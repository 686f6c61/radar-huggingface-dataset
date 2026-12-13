# SC117/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario SC117 sobre el trabajo de cuantizacion de Unsloth. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, al que se le anade una capa de prediccion n-gram por capa (PLE) de 20.500 millones de parametros, vision y decodificacion especulativa multi-token (MTP). El resultado es un modelo multimodal (image-text-to-text) con contexto largo y modo de razonamiento.

La particularidad de esta ficha es el proceso de "abliteracion por trasplante de tensores": el autor modifica exactamente 78 proyecciones de escritura del flujo residual en las capas intermedias L8-L33 a partir de pesos BF16 sin perdida, y las recuantiza con la imatrix oficial de Unsloth manteniendo el tipo GGML original por capa. Los 834 tensores restantes de 912 permanecen identicos byte a byte al modelo oficial. El resultado es un modelo sin los mecanismos de rechazo del original, pensado para red-teaming, investigacion de alineacion y generacion sin restricciones.

El modelo es relevante porque combina un MoE eficiente (solo 3B activos) con capacidades multimodales y de razonamiento, en un formato GGUF listo para llama.cpp, con licencia Apache 2.0 y un volumen de descargas muy alto (mas de 5,6 millones), lo que indica una adopcion amplia en la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capa PLE n-gram por capa, vision y MTP |
| Parametros totales | 35B (MoE) + 20,5B PLE por capa; 34.531.328 segun safetensors declarados |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (etiqueta "long-context", sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinamico Unsloth (9 tiers), tipos GGML por capa preservados |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. Incorpora tres componentes adicionales: una capa de prediccion n-gram por capa (PLE) de 20,5B parametros, un codificador de vision que habilita la pipeline image-text-to-text, y decodificacion especulativa multi-token (MTP) para acelerar la generacion. El contexto es largo segun la etiqueta del autor, aunque no se publica la cifra exacta.

El proceso de abliteracion de esta version concreta actua sobre 78 proyecciones de escritura del flujo residual en las capas L8-L33 (26 capas por 3 escritores), partiendo de pesos BF16 sin perdida y recuantizando con la imatrix oficial de Unsloth al tipo GGML original de cada capa. El resto de tensores (834 de 912) se mantiene identico byte a byte, verificado con hash blake2b y con delta de tamano de 0 bytes. El 7 de diciembre de 2026 el autor sincronizo los pesos MTP con la actualizacion oficial de Qwen mediante injerto in-place de blk.40.* (30 de 30 MTP coincidentes). No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de pensamiento (etiquetas think) segun las etiquetas del autor.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision integrado.
- Generacion de codigo y matematicas, herencia del modelo base Qwen4.
- Contexto largo, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa multi-token (MTP) para reducir latencia.
- Modelo "abliterated": sin los mecanismos de rechazo del original, orientado a generacion sin restricciones.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sin censura permite generar respuestas que el original rechazaria, util para auditar filtros y disenar contramedidas en pipelines de moderacion.
- Investigacion de alineacion: comparar el comportamiento del modelo abliterated frente al original en las mismas prompts permite estudiar que direcciones del flujo residual codifican el rechazo.
- Inferencia local en hardware de consumo: al ser un MoE con solo 3B activos y estar en GGUF, puede ejecutarse en llama.cpp con cuantizaciones bajas en GPUs de gama media.
- Procesamiento de documentos con imagenes: la pipeline image-text-to-text permite extraer y razonar sobre tablas, capturas y diagramas en ingles o chino.
- Asistentes de codigo en local: la ventana de contexto larga y el modo de razonamiento permiten analizar repositorios completos sin enviar codigo a la nube.
- Analisis de conversaciones multi-turno largas: el contexto extendido y la decodificacion MTP permiten mantener sesiones extensas con latencia contenida.
- Generacion creativa sin restricciones: escritura de ficcion o contenido que el modelo base filtraria, con la advertencia de que el autor no asume responsabilidad sobre el uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras concretas; el repo ocupa 488,6 GB e incluye 9 tiers de cuantizacion, por lo que el tier mas bajo cabe previsiblemente en GPUs de consumo y el mas alto requiere multiples GPUs.
- El autor enlaza una variante GSQ-RCO de 12-16 GB, lo que sugiere que existe un tier que cabe en una GPU de 16 GB.
- GPU recomendadas: no disponible; por el tamano del modelo base, un denso equivalente de 35B requeriria A100/H100, pero el MoE con 3B activos reduce el requisito de computo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extension Ollama y otros frontends compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B + 20,5B PLE | ~3B | no disponible | Apache 2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B + 20,5B PLE | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B + 20,5B PLE | ~3B | no disponible | Apache 2.0 | safetensors |

La diferencia principal frente a las dos alternativas es la abliteracion: este modelo elimina los rechazos a cambio de modificar 78 tensores, mientras que el base de Unsloth y el original de Qwen mantienen la alineacion intacta. No se dispone de datos de rendimiento comparativo entre las tres versiones.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o sesgado; no es apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la abliteracion puede agravar la confianza en afirmaciones falsas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no se publica, lo que impide planificar el troceado de documentos con precision.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede incumplir normativas locales de contenido; revisar antes de desplegar.
- El proceso de abliteracion modifica solo 78 tensores, pero no hay evaluacion publica del impacto en calidad o coherencia tras el cambio.
- El repo es muy grande (488,6 GB) por incluir 9 tiers; descargar solo el tier necesario.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
