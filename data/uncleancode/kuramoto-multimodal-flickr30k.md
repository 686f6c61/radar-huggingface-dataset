# UncleanCode/kuramoto-multimodal-flickr30k

## Resumen

`UncleanCode/kuramoto-multimodal-flickr30k` es un modelo multimodal experimental desarrollado por UncleanCode que aborda la alineacion imagen-texto mediante una arquitectura basada en osciladores de Kuramoto vectoriales acoplados, al estilo de AKOrN, en lugar de los mecanismos de atencion convencionales. Combina dos codificadores preentrenados (ViT-Base/16 a 224 px para imagen y `sentence-transformers/all-MiniLM-L6-v2` para texto) con un modulo dinamico de 16 osciladores de dimension 8 que aplica un acoplamiento cruzado condicionado por coherencia.

Su relevancia es principalmente investigadora: explora el uso de sistemas dinamicos y sincronizacion oscilatoria como alternativa a las capas de atencion para tareas de recuperacion imagen-texto, evaluado sobre Flickr30k. El modelo tiene un tamano total de 727,824 parametros en los pesos publicados en el Hub, por lo que debe interpretarse como un prototipo ligero de investigacion mas que como un modelo de produccion. La licencia es MIT y se distribuye en formato safetensors para PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `KuramotoMultimodalModel`: osciladores de Kuramoto vectoriales acoplados (estilo AKOrN) con acoplamiento cruzado condicionado por coherencia |
| Parametros totales | 727,824 (pesos publicados en el Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |
| Codificador de imagen | `vit_base_patch16_224` (dim_a = 768) |
| Codificador de texto | `sentence-transformers/all-MiniLM-L6-v2` (dim_b = 384) |
| Osciladores | 16 osciladores, dimension 8 (`osc_dim`), `hidden_dim` = 512 |
| Acoplamiento cruzado | Si (`gated_cross: true`) |
| Dataset de evaluacion | `lmms-lab/flickr30k` |
| Tamano del repositorio | 0.0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

La arquitectura se documenta como `KuramotoMultimodalModel`. El componente diferencial es un bloque de 16 osciladores de Kuramoto vectoriales que evolucionan sobre la variedad $(\mathbb{S}^{N-1})^C$, con un acoplamiento cruzado entre modalidades condicionado por la coherencia de las fases. Esta aproximacion sustituye el calculo de atencion por un proceso de sincronizacion dinamica, inspirado en los trabajos de AKOrN (Artificial Kuramoto Oscillatory Neurons).

En cuanto a los codificadores, el modelo emplea un backbone visual ViT-Base con parches de 16x16 a 224 px (dimensión de embedding 768) y un backbone textual `sentence-transformers/all-MiniLM-L6-v2` (384 dimensiones). Ambos se combinan mediante una capa oculta de 512 dimensiones y un mecanismo de puerta que regula el acoplamiento cruzado. El entrenamiento se describe como autosupervisado (self-supervised multimodal alignment) sobre el conjunto `lmms-lab/flickr30k`. No se proporcionan en la informacion disponible datos sobre numero de tokens vistos, composicion detallada del dataset, uso de RLHF/DPO, regimen de entrenamiento, hiperparametros, ni innovaciones como decodificacion especulativa o atencion lineal adicionales.

## Capacidades

- Extraccion de embeddings multimodales alineados entre imagen y texto.
- Recuperacion imagen-texto y texto-imagen mediante similitud de embeddings.
- Modelado de dinamica oscilatoria con 16 osciladores y acoplamiento cruzado condicionado por coherencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales: no disponible mas alla de la propia dinamica de osciladores de Kuramoto.
- Generacion de texto: no disponible; el modelo se orienta a retrieval, no a generacion libre.
- Capacidades de vision: representaciones de imagen via ViT-Base/16, sin tareas de generacion o segmentacion documentadas.

## Casos de uso

- Recuperacion de imagenes a partir de descripciones textuales en un corpus tipo Flickr30k: el modelo proyecta imagenes (ViT-Base) y textos (MiniLM-L6) a un espacio comun y permite ordenar candidatos por similitud; se ajusta a tareas de busqueda visual con vocabulario cerrado y frases cortas.
- Clasificacion zero-shot de imagenes mediante prompts textuales: aprovechando el alineamiento imagen-texto, se pueden construir clasificadores sin reentrenamiento comparando el embedding de la imagen con embeddings de etiquetas.
- Filtrado y deduplicacion de bases de datos de imagenes etiquetadas: comparar cada imagen con su descripcion almacenada para detectar pares incoherentes o mal etiquetados.
- Prototipado de investigacion en sistemas dinamicos aplicados a machine learning: permite reproducir y extender el paradigma AKOrN con coste computacional bajo, util para comparar osciladores frente a atencion.
- Construccion de indices de busqueda multimodal en aplicaciones de archivo fotografico o catalogos pequeños (miles a decenas de miles de imagenes), donde el modelo actua como encoder para un indice vectorial.
- Base para tareas de grounding imagen-texto ligeras: el acoplamiento cruzado condicionado por coherencia puede analizarse para estudiar alineacion a nivel de fase entre regiones de imagen y fragmentos de texto.
- Experimentos docentes o de formacion sobre redes oscilatorias de Kuramoto: el modelo es lo bastante pequeño (727,824 parametros) para ejecutarse en CPU y analizar su dinamica internamente.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre Flickr30k:

| Metrica | Resultado |
|---|---:|
| Image a Text R@1 | 41.20% |
| Text a Image R@1 | 41.20% |
| Mean R@5 | 73.80% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, ni tablas comparativas frente a modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el numero de parametros publicados (727,824) los pesos residen practicamente en cualquier dispositivo, aunque los backbones ViT-Base/16 y MiniLM-L6 importan peso adicional que no se cuantifica en la ficha del modelo.
- GPU recomendadas: no se especifican; por tamano cabe en GPUs consumer (RTX 3060, RTX 4070, RTX 4090) y previsiblemente en CPU.
- Cabe en GPU consumer: si, segun los parametros publicados, aunque la memoria efectiva dependera de los backbones cargados.
- Opciones de despliegue: el modelo se distribuye para PyTorch (`library_name: pytorch`) y la carga se ilustra mediante `huggingface_hub.snapshot_download` y la utilidad `kuramoto_multimodal.hf_utils.load_kmc_weights`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible en la informacion proporcionada: no se han facilitado modelos comparables de la misma categoria ni datos cuantitativos para contrastar. Como referencia conceptual, el modelo se situa en la linea de trabajos de redes oscilatorias tipo AKOrN y de encoders multimodales ligeros sobre Flickr30k, pero sin cifras publicadas que permitan una comparacion directa.

## Limitaciones y advertencias

- Modelo de investigacion con un numero de parametros muy reducido (727,824), lo que limita su capacidad de representacion frente a encoders multimodales de mayor escala.
- Sin documentacion sobre sesgos conocidos; al entrenarse sobre Flickr30k es previsible que herede sesgos de ese conjunto (distribucion de vocabulario, dominios fotograficos).
- Riesgo de alucinacion en tareas generativas: el modelo no esta planteado para generacion libre, y no se documenta su comportamiento fuera de retrieval.
- Idiomas soportados no disponibles: la cobertura multilingue no esta garantizada; el backbone textual MiniLM-L6 se asocia normalmente a ingles, por lo que el uso en castellano no esta respaldado por datos publicados.
- Longitud de contexto no disponible: no se especifica maxima de tokens para el backbone textual.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero la licencia de los backbones subyacentes (ViT-Base y MiniLM-L6) debe verificarse por separado.
- Inconsistencia en la model card: el ejemplo de codigo usa el repo `JustPhemi/kuramoto-multimodal-flickr30k` mientras que el identificador publicado es `UncleanCode/kuramoto-multimodal-flickr30k`; conviene confirmar el ID antes de integrar.
- Tamano del repositorio reportado como 0.0 GB y ausencia de pipeline declarado, lo que sugiere que los pesos pueden no estar completos en el Hub; conviene inspeccionar la carpeta de archivos antes de desplegar.
- Cero descargas y cero likes en el momento de la ficha: no existe validacion comunitaria del funcionamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/UncleanCode/kuramoto-multimodal-flickr30k
- Dataset de evaluacion: https://huggingface.co/datasets/lmms-lab/flickr30k
- Backbone textual: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
