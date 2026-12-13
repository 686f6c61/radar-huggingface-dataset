# scottlowry/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp es una cuantizacion mixta del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario scottlowry. El checkpoint emplea la herramienta oQ (oMLX v0.8.6rc2) para aplicar precision mixta sobre los pesos originales, combinando capas en 4, 6 y 8 bits con otras mantenidas en BF16. El resultado se distribuye en formato MLX, orientado a inferencia en hardware Apple Silicon.

El modelo base presenta una arquitectura denominada qwen4_moe, con un componente de lenguaje de 35.038B parametros logicos, una tabla de embeddings N-gram de 20.480B, un codificador visual de 0.447B y una cabeza MTP (multi-token prediction) de 0.859B. El checkpoint completo suma 56.823B parametros logicos y ocupa 63,4 GB en disco. La nomenclatura "A3B" sugiere un esquema de mezcla de expertos con aproximadamente 3B parametros activos, aunque este dato no se confirma en la informacion disponible.

La relevancia de esta publicacion es acotada: se trata de una cuantizacion derivada, sin descargas ni interacciones registradas, y sin model card detallada sobre capacidades, entrenamiento o evaluacion. Su interes practico reside en la tecnica de cuantizacion mixta y en la inclusion de una cabeza MTP y una tabla N-gram, elementos poco habituales que apuntan a optimizaciones de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, segun tag del repositorio) |
| Parametros totales | 56.823B logicos en el checkpoint completo (35.038B en el modelo de lenguaje) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupos 64 y 128, BF16, I64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos identificada como qwen4_moe. El checkpoint cuantizado conserva la estructura completa: un tronco de lenguaje de 35.038B parametros logicos, una tabla de embeddings N-gram de 20.480B, un codificador de vision de 0.447B y una cabeza de prediccion multi-token (MTP) de 0.859B. La presencia conjunta de vision y MTP indica un modelo multimodal con soporte para decodificacion especulativa mediante prediccion de varios tokens por paso.

La cuantizacion aplicada por oQ distribuye la precision de forma no uniforme. El 58,1% de los pesos logicos (33.018B) se almacena en affine 4-bit con grupo 64, mientras que el 36,9% (20.950B) permanece en BF16; el resto se reparte entre affine 6-bit y 8-bit. Excluyendo la tabla N-gram, la media efectiva es de 4,934 bits por peso; incluyendola, asciende a 8,922 bits por peso. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados ni las tecnicas de alineacion (RLHF, DPO) empleadas en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el tronco de lenguaje de 35B parametros logicos soporta tareas generativas generales, aunque no se documentan evaluaciones especificas.
- Procesamiento de vision: el checkpoint incluye un codificador visual de 0.447B parametros, lo que habilita entrada de imagenes, sin detalle sobre resolucion o tareas soportadas.
- Prediccion multi-token (MTP): la cabeza dedicada de 0.859B parametros permite generar varios tokens por paso de decodificacion, lo que puede reducir la latencia en inferencia.
- Recuperacion mediante N-gram: la tabla de embeddings N-gram de 20.480B parametros sugiere un mecanismo de memoria o recuperacion basada en secuencias, sin documentacion adicional.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: al distribuirse en formato MLX, el checkpoint esta pensado para ejecutarse en equipos Mac con chip de la serie M mediante la libreria mlx, aprovechando la memoria unificada para cargar un modelo de gran tamano.
- Experimentacion con cuantizacion mixta: investigadores interesados en tecnicas de precision mixta pueden estudiar la distribucion de bits por capa y comparar su impacto en calidad frente al modelo base en BF16.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput al predecir varios tokens por paso, un caso de uso relevante para optimizacion de serving.
- Investigacion sobre recuperacion N-gram: la tabla de 20.480B parametros logicos abre la puerta a estudiar mecanismos de memoria basada en secuencias en tareas de copia, completado o recuperacion de contexto largo.
- Prototipado multimodal: el codificador visual integrado permite experimentar con tareas de imagen y texto en entornos de desarrollo sobre macOS, aunque sin garantias documentadas de calidad.
- Reproducibilidad de cuantizaciones: al publicar la distribucion exacta de bits y el desglose de almacenamiento, el repositorio sirve como referencia para replicar el pipeline de oQ sobre otros modelos Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 63,4 GB en disco (59,0 GiB); en MLX con memoria unificada se requiere al menos esa cantidad de RAM disponible, mas overhead de activaciones y cache KV.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M1, M2, M3 y M4); no se documenta soporte para GPU NVIDIA o AMD en esta publicacion.
- Cabe en consumer GPU: no en GPUs de consumo convencionales con 24 GB o menos; en Apple Silicon requiere configuraciones de memoria unificada alta (64 GB o superior, con margen para overhead).
- Opciones de despliegue: libreria mlx (formato nativo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp | 56.823B logicos (35.038B LM) | no disponible | MLX safetensors | no disponible | Hugging Face, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos Qwen MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa de rendimiento con alternativas de la misma categoria. La unica referencia directa es el modelo base sin cuantizar, del que no se documentan especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de model card sustantiva: no se documentan capacidades, idiomas, contexto, licencia ni evaluaciones, lo que impide validar el comportamiento del modelo en produccion.
- Licencia no especificada: al no indicarse la licencia, no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B antes de cualquier despliegue.
- Cuantizacion agresiva: el 58,1% de los pesos logicos esta en 4 bits, lo que puede degradar la calidad en tareas sensibles a precision, como matematicas o codigo, sin que existan evaluaciones publicadas que lo cuantifiquen.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a equipos Apple Silicon, lo que excluye infraestructura basada en NVIDIA habitual en produccion.
- Riesgo de alucinacion: no evaluado; al ser una cuantizacion de un modelo base sin documentacion, no hay garantias sobre la tasa de errores facticos.
- Tamano elevado del checkpoint: 63,4 GB dificultan su uso en entornos con memoria limitada y complican la distribucion.
- Sin adopcion verificable: cero descargas y cero interacciones reducen la probabilidad de que existan pruebas de terceros sobre su funcionamiento.
- La tabla N-gram de 20.480B parametros logicos domina el almacenamiento (38,1 GiB en BF16) y su funcionamiento no esta documentado, lo que anade incertidumbre sobre el comportamiento real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scottlowry/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
