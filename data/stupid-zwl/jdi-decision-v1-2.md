# stupid-zwl/JDI-Decision-V1

## Resumen

JDI-Decision-V1 es un sistema multimodal de toma de decisiones desarrollado por JD Industrials (京东工业) y publicado en Hugging Face bajo la cuenta `stupid-zwl`. Se construye sobre Qwen3.8-27B con adaptaciones de arquitectura de decisión D3 y produce elecciones estructuradas con probabilidades asociadas, tanto sobre texto como sobre imagenes. Internamente combina un encoder de vision, un componente OCR congelado basado en PaddleOCR v5 de Baidu, un backbone de decision y una cabeza de lectura en FP32.

El modelo pesa 26.085.330.160 parametros (aproximadamente 26,1 mil millones) y el repositorio ocupa 52,2 GB en formato PyTorch con safetensors. A diferencia de un LLM generativo convencional, el sistema devuelve respuestas estructuradas con probabilidades por opcion, lo que lo hace adecuado para tareas de clasificacion, seleccion entre alternativas y decision automatizada con trazabilidad numerica.

Su relevancia actual radica en la combinacion de vision, OCR y decision en un solo pipeline evaluado de extremo a extremo. El autor reporta una puntuacion publica de 79,7313 en Decision Index Vision (12.210 de 12.210 peticiones exitosas en 11 benchmarks) y una latencia media por peticion de 326,0 ms en dos nodos H200. La licencia CC BY-NC 4.0 restringe el uso comercial sin autorizacion separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con adaptaciones D3, encoder de vision, OCR congelado (PaddleOCR v5) y cabeza de lectura FP32; clase `qwen3_5` en el Hub |
| Parametros totales | 26.085.330.160 (~26,1 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | CC BY-NC 4.0 (pesos sobre los que JD Industrials tiene derechos de licencia); uso comercial requiere permiso separado |
| Formato de pesos | Safetensors, PyTorch, con `trust_remote_code` y codigo personalizado |

## Arquitectura y entrenamiento

La arquitectura sigue un flujo de inferencia en dos ramas paralelas sobre una sola GPU por peticion. Las imagenes se decodifican, se convierten a RGB y se redimensionan respetando un limite de pixeles. A continuacion, el encoder de vision extrae caracteristicas y, en paralelo, un componente PaddleOCR v5 congelado reconoce el texto de la imagen. Las transcripciones se inyectan en el estado como `state.image_text_transcription`, complementando la informacion visual en lugar de sustituirla. El backbone de decision procesa conjuntamente caracteristicas visuales, texto, preguntas y opciones, y una capa de lectura en FP32 genera la respuesta estructurada junto con las probabilidades de cada opcion.

Segun la model card, el modelo parte de Qwen3.8-27B con adaptaciones de arquitectura de decision D3. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni si hubo etapas de ajuste especificas para la decision. Los pesos de OCR conservan las condiciones de licencia de su distribucion original y se verifican por SHA256 desde el alojamiento oficial de Paddle. La evaluacion publica se realizo con dos nodos H200, un replicado completo del sistema por GPU y una peticion simultanea por GPU.

## Capacidades

- Decision estructurada multimodal: devuelve opciones seleccionadas y sus probabilidades tanto sobre texto como sobre imagenes.
- Reconocimiento de texto en imagenes mediante PaddleOCR v5 integrado, con transcripcion expuesta en el estado de la peticion.
- Comprension visual combinada con razonamiento sobre la pregunta y las alternativas planteadas.
- Entrada en formato de preguntas con tipo `choice`, instrucciones y criterios enumerados.
- Reutilizacion de caracteristicas visuales dentro de la misma peticion para evitar recalcular el encoder.
- Carga via `AutoModel.from_pretrained(..., trust_remote_code=True)` con el componente OCR incluido.
- Dos puntos de entrada documentados: `ocr_inference.ComboEngine` (sistema completo) e `inference.D3Engine` (backbone de decision sin OCR).
- Soporte de ejecucion en GPU CUDA con Python 3.12 mediante el entorno `ocr_inference`.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, generacion abierta de texto, audio ni modo de razonamiento extendido.

## Casos de uso

- Inspeccion automatizada de etiquetas y senalizacion industrial: el sistema puede recibir una fotografia de una senal o etiqueta y devolver la opcion correcta con su probabilidad, apoyandose en el OCR congelado para el texto y en el encoder de vision para el contexto visual.
- Verificacion de pedidos y documentos en plataformas B2B: combinando transcripcion OCR y lectura visual, el modelo puede elegir entre alternativas del tipo "producto conforme" frente a "producto no conforme" con una probabilidad auditable.
- Clasificacion de incidencias de calidad: el pipeline devuelve probabilidades por categoria, lo que permite fijar umbrales de confianza y derivar automaticamente a revision humana los casos dudosos.
- Control de accesos y lectura de documentos en puntos de consumo: con latencias medianas de 263,4 ms y p90 de 583,0 ms por peticion en H200, encaja en flujos interactivos donde se necesita respuesta inmediata.
- Triage y enrutamiento de solicitudes: las probabilidades de cada opcion permiten enrutar tickets o solicitudes de forma automatica y registrar la confianza de cada decision.
- Evaluacion de cumplimiento de politicas internas: el modelo puede comparar texto e imagen contra criterios definidos y seleccionar la alternativa que corresponde, con salida estructurada facil de auditar.
- Investigacion sobre metaevaluacion de decisiones: los datos publicos de evaluacion incluyen transcripciones OCR, respuestas, probabilidades, hashes y tiempos, y sirven para reproducir y analizar el comportamiento del sistema.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Index Vision (suite publica) | 79,7313 (autoinformado, no es rango confirmado) |
| Peticiones exitosas | 12.210 / 12.210 en 11 benchmarks |
| Latencia media | 326,0 ms |
| Latencia P50 | 263,4 ms |
| Latencia P80 | 401,1 ms |
| Latencia P90 | 583,0 ms |

Las latencias incluyen la decodificacion de imagen, el OCR, el encoding de vision y el pase forward de decision; excluyen carga de pesos, hashing de integridad y ejecuciones de perfilado. Las mediciones se hicieron con dos workers H200, una peticion simultanea por GPU. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales de texto en la informacion disponible. La evaluacion privada y la validacion oficial de latencia en RTX PRO 6000 estan pendientes segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 26,1 mil millones de pesos en FP16 se situarian en torno a los 52 GB solo para pesos, sin contar encoder de vision, PaddleOCR y buffers de activacion.
- GPU recomendadas: H200 es la unica opcion utilizada en la evaluacion reportada; la RTX PRO 6000 tiene validacion oficial pendiente.
- Cabe en GPU de consumo: no disponible. El tamano del repositorio (52,2 GB) y la ausencia de variantes cuantizadas documentadas hacen improbable su ejecucion en GPUs de consumo sin cuantizacion adicional.
- Opciones de despliegue: `ocr_inference.ComboEngine` y `inference.D3Engine` con Python 3.12 y CUDA; `AutoModel.from_pretrained` con `trust_remote_code=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: media de 326,0 ms y p90 de 583,0 ms por peticion en H200 con una peticion concurrente por GPU.
- Nota de ejecucion: cada peticion se ejecuta integramente en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JDI-Decision-V1 | ~26,1 mil millones | No disponible | Multimodal de decision con OCR integrado | CC BY-NC 4.0 | Hugging Face, 70 descargas, 12 likes |
| Qwen3.8-27B (base) | No disponible | No disponible | LLM generativo base | No disponible | No disponible en la informacion |
| PaddleOCR v5 | No disponible | No disponible | Reconocimiento de texto en imagen | Condiciones upstream de Paddle | Distribucion oficial de Paddle |

No se dispone de datos publicados suficientes para comparar JDI-Decision-V1 con otros modelos de decision multimodal de tamano equivalente en parametros, contexto, benchmarks o licencia. La informacion disponible solo permite identificarlo como una adaptacion del backbone Qwen3.8-27B y confirmar que el componente OCR proviene de PaddleOCR v5.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion separada de JD Industrials; la atribucion es obligatoria. Los componentes de terceros (OCR de Paddle, cabeceras de compilacion) mantienen sus propias condiciones.
- La puntuacion de 79,7313 en Decision Index Vision es autoinformada y corresponde a la suite publica; la evaluacion privada esta pendiente y no es un rango de leaderboard confirmado.
- La validacion oficial de latencia en RTX PRO 6000 esta pendiente; los datos de rendimiento provienen exclusivamente de H200.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide evaluar su cobertura multilingue o el manejo de entradas largas.
- Riesgo de alucinacion y comportamiento ante entradas fuera de distribucion no cuantificados en la informacion disponible.
- El sistema depende de un OCR congelado; errores en la transcripcion pueden propagarse a la decision final, aunque el texto OCR complementa y no sustituye a la informacion visual.
- Requiere codigo personalizado y `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y verificar hashes SHA256 de los archivos OCR descargados.
- `inference.D3Engine` no incluye el procesamiento OCR completo del sistema; usar el punto de entrada incorrecto cambia el comportamiento respecto a la evaluacion publicada.
- No se ofrecen pesos cuantizados ni alternativas ligeras, lo que dificulta el despliegue en infraestructura modesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stupid-zwl/JDI-Decision-V1
- Repositorio de resultados de evaluacion: https://huggingface.co/datasets/stupid-zwl/JDI-Decision-V1/tree/427820d71f624baac1c747e9b484a75a8f744ba6/runs/vision-paddle-v5
- Organizacion JD Industrials: https://www.jingdongindustrials.com/
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Guia de reproduccion: `REPRODUCE.md` dentro del repositorio
- Fuentes y hashes de OCR: `ocr_inference/ocr_sources.json` dentro del repositorio
