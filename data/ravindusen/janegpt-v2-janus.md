# RavinduSen/JaneGPT-v2-Janus

## Resumen

JaneGPT-v2-Janus es un modelo de clasificación de intenciones (intent classification) y extracción de slots, desarrollado por RavinduSen, pensado como el componente de comprensión del lenguaje natural (NLU) de un asistente virtual offline. Con 7.949.626 parámetros, el modelo está diseñado para ejecutarse en el borde (edge deployment), sin conexión a internet, y se integra con una aplicación web interactiva construida en React y Vite que se distribuye junto al proyecto.

El modelo resuelve un problema concreto: detectar la intención del usuario, determinar la acción asociada y extraer los slots relevantes en un flujo multitarea, incluyendo la detección de consultas fuera de dominio (OOD). Su relevancia actual radica en que combina un tamaño reducido (apto para portátiles, móviles o Raspberry Pi) con métricas OOD declaradas por el autor que alcanzan F1 de 0,973 en BANKING77 y 0,9418 en CLINC OOS.

La ficha se publica bajo licencia Apache 2.0, con soporte exclusivo del idioma inglés y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia JaneGPT v2 Janus) |
| Parametros totales | 7.949.626 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión nativa; se puede cuantizar a FP16/INT8/INT4 con herramientas estándar de PyTorch o ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia JaneGPT v2 Janus, una arquitectura transformer multitarea orientada a NLU. La tarea principal es text-classification, complementada con slot-filling y clasificación de intenciones OOD, lo que indica un diseño de cabeceras múltiples compartiendo el mismo encoder. Por los parámetros (~8M) y el tamaño del repositorio (0,1 GB), el encoder es compacto y no se corresponde con un transformer grande tipo decoder-only; encaja con un modelo BERT-small o similar (6-12 capas, dimensión 256-384), aunque la configuración exacta de capas y embedding no está disponible en la información proporcionada.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El model-index incluye métricas sobre BANKING77 y CLINC OOS (clasificación OOD), lo que sugiere que los conjuntos de entrenamiento o de evaluación parcial provienen de esas fuentes públicas de NLU de dominio bancario y comandos de asistente. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o attention lineal; el foco del proyecto está en el despliegue offline y la integración con un runtime de asistente (assistant-runtime) escrito en React/Vite.

## Capacidades

- Clasificación de intenciones de usuario (intent classification) con detección de intenciones fuera de dominio (OOD).
- Extracción de slots (slot-filling) para construir consultas estructuradas a partir de texto libre.
- Predicción de acciones (action classification) como paso previo a la ejecución de comandos en un asistente virtual.
- Capacidad multitarea (multitask-learning): un mismo modelo atiende dominio, acción y slots.
- Pipeline de text-classification compatible con la librería `transformers` de Hugging Face.
- Diseñado para asistentes virtuales y de voz offline, con despliegue en el borde (edge).
- Soporte exclusivo de inglés: no hay capacidades multilingües declaradas.
- No se declaran capacidades de generación de texto, código, visión, audio, tool calling agéntico ni modo de razonamiento explícito.

## Casos de uso

- Asistente de voz offline en dispositivos domésticos: el modelo clasifica la intención del comando ("enciende la luz", "pon una alarma") y extrae los slots (habitación, hora) sin enviar datos a la nube. Su tamaño de 8M parámetros permite ejecutarlo en Raspberry Pi o en el microcontrolador de un altavoz inteligente.
- Atención al cliente sobre banca: dado su rendimiento declarado en BANKING77, se puede usar para enrutar consultas bancarias (bloqueo de tarjeta, consulta de saldo, disputa de cargos) hacia el departamento correcto y, si la consulta no es reconocida, marcarla como OOD para escalarla a un agente humano.
- Aplicaciones web interactivas de NLU: el proyecto incluye un runtime React/Vite (Temple of Janus) que puede embeberse en una app de productividad para interpretar instrucciones del usuario sin necesidad de backend.
- Enrutamiento de peticiones en pipelines de extracción de datos: el modelo clasifica cada documento entrante y asigna una acción; los slots alimentan campos estructurados para bases de datos o formularios automáticos.
- Sistema de autoservicio en quioscos o mostradores: detección de intención de usuario en tiempo real con latencia baja (inferencia de un modelo de 8M parámetros) para guiar el flujo sin conexión a internet.
- Componente de un asistente interno para desarrolladores: clasificación de comandos en herramientas de línea de comandos o IDE que ejecutan acciones locales (crear fichero, abrir terminal, cambiar de rama) a partir de una frase en inglés.
- Base de investigación en NLU de bajo recurso: por su licencia Apache 2.0 y formato safetensors, sirve como punto de partida para fine-tuning en dominios como salud, legal o soporte interno.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por el Hub; todos los valores son los publicados):

| Dataset | Métrica | Valor |
|---|---|---|
| BANKING77 | OOD Precision | 1,000 |
| BANKING77 | OOD F1 | 0,973 |
| BANKING77 | OOD Recall | 0,9475 |
| CLINC OOS | OOD Precision | 1,000 |
| CLINC OOS | OOD F1 | 0,9418 |
| CLINC OOS | OOD Recall | 0,8900 |
| Validación (conjunto no especificado) | Validation Domain Accuracy | 0,9887 |
| Validación (conjunto no especificado) | Validation Action Accuracy | 0,9847 |
| Validación (conjunto no especificado) | Slot Extraction F1 | 0,9933 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 de 8M parámetros ocupan aproximadamente 32 MB; en FP16, unos 16 MB; en INT8, unos 8 MB. La memoria total en ejecución (activaciones, buffers) rondará los 50-150 MB en FP32, por lo que cualquier GPU o CPU moderna es suficiente.
- GPU recomendadas: no requiere GPU dedicada. Cualquier CPU de consumo (x86-64, ARM64) o incluso modelos de placa como Raspberry Pi 4/5 son suficientes. Si se usa GPU, cualquier RTX 3050 o superior, o una iGPU integrada, cumple con holgura.
- Cabe en consumer GPU: sí, en cualquier tarjeta de consumo de los últimos 10 años; también en dispositivos sin GPU.
- Opciones de despliegue: `transformers` (PyTorch), `onnxruntime` y `torchscript` tras conversión, y `llama.cpp` no aplica directamente al no ser un GGUF; herramientas como `optimum` permiten exportarlo a ONNX para ejecución en CPU.
- Latencia y throughput estimados: no disponible en la información proporcionada. Por el tamaño (8M parámetros), en CPU moderna debería estar en el rango de decenas de milisegundos por petición, pero no ha sido medido ni publicado por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JaneGPT-v2-Janus | 7,95M | No disponible | BANKING77 OOD F1 0,973; CLINC OOS OOD F1 0,9418 | Apache 2.0 | Hugging Face (RavinduSen/JaneGPT-v2-Janus) |
| BERT-base (clasificación de intenciones) | 109M | No aplica (encoder) | Depende del fine-tuning; no hay valores declarados aquí | Apache 2.0 (BERT) | Hugging Face |
| DistilBERT fine-tuned para CLINC | 66M | No aplica (encoder) | Depende del fine-tuning; no hay valores declarados aquí | Apache 2.0 | Hugging Face |
| MiniLM-L6 fine-tuned para NLU | 22,7M | No aplica (encoder) | Depende del fine-tuning; no hay valores declarados aquí | MIT (según configuraciones comunes) | Hugging Face |

Advertencia: los modelos alternativos no tienen cifras de referencia aportadas en la información de esta ficha; la tabla se limita a mostrar la categoría a la que pertenece el modelo. No se dispone de una comparativa directa y validada con cifras para JaneGPT-v2-Janus frente a otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado explícitamente sesgos demográficos, culturales o de dominio. Al estar entrenado sobre BANKING77 y CLINC OOS, la cobertura se centra en inglés y en dominios bancarios y de comandos de asistente, por lo que fuera de esos dominios puede degradarse.
- Riesgo de alucinación: al ser un modelo clasificador de intenciones/slots, no genera texto libre; el riesgo se traslada a la predicción de una intención incorrecta o de un slot erróneo, que podría desencadenar acciones no deseadas en un asistente. Se recomienda umbral de confianza y verificación de slots en producción.
- Limitaciones de contexto: la longitud máxima de contexto no está publicada; no se recomienda usar secuencias excesivamente largas sin validación previa. El idioma soportado es solo inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con la obligación de mantener avisos de copyright y de licencia. No impone restricciones de uso adicionales.
- Caveats para producción: el autor declara métricas OOD muy altas (precision 1,0 en ambos datasets), lo que debe revisarse porque una precisión perfecta en OOD suele indicar conjuntos de evaluación limitados o poco balanceados. Las métricas no están verificadas (`verified: false`). El proyecto tiene 34 descargas y 2 likes, por lo que no hay evidencia de despliegue masivo ni comunidad activa. Se recomienda evaluar con conjuntos propios antes de integrar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RavinduSen/JaneGPT-v2-Janus
- Demo web (Temple of Janus): https://janus-web-demo.vercel.app/
- Model-index y métricas declaradas: incluidas en la model card del enlace anterior
- No se han encontrado papers, blogs, repositorios de código ni issues asociados en la información proporcionada.
