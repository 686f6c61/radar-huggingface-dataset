# ppooiinntt/Dolphin-Mistral-24B-Venice-Edition

## Resumen

Dolphin Mistral 24B Venice Edition es un ajuste fino (fine-tune) del modelo Mistral-Small-24B-Instruct-2501 de Mistral AI, desarrollado por el equipo de Dolphin (dphn.ai) en colaboración con Venice.ai. El objetivo declarado es producir la versión "menos censurada" posible de Mistral 24B para integrarla en el ecosistema de Venice.ai, donde se ofrece como "Venice Uncensored", el modelo por defecto de la plataforma. El modelo se distribuye bajo licencia Apache 2.0 y mantiene la plantilla de chat original de Mistral (formato V7-Tekken), lo que facilita su integración en pipelines existentes.

Arquitectura Mistral 3 (mistral3) con capacidad image-text-to-text, es decir, multimodal con entrada de imagen y texto. Cuenta con 24.011.361.280 parámetros totales (aproximadamente 24 mil millones) y un repositorio de 48,1 GB en safetensors. El entrenamiento se realizó sobre 8 GPU B200 proporcionadas por targon.com. La relevancia actual reside en su propuesta de "alineación controlable por el propietario del sistema": el prompt de sistema define el tono y las directrices, sin que el proveedor imponga una alineación única.

El modelo está pensado para desarrolladores que necesitan control total sobre el comportamiento del modelo, la versión y los datos, evitando los problemas de dependencia de APIs propietarias (cambios silenciosos de versión, deprecaciones, control del prompt de sistema y exposición de consultas). No obstante, su naturaleza "uncensored" implica riesgos importantes que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer multimodal, image-text-to-text) |
| Parametros totales | 24.011.361.280 (~24B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en vLLM con `--max-model-len 131072`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato nativo safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-24B-Instruct-2501, un transformer de Mistral AI con capacidades multimodales (pipeline image-text-to-text). El ajuste fino lo realizó el equipo de Dolphin sobre 8 GPU NVIDIA B200 proporcionadas por Targon. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o preference tuning; únicamente indica que el objetivo fue maximizar el grado de "descensura" del modelo base.

Se mantiene la plantilla de chat original de Mistral (V7-Tekken) y el tokenizador de Mistral (`tokenizer_mode="mistral"` en vLLM). La innovación principal no es arquitectónica sino de alineación: el prompt de sistema es el mecanismo para definir tono, personaje y reglas de comportamiento, trasladando la responsabilidad de la alineación al operador. Se recomienda temperatura baja (0,15) para respuestas más deterministas. El modelo soporta tool calling mediante el parser `mistral` de vLLM y acepta hasta 10 imágenes por prompt según la configuración de ejemplo.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 131.072 tokens).
- Entrada multimodal image-text-to-text: procesamiento de imágenes junto con texto (hasta 10 imágenes por prompt en la configuración de vLLM indicada).
- Tool calling / function calling: soportado en vLLM con `--tool-call-parser mistral` y `--enable-auto-tool-choice`.
- Control de comportamiento mediante prompt de sistema: permite definir personaje, tono y reglas.
- Generación de código y respuestas técnicas (heredadas del modelo base Mistral Small 24B Instruct).
- Multilingüismo: no declarado explícitamente en la model card; se hereda lo que soporte el modelo base (no confirmado).
- Modo "uncensored": responde sin rechazos por defecto cuando se configura el prompt de sistema adecuado.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (131k tokens) y un prompt de sistema que defina la política de la empresa, sin que un proveedor externo modifique el comportamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE mediante vLLM con el parser de herramientas de Mistral.
- Procesamiento de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, formularios escaneados o diagramas combinándolos con instrucciones textuales.
- Investigación sobre alineación y seguridad: útil para estudiar el comportamiento de modelos con alineación mínima y comparar con variantes alineadas del mismo modelo base.
- Despliegue on-premise con control de datos: al ser Apache 2.0 y pesos abiertos, permite ejecución local sin enviar consultas a terceros, apto para entornos con requisitos de privacidad.
- Creación de personajes y agentes conversacionales: el prompt de sistema permite definir personalidad, reglas y estilo, adecuado para asistentes de rol o simulación.
- Fine-tuning posterior: al ser un modelo abierto con licencia permisiva, sirve como base para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que ejecutar el modelo en GPU requiere más de 60 GB de RAM de GPU en precisión completa (el ejemplo usa `tensor_parallel_size=8`).
- GPU recomendadas: el entrenamiento se realizó en 8x NVIDIA B200. Para inferencia se recomienda multi-GPU (por ejemplo, 2x A100 80GB, 2x H100 80GB) o GPUs con suficiente memoria agregada.
- GPU de consumo: no cabe en una sola GPU de consumo (RTX 4090 con 24 GB) en precisión completa; requeriría cuantización, de la que no se proporcionan datos.
- Opciones de despliegue: vLLM (recomendado por el autor), además de Ollama, LM Studio, Transformers, SGLang y TGI según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Dolphin Mistral 24B Venice Edition | ~24B | 131.072 | Si (image-text-to-text) | Apache 2.0 | Fine-tune "uncensored" de Mistral Small 24B |
| Mistral-Small-24B-Instruct-2501 | ~24B | no disponible en esta ficha | Si | Apache 2.0 | Modelo base, alineación estándar de Mistral |
| Alternativas de ~24B con licencia permisiva | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo explícitamente "uncensored": puede generar contenido dañino, ilegal o éticamente problemático si el prompt de sistema lo permite. No apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación: como todo modelo de lenguaje, puede inventar datos; la ausencia de alineación de seguridad no corrige este problema.
- Idiomas soportados no declarados: no se confirma el rendimiento multilingüe más allá de lo que herede del modelo base.
- Cuantizaciones no documentadas: no se listan versiones GGUF, AWQ o GPTQ oficiales, lo que dificulta el despliegue en hardware limitado.
- Requisitos de hardware elevados: más de 60 GB de VRAM en precisión completa; no cabe en GPU de consumo sin cuantizar.
- Licencia Apache 2.0 permite uso comercial, pero el operador asume toda la responsabilidad legal y ética sobre las salidas.
- El prompt de sistema es crítico: sin él, el modelo actúa en un modo por defecto que puede no ser el deseado.
- Fecha de creación del repositorio (2026-12-02) y bajo número de descargas (237) y likes (0): ecosistema y validación comunitaria limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ppooiinntt/Dolphin-Mistral-24B-Venice-Edition
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Web de Dolphin: https://dphn.ai
- Twitter de Dolphin: https://x.com/dphnAI
- Chat web: https://chat.dphn.ai
- Bot de Telegram: https://t.me/DolphinAI_bot
- Venice.ai: https://venice.ai/
- Targon: https://targon.com/
- vLLM: https://github.com/vllm-project/vllm
