# RhizomeResearch/convnext-femto-ols

## Resumen

convnext-femto-ols es una conversión de los pesos de ConvNeXt en su variante femto, publicada por RhizomeResearch para su biblioteca Meristax, un framework de modelos multimodales construido sobre JAX y Equinox. El modelo original procede de timm (PyTorch Image Models) y corresponde al checkpoint `convnext_femto_ols.d1_in1k`, entrenado sobre ImageNet-1k. ConvNeXt es una red puramente convolucional que moderniza el diseño de las CNN clásicas incorporando decisiones propias de los Vision Transformers, como convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU.

La relevancia de esta ficha no reside en el modelo en sí, que es un clasificador de imágenes muy pequeño (5.226.520 parámetros, unos 20,9 MB), sino en su formato: es una de las pocas distribuciones de pesos de visión en safetensors con layout de parámetros nativo para JAX/Equinox, lo que permite cargarlos directamente en pipelines de JAX sin pasar por PyTorch. La conversión se ha validado numéricamente contra la implementación original con un error absoluto máximo de 9,89e-06.

No se trata de un modelo generativo ni de un modelo de lenguaje: no tiene contexto, no procesa texto y no soporta tool calling. Es un clasificador de imágenes de ImageNet-1k de 1000 clases, pensado para experimentación en JAX y para servir como componente de visión en arquitecturas multimodales dentro de Meristax.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño modernizado tipo ViT) |
| Parámetros totales | 5.226.520 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica) |
| Tipos de cuantización | no disponible (pesos en safetensors; soporte de cuantización no documentado) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox); el original upstream es PyTorch |

## Arquitectura y entrenamiento

ConvNeXt se describe en el paper "A ConvNet for the 2020s" (Liu et al., CVPR 2022) como una CNN que adopta progresivamente elementos de los Transformers: parches con stride no solapado, convoluciones depthwise con kernels de 7x7, relación de expansión invertida de 4, LayerNorm en lugar de BatchNorm, activación GELU y menos capas de normalización y activación. La variante femto es la más pequeña de la familia, con un número muy reducido de canales por bloque.

El checkpoint `convnext_femto_ols.d1_in1k` procede de timm y fue entrenado sobre ImageNet-1k (1000 clases) con la receta de entrenamiento de timm para modelos pequeños. El sufijo `ols` hace referencia a la variante de inicialización o configuración concreta del bloque dentro de la familia femto de timm. No se dispone de información detallada sobre el número de tokens, composición del dataset más allá de ImageNet-1k, ni sobre uso de RLHF/DPO (no aplica a un clasificador supervisado).

La innovación técnica de esta publicación es la conversión: los pesos se transformaron desde un archivo Equimo 2.1.0 al layout de parámetros de Meristax (JAX/Equinox) y se almacenaron en safetensors, con verificación SHA-256 de cada archivo descargado y comparación numérica contra la implementación upstream (error máximo absoluto 9,89e-06, error medio 1,96e-06).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias de la red convolucional).
- Inferencia en JAX/Equinox con `jax.vmap` para procesar lotes de ejemplos.
- Carga con precisión y dispositivo configurables mediante los argumentos `dtype=` y `device=`.
- Verificación de integridad de pesos por SHA-256 en la carga.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesa texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en pipelines JAX: integrar el modelo como cabecera de clasificación en un flujo de preprocesado e inferencia escrito íntegramente en JAX, evitando la dependencia de PyTorch en producción.
- Componente de visión en modelos multimodales de Meristax: usar el extractor convolucional como encoder visual dentro de arquitecturas que combinen visión y otras modalidades en el mismo framework.
- Prototipado rápido en investigación: al ocupar 20,9 MB y tener 5,2 M de parámetros, permite iterar sobre experimentos de visión en una sola GPU consumer o incluso en CPU.
- Extracción de embeddings para búsqueda o clustering de imágenes: las activaciones intermedias sirven como representación compacta para tareas de recuperación visual.
- Baseline de comparación: servir como referencia de bajo coste frente a modelos de visión más grandes en estudios de ablación o eficiencia.
- Validación de conversiones de pesos: el modelo es un caso de prueba para verificar pipelines de conversión PyTorch a JAX/Equinox, dado que se publica el error numérico de la conversión.
- Educación y demos: clasificador ligero para tutoriales de JAX y Equinox donde el coste computacional debe ser mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (20,9 MB de pesos más activaciones de un modelo femto); en la práctica cabe en cualquier GPU.
- GPU recomendadas: cualquier GPU con soporte JAX/CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha aceleradores de gama alta por su tamaño.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas; también es viable en CPU.
- Opciones de despliegue: JAX con Equinox a través de Meristax; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-femto-ols (esta ficha) | 5.226.520 | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (RhizomeResearch) |
| timm/convnext_femto_ols.d1_in1k | no disponible en la información | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (timm), formato PyTorch |
| ConvNeXt atto (timm) | no disponible en la información | no aplica | Clasificación ImageNet-1k/12k | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt nano (timm) | no disponible en la información | no aplica | Clasificación ImageNet-1k/12k | Apache 2.0 | Hugging Face (timm) |

La comparación relevante es contra el checkpoint upstream de timm, del que este modelo es una conversión directa con pesos equivalentes (error máximo 9,89e-06). La diferencia práctica es el formato: safetensors con layout JAX/Equinox frente a PyTorch. Las variantes atto y nano de ConvNeXt en timm son alternativas del mismo autor original con distinto tamaño; no se dispone de sus recuentos de parámetros en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de ImageNet-1k: no genera texto, no razona y no responde a instrucciones.
- Hereda los sesgos del dataset ImageNet-1k, incluidas desequilibrios de clase y sesgos culturales y geográficos en las categorías.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- No soporta otros idiomas ni modalidades; su ámbito es exclusivamente visual.
- La licencia Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; debe consultarse la versión vigente enlazada en el repositorio.
- Es una conversión independiente, no una release oficial de los autores originales; no implica respaldo por su parte.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- El soporte de cuantización no está documentado; no se debe asumir compatibilidad con formatos GGUF u otros fuera de safetensors.
- La librería Meristax es específica del ecosistema JAX/Equinox; no es portable directamente a PyTorch sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-femto-ols
- Modelo upstream en timm: https://huggingface.co/timm/convnext_femto_ols.d1_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt original: https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia upstream: https://huggingface.co/timm/convnext_atto.d2_in1k
