# tlwu/Muse-Glimmer-1.5-30B-UBTree

## Resumen

Muse-Glimmer-1.5-30B-UBTree es un modelo borrador (*drafter*) para decodificación especulativa en árbol, desarrollado por el usuario tlwu sobre el modelo objetivo Muse-Glimmer-1.5-30B de meta-models. No es un modelo generativo autonomo: se carga junto al modelo objetivo, que aporta el tokenizador, los embeddings de entrada y la cabeza LM, y su funcion es proponer arboles de tokens candidatos que el modelo objetivo verifica en una sola pasada hacia delante.

Tecnicamente, conserva el backbone DFlash-2 de cinco capas del asistente oficial Muse-Glimmer-1.5-30B-assistant y sustituye su selector en cadena por el selector de bigramas calibrado por profundidad de UBTree. Con 2.786.315.550 parametros en BF16 (frente a 2.772.159.744 del asistente oficial), realiza una pasada de borrador paralela de 15 posiciones (bloque de 16 con el token ancla) que se convierte en un arbol podado que el objetivo verifica de una vez mediante atencion en arbol.

Su relevancia reside en que implementa decodificacion especulativa en arbol con muestreo exactamente sin perdida (T > 0), lo que permite acelerar la inferencia del modelo objetivo sin degradar la distribucion de salida. El repositorio ocupa 5,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UBTreeDFlash2DraftModel (borrador de decodificacion especulativa en arbol; backbone DFlash-2 de 5 capas sliding-window de 2048 con convoluciones dinamicas agrupadas) |
| Parametros totales | 2.786.315.550 (BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto propio; ventana deslizante de 2048 por capa en el backbone borrador |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

Detalles adicionales de arquitectura: hidden 6656, 32 cabezas de atencion y 8 cabezas KV, dimension de cabeza 128. Selector CP bigram de rango 256 con factores de token (codebook libre mas residual MLP sobre embeddings profundos del objetivo, 6656 → 1024 → 256) y escalas α, λ por profundidad. Capas de caracteristicas del objetivo: 1, 13, 25, 37 y 49 (salidas de capa). Tamano de bloque 16 (ancla mas 15 posiciones de borrador), token de mascara 201818, 64 candidatos por posicion. Perfiles de arbol: concurrencia 1 con budget 63 y width 16; concurrencia 4 con budget 31 y width 12; τ = 0.5 para T > 0.

## Arquitectura y entrenamiento

El borrador combina dos componentes. El backbone DFlash-2 lee caracteristicas del modelo objetivo (salidas de las capas 1, 13, 25, 37 y 49) y predice 15 posiciones futuras en paralelo a partir de un bloque compuesto por un ancla y 15 tokens de mascara. Sobre esas predicciones, la cabeza LM del objetivo puntua los estados del backbone; los 64 candidatos superiores por posicion se conectan mediante el selector UBTree `s_d(a, b) = α_d · u_d(b) + λ_d · (P h_d ⊙ φ(a))ᵀ ψ(b)` (rango 256), generando log-probabilidades de transicion de forma `[15, 64, 64]`. Una busqueda DARTree podada conserva las mejores extensiones por profundidad y selecciona los nodos de mayor puntuacion global. El objetivo verifica todos los nodos a la vez con atencion en arbol. En decodificacion voraz se sigue el argmax del objetivo; en muestreo (T > 0) el esquema es exactamente sin perdida: los `n − 1` sucesores superiores son propuestas deterministas y un hijo se muestrea de la distribucion de cola del selector (con temperatura de cola τ = 0.5), aceptando el hijo determinista si coincide con `y ~ p` o probando el muestreado con `min(1, p_res / q_tail)` y emitiendo desde el residual en caso de rechazo.

El entrenamiento parte del asistente oficial: se copian el backbone DFlash-2 y, a traves de los factores de codebook y la proyeccion oculta, el selector DFlash-2 (la retícula inicial coincide con la de DFlash-2); los MLP profundos de factores arrancan a cero y las escalas de profundidad a uno. Los datos son 193.982 rollouts (882,5 M de tokens, 524,4 M generados) regenerados por el propio Muse-Glimmer-1.5-30B a T = 1 (top-p 0,95, top-k 64) a partir de open-perfectblend, OpenCodeReasoning, Nemotron-Post-Training-Dataset-v2 y trayectorias SWE-smith (turnos de tool calling), con esfuerzo de razonamiento mixto y decontaminacion frente a SPEED-Bench y LiveCodeBench v6 (solapamiento de 13-gramas). La funcion objetivo es KL directa desde la distribucion del objetivo a T = 1 hacia el selector sobre los 256 candidatos superiores del proponente, mas 0,1 × entropia cruzada del proponente, con 512 anclas por secuencia. El calendario es de una epoca con FSDP2 sobre 7 × H200, batch global de 28 secuencias, AdamW y LR 2e-4 para el selector (el resto de hiperparametros no esta disponible en la informacion proporcionada).

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa en arbol para el modelo objetivo Muse-Glimmer-1.5-30B.
- Generacion de propuestas paralelas de 15 posiciones por pasada de borrador (bloque de 16).
- Construccion de arboles de tokens podados (DARTree) con seleccion global de nodos (budget 63 / width 16 en concurrencia 1; budget 31 / width 12 en concurrencia 4).
- Muestreo exactamente sin perdida para T > 0, con gestion de residual en rechazo.
- Verificacion en una unica pasada hacia delante del objetivo mediante atencion en arbol.
- Soporte de tablas de factores precalculadas opcionales (`predecessor_table` / `successor_table`, `[202048, 256]` BF16) para exportadores como ONNX Runtime GenAI.
- No genera texto por si solo: requiere el modelo objetivo para tokenizador, embeddings y cabeza LM.
- Capacidades multilingues, tool calling, vision o agentes: no disponibles como capacidades propias del borrador (heredadas del modelo objetivo).

## Casos de uso

- Servicio de inferencia de Muse-Glimmer-1.5-30B con baja latencia: el borrador se carga junto al objetivo en un motor compatible (por ejemplo SGLang, cuya implementacion DFlash-2 de este objetivo se tomo como referencia) para reducir el numero de pasadas del modelo grande por token generado.
- Despliegue de chat interactivo en produccion: con T > 0 el esquema de muestreo es exactamente sin perdida, por lo que la aceleracion no altera la distribucion de salida del objetivo, requisito habitual en aplicaciones de cara al usuario.
- Generacion de codigo asistida con tool calling: el entrenamiento incluye trayectorias SWE-smith con turnos de tool calling y OpenCodeReasoning, por lo que el borrador esta especializado en proponer tokens plausibles en flujos de codigo y llamadas a herramientas.
- Razonamiento de multiples pasos: los datos de entrenamiento incluyen esfuerzo de razonamiento mixto y Nemotron-Post-Training-Dataset-v2, lo que cubre trazas de razonamiento largas donde la especulacion en arbol amortiza mejor el coste.
- Exportacion a motores ONNX Runtime GenAI: las tablas de factores precalculadas (`ubtree_factor_tables.safetensors`) permiten a un exportador evitar evaluar los MLP de factores sobre las 202.048 filas de embeddings en tiempo de carga.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repo sirve como implementacion de referencia de UBTree frente al selector en cadena del asistente oficial, con perfiles `bs1` y `bs4` en `config.json`.
- Ajuste de concurrencia en servidores con batching: los dos perfiles de arbol permiten intercambiar budget y width segun la concurrencia (1 frente a 4) para equilibrar tasa de aceptacion y coste de verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El borrador tiene 2.786.315.550 parametros en BF16; el repositorio ocupa 5,8 GB. La VRAM total depende del modelo objetivo Muse-Glimmer-1.5-30B, cuyos requisitos no estan disponibles en la informacion proporcionada.
- El entrenamiento se realizo con FSDP2 sobre 7 × H200, lo que indica que el borrador se entreno en GPUs de centro de datos, aunque la inferencia del borrador aislado es mucho mas ligera que el entrenamiento.
- No hay datos sobre si el borrador cabe en GPU de consumo; el tamaño de pesos de 5,8 GB sugiere que si, pero no se dispone de cifras verificadas de VRAM para inferencia.
- Opciones de despliegue: motores que implementen el contrato de servicio DFlash-2 (la referencia citada es SGLang); exportacion a ONNX Runtime GenAI mediante las tablas de factores. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El diseno busca reducir pasadas del objetivo verificando hasta 63 nodos no raiz en una sola pasada (concurrencia 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UBTree (este) | 2.786.315.550 (BF16) | Ventana deslizante 2048 por capa en el backbone | Borrador UBTree (arbol) para Muse-Glimmer-1.5-30B | apache-2.0 | Hugging Face (12 descargas, 1 like) |
| Muse-Glimmer-1.5-30B-assistant (oficial) | 2.772.159.744 | Ventana deslizante 2048 por capa en el backbone | Borrador DFlash-2 con selector en cadena | no disponible | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B (objetivo) | no disponible | no disponible | Modelo generativo objetivo | no disponible | Hugging Face (meta-models) |

La diferencia clave frente al asistente oficial es el selector: UBTree sustituye la cadena por un arbol podado con selector de bigramas calibrado por profundidad, manteniendo el mismo backbone DFlash-2 de cinco capas.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Muse-Glimmer-1.5-30B no puede generar texto (necesita tokenizador, embeddings y cabeza LM).
- El contrato de servicio es estricto: las caracteristicas de borrador deben ser las salidas de las capas 1, 13, 25, 37 y 49; los tokens del bloque usan el embedding crudo del objetivo (sin RMSNorm); la atencion del borrador es bidireccional dentro del bloque; la verificacion en capas deslizantes ve los tokens confirmados desde `P + d − 2047` mas los ancestros del arbol; y el muestreo del objetivo aplica temperatura, top-k y top-p sobre la distribucion completa. Un motor que no reproduzca estos detalles puede degradar la tasa de aceptacion o romper la garantia de muestreo sin perdida.
- El muestreo sin perdida solo esta garantizado con el esquema de cola descrito (τ = 0.5); otros esquemas de muestreo del arbol no estan cubiertos.
- Los perfiles de arbol publicados son solo dos (concurrencia 1 y 4); no hay datos para otras concurrencias.
- El modelo se entreno con datos regenerados por el propio objetivo y decontaminados frente a SPEED-Bench y LiveCodeBench v6; no hay evaluaciones independientes publicadas.
- Riesgo de sesgos y alucinacion: no disponible como dato especifico del borrador; hereda los del modelo objetivo en la medida en que propone tokens.
- Idiomas soportados: no disponibles.
- Uso comercial: permitido bajo Apache 2.0 para el borrador; las condiciones del modelo objetivo deben verificarse por separado.
- El recuento de parametros figura como no verificado en los metadatos del repositorio; no debe inferirse el tamaño de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlwu/Muse-Glimmer-1.5-30B-UBTree
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente oficial DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Paper UBTree: https://arxiv.org/abs/2609.39972
- Codigo (fork): https://github.com/tianleiwu/ubtree/tree/muse-glimmer-ubtree
- Repositorio original UBTree: https://github.com/inclusionAI/ubtree
- Implementacion del borrador: https://github.com/tianleiwu/ubtree/blob/muse-glimmer-ubtree/training/specforge/modeling/draft/ubtree_dflash2.py
