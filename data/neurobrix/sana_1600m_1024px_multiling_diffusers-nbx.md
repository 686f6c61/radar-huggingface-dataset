# Neurobrix/Sana_1600M_1024px_MultiLing_diffusers-nbx

## Resumen

`Neurobrix/Sana_1600M_1024px_MultiLing_diffusers-nbx` es una conversión al formato NBX (runtime Triton de Neurobrix para inferencia local) del modelo de difusión texto-a-imagen Sana 1600M en resolución 1024 px de la variante multilingüe publicada por Efficient-Large-Model. Lo desarrolla el usuario Neurobrix como artefacto de redistribución: el peso original procede de `Efficient-Large-Model/Sana_1600M_1024px_MultiLing_diffusers` y aquí se empaqueta para ejecutarse con el stack de inferencia local basado en kernels Triton.

El problema que resuelve es doble: por un lado, Sana es una familia de difusión con attention lineal (Linear DiT) diseñada para generar imágenes de alta resolución con coste computacional y huella de memoria muy reducidos frente a modelos de difusión transformer de tamaño comparable; por otro, esta conversión permite ejecutarlo fuera de los pipelines estándar de PyTorch/diffusers mediante el runtime NBX. Es relevante ahora porque la generación de imágenes en local con calidad de 1024 px y requisitos de VRAM ajustados sigue siendo un cuello de botella en equipos de consumo y en despliegues on-premise.

La ficha se basa únicamente en los metadatos públicos del repositorio (9,7 GB, pipeline `text-to-image`, licencia Apache 2.0, acceso restringido). El autor no ha publicado model card técnica con detalles de entrenamiento ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión transformer con attention lineal (Sana, Linear DiT); empaquetado en formato NBX con kernels Triton |
| Parametros totales | 1600M (1,6 B), según el nombre del modelo base |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; resolución de salida 1024 px) |
| Tipos de cuantizacion | No disponible; el repo ocupa 9,7 GB, lo que sugiere pesos en precisión alta (bf16/fp16) sin cuantización publicada |
| Idiomas soportados | No disponibles; la variante del modelo base se denomina MultiLing, lo que indica prompts multilingües, pero el autor no lista los idiomas |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Formato NBX propietario de Neurobrix para runtime Triton (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo subyacente es Sana 1600M en su variante 1024 px multilingüe: un diffusion transformer (DiT) de aproximadamente 1,6 mil millones de parámetros con attention lineal, sustituyendo la attention cuadrática estándar por una atención lineal por bloques que reduce el coste de FLOPS y memoria de forma cuadrática a lineal respecto a la longitud de la secuencia de tokens de imagen. En Sana esta innovación se combina con un codificador de texto y una VAE de tokens comprimidos que permiten generar 1024×1024 con menos tokens efectivos que un DiT convencional.

La conversión NBX conserva la arquitectura y los pesos del checkpoint original de diffusers, pero reemplaza las capas ejecutadas por PyTorch por kernels Triton empaquetados por el runtime de Neurobrix, orientado a inferencia local. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni técnicas de muestreo mejorado (decodificación especulativa, distillation, etc.) aplicadas a esta conversión.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución de 1024 px.
- Prompts en múltiples idiomas (por la designación MultiLing del modelo base), aunque la lista concreta de idiomas no está publicada.
- Inferencia local mediante el runtime NBX con kernels Triton, sin dependencia del pipeline estándar de diffusers.
- Pipeline declarado `text-to-image` en la metadata de Hugging Face.
- No se documentan capacidades de imagen-a-imagen, inpainting, controlnet, vídeo, audio ni edición de imágenes en la información disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico (no aplica a un modelo de difusión).

## Casos de uso

- Generación de ilustraciones para prototipado web y móvil: el modelo produce imágenes de 1024 px con un checkpoint de 1,6 B de parámetros, lo que permite iterar rápido en bancos de pruebas de diseño sin depender de APIs externas.
- Flujos creativos on-premise con requisitos de soberanía de datos: al ejecutarse con el runtime NBX en local, las prompts y las imágenes no salen de la infraestructura propia, algo crítico para estudios con material bajo confidencialidad.
- Generación de assets en pipelines batch: el empaquetado Triton permite lanzar generaciones por lotes en servidores con GPU consumer o de gama media, reduciendo el coste por imagen frente a servicios gestionados.
- Prototipos de generación multilingüe: al ser una variante MultiLing, permite escribir prompts en varios idiomas en aplicaciones de comercio electrónico internacional sin traducir a inglés previamente.
- Benchmarking de runtime: útil como caso de prueba para medir el rendimiento del stack Triton de Neurobrix frente a diffusers/PyTorch sobre la misma arquitectura subyacente (Sana 1600M 1024 px).
- Aplicaciones educativas y de investigación: sirve para estudiar attention lineal en difusión transformer con un checkpoint de tamaño medio y licencia Apache 2.0, sin restricciones de redistribución adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de FID, CLIP score, throughput ni comparativas frente a otros modelos de difusión.

## Requisitos de hardware

- Repo de 9,7 GB: el tamaño de los pesos en formato NBX sugiere que se requiere del orden de 10-16 GB de VRAM o memoria de sistema para cargar el modelo en precisión alta, cifra estimada a partir del tamaño del repositorio y no publicada oficialmente.
- GPU recomendadas: no documentadas por el autor; por tamaño de checkpoint y el uso de Triton, caben en GPUs consumer de gama alta como RTX 4090, y en GPUs de datacenter como A100, H100 o L40S.
- Cabe en GPU consumer: previsiblemente sí en modelos con 16 GB o más de VRAM (RTX 4080/4090, RTX 4060 Ti de 16 GB), aunque no hay cifras oficiales.
- Opciones de despliegue: el único runtime soportado declarado es la librería `neurobrix` (kernels Triton); no se publican conversiones a GGUF, Diffusers ni vLLM para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurobrix/Sana_1600M_1024px_MultiLing_diffusers-nbx | ~1,6 B | 1024 px | Sin benchmarks publicados | Apache 2.0 | Gated (requiere aceptar condiciones) |
| Efficient-Large-Model/Sana_1600M_1024px_MultiLing_diffusers | ~1,6 B | 1024 px | Sin datos disponibles en esta ficha | Apache 2.0 | Checkpoint original en diffusers |
| Sana 0.6B (variante menor de la familia) | ~0,6 B | Según variante | Sin datos disponibles en esta ficha | Apache 2.0 | Público en Hugging Face |
| Modelos de difusión tipo SDXL | ~2,6 B | 1024 px | No comparable sin datos | Licencia propia | Público en Hugging Face |

La comparativa se limita a la familia Sana y a la distinción con SDXL por arquitectura (attention lineal frente a attention cuadrática) y tamaño; no se dispone de cifras de rendimiento comparativas porque el autor no ha publicado benchmarks.

## Limitaciones y advertencias

- Sesgos: al no existir model card técnico, no hay documentación de sesgos conocidos; los modelos de difusión entrenados con datasets web reproducen sesgos demográficos y estéticos del dataset, pero el autor no detalla el dataset.
- Alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, texto ilegible en imágenes y objetos incoherentes, especialmente con prompts ambiguos o multilingües.
- Limitaciones de idioma: no se publica la lista de idiomas cubiertos por la variante MultiLing; fuera de los idiomas entrenados la calidad puede degradarse.
- Licencia: Apache 2.0 permite uso comercial y redistribución, pero conviene verificar las condiciones del modelo base original (Sana) y cualquier cláusula de uso aceptable en la página original de Efficient-Large-Model.
- Acceso restringido: el repositorio está en modo gated y requiere aceptar condiciones en Hugging Face, lo que puede bloquear descargas automatizadas en CI/CD.
- Dependencia de runtime propietario: los pesos NBX no son compatibles con diffusers, vLLM ni llama.cpp; cualquier despliegue queda acoplado a la librería `neurobrix`.
- Sin benchmarks: no hay datos que permitan validar la fidelidad de la conversión NBX frente al checkpoint original en diffusers.
- Actualización reciente: el repo se actualizó el 26 de diciembre de 2026; conviene fijar una revisión concreta del repo para reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neurobrix/Sana_1600M_1024px_MultiLing_diffusers-nbx
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_1600M_1024px_MultiLing_diffusers
