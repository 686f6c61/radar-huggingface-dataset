# Thunai-edge/Nemotron-3-Diarization

## Resumen

Nemotron-3-Diarization es un modelo de diarización de hablantes (identificación de "quién habla y cuándo") desarrollado originalmente por NVIDIA. El repositorio analizado, Thunai-edge/Nemotron-3-Diarization, no es un modelo nuevo sino un espejo (mirror) sin modificar de un único fichero en formato GGUF cuantizado a q8_0, extraído del repositorio oficial nvidia/Nemotron-3-Diarization en el commit 52a4326. Su función es servir como punto de descarga para la aplicación de escritorio Thunai Edge, que ejecuta el modelo mediante NeMo-Speech.cpp y recurre al repositorio de NVIDIA como respaldo si este espejo no está disponible.

El modelo cuenta con 99.260.363 parámetros según los metadatos del Hub y está etiquetado con el pipeline voice-activity-detection, además de las etiquetas speaker-diarization, gguf y mirror. El fichero GGUF ocupa 107.012.128 bytes (aproximadamente 0,1 GB), lo que refleja una cuantización de 8 bits por peso. La licencia es OpenMDW 1.1, que el repositorio redistribuye junto con una copia del acuerdo, tal y como exige dicha licencia.

La relevancia de esta ficha radica en su carácter de artefacto de distribución: no aporta pesos nuevos ni ajustes, sino una copia byte a byte verificable mediante SHA-256. Para desarrolladores que necesiten integrar diarización en pipelines de audio en local, el interés está en el modelo original de NVIDIA, mientras que este repositorio resulta útil únicamente como CDN alternativo o como ejemplo de empaquetado GGUF para inferencia con NeMo-Speech.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarización de hablantes; detalles en la model card original de NVIDIA) |
| Parametros totales | 99.260.363 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (GGUF); el repositorio original ofrece safetensors y checkpoint .nemo |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (Nemotron-3-Diarization.q8_0.gguf); safetensors y .nemo en el repositorio de NVIDIA |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo. Se trata de un modelo de diarización de hablantes con pipeline voice-activity-detection, orientado a segmentar audio por hablante ("who spoke when"). El repositorio espejo no incluye descripción de arquitectura, datos de entrenamiento, número de tokens ni procesos de RLHF o DPO; esos detalles, según la propia model card del espejo, están en la model card original de NVIDIA, copiada como ORIGINAL_README.md y no incluida en la información disponible.

La innovación relevante de este repositorio no es técnica sobre el modelo, sino de empaquetado y verificación: el fichero GGUF es byte a byte idéntico al del repositorio de NVIDIA en el commit indicado, con SHA-256 08456d9e22cd9a323c0364d98375f3746d6e68507ebb705cd46438c534c7a3a1, y está pensado para ejecutarse con NeMo-Speech.cpp, una implementación en C++ orientada a inferencia local. No se ha retrenado, convertido ni editado ningún peso.

## Capacidades

- Diarización de hablantes: separación de audio en segmentos atribuidos a distintos hablantes.
- Detección de actividad de voz (voice activity detection), según el pipeline declarado.
- Ejecución local mediante NeMo-Speech.cpp en formato GGUF q8_0.
- Integración en aplicación de escritorio (Thunai Edge) con mecanismo de respaldo hacia el repositorio de NVIDIA.
- Verificación de integridad mediante SHA-256 del fichero distribuido.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, razonamiento multi-paso, visión o audio generativo: no disponibles; el modelo está especializado en procesamiento de audio para diarización.

## Casos de uso

- Transcripción de reuniones con atribución de hablante: el modelo segmenta el audio por interlocutor y permite etiquetar cada fragmento de una transcripción generada por un ASR independiente, lo que facilita actas y resúmenes por participante.
- Subtitulado de entrevistas y podcasts: al identificar cambios de hablante, se pueden generar subtítulos con etiquetas de quién habla en cada momento, mejorando la accesibilidad y la revisión editorial.
- Análisis de llamadas de atención al cliente: la diarización permite separar la voz del agente y del cliente para medir tiempos de habla, solapamientos y calidad de la conversación en grabaciones de contact center.
- Investigación cualitativa y ciencias sociales: segmentación automática de entrevistas semiestructuradas para agilizar la codificación por participante y el análisis de turnos de palabra.
- Verificación de reuniones y actas legales: la atribución de intervenciones sirve como apoyo en la revisión de actas y en la trazabilidad de quién dijo qué en entornos con requisitos de documentación.
- Procesamiento local con privacidad: al ejecutarse con NeMo-Speech.cpp en formato GGUF q8_0, es adecuado para despliegues en escritorio donde el audio no debe salir del dispositivo, como en entornos sanitarios o jurídicos.
- Pipeline de preprocesado para ASR: la salida de diarización se puede usar como entrada para separar flujos de audio antes de la transcripción, reduciendo errores en conversaciones con múltiples voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 99,3 millones de parámetros en q8_0 (fichero de 107 MB), la huella de pesos es de aproximadamente 0,1 GB, a la que hay que sumar memoria para buffers de audio y estados intermedios no cuantificados.
- GPU recomendadas: no disponibles; por tamaño, el modelo es apto para GPUs de consumo, aunque la información no confirma requisitos oficiales.
- ¿Cabe en GPU de consumo? Por el tamaño del fichero (0,1 GB) es previsible que sí en la mayoría de GPU modernas, pero no hay confirmación en la información disponible.
- Opciones de despliegue: NeMo-Speech.cpp (mencionado explícitamente en la model card); otros runners GGUF no están confirmados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thunai-edge/Nemotron-3-Diarization (espejo) | 99.260.363 | no disponible | GGUF q8_0 | OpenMDW 1.1 | Hugging Face (espejo) |
| nvidia/Nemotron-3-Diarization (original) | 99.260.363 | no disponible | safetensors, .nemo, GGUF | OpenMDW 1.1 | Hugging Face (oficial) |
| Otros modelos de diarización | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (por ejemplo, modelos de diarización de pyannote o similares) no está disponible en la información proporcionada. La diferencia principal entre el espejo y el original es de distribución, no de capacidades: mismo fichero, misma licencia y mismo SHA-256.

## Limitaciones y advertencias

- El repositorio no es un modelo independiente: es una copia sin modificar de un fichero de NVIDIA; cualquier limitación del modelo original aplica íntegramente.
- La información sobre sesgos, alucinación, idiomas y contexto no está disponible en este repositorio; debe consultarse la model card original de NVIDIA (ORIGINAL_README.md).
- La licencia OpenMDW 1.1 impone condiciones de uso y redistribución; para uso comercial es necesario revisar el texto completo del acuerdo incluido como LICENSE.
- El repositorio solo contiene el fichero GGUF q8_0; para safetensors o el checkpoint .nemo hay que acudir al repositorio oficial de NVIDIA.
- El pipeline declarado es voice-activity-detection, lo que puede no cubrir todos los matices de una diarización completa; conviene validar el comportamiento en el caso de uso concreto.
- Al ser un espejo de un tercero, la disponibilidad y el mantenimiento dependen de Thunai-edge; la aplicación ya contempla un mecanismo de respaldo hacia NVIDIA.
- No hay datos de benchmarks ni de rendimiento publicados en la información disponible, por lo que no se puede avalar su precisión frente a alternativas.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/Thunai-edge/Nemotron-3-Diarization
- Repositorio original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Commit de origen: https://huggingface.co/nvidia/Nemotron-3-Diarization/tree/52a432672732425e4c19765b9fec9b5810e6f4ba
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
