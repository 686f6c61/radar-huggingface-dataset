# Salem85/sdxl-living-room-lora

## Resumen

SDXL Living Room LoRA es un adaptador LoRA para Stable Diffusion XL (SDXL) entrenado específicamente para generar imágenes fotorrealistas de salones de estilo editorial y arquitectónico. Lo desarrolla Salem85 como parte del proyecto AI Living Room Generator, y su función es sesgar la generación de SDXL hacia interiores de salón modernos con mobiliario cuidado, paletas cálidas y materiales realistas, evitando que el modelo base derive hacia composiciones genéricas.

El adaptador emplea un rango LoRA de 16 y se entrena a resolución 1024 × 1024 sobre el modelo base stabilityai/stable-diffusion-xl-base-1.0, con 1000 pasos y una tasa de aprendizaje de 1e-4. Se distribuye como pesos `.safetensors` compatibles con la librería diffusers y se activa mediante la frase disparadora "lvngrm living room".

Su relevancia es acotada pero práctica: es un ejemplo de adaptación de bajo coste (repo de 0,1 GB) para un dominio vertical concreto, útil para prototipar aplicaciones de visualización de interiores sin reentrenar un modelo completo. No es un modelo de lenguaje ni un modelo fundacional, sino un complemento de generación de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (U-Net + VAE + text encoders) |
| Parámetros totales | no disponible (adaptador LoRA, rango 16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; condicionamiento por prompt de texto) |
| Tipos de cuantización | no disponible (pesos fp16 según el ejemplo de uso) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SDXL, un modelo de difusión latente con arquitectura U-Net y dos text encoders, que genera imágenes a 1024 × 1024 píxeles a partir de prompts de texto. El LoRA introduce matrices de bajo rango (rango 16) en las capas de atención, de modo que solo se entrenan esos parámetros adicionales mientras el modelo base permanece congelado.

El pipeline de entrenamiento documentado parte de datasets de interior design de Kaggle, a los que se aplica limpieza, deduplicación, filtrado de calidad de imagen y upscaling con Real-ESRGAN x4 hasta 1024 píxeles. Las imágenes se captionan con BLIP y los captions se enriquecen con Qwen, incorporando la frase disparadora en la preparación del dataset. El entrenamiento se realizó con Diffusers SDXL LoRA a 1000 pasos y learning rate 1e-4. El autor advierte que estos valores corresponden a los defaults del proyecto y que podrían diferir del run final si se usaron overrides por variables de entorno.

## Capacidades

- Generación de imágenes fotorrealistas de salones de estar (text-to-image).
- Estilización hacia estética editorial y de fotografía de arquitectura de interiores.
- Control de la influencia del estilo mediante el parámetro `scale` en `cross_attention_kwargs`.
- Soporte de estilos concretos vía prompt: escandinavo, lujo contemporáneo, Japandi y moderno.
- Activación mediante frase disparadora "lvngrm living room".
- Compatible con el ecosistema diffusers y con el modelo base SDXL 1.0.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Visualización de interiores para estudios de diseño: generar variantes de un salón con distintos estilos (escandinavo, Japandi, lujo) a partir de un prompt descriptivo, usando la frase disparadora para forzar la estética de interior.
- Prototipado de aplicaciones de decoración: integrar el LoRA en una app que reciba preferencias del usuario y devuelva imágenes de concepto, aprovechando que el adaptador pesa solo 0,1 GB y se carga sobre SDXL estándar.
- Inspiración de mobiliario y materiales: generar composiciones con paletas cálidas y materiales realistas para presentar opciones a clientes antes de la compra.
- Visualización arquitectónica preliminar: producir imágenes de salones con ventanales, iluminación natural y distribución equilibrada como apoyo a presentaciones de proyecto.
- Generación de contenido para marketing inmobiliario: crear imágenes de salones atractivos para fichas de propiedades o campañas, ajustando el `scale` del LoRA para modular el estilo.
- Experimentación e investigación en adaptación de difusión: servir como caso de estudio de un pipeline completo (limpieza, upscaling con Real-ESRGAN, captioning con BLIP y Qwen, entrenamiento LoRA) reproducible en hardware de consumo.
- Pruebas de concepto en generación de imagen condicionada por estilo: evaluar cómo un LoRA de rango 16 y 1000 pasos modifica el comportamiento de SDXL antes de invertir en un fine-tuning mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 0,1 GB; el coste real de VRAM lo determina el modelo base SDXL 1.0.
- Inferencia con SDXL en fp16: se recomienda al menos 8-10 GB de VRAM para 1024 × 1024; 12 GB o más para mayor holgura con batch y pasos altos.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para throughput alto; RTX 3060/4060 Ti de 12-16 GB para uso individual.
- Cabe en GPU de consumo con 8 GB o más aplicando optimizaciones de memoria de diffusers (attention slicing, VAE tiling) o cuantización del modelo base.
- Despliegue: diffusers con `StableDiffusionXLPipeline` y `load_lora_weights`; también puede exportarse a otros runners compatibles con SDXL LoRA, aunque la model card solo documenta diffusers.
- Latencia y throughput: no disponibles; dependen de la GPU, del número de pasos (el ejemplo usa 30) y del guidance scale (7,5).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Salem85/sdxl-living-room-lora | LoRA de dominio (interiores) | SDXL 1.0 | 1024 × 1024 | MIT | Hugging Face, 71 descargas |
| SDXL 1.0 base | Modelo fundacional text-to-image | — | 1024 × 1024 | CreativeML Open RAIL++-M | Hugging Face, ampliamente usado |
| LoRA de interiores genéricos (otros autores) | LoRA de dominio | SDXL u otros | 1024 × 1024 | variable | no disponible con detalle |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con prompts en inglés; el rendimiento con prompts en castellano no está documentado y probablemente sea inferior.
- Es un adaptador de dominio estrecho: fuera de salones de estar, su efecto puede degradar la coherencia de la imagen o imponer una estética no deseada.
- Riesgo de sobreajuste al estilo del dataset (paletas cálidas, composiciones editoriales), limitando la diversidad visual.
- No hay benchmarks publicados que cuantifiquen calidad, fidelidad al prompt ni tasas de fallo.
- Los valores de entrenamiento documentados podrían no coincidir con el run final, según advierte el propio autor.
- La licencia MIT del adaptador no exime de cumplir las condiciones del modelo base SDXL 1.0 (CreativeML Open RAIL++-M), que incluyen restricciones de uso.
- Proyecto con muy poca tracción (71 descargas, 1 like) y sin validación comunitaria; conviene evaluarlo antes de usarlo en producción.
- No apto para tareas de lenguaje, razonamiento, código ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Salem85/sdxl-living-room-lora
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Repositorio del proyecto: https://github.com/SalemBenafia/coding_ai_image_living-room_Gen
