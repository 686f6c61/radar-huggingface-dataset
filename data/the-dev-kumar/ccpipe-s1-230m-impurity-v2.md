# the-dev-kumar/ccpipe-s1-230m-impurity-v2

## Resumen

ccpipe-s1-230m-impurity-v2 es un checkpoint inicial de ajuste fino supervisado (SFT) del modelo base LiquidAI/LFM2.5-230M-Base, publicado por el usuario the-dev-kumar en Hugging Face. Su proposito es realizar clasificacion de impurezas y enrutamiento ("routing") sobre documentos de Common Crawl procesados en CPU, dentro de un pipeline denominado "System 1 v2". El modelo no es un asistente conversacional generalista, sino un clasificador especializado que emite un esquema estructurado con acciones, rutas, esfuerzo de reescritura, puntuaciones y banderas binarias.

El modelo cuenta con 229.693.184 parametros (aproximadamente 230M) y esta configurado para una longitud de contexto de 32.768 tokens, heredada del modelo base LFM2.5-230M. El entrenamiento se realizo sobre un subconjunto estratificado de 2.000 documentos etiquetados por un profesor de contexto largo (muse-ember-1.1-free), con 2 epocas y una evaluacion sobre 628 documentos reservados. Es relevante ahora como ejemplo de destilacion de un clasificador compacto para tareas de curacion de datos a gran escala, aunque su rendimiento actual es limitado y se presenta explicitamente como un checkpoint inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia de transformers de LiquidAI; detalles internos no disponibles) |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado; el base soporta 32K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM2 de LiquidAI, segun los tags del repositorio y la referencia al modelo base LiquidAI/LFM2.5-230M-Base. No se proporcionan detalles especificos sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea componentes hibridos o SSM; esta informacion no esta disponible en la model card.

El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre 6.458 documentos unicos filtrados por CPU y etiquetados por el profesor de contexto largo muse-ember-1.1-free con un prompt refinado. El SFT inicial en una GPU T4 utilizo un subconjunto estratificado de 2.000 documentos (hasta 16k caracteres), durante 2 epocas, con tamano de batch 3, acumulacion de gradientes 2 y tasa de aprendizaje 3e-5. El entrenamiento empleo un max_len de 32.768 con batching dinamico por presupuesto de tokens. La evaluacion se realizo sobre 628 documentos reservados. No se menciona el uso de RLHF ni DPO en esta fase.

## Capacidades

- Clasificacion estructurada de documentos segun el esquema `s1-impurity-v2`, que incluye: accion (keep/rewrite/drop), ruta (final/rewriter/editor/drop), esfuerzo de reescritura, 4 puntuaciones y 28 banderas binarias.
- Enrutamiento de documentos hacia distintas etapas de un pipeline (final, rewriter, editor o drop).
- Procesamiento de documentos largos gracias a una ventana de contexto de 32.768 tokens.
- Clasificacion de impurezas en contenido de Common Crawl (filtrado previo en CPU).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Curacion de datasets de Common Crawl: el modelo puede clasificar cada documento como keep, rewrite o drop y asignar una ruta dentro del pipeline, reduciendo el coste de revision manual en corpus de miles de millones de paginas.
- Enrutamiento previo a etapas de reescritura: los documentos marcados con ruta "rewriter" o "editor" se derivan automaticamente a los modulos correspondientes, optimizando el uso de modelos mas costosos.
- Deteccion de impurezas y contenido de baja calidad: las 28 banderas binarias permiten filtrar categorias concretas (aunque con recall limitado en banderas raras como PII, secretos o seguridad).
- Puntuacion de calidad y formateo: las 4 puntuaciones (informacion, limpieza, formateo y global) permiten ordenar o priorizar documentos en procesos de seleccion de datos de entrenamiento.
- Clasificacion de documentos largos en pipelines offline: con 32K tokens de contexto, puede procesar articulos y paginas extensas sin truncado agresivo, siempre que se gestione el coste de inferencia.
- Prototipado de destilacion de profesores: sirve como ejemplo de como destilar un profesor de contexto largo en un modelo de 230M para tareas de etiquetado estructurado, replicable en otros dominios.
- Filtrado en pipelines de datos en produccion: al ser un modelo pequeno, puede desplegarse en CPU o GPU de gama baja para prefiltrar grandes volumenes antes de etapas mas caras.

## Benchmarks y rendimiento

Resultados de evaluacion sobre 628 documentos reservados, comparados contra las etiquetas del profesor:

| Metrica | Valor |
|---|---|
| action_acc | 0,6943 |
| route_acc | 0,6369 |
| flag micro-F1 | 0,5910 |
| score MAE overall | 0,1433 |
| score MAE info | 0,1002 |
| score MAE cleanliness | 0,1400 |
| score MAE formatting | 0,0789 |
| Recall clase keep | 0,5741 |
| Recall clase rewrite | 0,7897 |
| Recall clase drop | 0,6426 |
| Recall ruta final | 0,5926 |
| Recall ruta editor | 0,7500 |
| Recall ruta drop | 0,6506 |
| Recall ruta rewriter | 0,2182 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 230M parametros en fp16 se estiman aproximadamente 0,5 GB de pesos, mas memoria para el contexto de 32K tokens (la KV cache puede anadir varios GB segun la arquitectura).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4, lo que indica que el modelo es viable en GPUs de gama media y baja.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4090, etc.), aunque no se han publicado medidas concretas.
- Opciones de despliegue: no se especifican; al estar en formato safetensors y basarse en LFM2, seria compatible con frameworks que soporten esa arquitectura (no confirmado en la informacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se basa en LiquidAI/LFM2.5-230M-Base, pero no se han publicado comparativas con alternativas de la misma categoria (clasificadores de curacion de datos de ~230M).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ccpipe-s1-230m-impurity-v2 | 229,7M | 32.768 | no disponible | Hugging Face |
| LiquidAI/LFM2.5-230M-Base | ~230M | 32K (segun model card) | no disponible | Hugging Face |
| Alternativas de clasificacion de datos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint inicial de SFT: el propio autor lo etiqueta como "initial SFT checkpoint" y recomienda mas entrenamiento o RL sobre el conjunto completo de 6.458 etiquetas.
- Rendimiento limitado: action_acc de 0,6943 y route_acc de 0,6369 sobre etiquetas del profesor, insuficientes para uso autonomo sin revision.
- Recall muy bajo en la ruta "rewriter" (0,2182), lo que implica que muchos documentos que deberian reescribirse no se enrutan correctamente.
- Banderas raras con recall deficiente: el autor senala explicitamente que banderas como PII, secretos, seguridad o pirateria necesitan mas entrenamiento.
- Documentos muy largos: el autor advierte que los documentos extensos requieren mas entrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica de forma directa al ser un clasificador, pero las etiquetas pueden ser incorrectas en casos ambiguos.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Idiomas soportados: no disponibles; el entrenamiento se realizo sobre Common Crawl, que es multilingue, pero no se documenta cobertura.
- Caveat de produccion: el modelo fue entrenado con etiquetas generadas por un profesor (muse-ember-1.1-free), por lo que hereda sus errores y sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/the-dev-kumar/ccpipe-s1-230m-impurity-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base (referenciado en la model card)
- Repositorio de datos de entrenamiento mencionado: `s1_finetune/data/sft_v2_run1/` (ruta interna citada en la model card, sin URL publica disponible)
