# RhizomeResearch/convnext-nano-r384-ad-in12k

## Resumen

convnext-nano-r384-ad-in12k es una conversión a JAX/Equinox de los pesos ConvNeXt publicados por timm, empaquetada para Meristax, una biblioteca de modelos multimodales desarrollada por RhizomeResearch. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un clasificador de imágenes puro: una red convolucional ConvNeXt en su variante nano, con resolución de entrada de 384x384 píxeles, cabezal ajustado sobre ImageNet-12k y pesos afinados para ImageNet-1k (sufijo `ad_in12k`).

El modelo resuelve el problema de clasificación de imágenes a nivel de ImageNet y sirve como extractor de características visuales dentro de pipelines multimodales. Su relevancia actual es de infraestructura: permite ejecutar un backbone ConvNeXt en ecosistemas JAX sin pasar por PyTorch, con verificación de integridad de pesos mediante SHA-256 y una comprobación de equivalencia numérica frente a la implementación original (error absoluto máximo de 6,96e-05).

Con 22,5 millones de parámetros y un checkpoint de 90,1 MB, es un modelo ligero pensado para inferencia en CPU o aceleradores modestos. La arquitectura ConvNeXt moderniza la convolución clásica con decisiones de diseño propias de Vision Transformer (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU), lo que la hace competitiva frente a ViT en clasificación de imágenes con un coste computacional menor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, variante nano) |
| Parámetros totales | 22.529.821 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (heredada del upstream ConvNeXt/timm) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Modalidad | visión |
| Tamaño del checkpoint | 90,1 MB |
| Resolución de entrada | 384x384 |
| Modelo base | timm/convnext_nano.r384_ad_in12k |
| Librería | meristax (JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional pura que adopta decisiones de diseño de Vision Transformer: convoluciones depthwise con kernels grandes (7x7), estructura de cuello de botella invertido, normalización LayerNorm en lugar de BatchNorm y activación GELU. La variante nano reduce el número de bloques y canales respecto a las variantes base y large, lo que explica sus 22,5 millones de parámetros. El sufijo `r384` indica resolución de entrenamiento e inferencia de 384x384 píxeles; `ad_in12k` señala que los pesos proceden de un preentrenamiento sobre ImageNet-12k seguido de un ajuste fino sobre ImageNet-1k.

Los detalles de entrenamiento (número de épocas, composición exacta del dataset, uso de técnicas de aumento de datos o destilación) no están documentados en la información disponible de esta conversión; corresponden al modelo original de timm y al paper "A ConvNet for the 2020s" (Liu et al., CVPR 2022). La conversión a Meristax se realizó desde un archivo Equimo 2.1.0 y se validó comparando las salidas con la implementación upstream: error absoluto máximo de 6,96e-05 y error absoluto medio de 1,46e-05. No se aplicó RLHF ni ajuste por preferencias, al no ser un modelo generativo.

## Capacidades

- Clasificación de imágenes a nivel de ImageNet-1k (1000 clases) y, por herencia del preentrenamiento, representaciones útiles para ImageNet-12k.
- Extracción de características visuales para tareas downstream (detección, segmentación, recuperación de imágenes) mediante el uso del backbone sin cabezal.
- Inferencia en JAX/Equinox: el modelo acepta un ejemplo no batcheado y requiere `jax.vmap` para procesar lotes.
- Carga con verificación de integridad: cada archivo descargado se comprueba contra su digest SHA-256.
- Carga directa en otra precisión o en acelerador mediante los argumentos `dtype=` y `device=`.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades de agente, modo thinking, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en producción con JAX: el modelo puede desplegarse como clasificador de 1000 clases en un servicio que ya use el ecosistema JAX/Equinox, evitando la dependencia de PyTorch y aprovechando la verificación SHA-256 de pesos en cada arranque.
- Extracción de características para búsqueda visual: usar el backbone ConvNeXt nano como extractor de embeddings de imagen y alimentar un índice vectorial para recuperación de imágenes por similitud, con un coste de 22,5 millones de parámetros por imagen.
- Preprocesamiento en pipelines multimodales: dentro de Meristax, el clasificador puede actuar como codificador visual previo a un modelo de lenguaje multimodal, etiquetando o filtrando imágenes antes de pasarlas a etapas más costosas.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías predefinidas para triaje automático, aprovechando la resolución 384x384 para captar detalle en objetos pequeños.
- Clasificación en dispositivos con recursos limitados: con 90,1 MB de checkpoint y 22,5 millones de parámetros, cabe en CPU y en GPUs de gama baja para inferencia por lotes pequeños.
- Investigación en visión con JAX: servir como baseline reproducible para experimentos de fine-tuning o comparación de arquitecturas convolucionales frente a transformers en el ecosistema JAX.
- Etiquetado automático de datasets: generar etiquetas ImageNet-1k sobre grandes colecciones de imágenes para preentrenar o curar datasets de otras tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la validación de la conversión (error absoluto máximo de 6,96e-05 y error absoluto medio de 1,46e-05 frente a la implementación upstream), no métricas de precisión como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un ejemplo individual (22,5 millones de parámetros, unos 90 MB de pesos); en fp16/bf16, aproximadamente 45 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican para procesar lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia individual.
- Opciones de despliegue: Meristax sobre JAX/Equinox (soporte nativo); al ser pesos convertidos, no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos. Para servir en PyTorch habría que volver al checkpoint original de timm.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-nano-r384-ad-in12k (este) | 22,5 M | 384x384 | imagen | Apache 2.0 | Hugging Face (Meristax) |
| timm/convnext_nano.r384_ad_in12k | no disponible en la información | 384x384 | imagen | Apache 2.0 | Hugging Face (timm, PyTorch) |
| ConvNeXt atto / femto (timm) | no disponible en la información | variable | imagen | Apache 2.0 | Hugging Face (timm) |
| ViT nano / variantes pequeñas | no disponible en la información | variable | imagen | variable | Hugging Face |

La comparación cuantitativa con alternativas (precisión top-1, latencia) no está disponible en la información proporcionada. La diferencia principal frente al checkpoint de timm es el formato: este repositorio ofrece pesos en layout JAX/Equinox para Meristax, mientras que timm publica pesos PyTorch.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso conversacional es inválido.
- Sesgos conocidos: hereda los sesgos de los datos de ImageNet-12k e ImageNet-1k, con posibles desequilibrios por clase, geografía y demografía; no se documenta un análisis de sesgo específico.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede asignar etiquetas con alta confianza a imágenes fuera de distribución; conviene calibrar umbrales en producción.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; la model card advierte de consultar la versión vigente antes de usar. Es una conversión independiente, no un release oficial de los autores originales, y no implica su respaldo.
- Caveat de producción: la API de Meristax espera ejemplos no batcheados; es necesario usar `jax.vmap` para lotes, lo que puede afectar al diseño del servicio.
- Compatibilidad limitada: al estar en formato JAX/Equinox, no es directamente cargable con herramientas PyTorch habituales; para ecosistemas PyTorch conviene usar el checkpoint original de timm.
- Sin datos de benchmarks: no hay métricas publicadas de precisión en esta conversión, por lo que la evaluación en el caso de uso concreto corre a cargo del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-nano-r384-ad-in12k
- Modelo base en timm: https://huggingface.co/timm/convnext_nano.r384_ad_in12k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia upstream: https://huggingface.co/timm/convnext_atto.d2_in1k
