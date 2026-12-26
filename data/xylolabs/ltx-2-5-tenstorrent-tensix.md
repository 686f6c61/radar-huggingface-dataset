# Xylolabs/LTX-2.5-Tenstorrent-Tensix

## Resumen

Xylolabs/LTX-2.5-Tenstorrent-Tensix es una versión cuantizada del modelo de generación de vídeo a partir de imagen (image-to-video) Lightricks/LTX-2.5, adaptada para ejecutarse sobre el hardware Tenstorrent con núcleos Tensix mediante la pila TTNN. El modelo se distribuye con pesos en formato de block floating point (bfp8_b y bfp4_b), lo que reduce el tamaño del repositorio hasta 26,9 GB y permite la inferencia en aceleradores Tensix con memoria limitada.

El paquete incluye el componente denoiser (diffusion transformer) y el text encoder cuantizados. La licencia ltx-2.x-community-license-agreement impone condiciones de uso específicas para proyectos comerciales. El acceso al modelo está restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones antes de descargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (LTX-2.5) cuantizado con block floating point (bfp8_b / bfp4_b) sobre núcleos Tensix |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfloat8_b (bfp8_b) y bfloat4_b (bfp4_b) en bloques (block0) |
| Idiomas soportados | No disponible (el componente text encoder se distribuye, pero no se listan idiomas) |
| Licencia | ltx-2.x-community-license-agreement |
| Formato de pesos | Pesos cuantizados Tenstorrent/TTNN (block floating point); no se confirma safetensors ni GGUF |
| Pipeline | image-to-video |
| Modelo base | Lightricks/LTX-2.5 |
| Tamaño del repositorio | 26,9 GB |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo es una conversión del modelo base Lightricks/LTX-2.5 a formato de inferencia optimizado para el acelerador Tenstorrent (núcleos Tensix, pila TTNN). La cuantización utiliza block floating point en dos variantes (bfp8_b y bfp4_b), con bloques de tamaño block0, técnica que reduce la huella de memoria y el ancho de banda de pesos sin recurrir a enteros de rango fijo. La arquitectura subyacente del modelo base corresponde a un diffusion transformer para tareas image-to-video con componente text encoder.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF o DPO en la conversión Tenstorrent. El proceso de conversión se centra en la cuantización y el empaquetado de pesos para la pila TTNN, no en un reentrenamiento del modelo base.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video).
- Cuantización en bfp8_b y bfp4_b para ejecución en hardware Tenstorrent.
- Text encoder cuantizado incluido como componente.
- Integración con la pila TTNN (toolchain Tenstorrent).
- Capacidades multilingües: no disponibles.
- Tool calling, agentes y multi-step reasoning: no disponibles.
- Capacidades de visión (entendimiento): no disponibles (el modelo es generativo de vídeo).

## Casos de uso

- Generación de vídeos cortos a partir de imágenes de producto para campañas de marketing, ejecutándose en aceleradores Tenstorrent en entornos de borde o locales.
- Prototipado de animación de personajes o escenas sobre placas Tenstorrent como alternativa hardware a GPU en equipos de I+D.
- Pipelines de contenido audiovisual en instalaciones con infraestructura Tenstorrent, aprovechando la cuantización bfp8_b/bfp4_b para reducir el consumo de memoria frente al modelo base.
- Investigación en inferencia eficiente de diffusion transformers: el paquete permite comparar el comportamiento del modelo base frente a sus versiones cuantizadas bfp8_b y bfp4_b.
- Despliegue en entornos con restricciones de memoria: la reducción a 26,9 GB permite cargar el modelo donde la versión original no cabe.
- Generación de clips de redes sociales a partir de fotos fijas en estaciones de trabajo locales con aceleradores Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con núcleos Tensix y soporte para TTNN.
- VRAM/memoria: el repositorio ocupa 26,9 GB; la memoria necesaria en el dispositivo depende de la cuantización efectiva (bfp8_b o bfp4_b) y del pipeline, no disponible con detalle.
- GPU convencionales (NVIDIA/AMD): no es el objetivo de este paquete; la conversión está orientada a Tensix y no se confirma compatibilidad con CUDA.
- Opciones de despliegue: pila TTNN de Tenstorrent; no se confirma soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/LTX-2.5-Tenstorrent-Tensix | No disponible | No disponible | bfp8_b / bfp4_b | ltx-2.x-community-license-agreement | Tenstorrent Tensix |
| Lightricks/LTX-2.5 (base) | No disponible | No disponible | No especificada | No disponible en la ficha | GPU (no confirmado) |
| Otras conversiones Tenstorrent de diffusion models | No disponible | No disponible | bfp8_b / bfp4_b | Variable | Tenstorrent Tensix |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El acceso está restringido (gated): es necesario solicitar y aceptar la licencia en Hugging Face antes de descargar.
- La licencia ltx-2.x-community-license-agreement impone restricciones que deben revisarse antes de cualquier uso comercial.
- No se han publicado datos de benchmarks, por lo que no hay evidencia pública del impacto de la cuantización bfp8_b/bfp4_b en la calidad del vídeo generado.
- La cuantización en bfp4_b puede degradar la fidelidad frente a bfp8_b; no se documentan métricas que lo cuantifiquen.
- La compatibilidad está limitada al hardware Tenstorrent con TTNN; no se confirma su ejecución en GPU convencionales.
- No se detallan idiomas soportados, sesgos ni riesgos de contenido generado.
- No se especifican requisitos de memoria por dispositivo ni latencias en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LTX-2.5-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia: ltx-2.x-community-license-agreement (referenciada en la ficha del modelo)
