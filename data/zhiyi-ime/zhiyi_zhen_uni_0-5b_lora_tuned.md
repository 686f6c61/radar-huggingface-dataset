# zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned

## Resumen

zhiyi_zhen_uni_0.5B_lora_tuned es un conjunto de seis adaptadores LoRA (formato PEFT, rango 64 sobre todas las proyecciones de atención y MLP) entrenados sobre Qwen/Qwen2.5-0.5B para un motor de entrada (IME) de chino y inglés, publicados por el autor zhiyi-ime junto al proyecto Zhiyi IME. Cada adaptador resuelve una tarea concreta: conversión de frase completa (`compose`), predicción de siguiente palabra (`predict`), selección de candidatos del motor (`choice`), corrección ortográfica de lo tecleado (`correct`), ranking de notas del usuario (`rerank`) y mantenimiento de notas (`memory`). Los seis comparten una única matriz de salida (`out_head.safetensors`, 235 MB) sobre un subconjunto de 65.536 identificadores de token de Qwen: 49.152 filas comunes a todos y 16.384 adicionales solo para `correct`.

El modelo base es un transformer denso de 0,5B parámetros de Qwen (Qwen2.5-0.5B), por lo que la inferencia es perfectamente viable en CPU o GPU de gama doméstica, y la carga se hace una sola vez descargando el modelo base y cambiando el adaptador según la tarea. El interés actual reside en que cubre flujos de IME poco habituales: esquemas Pinyin (todos los estilos comunes, errores tipográficos, tecleo por bloques de palabras), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列), además de corrección de texto hablado desordenado y ranking de notas personales con salida `是`/`否`. El autor avisa de que ha detectado «problemas funcionales serios» en sus LoRA y está reentrenándolos, por lo que la ficha refleja un artefacto en estado inestable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) con adaptadores LoRA de rango 64 sobre todas las proyecciones de atencion y MLP (formato PEFT) |
| Parametros totales | 0,5B en el modelo base Qwen/Qwen2.5-0.5B; 141 MB por adaptador LoRA; matriz de salida compartida de 235 MB |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en la version GGUF (base); adaptadores LoRA en PEFT (base sin cuantizar) o GGUF |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT y matriz de salida), GGUF para llama.cpp (base Q8_0 de 676 MB y LoRA GGUF de 37 MB cada uno) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B, un transformer denso de 0,5B parámetros. Sobre él se aplican seis LoRA independientes de rango 64 sobre todas las proyecciones de atención y MLP, cada uno de 141 MB. La peculiaridad técnica principal es la matriz de salida compartida `out_head.safetensors`: los LoRA escriben únicamente sobre un subconjunto de los 151.936 identificadores de token de Qwen, con 49.152 filas comunes a los seis adaptadores y 16.384 filas adicionales reservadas a `correct`. La función `score()` de `zhiyi_uni.py` reparte los tokens fuera de esas 49.152 filas del mismo modo que se hizo durante el entrenamiento, algo necesario para no desalinear probabilidades.

Se publican además dos cabezas borrador (`draft_head/compose`, 252 MB, y `draft_head/correct`, 311 MB) que implementan decodificación especulativa greedy en `draft_head.py`: la generación con y sin cabeza borrador produce el mismo texto, pero la versión especulativa reduce el número de pasos. El ranking de notas (`rerank`) no usa la matriz de salida normal, sino la diferencia `logit(是) − logit(否)` en la última posición del prompt, de modo que los candidatos que comparten prefijo pueden reutilizar su caché KV. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del corpus ni técnica de alineación (RLHF/DPO).

## Capacidades

- Conversión de frase completa (`compose`): a partir de las teclas pulsadas genera el texto completo, en chino simplificado o tradicional, conservando el inglés en su sitio; también produce líneas de inglés, fórmulas y código.
- Predicción de siguiente palabra (`predict`) sin ninguna entrada del usuario.
- Selección de candidatos (`choice`): puntúa con log-probabilidad los candidatos del motor de entrada y coloca el mejor primero.
- Corrección ortográfica de lo tecleado (`correct`) y limpieza de texto hablado o desordenado (muletillas, repeticiones, autocorrecciones).
- Ranking de notas (`rerank`): decide si una nota del usuario es relevante ahora, con salida `是`/`否`.
- Mantenimiento de notas (`memory`): genera ediciones de las notas del usuario con salidas `加 …` / `改2 …` / `删3` / `无`.
- Campos opcionales compartidos: notas del usuario, texto antes y después del cursor y palabras propias del usuario coincidentes con las teclas.
- Esquemas de entrada: Pinyin (todos los estilos comunes, errores tipográficos, tecleo por bloques), Wubi 86, Zhuyin (Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Decodificación especulativa greedy mediante cabezas borrador para las tareas `compose` y `correct`.
- Multilingüe limitado a chino e inglés, con código mezclado (code-switching) en ambos sentidos.

## Casos de uso

- Motor de entrada de escritorio o móvil para usuarios de chino simplificado y tradicional: `compose` convierte la secuencia de teclas en la frase final mientras respeta las palabras en inglés intercaladas, lo que cubre el caso más frecuente de tecleo mixto zh/en.
- Corrección automática de entradas con esquemas minoritarios (Wubi 86, Cangjie 5/3, Zhuyin Dachen, Jyutping, Quick, Array 30): el adaptador `correct` repara errores tipográficos y ordena la frase sin necesidad de validar candidatos individuales.
- Asistente de escritura para texto dictado: `correct` elimina muletillas, repeticiones y autocorrecciones sobre transcripciones ruidosas, y `predict` sugiere la siguiente palabra sin que el usuario haya tecleado nada.
- Reordenación de candidatos en IME existentes: `choice` puede integrarse en un motor de terceros para rescorar la lista de candidatos mediante log P(candidato + token de fin | prompt), reutilizando la caché KV de los candidatos con prefijo común.
- Sistema de notas personales con memoria contextual: `rerank` filtra qué nota guardada es relevante en la conversación actual y `memory` genera operaciones de alta, edición y borrado (`加`, `改2`, `删3`, `无`) a partir de lo que escribe el usuario.
- Autocompletado de bajo coste en entornos sin GPU: con el GGUF Q8_0 (676 MB) y los adaptadores GGUF (37 MB cada uno) se ejecuta en llama.cpp sobre CPU, útil para clientes de escritorio con portátiles modestos.
- Generación asistida en producción con latencia contenida: las cabezas borrador de `compose` y `correct` permiten decodificación especulativa greedy que produce el mismo texto que la decodificación normal, con menos pasos por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card tampoco incluye métricas propias de evaluación para las seis tareas; declara explícitamente la existencia de «problemas funcionales serios» pendientes de corregir en un reentrenamiento.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B ocupa aproximadamente 1 GB en fp16 y del orden de 1,5 a 2 GB contando la matriz de salida compartida (235 MB); la cifra exacta no está publicada, porque el recuento de parámetros está marcado como no verificado y el tamaño lógico del repo (15,5 GB) incluye el historial de pesos, no una única copia en memoria.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM puede ejecutar el pipeline; es suficiente una RTX 3060, RTX 4090 o incluso GPU integradas con memoria compartida. Para carga en servidor, A100/H100 son sobredimensionadas para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente todas las actuales.
- Opciones de despliegue: PyTorch + Transformers + PEFT + Safetensors (`zhiyi_uni.py`, `example.py`); llama.cpp con el GGUF Q8_0 y los seis LoRA GGUF; el pipeline también es compatible con endpoints estándar (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible. Lo único medible es el ahorro de pasos de decodificación especulativa con `k=4` en la interfaz de `draft_head.generate`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi_zhen_uni_0.5B_lora_tuned | 0,5B (base) + 6 LoRA r64 de 141 MB | no disponible | IME chino/inglés multi-tarea | Apache 2.0 | Hugging Face, GGUF en el mismo repo |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Otros modelos especializados en IME chino | no disponible | no disponible | Conversión de teclas a texto | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (IME chino con múltiples esquemas de entrada y adaptadores LoRA por tarea); la comparación relevante se establece con el propio modelo base Qwen2.5-0.5B, del que este artefacto hereda arquitectura, licencia y capacidad general.

## Limitaciones y advertencias

- El autor declara en la model card haber identificado «problemas funcionales serios» en sus LoRA y estar reentrenándolos, con corrección prevista en la próxima actualización. No se recomienda su uso en producción en el estado actual.
- La matriz de salida compartida restringe el vocabulario efectivo: los token ids fuera de las 49.152 filas comunes (o de las 16.384 adicionales de `correct`) no deben usarse; hacerlo desalinea la generación. Solo `score()` gestiona el reparto correctamente.
- Cobertura idiomática limitada a chino e inglés; el inglés incluido corresponde a palabras intercaladas en frases chinas, no a generación general en inglés.
- Riesgo de alucinación inherente a un modelo de 0,5B, especialmente en tareas abiertas de `compose` sobre frases largas o código.
- El repositorio acumula numerosas revisiones de pesos (commits 1a59236, 8fdb747, b8a6c40, e294805, c464034, ac2cd1d y d4832f3) con cambios en distintas tareas en fechas distintas; conviene fijar la revisión concreta para reproducibilidad.
- Los adaptadores LoRA y la matriz de salida se entrenaron sobre una versión concreta de Qwen2.5-0.5B; cualquier reemplazo del base invalida el acuerdo de token ids.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de funcionamiento anteriores pesan más que la licencia para decisiones de producto.
- No hay datos publicados de sesgos, de evaluación cuantitativa ni de contexto máximo soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Paper citado en los tags (arXiv:2503.01840): https://arxiv.org/abs/2503.01840
