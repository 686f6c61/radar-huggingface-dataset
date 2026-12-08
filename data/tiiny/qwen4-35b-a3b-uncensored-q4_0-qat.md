# Tiiny/Qwen4-35B-A3B-Uncensored-Q4_0-QAT

## Resumen

Qwen4-35B-A3B-Uncensored-Q4_0-QAT es una variante afinada de la familia Qwen4, publicada por Tiiny AI sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con 256 expertos y enrutamiento top-8. Emplea la clase `Qwen4MoeForConditionalGeneration` e incorpora pesos multimodales de vision (pipeline image-text-to-text), ademas de una ventana de contexto declarada de 1 millon de tokens.

El modelo se distribuye como checkpoint BF16 en `safetensors` (34 shards, repositorio de 38,4 GB) entrenado con quantization-aware training (QAT) orientado a cuantizacion Q4_0, de modo que la conversion a GGUF Q4_0 para motores locales como llama.cpp o PowerInfer mantenga la calidad. La modificacion respecto al base consiste en una reduccion de rechazos innecesarios (variante "uncensored") preservando el razonamiento general y los pesos de vision.

Es relevante para desarrolladores que necesitan desplegar un modelo MoE grande con contexto muy largo en hardware modesto: al activar solo 3B de parametros, el coste de inferencia por token se aproxima al de un modelo denso pequeno, mientras que la capacidad efectiva y el contexto de 1M tokens lo sitúan en otra categoria. La licencia Apache-2.0 heredada facilita el uso comercial, aunque la reduccion de rechazos exige controles de seguridad propios en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4MoeForConditionalGeneration`), atencion densa (`qsa_dense_attention: true`), `mtp_num_hidden_layers: 0` |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B por token (256 expertos, enrutamiento top-8) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | QAT orientado a Q4_0; checkpoint nativo BF16; conversion a GGUF Q4_0 documentada |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `safetensors` BF16, 34 shards (~38,4 GB); conversion a GGUF Q4_0 |
| Modalidades | Texto e imagen (image-text-to-text) |
| Libreria | transformers (requiere version compatible con Qwen4 y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 256 expertos y enrutamiento top-8, lo que resulta en unos 3B de parametros activos sobre un total de 35B. La model card indica atencion densa (`qsa_dense_attention: true`) y ausencia de capas MTP (`mtp_num_hidden_layers: 0`), es decir, sin decodificacion especulativa multi-token integrada en el checkpoint. El modelo base es multimodal: incluye pesos de vision y se etiqueta como image-text-to-text, por lo que acepta entradas de imagen y texto.

El entrenamiento del checkpoint publicado es quantization-aware training (QAT) con un esquema compatible con Q4_0, de forma que la cuantizacion a 4 bits no degrade significativamente la calidad respecto al BF16. Sobre esa base, Tiiny AI aplico un post-procesado "uncensored" que reduce los rechazos innecesarios manteniendo el razonamiento general y los pesos multimodales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO especificas para esta variante.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Capacidad de codigo y matematicas heredada del modelo base Qwen4 (no cuantificada en la informacion disponible).
- Soporte bilingue: ingles y chino.
- Reduccion de rechazos: responde a peticiones que el modelo base rechazaria por defecto, manteniendo el razonamiento general.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Despliegue en motores locales tras conversion a GGUF Q4_0 (llama.cpp, PowerInfer).

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion ni recuperacion externa.
- Procesamiento de imagenes en pipelines de documentacion: al ser image-text-to-text, permite extraer informacion de capturas, graficos o documentos escaneados y combinarla con texto en una misma conversacion.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_0 reduce el peso a unos 20 GB aproximadamente, lo que permite ejecutarlo en GPUs de consumo alto o en configuraciones multi-GPU modestas mediante llama.cpp.
- Asistentes de investigacion sin restricciones de rechazo: util para exploracion de temas sensibles (seguridad, analisis de contenido) donde los rechazos por defecto del base interrumpen el flujo, con controles de seguridad aplicados en la capa de aplicacion.
- Generacion de codigo en entornos aislados: la naturaleza MoE con 3B activos mantiene la latencia baja por token, adecuada para autocompletado y generacion en IDE con contexto de repositorio completo.
- Traduccion y localizacion en/zh: cobertura bilingue para equipos que trabajan con documentacion tecnica en ingles y chino.
- Chat de atencion al cliente multi-turno: el contexto largo permite mantener historiales extensos y referencias a conversaciones anteriores sin perdida de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~70 GB para los 35B parametros totales; requiere multiples GPU (por ejemplo, 2x A100 40 GB o 1x H100 80 GB) para cargar el checkpoint completo sin cuantizar.
- VRAM estimada en Q4_0: aproximadamente 20 GB para los pesos, mas overhead de contexto; cabe en una RTX 4090 (24 GB) con contexto moderado, o en 2x RTX 3090/4090 para contexto largo.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; RTX 4090, RTX 3090 o A6000 para Q4_0.
- Despliegue: transformers con `trust_remote_code=True` para BF16; conversion a GGUF Q4_0 para llama.cpp y PowerInfer. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Al activar solo ~3B parametros por token, el coste computacional por token es bajo en comparacion con un denso de 35B, pero la memoria requerida sigue siendo la del modelo completo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q4_0-QAT | 35B / ~3B | 1M | Apache-2.0 | Si (imagen-texto) | Variante QAT Q4_0 con rechazos reducidos |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B | 1M | Apache-2.0 | Si (imagen-texto) | Modelo original con rechazos por defecto |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La reduccion de rechazos implica que el modelo puede generar contenido inapropiado, danino o ilegal; el despliegue en produccion exige filtros y politicas de seguridad propios en la capa de aplicacion.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base Qwen4 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos generativos; el contexto de 1M tokens no elimina la posibilidad de fabricar informacion, especialmente en tareas de recuperacion.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia Apache-2.0 permite uso comercial, pero el autor declina responsabilidad sobre el cumplimiento legal del contenido generado.
- El checkpoint es BF16 de 38,4 GB; la ventaja de la cuantizacion Q4_0 solo se materializa tras la conversion a GGUF, que no se incluye en el repositorio.
- Requiere una version de transformers compatible con Qwen4 y `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor.
- No se han publicado benchmarks que verifiquen la degradacion por cuantizacion ni la calidad de la variante uncensored frente al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Uncensored-Q4_0-QAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
