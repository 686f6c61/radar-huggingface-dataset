# QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF

## Resumen

Gemma 4 E4B IT QUASAR Q4_0 GGUF es una cuantización de 4 bits del modelo instructivo Gemma 4 E4B de Google, publicada por QUASAR-QAT el 10 de septiembre de 2026. No es una cuantización convencional posterior al entrenamiento: el checkpoint GGUF almacena directamente los códigos INT4 y las escalas obtenidos mediante entrenamiento con cuantización consciente (QAT), sin recuantizar después los pesos. El resultado es un archivo de 5,23 GB que se ejecuta con el runtime estándar Q4_0 de llama.cpp, Ollama y LM Studio.

La relevancia de esta variante radica en la fidelidad numérica: según la model card, su divergencia KL respecto al modelo BF16 de referencia es de 0,044, frente a 0,088 de la cuantización QAT oficial de Google y 0,193 de una Q4_0 sin imatrix. El modelo base es multimodal (texto e imagen), con ventana de contexto de 131.072 tokens, modo de razonamiento activado por defecto y soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (proyector de visión BF16 + torre de texto), no disponible el detalle exacto de capas |
| Parametros totales | 7.463.013.674 (metadatos del Hub para los pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_0 (lineales en 4 bits con escalas entrenadas por grupo de 64; embeddings de tokens en Q6_K); proyector de visión sin cuantizar en BF16 |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-E4B-it-QUASAR-Q4_0.gguf`, 5,23 GB; `mmproj-gemma-4-E4B-it-BF16.gguf`, 992 MB) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-E4B-it, es un modelo multimodal de Google que procesa texto e imagen y expone un modo de razonamiento mediante etiquetas think integradas en su plantilla de chat. La versión publicada aquí conserva intacto el proyector de visión en BF16 y cuantiza únicamente la torre de texto mediante QAT nativo: los 258 tensores cuantizados son bit a bit idénticos a los del gemelo W4A16 de QUASAR-QAT, lo que se verifica con el script `scripts/export_gemma4_gguf_q4_0.py --verify` y el recibo `native_q4_0_receipt.json`.

El entrenamiento de cuantización consciente se describe en el artículo arXiv:2608.13966. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se emplearon RLHF o DPO. El tamaño del repositorio es de 6,2 GB y el GGUF incluye la plantilla de chat de Gemma 4 incrustada.

## Capacidades

- Generación de texto conversacional con plantilla de chat instruccional incluida.
- Razonamiento con modo de pensamiento activado por defecto; puede desactivarse con `--chat-template-kwargs '{"enable_thinking": false}'`.
- Comprensión de imágenes mediante entrada image-text-to-text, con el proyector de visión BF16.
- Tool calling y function calling, con soporte para flujos agénticos de varios pasos.
- Razonamiento matemático y resolución de problemas complejos.
- Capacidades multilingües, con cobertura completa del inglés.
- Contexto largo de 131.072 tokens para documentos extensos y conversaciones multi-turno.
- Compatibilidad directa con llama.cpp, Ollama y LM Studio sin requisitos de runtime especiales.
- La model card menciona etiquetas audio entre los tags del modelo, pero no se detalla la implementación de audio en el GGUF.

## Casos de uso

- Asistente de atención al cliente multi-turno: la ventana de 131.072 tokens permite mantener historiales largos y referencias a conversaciones previas sin truncar el contexto, y el modo conversacional instruccional encaja con el formato de chat incrustado.
- Ejecución local en portátil o equipo de sobremesa con GPU de gama media: el archivo Q4_0 de 5,23 GB cabe en tarjetas de 8 GB de VRAM y se carga directamente en Ollama o LM Studio, lo que permite desplegar un asistente privado sin conexión a servicios externos.
- Análisis de documentos e imágenes en local: la combinación de proyector de visión BF16 y contexto largo permite extraer información de capturas, diagramas o PDF escaneados acompañados de texto extenso.
- Pipelines agénticos con herramientas: el soporte de tool calling permite integrar el modelo en flujos que consulten APIs, ejecuten búsquedas o encadenen llamadas a funciones, con el modo de razonamiento activado para planificación multi-paso.
- Entornos con requisitos de privacidad o air-gapped: al distribuirse en GGUF y ejecutarse con llama.cpp, los datos no salen del equipo, algo adecuado para sectores con restricciones regulatorias.
- Prototipado rápido de aplicaciones VLM: el tamaño moderado y la cuantización de 4 bits reducen el coste de iteración para equipos que quieren validar casos de uso de visión y lenguaje antes de pasar a modelos mayores.
- Evaluación de técnicas de cuantización: el recibo de verificación bit a bit y las métricas KL publicadas lo convierten en una referencia útil para comparar estrategias de cuantización en investigación.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización y benchmarks de downstream medidos sobre el gemelo W4A16, que comparte los mismos códigos entrenados.

Fidelidad respecto a BF16 (Q4_0):

| Q4_0 | KL a BF16 (menor es mejor) | Acuerdo Top-1 |
|---|---|---|
| QUASAR | 0,044 | 92,8% |
| Unsloth Q4_0 (imatrix) | 0,067 | 91,1% |
| Google QAT | 0,088 | 90,6% |
| Q4_0 estándar sin imatrix | 0,193 | 85,7% |

Benchmarks downstream (cuantización W4A16 con los mismos códigos entrenados):

| Benchmark | QUASAR | Google QAT |
|---|---|---|
| TriviaQA | 23,8 | 20,1 |
| NQ-open | 4,7 | 2,4 |
| TruthfulQA | 58,2 | 55,4 |
| ARC-Easy | 79,8 | 78,3 |
| ARC-Challenge | 56,2 | 56,0 |
| GSM8K | 82,0 | 81,5 |
| IFEval | 82,6 | 81,9 |
| MATH-hard | 60,7 | 59,4 |
| Media | 56,0 | 54,4 |

Los detalles completos de configuración, resultados en BF16 e intervalos de confianza por bootstrap aparecen en `EVAL.md` del repositorio.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 5,23 GB y el proyector de visión 992 MB, por lo que se necesita aproximadamente 6,2 GB solo para los pesos, más el espacio de la caché KV para el contexto elegido.
- GPU recomendadas: tarjetas con 8 GB de VRAM o más para contexto moderado; 12-24 GB para aprovechar ventanas largas. No se especifican modelos concretos en la documentación proporcionada.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante con cuantización Q4_0 y contexto estándar; el contexto de 131.072 tokens exige más memoria por la caché KV.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para visión), Ollama (`ollama run hf.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF`), LM Studio (búsqueda `QUASAR-QAT gemma-4-E4B`).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KL a BF16 (Q4_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUASAR Q4_0 (este) | 7,46B (pesos completos) | 131.072 | 0,044 | Apache 2.0 | GGUF en Hugging Face |
| Google Gemma 4 E4B QAT Q4_0 | mismo base | no disponible | 0,088 | Apache 2.0 | GGUF oficial |
| Unsloth Q4_0 (imatrix) | mismo base | no disponible | 0,067 | no disponible | GGUF en Hugging Face |
| LM Studio Q4_K_M | mismo base | no disponible | 0,114 | no disponible | GGUF en Hugging Face |
| QUASAR W4A16 G64 (vLLM) | mismo base | no disponible | 0,022 | Apache 2.0 | safetensors/W4A16 |

## Limitaciones y advertencias

- El modelo base es de Google y su model card no se incluye en la información disponible; sesgos y riesgos de alucinación deben consultarse en la documentación oficial de google/gemma-4-E4B-it.
- La cuantización a 4 bits introduce degradación respecto al BF16, aunque medida y documentada (KL 0,044); para tareas de alta precisión conviene validar contra el modelo de referencia.
- El idioma principal es el inglés; aunque la etiqueta indica multilingüe, no se detallan niveles de calidad por idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base en el enlace de licencia de la model card.
- Los benchmarks downstream se midieron sobre el gemelo W4A16 y no directamente sobre este GGUF; la equivalencia se justifica por compartir los códigos entrenados.
- El modo de razonamiento está activado por defecto, lo que incrementa la longitud de las respuestas y el coste computacional si no se desactiva explícitamente.
- La model card incluye la etiqueta audio sin documentación técnica sobre su soporte en este GGUF.
- El repositorio ocupa 6,2 GB, por lo que la descarga requiere espacio en disco y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Artículo: https://arxiv.org/abs/2608.13966
- Página del proyecto: https://quasar-qat.github.io/
- Código: https://github.com/vincentcounathe/quasar-qat
- Colección QUASAR QAT Gemma 4: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-gemma-4-6aa3561770e6e4001271bf1e
- Evaluación detallada: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF/blob/main/EVAL.md
- Recibo de verificación: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF/blob/main/native_q4_0_receipt.json
- Gemelo W4A16: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-W4A16-G64
- QAT oficial de Google (Q4_0): https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- QAT oficial de Google (W4A16): https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Unsloth Q4_0: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- LM Studio Q4_K_M: https://huggingface.co/lmstudio-community/gemma-4-E4B-it-GGUF
