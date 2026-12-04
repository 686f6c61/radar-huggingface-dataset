# VisualGenMi/StepBridge-2step-LoRA

## Resumen

StepBridge-2step-LoRA es un paquete de siete adaptadores LoRA para destilación de modelos de difusión texto-a-vídeo, desarrollado por VisualGenMi. Cada adaptador convierte un backbone Wan2.1 (en versiones de 1.3B o 14B parámetros) en un estudiante de dos pasos (2 NFE, number of function evaluations), reduciendo drásticamente el coste de inferencia frente a los 50 pasos habituales de los modelos de difusión estándar. El método subyacente, StepBridge, unifica supervisión de trayectoria y de distribución para la generación eficiente en dos pasos.

El repositorio agrupa siete estudiantes independientes que implementan distintas técnicas de destilación: SMD, DMD, DMD2, ADV y rCM, sobre los backbones Wan2.1-T2V-1.3B y Wan2.1-T2V-14B. Cada directorio contiene un adaptador LoRA más un fichero `stepbridge_config.json` que indica al código de inferencia qué backbone, sampler y convención de embeddings debe usar. El tamaño total del repositorio es de 8,4 GB.

La relevancia del modelo radica en que permite generar vídeos de 81 fotogramas a 480×832 y 16 fps con solo dos evaluaciones de la red, sin módulos auxiliares en inferencia y sin classifier-free guidance (CFG-free), lo que reduce el coste computacional en uno o dos órdenes de magnitud respecto a la inferencia de difusión tradicional. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre backbones de difusión Wan2.1 (transformer de difusión para texto-a-vídeo) |
| Parámetros totales | Depende del backbone: 1.3B o 14B; los adaptadores LoRA añaden una fracción (tamaños de 0,7 GB y 2,3 GB respectivamente) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-vídeo; longitud de prompt no especificada) |
| Tipos de cuantización | No disponible (pesos en bf16 según el script de conversión; no se documentan otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA) más fichero de configuración JSON |

## Arquitectura y entrenamiento

Los adaptadores se construyen sobre los backbones Wan2.1-T2V en sus variantes de 1.3B y 14B parámetros, que son transformers de difusión para generación de vídeo a partir de texto. La innovación principal es el método StepBridge, que destila un modelo profesor de múltiples pasos en un estudiante de dos pasos (2 NFE) combinando supervisión de trayectoria (trajectory supervision) y supervisión de distribución (distribution supervision). El muestreo se realiza con un Euler de dos pasos sin CFG sobre la rejilla de flujo rectificado (rectified-flow) con shift 5.0.

Los siete estudiantes implementan distintas estrategias de destilación: SMD (aplicable directamente sobre el backbone Wan2.1 base), DMD y DMD2 (adaptadores relativos a sus respectivos backbones puente de cuatro pasos alojados en `VisualGenMi/StepBridge-4step-bridge`), ADV (relativo al generador oficial de cuatro pasos de adaptive-video-distillation) y rCM (relativo al checkpoint oficial de cuatro pasos de NVIDIA). Los estudiantes ADV y rCM requieren descargar los checkpoints originales y convertirlos con `tools/convert_backbone.py` del repositorio de código. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con 81 fotogramas a resolución 480×832 y 16 fps.
- Inferencia en dos pasos (2 NFE) sin classifier-free guidance, lo que reduce el coste computacional.
- Sin módulos auxiliares en inferencia (zero auxiliary modules).
- Siete variantes de destilación intercambiables (SMD, DMD, DMD2, ADV, rCM) sobre backbones de 1.3B y 14B.
- Compatibilidad con el pipeline `text-to-video` de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación rápida de vídeo para prototipado creativo: con solo dos pasos de inferencia, el modelo permite iterar sobre prompts de texto y obtener clips de 81 fotogramas en 480×832 en una fracción del tiempo que requeriría un modelo de difusión de 50 pasos, lo que acelera la exploración de ideas en estudios de diseño y publicidad.
- Producción de vídeo a gran escala con coste reducido: al eliminar el CFG y reducir a 2 NFE, el coste por clip disminuye drásticamente, lo que hace viable generar grandes volúmenes de clips para redes sociales, banners animados o contenido de relleno en plataformas.
- Investigación en destilación de modelos de difusión: los siete estudiantes con distintas técnicas (SMD, DMD, DMD2, ADV, rCM) sirven como banco de pruebas comparativo para estudiar el impacto de cada método de destilación en la calidad del vídeo generado.
- Integración en pipelines de generación de contenido automatizado: el adaptador LoRA se fusiona sobre el backbone Wan2.1 y se puede invocar desde scripts de Python con `diffusers`, lo que permite encadenarlo a sistemas de generación de guiones o prompts automáticos.
- Despliegue en hardware con recursos limitados: la variante de 1.3B con adaptador de 0,7 GB reduce los requisitos de VRAM frente al backbone de 14B, lo que permite ejecutar generación de vídeo en GPUs de gama alta para consumidores.
- Evaluación comparativa de backbones: la disponibilidad de estudiantes sobre 1.3B y 14B permite a investigadores comparar la calidad de generación entre ambas escalas con el mismo método de destilación, aislando el efecto del tamaño del modelo.
- Fine-tuning posterior sobre dominios específicos: al ser adaptadores LoRA, se pueden combinar o entrenar sobre ellos para especializar la generación en estilos o dominios concretos sin reentrenar el backbone completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el backbone Wan2.1-T2V-1.3B en bf16 requiere aproximadamente 2,6 GB solo para pesos, más activaciones para vídeo de 81 fotogramas a 480×832; el backbone de 14B en bf16 requiere aproximadamente 28 GB solo para pesos. Los adaptadores LoRA añaden 0,7 GB (1.3B) o 2,3 GB (14B).
- GPU recomendadas: para la variante 1.3B, GPUs con 16-24 GB de VRAM (RTX 4090, A100 40GB); para la variante 14B, GPUs con 40-80 GB (A100 80GB, H100).
- ¿Cabe en consumer GPU? La variante 1.3B es viable en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con optimizaciones; la variante 14B no cabe en consumer GPU de forma holgada.
- Opciones de despliegue: el repositorio proporciona `infer.py` basado en `torch`, `diffusers`, `transformers`, `safetensors`, `huggingface_hub`, `av` y `ftfy`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no para difusión). No se documenta integración con ComfyUI ni otros frontends.
- Latencia y throughput estimados: no disponibles. La reducción a 2 NFE frente a los 50 pasos típicos implica una aceleración teórica de aproximadamente 25× en el número de evaluaciones de red, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de inferencia | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StepBridge-2step-LoRA (SMD 1.3B) | 1.3B + LoRA 0,7 GB | 2 NFE | 81 frames, 480×832, 16 fps | Apache 2.0 | Hugging Face |
| Wan2.1-T2V-1.3B (backbone base) | 1.3B | ~50 pasos (típico) | 81 frames, 480×832 | Apache 2.0 | Hugging Face |
| StepBridge-2step-LoRA (SMD 14B) | 14B + LoRA 2,3 GB | 2 NFE | 81 frames, 480×832, 16 fps | Apache 2.0 | Hugging Face |
| Wan2.1-T2V-14B (backbone base) | 14B | ~50 pasos (típico) | 81 frames, 480×832 | Apache 2.0 | Hugging Face |

La comparativa principal es frente a los backbones Wan2.1 sin destilar: StepBridge reduce los pasos de inferencia de ~50 a 2, a costa de una posible pérdida de calidad que no se cuantifica en la información disponible. No se dispone de datos de benchmarks para comparar la calidad de generación con otros modelos de vídeo como CogVideoX, HunyuanVideo o Mochi.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad de vídeo, por lo que no es posible verificar la fidelidad de la destilación a dos pasos frente al backbone original.
- Los estudiantes DMD y DMD2 son adaptadores relativos a backbones puente de cuatro pasos; fusionarlos sobre el backbone Wan base produce un modelo incorrecto, lo que exige seguir estrictamente las instrucciones de configuración.
- Los estudiantes ADV y rCM requieren descargar checkpoints oficiales de terceros y convertirlos con una herramienta específica; no se redistribuyen en este repositorio, lo que añade fricción al despliegue.
- La generación de vídeo de 81 fotogramas a 480×832 consume VRAM considerable; la variante 14B no es viable en GPUs de consumo.
- No se documentan sesgos conocidos, riesgo de alucinación visual, ni limitaciones idiomáticas; la información disponible no permite evaluarlos.
- La licencia Apache 2.0 permite uso comercial, pero los checkpoints de terceros (ADV, rCM) pueden tener licencias propias que deben verificarse en sus fuentes originales.
- El modelo está especializado exclusivamente en texto-a-vídeo; no soporta otras modalidades ni tareas.
- Las fechas de creación y actualización del repositorio (noviembre-diciembre de 2026) y la cita con año 2027 sugieren que el material puede referirse a un trabajo aún no publicado formalmente; conviene verificar la disponibilidad del paper.

## Enlaces

- Hugging Face: https://huggingface.co/VisualGenMi/StepBridge-2step-LoRA
- Página del proyecto StepBridge: https://visualgenmi.github.io/StepBridge-Page/
- Repositorio de código: https://github.com/VisualGenMi/StepBridge
- Backbones puente de cuatro pasos: https://huggingface.co/VisualGenMi/StepBridge-4step-bridge
- Backbone Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Backbone Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- SMD: https://github.com/zjwfufu/SMD
- DMD (paper): https://arxiv.org/abs/2311.18828
- DMD2: https://tianweiy.github.io/dmd2/
- ADV: https://adaptive-video-distillation.github.io/
- ADV en Hugging Face: https://huggingface.co/adaptive-video-distillation/ADV
- rCM: https://research.nvidia.com/labs/dir/rcm
- rCM checkpoint: https://huggingface.co/worstcoder/Wan
