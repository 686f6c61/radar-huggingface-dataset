# UWGZQ/ConCor-2-4B

## Resumen

ConCor-2-4B es un modelo vision-language de la familia ConCor-2 (Bidirectional Concept Correspondence Across Space and Time), desarrollado en el RAIVN Lab de la Universidad de Washington y publicado por el autor UWGZQ. Formula el grounding vision-language como una correspondencia bidireccional de conceptos: dado un input visual (imagen o vídeo) junto con su texto pareado (caption, expresión referencial o lista de categorías), predice el conjunto completo de correspondencias entre fragmentos de texto y aquello a lo que se refieren, sin que se le indique qué fragmentos hay que groundear.

ConCor-2 amplía ConCor-1 desde imágenes hacia vídeo y desde objetos hacia acciones. Se construye sobre Qwen3.5-4B, que se ejecuta como un encoder no autorregresivo sobre los tokens visuales, el texto y un conjunto de tokens puente aprendibles: 380 tokens puente de objeto (cada uno candidato a una correspondencia de objeto: score, máscara de texto y máscara de instancia por frame) y 33 tokens puente de acción (score, máscara de texto y máscara temporal sobre los frames de entrada). El modelo no genera texto: una única pasada hacia delante devuelve todas las correspondencias.

Es relevante ahora porque cubre de forma unificada tareas que habitualmente se resuelven con cabezales y pipelines separados: phrase grounding, referring expression segmentation, segmentación open-vocabulary, referring video object segmentation, video instance segmentation y temporal grounding. El checkpoint publicado es el paso 40.000 de un entrenamiento con un schedule de learning rate de 50.000 pasos, con pesos de 4.581.676.032 parámetros en formato safetensors (9,3 GB) y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language no autorregresivo sobre backbone Qwen3.5-4B (capas de atención completa y capas de atención lineal), con cabezales de tokens puente de objeto (380) y de acción (33) |
| Parámetros totales | 4.581.676.032 |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos almacenados en bfloat16 para el backbone y float32 para los cabezales de predicción) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con código propio: configuration_concor.py, modeling_concor.py, processing_concor.py) |

## Arquitectura y entrenamiento

El modelo reutiliza Qwen3.5-4B como encoder no autorregresivo que procesa conjuntamente los tokens visuales, el texto y un conjunto de tokens puente aprendibles. La predicción se organiza en dos familias de tokens puente: 380 tokens de objeto, cada uno de los cuales produce un score, una máscara sobre los tokens de texto y una máscara de instancia por cada frame de entrada; y 33 tokens de acción, cada uno de los cuales produce un score, una máscara de texto y una máscara temporal sobre los frames (los segmentos temporales se devuelven en segundos). El backbone combine capas de atención completa (con soporte de PyTorch SDPA y FlashAttention 2) y capas de atención lineal (con soporte opcional de causal-conv1d y de la librería flash-linear-attention).

El entrenamiento se basa en el dataset UWGZQ/ConCor-2-Data. El checkpoint corresponde al paso 40.000 de una ejecución con un schedule de learning rate de 50.000 pasos. La entrada de vídeo se muestrea a 1 fps. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (típicamente innecesarias en un modelo no generativo como este, pero no confirmado en la documentación). Los ejemplos de la model card indican que, para un vídeo de ejemplo, el modelo devuelve dos objetos (el hombre citado como "A man", "he", "he" y la roca citada como "a rock", "the rock") y cuatro acciones con sus segmentos temporales, lo que ilustra la capacidad de resolver múltiples correspondencias en una sola pasada.

## Capacidades

- Generación de texto: no. El modelo no genera texto; devuelve correspondencias estructuradas.
- Vision-language grounding bidireccional: predicción conjunta de todos los pares texto-visual existentes sin indicar qué fragmentos groundear.
- Phrase grounding: localización de expresiones textuales (frases, expresiones referenciales) en la imagen.
- Referring expression segmentation: segmentación de la región que corresponde a una expresión referencial.
- Open-vocabulary segmentation: acepta listas de categorías separadas por puntos; las categorías ausentes no producen correspondencia.
- Referring video object segmentation y video instance segmentation: máscaras por frame (frames, altura, anchura) para cada objeto detectado en vídeo muestreado a 1 fps.
- Temporal grounding de acciones: segmentos temporales en segundos para cada acción identificada en el texto.
- Soporte multi-objeto y multi-acción en una única pasada.
- Idiomas: únicamente inglés.
- Modo "thinking" o etiquetas think: no aplica; no es un modelo generativo.
- Tool calling / function calling: no disponible (no es un modelo de chat ni de agentes).
- Capacidades de audio: no.

## Casos de uso

- Anotación automática de datasets de segmentación: dado un caption o una lista de categorías, el modelo genera máscaras de instancia y correspondencias texto-región que pueden usarse como preanotaciones para revisión humana, reduciendo el coste de etiquetado en pipelines de visión por computador.
- Búsqueda visual por descripción textual: indexar imágenes o vídeos por regiones y objetos con sus frases asociadas permite construir sistemas de recuperación que devuelven la región concreta que corresponde a una consulta, no solo la imagen completa.
- Análisis de vídeo para deportes o actividades: el grounding temporal de acciones (segmentos en segundos) y el seguimiento de objetos por frame permiten extraer automáticamente intervalos de tiempo donde ocurre una acción descrita en texto, útil en análisis de rendimiento deportivo o revisión de material audiovisual.
- Control de calidad y moderación de contenido visual: con listas de categorías abiertas, se pueden localizar objetos concretos en imágenes y vídeos para auditar contenido, detectar elementos no deseados o verificar cumplimiento de políticas sobre material generado por usuarios.
- Robótica y percepción guiada por lenguaje: la capacidad de segmentar objetos referidos por expresiones ("la taza roja sobre la mesa") a partir de instrucciones en lenguaje natural es aplicable a pipelines de percepción que necesitan localizar objetos señalados por un operador.
- Accesibilidad y descripción visual: a partir de un caption, obtener las regiones de imagen o los intervalos de vídeo asociados a cada entidad permite generar descripciones enriquecidas, subtítulos con localización espacial o resúmenes temporales de acciones.
- Investigación en grounding y correspondencia conceptual: el modelo sirve como base para reproducir y extender los resultados de ConCor-2 (que cubre objetos y acciones en imagen y vídeo) y como punto de partida para fine-tuning sobre dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 9,3 GB en el repositorio (backbone en bfloat16 y cabezales en float32). En la práctica se requiere algo más de 9,3 GB de VRAM para cargar los pesos en GPU, más el overhead de activaciones, que depende del número de frames del vídeo, de la resolución y de la longitud del texto. Como referencia, una GPU con 16-24 GB permite inferencia en bfloat16; no se proporcionan cifras exactas de consumo en la documentación.
- GPU recomendadas: no se especifican modelos concretos. El autor indica que los resultados reportados se obtuvieron con FlashAttention 2 como backend (flash-attn>=2.8.0), lo que implica GPUs Ampere o posteriores (A100, H100, RTX 4090, etc.). También es compatible con PyTorch SDPA para las capas de atención completa.
- Cabe en consumer GPU: sí, en GPUs con al menos ~10-12 GB de VRAM para el modelo en bfloat16 (por ejemplo RTX 3080/3090, RTX 4070 Ti/4080/4090), siempre que el tamaño del batch y el número de frames se mantenga reducido. No se confirma compatibilidad con GPUs de 8 GB.
- Opciones de despliegue: transformers 5.3.0 con trust_remote_code=True (el repositorio incluye el código del modelo). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, estas herramientas de serving de LLM no aplican. Dependencias: Python >=3.11, PyTorch 2.8.0, torchvision 0.23.0, safetensors>=0.4.0, numpy>=1.24, pillow>=10.0, flash-linear-attention>=0.4.1, decord (solo para leer ficheros de vídeo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConCor-2-4B | 4,58 B | No disponible | Grounding imagen y vídeo, segmentación de objetos y acciones | Apache 2.0 | Hugging Face (UWGZQ/ConCor-2-4B) |
| ConCor-2-2B | No disponible en la información | No disponible | Las mismas que ConCor-2-4B | Apache 2.0 (según el repositorio de modelos) | Hugging Face (UWGZQ/ConCor-2-2B) |
| ConCor-2-0.8B | No disponible en la información | No disponible | Las mismas que ConCor-2-4B | Apache 2.0 (según el repositorio de modelos) | Hugging Face (UWGZQ/ConCor-2-0.8B) |
| ConCor-1 | No disponible en la información | No disponible | Grounding en imágenes, objetos (no vídeo ni acciones) | No disponible | Hugging Face (UWGZQ/ConCor-1) |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a esos modelos ni frente a alternativas de la misma categoría (segmentación open-vocabulary o referring segmentation). La comparativa de parámetros y licencias se limita a lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al estar entrenado sobre un dataset específico (UWGZQ/ConCor-2-Data), es previsible que herede la distribución y los sesgos de ese corpus, pero no hay información disponible para cuantificarlo.
- Riesgo de alucinación: el modelo no genera texto, pero asigna scores y máscaras a correspondencias; puede producir correspondencias espurias o máscaras imprecisas, especialmente con objetos pequeños, oclusiones o frases ambiguas. La documentación indica que una categoría ausente en la imagen no produce correspondencia, pero no detalla la fiabilidad de esa abstención en todos los casos.
- Limitaciones de idioma: solo inglés. No hay soporte declarado para otros idiomas.
- Limitación de muestreo temporal: el vídeo se muestrea a 1 fps, lo que limita la resolución temporal de las acciones detectadas y puede perder eventos breves.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías. No obstante, el modelo deriva de Qwen/Qwen3.5-4B y conviene verificar la licencia del modelo base, que no se detalla en la información proporcionada.
- Estado del checkpoint: el checkpoint publicado es el paso 40.000 de un entrenamiento de 50.000 pasos, por lo que no es el modelo final del run.
- Contexto de uso en producción: requiere ejecución con trust_remote_code=True, lo que implica ejecutar código Python del autor del repositorio; conviene auditar esos tres ficheros antes de desplegarlo. No se ofrecen garantías de estabilidad de API ni de soporte a largo plazo desde el repositorio. El repositorio del modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin señal de adopción comunitaria.
- Dependencias técnicas: transformers 5.3.0, PyTorch 2.8.0 y flash-linear-attention>=0.4.1 son requisitos específicos y recientes; la incompatibilidad de versiones puede impedir la carga. Para vídeo se requiere decord.

## Enlaces

- Hugging Face: https://huggingface.co/UWGZQ/ConCor-2-4B
- Dataset: https://huggingface.co/datasets/UWGZQ/ConCor-2-Data
- Repositorio GitHub: https://github.com/RAIVNLab/ConCor
- ConCor-2-0.8B: https://huggingface.co/UWGZQ/ConCor-2-0.8B
- ConCor-2-2B: https://huggingface.co/UWGZQ/ConCor-2-2B
- ConCor-1: https://huggingface.co/UWGZQ/ConCor-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
