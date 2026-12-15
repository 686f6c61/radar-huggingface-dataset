# stabilityai/stable-diffusion-3.5-medium-amdnpu-medusa

## Resumen

Stable Diffusion 3.5 Medium para AMD NPU (variante Medusa M1.0) es una conversión optimizada del modelo de generación de imágenes a partir de texto Stable Diffusion 3.5 Medium de Stability AI, publicada por AMD en Hugging Face. El modelo original emplea una arquitectura Multimodal Diffusion Transformer (MMDiT) y esta variante reorganiza y exporta el transformer y el decodificador VAE para ejecutarse sobre las NPU (unidades de procesamiento neuronal) de AMD, manteniendo el resto de componentes (codificadores de texto CLIP y T5, tokenizadores y scheduler) como piezas compartidas.

El repositorio tiene un tamaño de 9,5 GB y se distribuye con la librería diffusers y formato ONNX, lo que facilita su integración en pipelines de inferencia locales. Su relevancia radica en que permite desplegar generación de imágenes de alta calidad en hardware AMD con aceleración NPU, un nicho tradicionalmente dominado por CUDA y GPU NVIDIA, y en que la variante M1.0 deriva de la versión `amd/stable-diffusion-3.5-medium-amdnpu`.

La información disponible en la model card es escasa en cuanto a datos de entrenamiento, benchmarks y requisitos de hardware concretos; esta ficha refleja únicamente lo publicado y marca como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal Diffusion Transformer (MMDiT) para difusión texto-a-imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de prompt limitada por los tokenizadores CLIP y T5) |
| Tipos de cuantizacion | Incluye variante INT4 del codificador de texto T5 (`text_encoder_3_int4`); no se detallan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | Stability AI Community License (`stabilityai-ai-community`, acceso con gate) |
| Formato de pesos | ONNX (repositorio estructurado para NPU AMD) |

## Arquitectura y entrenamiento

El modelo se basa en Stable Diffusion 3.5 Medium, un modelo de difusión con arquitectura Multimodal Diffusion Transformer (MMDiT) que procesa conjuntamente embeddings de texto e imagen latente. La conversión de AMD reorganiza el pipeline en dos bloques: `common/`, con scheduler, codificadores de texto CLIP y T5 (incluida una versión INT4 de T5), tokenizadores y codificadores/decodificadores VAE; y `normal/transformer/`, con el transformer MMDiT exportado para ejecutarse en la NPU de AMD. El decodificador VAE también está estructurado para aprovechar la NPU en la reconstrucción de la imagen.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card remite a la ficha original de `stabilityai/stable-diffusion-3.5-medium` para información sobre entrenamiento y mejoras respecto a SD3 Medium (mejor adherencia al prompt, calidad y diversidad). El sufijo "medusa" y la versión M1.0 indican una optimización específica para el acelerador NPU de AMD, pero no se detalla la técnica concreta de aceleración.

## Capacidades

- Generación de imágenes a partir de prompts de texto en inglés.
- Mejora de la adherencia al prompt, tipografía y comprensión de instrucciones respecto a SD3 Medium, según la model card original.
- Generación de imágenes diversas con mayor calidad.
- Ejecución acelerada en NPU de AMD para el transformer y el decodificador VAE.
- Uso de codificadores de texto CLIP y T5, con variante INT4 de T5 para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni modo de razonamiento (no aplica a un modelo de difusión texto-a-imagen).

## Casos de uso

- Generación de ilustraciones y arte conceptual en estaciones de trabajo con NPU AMD: el modelo permite crear imágenes a partir de descripciones textuales aprovechando la aceleración NPU, útil en entornos donde no hay GPU NVIDIA.
- Prototipado de assets para videojuegos y diseño gráfico: generación rápida de variaciones de personajes, texturas o escenarios a partir de prompts en inglés, con la ventaja de ejecutarse localmente.
- Creación de material de marketing y redes sociales: generación de imágenes bajo demanda en flujos de trabajo automatizados, sin depender de servicios en la nube.
- Generación de imágenes en entornos con requisitos de privacidad: al ejecutarse localmente sobre hardware AMD, los prompts y las imágenes no salen del equipo, lo que encaja en contextos con datos sensibles.
- Integración en pipelines de diseño asistido por IA: el formato ONNX y la estructura por carpetas facilitan su carga en aplicaciones personalizadas que orquesten el pipeline de difusión.
- Investigación en aceleración de modelos de difusión sobre NPU: el repositorio sirve como referencia para estudiar cómo se exporta y estructura un MMDiT para hardware NPU de AMD.
- Educación y demostraciones de IA generativa: permite mostrar generación de imágenes en equipos AMD sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 9,5 GB, lo que da una referencia del espacio en disco necesario.
- GPU recomendadas: el modelo está optimizado para NPU de AMD, no para GPU; no se especifican modelos de NPU concretos.
- Compatibilidad con GPU de consumo: no disponible; la model card indica que el transformer y el decodificador VAE están optimizados para NPU AMD.
- Opciones de despliegue: librería diffusers y formato ONNX; la model card remite a `github.com/amd/sd-sandbox` para empezar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion 3.5 Medium (AMD NPU, Medusa M1.0) | no disponible | no disponible | no disponible | Stability AI Community | Hugging Face (gate) |
| Stable Diffusion 3.5 Medium (original, Stability AI) | no disponible | no disponible | no disponible | Stability AI Community | Hugging Face (gate) |
| Stable Diffusion 3.5 Medium (AMD NPU, base `amdnpu`) | no disponible | no disponible | no disponible | Stability AI Community | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparativa cuantitativa; la diferencia principal entre las variantes es el formato y la optimización para NPU AMD.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo de difusión texto-a-imagen, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de texto, pero el modelo puede generar imágenes que no se correspondan fielmente con el prompt.
- Limitaciones de contexto o idioma: solo soporta inglés; los prompts en otros idiomas pueden degradar la calidad.
- Restricciones de licencia: licencia Stability AI Community con acceso mediante gate (nombre, correo, país, organización y uso previsto); es necesario revisar los términos para uso comercial.
- Caveat para producción: el modelo está optimizado para NPU de AMD; su despliegue en GPU u otro hardware no está garantizado y no se documentan requisitos de memoria ni latencias.
- La información sobre entrenamiento, benchmarks y hardware es muy limitada; conviene consultar la ficha original de Stability AI para detalles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium-amdnpu-medusa
- Modelo original: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Variante base AMD NPU: https://huggingface.co/amd/stable-diffusion-3.5-medium-amdnpu
- Repositorio de referencia AMD: https://huggingface.co/amd/stable-diffusion-3.5-medium_m1.0_npu
- Licencia: https://huggingface.co/amd/stable-diffusion-3.5-medium_m1.0_npu/blob/main/LICENSE
- Guía de inicio: https://github.com/amd/sd-sandbox
- Comunidad AMD: https://discord.gg/amd-dev
