# uaxen-com/RealisticVision_V6_qnn2.28_min

## Resumen

RealisticVision_V6_qnn2.28_min es una conversión del modelo de difusión text-to-image Realistic_Vision_V6.0_B1_noVAE (original de SG161222) a un formato optimizado para el runtime QNN 2.28, presumiblemente orientado a la NPU Hexagon de Qualcomm. El autor de la conversión es el usuario uaxen-com, que mantiene un repositorio agregador de modelos Stable Diffusion 1.5 convertidos a este formato propietario. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue derivado del checkpoint original.

El modelo base, Realistic Vision V6.0 B1, es un fine-tune de Stable Diffusion 1.5 especializado en fotografía realista, muy popular en Civitai para generación de retratos e imágenes fotorrealistas. La conversión a QNN 2.28 busca permitir su ejecución en hardware con acelerador neuronal Qualcomm, algo relevante para despliegue en dispositivos móviles o edge con eficiencia energética.

El repositorio ocupa 13,5 GB y no incluye VAE integrado (la variante del checkpoint base es "noVAE"). La información publicada por el autor es mínima: no hay model card descriptiva, ni datos de entrenamiento, ni benchmarks. La licencia del artefacto no está especificada, lo que constituye un riesgo relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (U-Net, familia Stable Diffusion 1.5) |
| Parametros totales | no disponible (el checkpoint SD 1.5 base ronda 860 M en la U-Net; el dato exacto de esta conversión no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusión; resolución de imagen no especificada) |
| Tipos de cuantizacion | qnn2.28_min (formato QNN 2.28, presumiblemente cuantizado) |
| Idiomas soportados | no disponible (los prompts en SD 1.5 suelen funcionar mejor en inglés) |
| Licencia | no disponible |
| Formato de pesos | QNN 2.28 (conversión desde safetensors originales) |

## Arquitectura y entrenamiento

El modelo subyacente es un U-Net de difusión latente propio de Stable Diffusion 1.5, con encoder de texto CLIP y sin VAE incluido en esta variante ("noVAE"). Realistic Vision V6.0 B1 es un fine-tune del checkpoint base de SD 1.5, orientado a estética fotográfica realista mediante ajuste sobre datasets de imágenes reales; no se dispone de detalles del dataset, número de pasos ni uso de RLHF/DPO en la información proporcionada.

La innovación de este artefacto no está en el entrenamiento sino en la conversión: el autor transforma los pesos safetensors originales al formato QNN 2.28 mediante un script propio (github.com/uaxen/sd15conv) siguiendo una guía pública. Este formato está pensado para ejecución en la NPU Hexagon de SoCs Qualcomm, lo que permite inferencia en dispositivos móviles o plataformas edge con aceleración dedicada. No se documenta el esquema exacto de cuantización (bits, granularidad) ni las métricas de degradación introducidas por la conversión.

## Capacidades

- Generación de imágenes text-to-image con estética fotorrealista (retratos, escenas cotidianas, fotografía de producto).
- Soporte de prompts negativos y pesos de atención propios de la familia SD 1.5.
- Compatible con técnicas habituales del ecosistema SD 1.5: sampler, CFG scale, seeds, LoRAs (sujeto a compatibilidad con el runtime QNN).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.
- Capacidades multilingües limitadas al tokenizador CLIP de SD 1.5 (mejor rendimiento en inglés).
- No incluye VAE en este artefacto; requiere un VAE externo compatible para decodificar latentes a imagen.

## Casos de uso

- Generación de retratos realistas en aplicaciones móviles: al estar convertido a QNN 2.28, puede ejecutarse en la NPU Hexagon de smartphones Qualcomm, permitiendo generación de avatares o retratos en el dispositivo sin enviar datos a la nube.
- Prototipado de imágenes de producto para e-commerce: el sesgo fotorrealista del modelo base lo hace adecuado para generar mockups de producto con iluminación natural, útil en catálogos preliminares.
- Creación de contenido para redes sociales: generación de imágenes de estilo fotográfico para campañas, con control mediante prompts negativos para evitar artefactos.
- Herramientas de edición fotográfica asistida: integrado en pipelines de inpainting/outpainting (con el runtime adecuado) para rellenar o extender imágenes con coherencia fotográfica.
- Investigación en despliegue edge de modelos de difusión: útil como caso de estudio para medir latencia y consumo en NPU Qualcomm frente a ejecución en GPU.
- Generación de datasets sintéticos de imágenes realistas para entrenamiento de modelos de visión, con la cautela de posibles sesgos del checkpoint original.
- Aplicaciones de privacidad: generación local en dispositivo sin conexión, relevante para sectores con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el formato QNN (no usa VRAM convencional); el checkpoint SD 1.5 en fp16 requiere en torno a 4-6 GB en GPU, pero esta conversión está pensada para NPU Qualcomm.
- GPU recomendadas: no aplica directamente; el artefacto QNN 2.28 está orientado a NPU Hexagon de SoCs Qualcomm (Snapdragon). Para ejecutar el modelo base en GPU se usarían RTX 3060/4060 o superiores.
- Cabe en GPU consumer: el modelo base SD 1.5 sí cabe en GPUs con 6 GB o más; la conversión QNN no está pensada para GPU.
- Opciones de despliegue: runtime QNN 2.28 (Qualcomm AI Engine Direct / QNN SDK); para el modelo base, Diffusers, ComfyUI, Automatic1111, InvokeAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealisticVision_V6_qnn2.28_min | no disponible (base SD 1.5) | no disponible | no disponible | no disponible | Hugging Face (uaxen-com) |
| SG161222/Realistic_Vision_V6.0_B1_noVAE | ~860 M (U-Net SD 1.5) | 512x512 nativo | referencia del fine-tune original | CreativeML OpenRAIL-M (según autor original) | Hugging Face |
| Stable Diffusion 1.5 base | ~860 M (U-Net) | 512x512 nativo | calidad fotorrealista inferior al fine-tune | CreativeML OpenRAIL-M | Hugging Face / múltiples |
| SDXL 1.0 | ~2,6 B (U-Net) + refiner | 1024x1024 nativo | mayor calidad y resolución | CreativeML OpenRAIL++-M | Hugging Face |

## Limitaciones y advertencias

- Licencia no especificada en el repositorio: riesgo legal para uso comercial; conviene verificar la licencia del checkpoint original (CreativeML OpenRAIL-M) y la del artefacto convertido.
- No incluye VAE: requiere un VAE externo compatible, lo que añade un paso de configuración.
- La conversión a QNN 2.28 puede introducir degradación de calidad respecto al modelo original; no se publican métricas de fidelidad.
- Sesgos heredados del checkpoint base: el fine-tune fotorrealista de SD 1.5 tiende a sobrerrepresentar ciertos cánones estéticos y puede reproducir sesgos demográficos del dataset original.
- Riesgo de alucinación visual: generación de detalles anatómicos o textuales incorrectos, habitual en SD 1.5.
- Limitación de resolución nativa a 512x512; resoluciones mayores requieren upscaling externo.
- Idioma: prompts en inglés funcionan mejor; el soporte multilingüe es limitado.
- Documentación mínima: sin model card descriptiva, sin datos de cuantización ni benchmarks, lo que dificulta su evaluación rigurosa.
- Dependencia de hardware Qualcomm: el formato QNN limita su portabilidad a otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/uaxen-com/RealisticVision_V6_qnn2.28_min
- Repositorio agregador de conversiones: https://huggingface.co/uaxen-com/stable_diffusion_1.5_models_qnn2.28_min/tree/main
- Modelo base: https://huggingface.co/SG161222/Realistic_Vision_V6.0_B1_noVAE
- Modelo original en Civitai: https://civitai.com/models/4201/realistic-vision-v60-b1?modelVersionId=245598
- Guía de conversión: https://ld-guide.chino.icu/conversion/sd15
- Script de conversión: https://github.com/uaxen/sd15conv
