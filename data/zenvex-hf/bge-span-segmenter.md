# zenvex-hf/bge-span-segmenter

## Resumen

`zenvex-hf/bge-span-segmenter` es una cabeza neuronal ligera (MLP/lineal) de segmentación por spans diseñada como complemento de `BAAI/bge-small-en-v1.5`. Su función es predecir puntos de corte semánticos entre frases o tokens sobre los estados ocultos de 384 dimensiones del modelo base, de modo que los documentos se fragmenten por significado en lugar de por ventanas fijas de tokens.

El modelo se publica como sidecar: no duplica los pesos del backbone y opera directamente sobre los vectores de embedding, lo que reduce su huella en pipelines de ingesta RAG. El repositorio incluye scripts de entrenamiento (`train.py`), verificación de invariantes (`test.py`) y subida al Hub (`push_to_hub.py`), lo que facilita reproducir el flujo completo.

Su relevancia radica en el problema del chunking en sistemas RAG: los cortes arbitrarios por longitud degradan la recuperación. Este modelo aporta probabilidades deterministas de frontera antes de la indexación vectorial. No se han publicado datos de tamaño de parámetros, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MLP/lineal sobre estados ocultos de un transformer (BAAI/bge-small-en-v1.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint estándar) |

## Arquitectura y entrenamiento

El modelo es una cabeza de clasificación binaria que consume vectores de 384 dimensiones (`hidden_size` = 384) procedentes de `BAAI/bge-small-en-v1.5` y emite, por cada token o frase, una probabilidad de frontera de span. La salida son índices de span y probabilidades deterministas que se aplican antes de la indexación vectorial en el pipeline de ingesta RAG.

El repositorio documenta el entrenamiento mediante `train.py`, que genera `config.json` y los pesos en el directorio de salida. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la función de pérdida ni el esquema de etiquetado de fronteras.

## Capacidades

- Segmentación semántica de documentos mediante puntuación de fronteras por token o frase.
- Generación de probabilidades de corte deterministas e índices de span para chunking previo a la indexación.
- Integración directa como módulo complementario de `BAAI/bge-small-en-v1.5` (entrada de 384 dimensiones).
- Ejecución en precisión fp32 con checkpoint estándar de PyTorch.
- Flujo reproducible con scripts de entrenamiento, verificación y publicación en el Hub.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling y capacidades de agente: no disponibles (el modelo no es un generador, es una cabeza de segmentación).

## Casos de uso

- Ingesta RAG de documentación técnica: el segmentador sitúa fronteras en cambios de tema antes de indexar en la base vectorial, lo que mejora la precisión de recuperación frente a cortes por ventana fija.
- Fragmentación de contratos y documentos legales: las cláusulas se separan en spans coherentes usando las probabilidades de frontera, evitando que una cláusula quede partida entre dos chunks.
- Pipeline de preprocesado de artículos largos: se aplica sobre los estados ocultos del backbone para producir índices de span reproducibles y auditables antes del embedding final.
- Sistemas de búsqueda interna sobre wikis corporativas: el chunking semántico reduce la recuperación de fragmentos truncados y mejora la calidad de las citas devueltas al usuario.
- Evaluación comparativa de estrategias de chunking: las probabilidades deterministas permiten reproducir experimentos y comparar frente a cortes por longitud fija.
- Integración en CI/CD de datos: los scripts `test.py` verifican formas de salida, valores finitos e invariantes de split, lo que permite validar artefactos en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se detalla el tamaño de la cabeza; al operar sobre vectores de 384 dimensiones y no duplicar el backbone, la huella de la cabeza es reducida, pero el backbone `BAAI/bge-small-en-v1.5` debe cargarse aparte).
- GPU recomendadas: no disponible. Por el tamaño del backbone asociado (modelo small de 384 dimensiones), es previsible que funcione en GPU consumer, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible de forma explícita; el backbone asociado es de tipo small.
- Opciones de despliegue: PyTorch (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenvex-hf/bge-span-segmenter | Cabeza de segmentación de spans | no disponible | no disponible | Apache 2.0 | Hugging Face |
| BAAI/bge-small-en-v1.5 | Modelo de embeddings (backbone) | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Alternativas de segmentación semántica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer comparativas cuantitativas con modelos de la misma categoría.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al depender de `BAAI/bge-small-en-v1.5` hereda las características y sesgos del backbone.
- Riesgo de alucinación no aplicable en sentido generativo, pero la calidad de las fronteras depende de la calidad de los estados ocultos del backbone y de los datos de entrenamiento no especificados.
- Limitaciones de idioma y contexto: no disponibles; el backbone de nombre `bge-small-en-v1.5` sugiere orientación al inglés, pero no se confirma.
- Licencia Apache 2.0 permite uso comercial con atribución y aviso de licencia; debe verificarse también la licencia del backbone `BAAI/bge-small-en-v1.5`.
- No se especifican umbrales recomendados para convertir probabilidades en fronteras ni el número esperado de spans por documento.
- El repositorio indica tamaño 0.0 GB y 0 descargas: los artefactos pueden no estar disponibles o ser mínimos, por lo que conviene verificar el contenido antes de integrarlo en producción.
- El flujo de uso del README muestra solo la carga de `config.json`; no se incluye un ejemplo completo de inferencia con tensores de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/bge-span-segmenter
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
