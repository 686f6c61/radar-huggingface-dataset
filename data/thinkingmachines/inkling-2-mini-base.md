# thinkingmachines/Inkling-2-Mini-Base

## Resumen

Inkling 2 Mini Base es un modelo base multimodal (entrada de texto e imagen, salida de texto) desarrollado por Thinking Machines Lab, Inc., publicado el 11 de diciembre de 2026 bajo licencia Apache 2.0. Se trata de un checkpoint previo al post-entrenamiento, pensado como material de investigación y punto de partida para fine-tuning (LoRA, experimentos de midtraining y post-training, investigación de interpretabilidad y exploración directa del modelo base), no como un asistente listo para producción. Para uso final, el autor remite a la variante post-entrenada Inkling 2 Mini.

Arquitectónicamente es un transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos dispersa (MoE). Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. El modelo tiene 26.400 millones de parámetros totales y 5.400 millones activos por token (cifra que incluye el efecto del bucle; en una sola pasada serían 3.400 millones, y cada pasada adicional añade aproximadamente 1.000 millones). La ventana de contexto de entrenamiento alcanza los 512.000 tokens.

Su relevancia actual radica en la combinación de tres factores: un tamaño que permite inferencia en hardware local de gama alta, un contexto muy largo (512K tokens) poco habitual en modelos de esta escala y una naturaleza nativamente multimodal con cuantización de precisión reducida (NVFP4 y MXFP8) distribuida en un único checkpoint de unos 20 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer); atención híbrida local/global; vision transformer para imágenes |
| Parametros totales | 26.388.646.440 (26,4 B) |
| Parametros activos | 5,4 B por token (incluye bucle); 3,4 B en una sola pasada |
| Longitud de contexto | 512K tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint distribuido en precisión mixta); tag 8-bit y modelopt en el repo |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas de pesos. Las 12 capas centrales se reutilizan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token. Cada capa enruta cada token a 8 de 128 expertos (MoE dispersa), y la atención combina capas locales y globales. La multimodalidad es nativa: las imágenes se codifican mediante un vision transformer y tanto las representaciones de imagen como las de texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta. La resolución óptima por dimensión de imagen está entre 40 y 4096 píxeles.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet y repositorios accesibles, de terceros, generados internamente o sintéticos/aumentados. El pipeline de curación aplica limpieza, deduplicación y filtrado para eliminar datos de baja calidad y para objetivos de seguridad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; al ser un checkpoint previo al post-entrenamiento, no ha recibido SFT, elicitación de razonamiento ni RL. La innovación técnica destacable es el bucle de capas con pesos compartidos, que incrementa la profundidad efectiva sin aumentar el número de parámetros, junto con el soporte nativo de NVFP4 y MXFP8.

## Capacidades

- Generación de texto autorregresiva como predictor de siguiente token, sin alineamiento conversacional.
- Comprensión conjunta de texto e imagen (pipeline image-text-to-text), con entrada de imágenes en un rango amplio de resolución.
- Procesamiento de contexto muy largo, hasta 512K tokens, adecuado para documentos extensos o flujos multimodales largos.
- Soporte multilingüe general, con inglés como idioma principal.
- Base para fine-tuning con LoRA en la plataforma Tinker y para muestreo de completaciones en bruto (/v1/completions y muestreo a nivel de token vía SDK de Python).
- Punto de partida para entrenamiento de personajes y personas no-asistente, experimentos de midtraining y post-training e investigación de interpretabilidad.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente entrenadas, al carecer de post-entrenamiento.

## Casos de uso

- Fine-tuning de personajes y personas no-asistente: al ser un checkpoint base sin alineamiento, permite entrenar estilos de voz, personajes o roles concretos sin tener que desaprender comportamientos de asistente impuestos por SFT.
- Investigación en métodos de midtraining y post-training: sirve como punto de partida controlado para comparar recetas de SFT, DPO o RL manteniendo fijo el checkpoint base.
- Investigación de interpretabilidad: el bucle de capas con pesos compartidos y el enrutamiento a 8 de 128 expertos ofrecen una estructura poco común para estudiar reutilización de representaciones y especialización de expertos.
- Procesamiento de documentos largos multimodales: con 512K tokens de contexto puede ingerir informes extensos con figuras intercaladas y generar resúmenes o extracciones, siempre que se valide la calidad tras el fine-tuning.
- Base para modelos especializados en dominio (legal, médico, técnico): el tamaño de 26,4 B totales y 5,4 B activos permite fine-tuning con LoRA en infraestructura moderada y despliegue con coste de inferencia contenido gracias a la activación dispersa.
- Experimentación académica con cuantización de precisión reducida: el checkpoint en NVFP4 y MXFP8 permite estudiar el impacto de estas precisiones en tareas multimodales y de contexto largo.
- Generación de completaciones en bruto para estudios de sesgo y comportamiento: útil para analizar qué patrones aprende el modelo antes de cualquier alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica una suite de benchmarks independiente para Inkling 2 Mini Base, al tratarse de un checkpoint de investigación previo al post-entrenamiento, y remite a la model card de Inkling 2 Mini para evaluaciones downstream de la arquitectura y linaje.

## Requisitos de hardware

- Checkpoint único de aproximadamente 20 GB en precisión mixta NVFP4 y MXFP8; el repositorio en Hugging Face ocupa 19,6 GB.
- Hardware soportado oficialmente: 1x NVIDIA DGX Spark.
- Recomendación general del autor: GPU con 32 GB o más de VRAM.
- Cabe en GPU de consumo de gama alta con 32 GB o más (por ejemplo, tarjetas de 32 GB); por debajo de ese umbral no está soportado oficialmente.
- Frameworks de despliegue soportados para NVIDIA: SGLang, vLLM y Hugging Face con sus librerías de dependencias.
- Fine-tuning con LoRA disponible en la plataforma Tinker, sin necesidad de desplegar la infraestructura propia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (base multimodal MoE de aproximadamente 26 B con contexto de 512K), por lo que no es posible establecer una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias

- No ha recibido post-entrenamiento de seguridad: se comporta como predictor de siguiente token y continuará prompts sobre temas sensibles, dañinos o de rol adulto según los patrones de sus datos de preentrenamiento, sin rechazarlos.
- No está destinado a despliegue directo como chatbot o asistente en producción; el autor recomienda usar Inkling 2 Mini para ese fin.
- Ausencia de alineamiento conversacional, tool calling y modo de razonamiento; no es adecuado para flujos de agente sin fine-tuning previo.
- Riesgo de alucinación y de generar contenido inapropiado inherente a un modelo base sin salvaguardas conversacionales integradas.
- Idiomas: inglés como principal, con soporte multilingüe general no cuantificado; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor publica una Política de Uso Aceptable del Modelo que conviene revisar antes de explotarlo.
- La evaluación de capacidades peligrosas (CBRN, ciber, pérdida de control) se realizó sobre Inkling 2 Mini y variantes sin rechazo, no sobre este checkpoint base; sus capacidades peligrosas están acotadas por esas evaluaciones, pero no se han medido de forma independiente en el base.
- El checkpoint se distribuye en NVFP4 y MXFP8, lo que condiciona el hardware y los frameworks compatibles; no se documentan conversiones a otros formatos como GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Model card de Inkling 2 Mini (variante post-entrenada): https://thinkingmachines.ai/model-card/inkling-2-mini/
- Modelo Inkling 2 Mini en Hugging Face: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Documentación de Tinker: https://tinker-docs.thinkingmachines.ai/
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Política de Uso Aceptable del Modelo: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
