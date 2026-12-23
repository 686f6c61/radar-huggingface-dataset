# plant313/Saku-27B-Round2-VLM-4bit

## Resumen

Saku-27B-Round2-VLM-4bit es un checkpoint experimental de un modelo de lenguaje multimodal (image-text-to-text) derivado de la cadena Qwen/Qwen3.8-27B → Jackrong/Qwopus3.8-27B-Flash-V2, adaptado por el usuario plant313 para conversacion en coreano e ingles y cuantizado en 4 bits para la libreria MLX de Apple. El modelo conserva la arquitectura de vision del modelo base y se distribuye como snapshot de pesos safetensors en formato MLX affine 4-bit con tamano de grupo 64.

El propio autor lo etiqueta como experimental y no certificado para produccion: en la evaluacion BF16 de segunda ronda, las 10 de 10 respuestas emitieron etiquetas think sin filtrar (0/10 superaron la puerta de regresion de texto en modo no-thinking). La precision en tareas de imagen no se ha establecido de forma independiente. El repositorio ocupa 16,1 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada: sirve como material de investigacion sobre adaptacion conversacional y cuantizacion MLX de un modelo de 27B con vision, no como candidato de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.8-27B; detalles internos no disponibles |
| Parametros totales | 27B (segun la denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y pasa por Jackrong/Qwopus3.8-27B-Flash y Qwopus3.8-27B-Flash-V2 antes de la adaptacion inicial de Saku. Sobre esa base se aplico un ajuste supervisado adicional en coreano y optimizacion de preferencias (DPO, segun las etiquetas del repositorio), seguido de fusion a BF16 y cuantizacion MLX affine 4-bit con tamano de grupo 64, manteniendo la arquitectura de vision.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la arquitectura interna exacta (atencion, capas, cabezas) ni innovaciones tecnicas especificas. El autor advierte que los ejemplos de entrenamiento y los registros de evaluacion privados no se distribuyen con el modelo.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con arquitectura de vision conservada del modelo base.
- Razonamiento de tipo thinking: el modelo emite etiquetas think, aunque en la evaluacion de segunda ronda no logro suprimirlas en modo no-thinking.
- Capacidad de tool calling: no establecida; el autor indica que la ejecucion fiable de herramientas no esta demostrada.
- Capacidades de agente y razonamiento multi-paso: no establecidas.
- Capacidades multilingues adicionales fuera de coreano e ingles: no disponibles.
- Precision en tareas visuales: no establecida de forma independiente.

## Casos de uso

- Investigacion sobre cuantizacion MLX: el checkpoint permite estudiar el impacto de la cuantizacion affine 4-bit (grupo 64) en un modelo de 27B con vision sobre hardware Apple Silicon, comparando con el BF16 de origen.
- Estudio de regresion de etiquetas think: sirve como caso de analisis de por que un ajuste DPO no suprime las etiquetas de razonamiento en modo no-thinking, util para disenar puertas de evaluacion en pipelines de fine-tuning.
- Prototipado de asistentes conversacionales en coreano en entornos de laboratorio, siempre que no se requiera fiabilidad de produccion ni ejecucion de herramientas.
- Experimentos de adaptacion de modelos Qwen a idiomas de bajos recursos: la cadena de derivaciones documentada (Qwen → Qwopus → Saku) permite reproducir el proceso de SFT y DPO en coreano.
- Evaluacion comparativa de pipelines de vision-lenguaje: al conservar la arquitectura de vision, puede usarse para medir la degradacion de precision visual tras cuantizacion 4-bit, aunque la precision base no este establecida.
- Docencia y formacion: ejemplo practico de ficha de modelo experimental con advertencias explicitas de uso, util para ensenar buenas practicas de documentacion de checkpoints no certificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion mencionado es interno y negativo: en la evaluacion BF16 de segunda ronda, 10/10 respuestas emitieron etiquetas think sin filtrar (0/10 superaron la puerta de regresion de texto en modo no-thinking). El autor indica que la evaluacion archivada de primera ronda no es evidencia valida para este checkpoint cuantizado de segunda ronda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 16,1 GB en cuantizacion 4-bit; el autor advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles; el modelo esta empaquetado para MLX, orientado a Apple Silicon (chips M-series).
- Compatibilidad con GPU consumer: no confirmada. Al ser formato MLX, no es directamente ejecutable en CUDA sin conversion.
- Opciones de despliegue: libreria MLX (formato nativo del checkpoint). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saku-27B-Round2-VLM-4bit | 27B (no verificado) | no disponible | Sin benchmarks publicados; fallo la puerta de regresion no-thinking | Apache 2.0 | Hugging Face, formato MLX 4-bit |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible en esta ficha | Apache 2.0 (segun atribucion upstream) | Hugging Face |
| Jackrong/Qwopus3.8-27B-Flash-V2 | 27B | no disponible | no disponible en esta ficha | Apache 2.0 (segun atribucion upstream) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a linaje, licencia y formato de distribucion.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo declara explicitamente no certificado para produccion.
- Regresion en modo no-thinking: 10/10 respuestas emitieron etiquetas think sin filtrar en la evaluacion BF16 de segunda ronda.
- Riesgo de alucinacion reconocido por el autor; puede fallar solicitudes complejas.
- Precision en tareas de imagen no establecida de forma independiente.
- Ejecucion fiable de herramientas no demostrada.
- La evaluacion archivada de primera ronda no es evidencia valida para este modelo cuantizado.
- No se garantiza la ausencia de datos memorizados tras el fine-tuning.
- Idiomas limitados a coreano e ingles; sin soporte documentado de otros idiomas.
- Formato MLX: requiere hardware Apple Silicon o conversion para otros entornos.
- Licencia Apache 2.0 incluida del proyecto upstream; las modificaciones (adaptacion conversacional y cuantizacion) se distribuyen bajo la misma licencia segun la model card.
- Sin descargas ni likes registrados en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/plant313/Saku-27B-Round2-VLM-4bit
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-27B
