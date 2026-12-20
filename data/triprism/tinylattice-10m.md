# TriPrism/TinyLattice-10M

## Resumen

TinyLattice-10M es un transformer decoder-only de 10,36 millones de parametros entrenado desde cero por TriPrism, un autor independiente, con el objetivo declarado de explorar hasta donde puede llegar un modelo de escala minima. No es un asistente conversacional ni un modelo alineado: la propia model card advierte de que produce texto corto y poco coherente y de que obtiene puntuaciones cercanas al azar en los benchmarks mas exigentes.

Arquitectura clasica de transformer causal con 12 capas, dimension oculta de 256, atencion con GQA (4 cabezas de query y 2 de KV), QK-norm, MLP SwiGLU, posiciones RoPE y tokenizador BPE byte-level de 8.192 tokens con embeddings atados. La ventana de contexto es de 1.024 tokens y el modelo esta etiquetado unicamente para ingles.

Su relevancia es experimental y educativa: sirve como referencia reproducible de entrenamiento a escala minima, para estudiar dinamicas de entrenamiento en dos fases (preentrenamiento y continuacion con LR recalentado sobre una mezcla filtrada de UI, matematicas y codigo mas SciQ) y para validar pipelines de evaluacion o despliegue con un modelo de huella minima. No esta pensado para tareas de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal |
| Parametros totales | 10.362.624 (10,36 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible explicitamente; al ser safetensors en transformers, admite cuantizacion estandar (fp16/bf16, int8, int4) mediante librerias externas |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales de arquitectura: 12 capas, hidden size 256, atencion GQA con 4 query heads y 2 KV heads, QK-norm, MLP SwiGLU, RoPE, tokenizador byte-level BPE con vocabulario de 8.192 y embeddings atados.

## Arquitectura y entrenamiento

El modelo sigue el esquema estandar de un transformer causal decoder-only de escala reducida: 12 bloques con atencion de producto escalar escalada con Grouped Query Attention (4 cabezas de query, 2 de KV), normalizacion QK sobre las queries y claves, MLP SwiGLU y codificacion posicional rotatoria (RoPE). El tokenizador es un BPE byte-level con vocabulario de 8.192 tokens y embeddings atados entre entrada y salida, lo que reduce el numero de parametros efectivos dedicados a la capa de embedding.

El entrenamiento se realizo en dos ejecuciones documentadas. La Run 1 consistio en preentrenamiento desde cero en dos etapas (etiqueta `run1-final`). La Run 2 continuo el entrenamiento con un recalentamiento de learning rate de 6e-4 a 6e-5 sobre una mezcla filtrada de texto de UI, matematicas y codigo, mas el conjunto SciQ, manteniendo el contexto de 1.024 tokens. No se especifican en la informacion disponible el numero total de tokens vistos, la composicion exacta del dataset ni si se aplico RLHF, DPO o cualquier otra fase de alineacion; la model card indica explicitamente que el modelo no tiene ajuste de seguridad.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 1.024 tokens.
- Continuacion de prompts cortos con coherencia local limitada; la model card describe las salidas como "texto corto y poco coherente".
- Capacidad muy limitada de razonamiento aritmetico elemental: 38,0 en ArithMark-3 (50 items).
- Capacidad parcial de completar enunciados factuales sencillos: 61,80 de precision en SciQ y 34,8 (acc_norm) en HellaSwag, por encima del azar.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades multimodales (vision, audio) ni de agentes multi-paso.
- No dispone de capacidades multilingues: solo ingles.

## Casos de uso

- Docencia y formacion en entrenamiento de LLM: usar TinyLattice-10M como caso reproducible para explicar el ciclo completo de preentrenamiento, continuacion con LR recalentado y evaluacion con lm-eval, dado que su huella de 10,36 M de parametros permite entrenar y evaluar en una unica GPU de consumo.
- Validacion de pipelines de inferencia: sirve como modelo de humo para probar integraciones con `transformers`, text-generation-inference o endpoints compatibles antes de desplegar modelos mayores, gracias a su carga rapida y a su tamano de repositorio minimo.
- Experimentos de investigacion sobre escalado: util como punto de referencia en la curva de parametros para comparar perdida y precision en tareas como HellaSwag o SciQ frente a modelos de 50 M, 100 M o 1 B.
- Pruebas de cuantizacion y compresion: al ser un modelo pequeno con pesos safetensors, permite medir el impacto de cuantizaciones int8/int4 en perplejidad y latencia sin coste de infraestructura apreciable.
- Generacion de texto de relleno en entornos de desarrollo: util para pruebas unitarias de aplicaciones que consumen un endpoint de generacion de texto, donde se necesita una respuesta valida pero no de calidad.
- Estudio de sesgos y deriva en modelos no alineados: su falta de ajuste de seguridad y su sesgo hacia texto de UI, matematicas y codigo lo convierten en un objeto de analisis controlado para medir como se manifiestan estos sesgos en modelos de escala minima.

## Benchmarks y rendimiento

Resultados zero-shot sobre conjuntos completos, segun la model card. HellaSwag y SWAG son las cifras originales; PIQA hasta LAMBADA provienen de la ejecucion completa de lm-eval. `acc_norm` es la precision normalizada por longitud.

| Benchmark | acc | acc_norm | Azar |
|---|---:|---:|---:|
| HellaSwag | 31,9 | 34,8 | 25 |
| SWAG | 32,6 | 39,9 | 25 |
| PIQA | 57,89 | 56,42 | 50 |
| ARC-Easy | 37,46 | 35,35 | 25 |
| ARC-Challenge | 17,32 | 24,06 | 25 |
| SciQ | 61,80 | 53,10 | 25 |
| OpenBookQA | 13,80 | 27,20 | 25 |
| WinoGrande | 50,43 | — | 50 |
| LAMBADA | 19,33 (ppl 231) | — | — |
| ArithMark-3 (50 items) | 38,0 | — | — |

Segun la model card, el modelo supera claramente el azar en HellaSwag, SWAG, ARC-Easy y SciQ, y se situa en el nivel del azar en WinoGrande y ARC-Challenge. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (10,36 M de parametros a 4 bytes por parametro, unos 41 MB de pesos) y alrededor de 20-30 MB en fp16/bf16 o cuantizacion int8/int4, mas el overhead de activaciones y KV cache para 1.024 tokens, que es despreciable.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 3060, RTX 4090, A100 o H100; tambien es viable en CPU.
- Cabe holgadamente en GPU de consumo, incluso en iGPU y en dispositivos con poca memoria.
- Opciones de despliegue: `transformers` (metodo oficial documentado en la model card), text-generation-inference por la etiqueta `text-generation-inference`, y endpoints compatibles (`endpoints_compatible`); llama.cpp u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo y la ventana de 1.024 tokens, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, el modelo comparte rango de escala con otros transformers causales de decenas de millones de parametros entrenados desde cero con fines educativos, pero no se dispone de datos de esos modelos en la informacion proporcionada para construir una tabla comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyLattice-10M | 10,36 M | 1.024 | Apache 2.0 | Hugging Face |
| Alternativas de escala similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad muy reducida: la model card advierte de que los hechos son poco fiables y de que las salidas largas derivan; no debe usarse para tareas que requieran precision factual.
- Riesgo alto de alucinacion: con 10,36 M de parametros y sin ajuste de alineacion, el modelo puede generar afirmaciones incorrectas con fluidez local.
- Sesgo de dominio: el entrenamiento esta sesgado hacia texto de interfaz de usuario, matematicas y codigo, en ingles; el rendimiento fuera de esos dominios es limitado.
- Solo ingles: no hay soporte multilingue declarado.
- Ventana de contexto corta: 1.024 tokens, insuficiente para tareas que requieran contexto largo.
- Sin ajuste de seguridad: la model card indica explicitamente que no se use para nada importante.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion para tareas reales.
- No es un asistente: no tiene formato de chat ni instrucciones, por lo que no debe esperarse comportamiento conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/TriPrism/TinyLattice-10M
- Repositorio de pesos y assets: https://huggingface.co/TriPrism/TinyLattice-10M/tree/main
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios de codigo o demos) asociados al modelo.
