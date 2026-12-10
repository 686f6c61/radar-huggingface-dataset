# RhizomeResearch/convnext-large-fb-in22k-ft-in1k-384

## Resumen

`convnext-large-fb-in22k-ft-in1k-384` es una conversión a JAX/Equinox de los pesos ConvNeXt-Large publicados originalmente por Meta en timm. El modelo es una red neuronal puramente convolucional para clasificación de imágenes, modernizada con decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU). Resuelve la tarea de clasificación de imágenes en ImageNet-1k con resolución de entrada de 384x384 píxeles.

Lo relevante de esta ficha no es el modelo en sí, sino el ecosistema: RhizomeResearch publica estos pesos convertidos al formato de parámetros de Meristax, una librería de modelos multimodales en JAX/Equinox. Esto permite usar ConvNeXt en stacks de JAX sin depender de PyTorch, con verificación de integridad por SHA-256 y una tolerancia numérica declarada frente a la implementación original (error absoluto máximo de 3,81e-06).

El checkpoint tiene 197.767.336 parámetros (aproximadamente 197,8 millones) y ocupa 0,8 GB en el repositorio. Es un modelo de visión, no un modelo de lenguaje: no genera texto ni mantiene conversaciones, sino que produce logits sobre las 1.000 clases de ImageNet-1k. La licencia es Apache 2.0, heredada del modelo original de ConvNeXt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño modernizado estilo ViT) |
| Parametros totales | 197.767.336 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red convolucional que adopta decisiones de diseño de los Vision Transformers: convoluciones depthwise con kernel de 7x7, proporción de expansión invertida de 4, LayerNorm en lugar de BatchNorm, activación GELU y menos capas de normalización y activación que un ResNet clásico. La variante Large tiene cuatro etapas con bloques repetidos y un stem de convolución 4x4 con stride 4. La resolución de entrada es 384x384, lo que la distingue de la variante a 224.

El entrenamiento original procede de Meta: preentrenamiento en ImageNet-22k y ajuste fino posterior en ImageNet-1k, según indica el sufijo `fb_in22k_ft_in1k_384`. Los pesos de este repositorio no se han reentrenado: son una conversión del checkpoint de timm (revisión `1c3c222eca50028b09e888e12746ac10f2403a36`) al layout de parámetros de Meristax, partiendo de un archivo de Equimo 2.1.0. La validación numérica declara un error absoluto máximo de 3,81e-06 y un error absoluto medio de 6,79e-07 frente a la implementación upstream. No se documentan detalles adicionales sobre composición del dataset, número de tokens de entrenamiento ni uso de RLHF/DPO, que no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales de alta dimensionalidad (útil como backbone para tareas downstream).
- Inferencia en JAX/Equinox mediante la librería Meristax, con carga verificada por SHA-256.
- Ejecución en lote mediante `jax.vmap` (el modelo toma un ejemplo no batcheado).
- Carga directa en otra precisión o en acelerador mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni generación de texto.
- No tiene capacidades multilingües, de audio ni de visión-lenguaje.

## Casos de uso

- Clasificación de imágenes en producción con stack JAX: el modelo se integra en pipelines de inferencia escritos en JAX/Equinox sin necesidad de PyTorch, clasificando imágenes en 384x384 contra las 1.000 clases de ImageNet.
- Backbone para transfer learning: al ser un ConvNeXt-Large preentrenado en ImageNet-22k y ajustado en ImageNet-1k, sirve como extractor de características congelado para tareas de visión específicas de dominio.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías conocidas como parte de un filtro previo en plataformas de contenido.
- Etiquetado automático de datasets: generación de etiquetas ImageNet sobre grandes colecciones de imágenes para curación y auditoría de datos.
- Validación de pipelines de conversión: el checkpoint incluye tolerancias numéricas declaradas frente a PyTorch, por lo que es útil como referencia para verificar conversiones JAX/Equinox en entornos de investigación.
- Investigación en eficiencia de arquitecturas convolucionales: al ser una red puramente convolucional que compite con Transformers, permite estudiar latencia y throughput en aceleradores sin la sobrecarga de atención.
- Prototipado de sistemas multimodales en Meristax: como componente de visión dentro de la librería, puede combinarse con otros módulos del ecosistema en prototipos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad numérica de la conversión (error absoluto máximo 3,81e-06, error absoluto medio 6,79e-07 frente a la implementación upstream), no métricas de precisión como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: con 197,8 millones de parámetros en fp32, aproximadamente 0,8 GB de pesos más activaciones; en fp16/bf16, alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 para mayor throughput en lote.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) con margen amplio.
- Opciones de despliegue: la librería Meristax (JAX/Equinox); al ser un checkpoint convertido, no se distribuye en GGUF ni en formatos de llama.cpp u Ollama. Para despliegue en PyTorch puede usarse el modelo upstream de timm.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| convnext-large-fb-in22k-ft-in1k-384 (este) | 197,8 M | 384x384 | Apache 2.0 | JAX/Equinox (Meristax) |
| timm/convnext_large.fb_in22k_ft_in1k_384 (upstream) | 197,8 M | 384x384 | Apache 2.0 | PyTorch (timm) |
| ConvNeXt-Base (referencia de la familia) | no disponible en la informacion | 224x224 o 384x384 | Apache 2.0 | timm, Meristax |
| ViT-Large/16 (alternativa transformer) | no disponible en la informacion | 224x224 o 384x384 | no disponible | timm y otros |

No se dispone de datos de rendimiento comparado (top-1, top-5) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no genera texto, no razona y no mantiene conversaciones; cualquier uso como modelo generativo es inadecuado.
- Las clases se limitan a las 1.000 de ImageNet-1k; no reconoce categorías fuera de ese vocabulario.
- Sesgos conocidos: hereda los sesgos del dataset ImageNet-22k/1k en cuanto a representación de clases, geografía y demografía visual; la model card no documenta un análisis específico de sesgos.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; la model card recomienda consultar la versión vigente antes de su uso.
- Es una conversión independiente, no un release oficial de los autores originales; no implica respaldo por parte de Meta ni de timm.
- La librería Meristax es poco común; la integración en producción requiere validar el soporte de JAX/Equinox en el stack existente.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-large-fb-in22k-ft-in1k-384
- Modelo upstream en timm: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k_384
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio oficial de ConvNeXt: https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- Repositorio PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo de Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
