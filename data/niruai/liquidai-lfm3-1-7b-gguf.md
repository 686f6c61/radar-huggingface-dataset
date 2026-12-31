# niruai/LiquidAI-LFM3-1.7B-gguf

## Resumen

LiquidAI-LFM3-1.7B-gguf es la conversión cuantizada en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicada por el usuario niruai. El modelo subyacente lo desarrolla Liquid AI y se trata de un modelo de texto de 1,73 mil millones de parámetros construido sobre la arquitectura tri-híbrida LFM3, orientada a agentes locales, llamada a herramientas, salidas estructuradas y ajuste fino para dominios específicos.

La relevancia de esta release radica en que permite ejecutar el modelo en dispositivos de borde, como portátiles o teléfonos Android mediante Termux, con ficheros desde 717 MB hasta 1,85 GB según el nivel de cuantización. La cuantización se ha realizado con matrices de importancia (imatrix), que también se incluyen en el repositorio para permitir reproducir o generar cuantizaciones propias.

El modelo base soporta una ventana de contexto de 256.000 tokens, un vocabulario de 128.000 tokens y 16 idiomas, e incluye razonamiento activado por defecto y llamada a herramientas con formato XML compatible con entornos de agentes como Hermes Agent, Pi y OpenClaw.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 tri-híbrida, 24 capas densas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global) |
| Parámetros totales | 1.728.801.600 (1,73B; listado como ~2B en Hugging Face) |
| Parámetros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens (entrada más salida) |
| Tipos de cuantización | Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q4_K_S, Q4_K_M, Q6_K, Q8_0 (más imatrix para cuantización personalizada) |
| Idiomas soportados | 16: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco |
| Licencia | lfm1.0 (LFM Open 1.0) |
| Formato de pesos | GGUF (safetensors en el modelo base no verificable en esta ficha) |

## Arquitectura y entrenamiento

LFM3-1.7B emplea una arquitectura híbrida de 24 capas densas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Solo 6 de las 24 capas utilizan atención global, lo que reduce de forma notable la sobrecarga de la caché KV respecto a un transformer de atención completa de profundidad similar, y explica que el consumo de memoria se acerque al tamaño del fichero más un margen adicional.

El modelo base está post-entrenado para entornos de agentes, con razonamiento activado por defecto, llamada a herramientas en formato XML y soporte de búsqueda diferida de herramientas. El vocabulario cubre 128.000 tokens y el entrenamiento contempla 16 idiomas. No se dispone de datos en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

En cuanto a esta release concreta, consiste en una conversión a GGUF mediante cuantización asistida por matriz de importancia (imatrix). Se incluyen tanto la imatrix fusionada (LFM3-1.7B-imatrix.gguf, 3,66 MB) como los fragmentos en imatrix_shards/ para reproducibilidad. La cuantización cubre desde 2 bits (Q2_K_S) hasta 8 bits (Q8_0).

## Capacidades

- Generación de texto en 16 idiomas, incluido español.
- Razonamiento con modo de pensamiento activado por defecto mediante etiquetas think.
- Llamada a herramientas (tool calling) con formato XML y soporte de búsqueda diferida de herramientas.
- Soporte de agentes y razonamiento en varios pasos, post-entrenado para entornos de agentes como Hermes Agent, Pi y OpenClaw.
- Salidas estructuradas, según la descripción del modelo base.
- Ajuste fino orientado a dominios específicos.
- Conversación multi-turno compatibles con endpoints.
- No se indica soporte multimodal (visión o audio) en la información disponible.

## Casos de uso

- **Agentes locales en dispositivos de borde**: el modelo puede ejecutar bucles de razonamiento y llamada a herramientas íntegramente en un portátil o teléfono Android con Termux, gracias a que la cuantización Q4_K_M ocupa 1,1 GB y la caché KV es reducida por las 6 capas de atención global.
- **Asistencia y automatización en smartphones**: con los ficheros Q3_K_M (915 MB) o Q2_K (750 MB) se puede desplegar un asistente conversacional multilingüe en dispositivos con menos de 2 GB de RAM libre.
- **Enrutamiento y automatización de herramientas en flujos de trabajo internos**: la llamada a herramientas en XML y la búsqueda diferida permiten integrar el modelo en pipelines de automatización que consultan APIs o sistemas internos y estructuran los resultados.
- **Traducción y atención multilingüe en 16 idiomas**: un servicio de soporte regional puede atender consultas en español, portugués, árabe, hindi o vietnamita con un único modelo desplegable en CPU, aprovechando el vocabulario de 128K tokens.
- **Extracción de información y salidas estructuradas**: en tareas de clasificación, extracción de entidades o generación de JSON validado, el post-entrenamiento para salidas estructuradas y la cuantización Q6_K o Q8_0 preservan la calidad cercana al original.
- **Prototipado de agentes con contexto largo**: la ventana de 256K tokens permite procesar documentos largos o trazas de agente extensas, aunque en memoria limitada debe contemplarse margen adicional de 0,5 a 1,5 GB según la longitud de contexto.
- **Investigación y reproducción de cuantización**: la inclusión de la imatrix y los shards permite experimentar con niveles de cuantización personalizados con llama-quantize.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: aproximadamente el tamaño del fichero GGUF más entre 0,5 y 1,5 GB adicionales según la longitud de contexto. Para Q4_K_M (1,1 GB), el consumo total se sitúa en torno a 1,6-2,6 GB.
- **Tamaños por cuantización**: Q8_0 1,85 GB; Q6_K 1,43 GB; Q4_K_M 1,1 GB; Q4_K_S 1,06 GB; Q3_K_M 915 MB; Q3_K_S 855 MB; Q2_K 750 MB; Q2_K_S 717 MB.
- **GPU recomendadas**: no se especifican en la model card. El modelo está pensado para CPU, incluido Android con Termux, con descarga a GPU donde esté disponible; cualquier GPU con VRAM suficiente para el fichero más el margen de contexto puede albergarlo.
- **Cabe en GPU de consumo**: sí, en prácticamente cualquier GPU de consumo reciente para las cuantizaciones Q3 a Q8, y en CPU o teléfonos con 2-4 GB de RAM libre para Q4_K_M.
- **Opciones de despliegue**: llama.cpp v0.8.0 (b11960) o superior, LM Studio con motor llama.cpp 2.65.1+, Ollama v0.40.12+ y Termux en Android. No requiere binarios personalizados.
- **Latencia y throughput**: no disponibles. La model card indica que añadir --no-repack a llama.cpp reduce el pico de RAM a cambio de una pequeña pérdida de velocidad en CPU de escritorio.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos comparativos con modelos de la misma categoría (parámetros, contexto, rendimiento, licencia y disponibilidad).

## Limitaciones y advertencias

- **Pérdida de calidad por cuantización**: las versiones Q2_K y Q2_K_S presentan una caída de calidad apreciable; Q3_K_M y superiores son las opciones recomendadas para uso fiable.
- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible; el modelo base refleja los sesgos de sus datos de entrenamiento.
- **Alucinación**: como cualquier modelo de 1,7B parámetros, el riesgo de alucinación es relevante en tareas factuales; conviene validar salidas estructuradas y llamadas a herramientas.
- **Restricciones de licencia**: la licencia LFM Open 1.0 debe revisarse antes de uso comercial; el modelo base declara license: other con license_name lfm1.0 y enlace al texto completo en el repositorio de LiquidAI/LFM3-1.7B.
- **Contexto y memoria**: aunque la ventana es de 256K tokens, en dispositivos de baja memoria el contexto efectivo se ve limitado por el margen de 0,5-1,5 GB y más allá de ese margen.
- **Idiomas**: a pesar de los 16 idiomas declarados, la calidad puede variar por idioma y no se publican evaluaciones por idioma.
- **Caveat de producción**: la model card advierte de que llama.cpp puede reservar un búfer de repacking que eleva el pico de RAM; usar --no-repack en CPU de escritorio si la memoria es ajustada.
- **Calificación**: el repositorio cuantizado lo publica un tercero (niruai), no Liquid AI; para producción conviene verificar la fidelidad frente al modelo base.

## Enlaces

- https://huggingface.co/niruai/LiquidAI-LFM3-1.7B-gguf
- https://huggingface.co/LiquidAI/LFM3-1.7B
- https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- https://docs.liquid.ai/lfm/models/lfm3-1.7b
