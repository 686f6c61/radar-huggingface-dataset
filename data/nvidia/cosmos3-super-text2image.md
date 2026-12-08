# nvidia/Cosmos3-Super-Text2Image

## Resumen

Cosmos3-Super-Text2Image es un modelo de generación de imágenes a partir de texto desarrollado por NVIDIA como parte de la familia Cosmos 3, una plataforma de "world foundation models" orientada a Physical AI (robótica, conducción autónoma y entornos industriales). Se trata de un checkpoint post-entrenado del modelo base Cosmos3-Super, especializado en la síntesis de imágenes de alta fidelidad a partir de descripciones textuales.

El modelo emplea una arquitectura Mixture-of-Transformers (MoT) con dos torres complementarias: un transformer autorregresivo para la generación de tokens discretos y un transformer de difusión para la generación multimodal continua. Esta combinación permite unificar distintas modalidades dentro de un mismo marco preservando el mecanismo de generación más adecuado para cada una. El checkpoint cuenta con 64.593.861.104 parámetros (aproximadamente 64B), lo que lo sitúa en la gama alta de modelos generativos.

Es relevante porque NVIDIA lo publica bajo la licencia OpenMDW 1.1, que permite uso comercial y no comercial, y porque forma parte de un ecosistema más amplio (Cosmos 3) que abarca vídeo, audio y acciones, lo que lo convierte en una pieza potencialmente útil para pipelines de simulación y generación de datos sintéticos en robótica y automoción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT): torre autorregresiva + torre de difusión |
| Parametros totales | 64.593.861.104 (~64B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (entrada de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 198,1 GB |
| Pipeline | text-to-image |
| Fecha de publicacion | 31/05/2026 (Hugging Face y GitHub) |

## Arquitectura y entrenamiento

Cosmos3 se construye sobre una arquitectura Mixture-of-Transformers (MoT) que separa dos flujos de generación: un transformer autorregresivo que produce tokens discretos mediante decodificación next-token estándar, y un transformer de difusión que sintetiza modalidades continuas (imagen, vídeo, audio y acciones) mediante denoising iterativo. Esta separación permite que el modelo maneje entradas heterogéneas (texto, imagen, vídeo con o sin audio, trayectorias de acción) dentro de un único marco, aplicando a cada modalidad el mecanismo generativo que mejor le corresponde.

El checkpoint Cosmos3-Super-Text2Image es una variante post-entrenada del modelo base Cosmos3-Super, ajustada específicamente para la tarea de texto a imagen. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se desarrolló sobre el Cosmos Framework, disponible en el repositorio de NVIDIA en GitHub, y admite resoluciones de imagen de 256p, 480p y 720p con relaciones de aspecto 16:9, 4:3, 1:1, 3:4 y 9:16.

## Capacidades

- Generación de imágenes de alta fidelidad a partir de descripciones textuales, con soporte de resoluciones 256p, 480p y 720p.
- Soporte de múltiples relaciones de aspecto: 16:9, 4:3, 1:1, 3:4 y 9:16.
- Procesamiento de entradas multimodales en el modelo base (texto, imagen, vídeo con o sin audio, trayectorias de acción), aunque este checkpoint está especializado en texto a imagen.
- Generación de imágenes en formato JPG como salida principal.
- Capacidad de integración con frameworks de despliegue como vLLM-Omni, SGLang, SGLang-Diffusion y Diffusers, según las etiquetas del repositorio.
- Soporte de entrada de texto de hasta 4096 tokens.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking para este checkpoint.

## Casos de uso

- Generación de datos sintéticos para entrenamiento de modelos de percepción en robótica: el modelo puede producir imágenes fotorrealistas de escenas industriales o de interior a partir de descripciones textuales, útiles para aumentar datasets de visión artificial en entornos donde la captura real es costosa.
- Simulación de entornos para conducción autónoma: generación de imágenes de escenarios de tráfico (calles, intersecciones, condiciones meteorológicas) que alimenten simuladores o pruebas de percepción antes de validar en vehículo real.
- Prototipado rápido de conceptos visuales en diseño industrial: equipos de diseño pueden describir un producto o una escena de fábrica y obtener una imagen de referencia en segundos, acelerando la iteración temprana.
- Creación de material visual para documentación técnica: generación de ilustraciones de componentes, layouts de planta o configuraciones de robot a partir de especificaciones textuales, para manuales y formación interna.
- Enriquecimiento de pipelines de world modeling: como componente de generación de imágenes dentro del ecosistema Cosmos 3, puede alimentar etapas posteriores de simulación o de generación de vídeo cuando se combina con otros checkpoints de la familia.
- Generación de imágenes para investigación en Physical AI: investigadores pueden utilizar el modelo para crear estímulos visuales controlados en experimentos de percepción, planificación o aprendizaje por imitación.
- Integración en herramientas de autoría de contenido: con soporte para Diffusers y SGLang-Diffusion, puede incorporarse en aplicaciones de generación de imágenes bajo demanda con requisitos de resolución y aspecto configurables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 64,6B parámetros y pesos en safetensors, el repositorio ocupa 198,1 GB, lo que sugiere que la inferencia en precisión completa requiere múltiples GPUs de gama alta; no se confirman cuantizaciones oficiales.
- GPU recomendadas: no disponible de forma explícita. Por tamaño del modelo, se requerirían GPUs de centro de datos (A100, H100 o superiores) en configuraciones multi-GPU; no se confirma compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del checkpoint (198,1 GB) hace improbable su despliegue en una única GPU de consumo sin cuantización agresiva no documentada.
- Opciones de despliegue: el repositorio incluye etiquetas para vLLM-Omni, SGLang, SGLang-Diffusion y Diffusers, además de la librería `cosmos`. No se documentan opciones para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (generación texto a imagen de gran escala) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un modelo entrenado por NVIDIA para Physical AI, es previsible que herede sesgos de los datasets de entrenamiento, pero no se detallan.
- Riesgo de alucinación visual: como modelo generativo, puede producir imágenes plausibles pero incorrectas respecto a la descripción textual, especialmente en escenas complejas o con muchos objetos.
- Limitaciones de entrada: el texto de entrada está limitado a 4096 tokens y las imágenes de salida a resoluciones de 256p, 480p y 720p con relaciones de aspecto predefinidas; no se admiten entradas en escala de grises.
- Idiomas soportados: no disponible; la model card no especifica qué idiomas maneja para las descripciones textuales.
- Licencia: OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero es una licencia "other" que conviene revisar en detalle antes de un despliegue en producción.
- El checkpoint está especializado en texto a imagen; no debe asumirse que conserva todas las capacidades multimodales del modelo base Cosmos3-Super.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de robustez en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Super-Text2Image
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código en GitHub: https://github.com/nvidia/cosmos
- White paper técnico: https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf
- Sitio web del proyecto: https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Cosmos Framework: https://github.com/nvidia/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
