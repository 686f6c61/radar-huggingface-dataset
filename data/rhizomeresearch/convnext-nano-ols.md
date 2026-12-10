# RhizomeResearch/convnext-nano-ols

## Resumen

`convnext-nano-ols` es una conversión a JAX/Equinox de los pesos de ConvNeXt en su variante nano, publicada por RhizomeResearch para su biblioteca Meristax, una colección de modelos multimodales en JAX. El modelo original es `timm/convnext_nano_ols.d1h_in1k`, un clasificador de imágenes entrenado por Ross Wightman dentro del proyecto PyTorch Image Models (timm) y derivado del trabajo ConvNeXt de Meta AI Research (Liu et al., CVPR 2022). La arquitectura ConvNeXt es una red puramente convolucional que incorpora decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU) para competir con Transformers en clasificación de imágenes.

El modelo resuelve la tarea de clasificación de imágenes sobre ImageNet-1k (1000 clases) y su interés actual es doble: por un lado, ofrece una implementación de referencia en JAX/Equinox para quienes trabajan fuera del ecosistema PyTorch; por otro, su tamaño reducido (15,6 millones de parámetros, ~62,6 MB en safetensors) lo hace adecuado para experimentación en aceleradores y para servir como extractor de características ligero.

La relevancia de esta ficha es acotada: se trata de una conversión independiente, no de un modelo nuevo, con cero descargas y cero likes en el momento de la consulta. No debe confundirse con un modelo generativo ni con un modelo de lenguaje: es un clasificador de imágenes de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño modernizado tipo ViT) |
| Parametros totales | 15.649.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de clase en inglés) |
| Licencia | Apache 2.0 (heredada de ConvNeXt/timm) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional que adopta decisiones de diseño de los Vision Transformers: convoluciones depthwise de kernel 7x7, relación de expansión invertida de 4, activación GELU, normalización LayerNorm en lugar de BatchNorm y una etapa de downsample con capa de normalización intermedia. La variante `nano` es la más pequeña de la familia con cabezal ImageNet-1k, con aproximadamente 15,6 millones de parámetros. El sufijo `ols` en el nombre del checkpoint de timm corresponde a la variante de entrenamiento original de ConvNeXt con "layer scale" (OLS, layer scale original), manteniendo la inicialización de escala por capa.

Los detalles de entrenamiento del checkpoint upstream no están documentados en la información proporcionada. La model card indica que el modelo proviene de timm y que los pesos se convirtieron desde el archivo de Equimo 2.1.0 de `poiretclement/equimo` (revisión `8add307d...`) al layout de parámetros JAX/Equinox de Meristax, almacenándose en safetensors. La validación de la conversión reporta un error absoluto máximo de 2,59e-05 y un error absoluto medio de 4,21e-06 frente a la implementación upstream, lo que indica una conversión numéricamente fiel.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales (el backbone ConvNeXt puede usarse como encoder para tareas downstream).
- Ejecución en JAX/Equinox con `jax.vmap` para procesar lotes (el modelo acepta un ejemplo no batcheado por llamada).
- Carga de pesos con verificación de digest SHA-256 de cada archivo descargado.
- Carga directa en otra precisión o en acelerador mediante los parámetros `dtype=` y `device=`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- Sin capacidades de visión-lenguaje, audio ni thinking mode.

## Casos de uso

- Clasificación de imágenes en pipelines de investigación en JAX: el modelo se integra en flujos de trabajo con Equinox y `jax.vmap`, útil para equipos que ya trabajan en el ecosistema JAX y necesitan un clasificador de referencia con pesos verificados.
- Extracción de características para transfer learning: el backbone ConvNeXt nano sirve como encoder congelado para tareas de clasificación con datasets pequeños, dado su bajo coste computacional (15,6 M de parámetros).
- Prototipado rápido en aceleradores: la carga directa con `device=` permite desplegar el modelo en TPU o GPU sin pasar por PyTorch, simplificando la infraestructura.
- Validación de conversiones entre frameworks: el error de conversión documentado (2,59e-05 máximo) lo convierte en un buen caso de prueba para verificar pipelines de conversión PyTorch a JAX.
- Docencia y experimentación: su tamaño reducido (~62,6 MB) permite incluirlo en entornos con recursos limitados para demostrar arquitecturas convolucionales modernas.
- Baseline en benchmarks de visión: útil como referencia ligera en comparativas de clasificación de imágenes dentro de ImageNet-1k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (62,6 MB de pesos) más el espacio de activaciones, que depende del tamaño del lote y de la resolución de entrada.
- GPU recomendadas: cualquier GPU con soporte JAX (A100, H100, RTX 4090, RTX 3090, T4). El modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: Meristax (JAX/Equinox), con `jax.vmap` para lotes. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-nano-ols (esta ficha) | 15,6 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (JAX/Equinox) |
| timm/convnext_nano_ols.d1h_in1k | ~15,6 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch) |
| ConvNeXt atto (timm) | ~3,7 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch) |
| ViT-B/16 | ~86 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch) |

La comparativa se limita a variantes de la misma familia y a un Transformer de referencia; los datos de rendimiento de cada alternativa no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión independiente, no una release oficial de los autores de ConvNeXt ni de timm; no implica respaldo por su parte.
- No es un modelo generativo ni de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso.
- El modelo clasifica únicamente en las 1000 clases de ImageNet-1k; fuera de ese dominio su utilidad es la de un extractor de características.
- Riesgo de sesgos heredados del dataset ImageNet-1k (sesgos de representación, etiquetas controvertidas en algunas clases).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia Apache 2.0 puede cambiar upstream; la model card recomienda verificar la versión vigente antes de su uso.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia de uso en producción.
- No se documentan cuantizaciones ni latencias medidas; para producción conviene validar el rendimiento en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-nano-ols
- Modelo upstream en timm: https://huggingface.co/timm/convnext_nano_ols.d1h_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia (timm/convnext_atto): https://huggingface.co/timm/convnext_atto.d2_in1k
