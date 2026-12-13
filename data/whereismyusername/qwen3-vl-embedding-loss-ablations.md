# whereismyusername/qwen3-vl-embedding-loss-ablations

## Resumen

`whereismyusername/qwen3-vl-embedding-loss-ablations` es un repositorio de experimentos de ajuste fino (fine-tuning) sobre el modelo base Qwen3-VL-Embedding-2B, publicado por el usuario whereismyusername en Hugging Face. No se trata de un modelo generativo nuevo, sino de un artefacto de investigacion que contiene cinco ejecuciones de entrenamiento sobre el dataset food101: una con el objetivo completo y cuatro ablaciones que eliminan un componente de la funcion de perdida cada una. El proposito es medir la contribucion de cada termino de la perdida a la calidad del embedding resultante.

El repositorio usa PEFT (LoRA con r=16, alpha=32, dropout=0.1) sobre un backbone Qwen3-VL-Embedding-2B, con 30 epocas, batch de 128 y learning rate de 1e-4. La perdida combina cuatro componentes (L1, L2, L3 y Leps) con pesos lambda concretos, y cada ablacion desactiva uno de ellos. Los checkpoints guardan unicamente los pesos del adaptador LoRA junto con el estado del optimizador, el scaler AMP, el estado RNG y el historial, de modo que el modelo base se reconstruye desde su ruta de origen al reanudar.

Es relevante para investigadores que trabajan en representaciones visuales y embeddings multimodales, ya que ofrece un conjunto reproducible de ablaciones con semillas fijas y nombres de experimento derivados de huellas de hiperparametros, lo que evita mezclar configuraciones. El repo ocupa 289,8 GB, lo que sugiere que los checkpoints incluyen estados completos de entrenamiento y posiblemente artefactos intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con adaptadores LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; adaptadores LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` (PyTorch) con pesos LoRA, optimizador, scaler AMP y estado RNG |

## Arquitectura y entrenamiento

El backbone es Qwen3-VL-Embedding-2B, un modelo multimodal de la familia Qwen3-VL orientado a la generacion de embeddings, sobre el que se aplica un ajuste fino con LoRA (r=16, alpha=32, dropout=0.1). El entrenamiento se realiza sobre food101 con 16 imagenes reales por clase y 64 imagenes sinteticas por clase, durante 30 epocas, con batch de 128 y learning rate de 1e-4. La evaluacion se hace cada epoca con 80 imagenes por clase y una evaluacion final sobre el conjunto de test completo.

La innovacion principal del repositorio es la estructura de ablacion de la funcion de perdida. El objetivo completo combina cuatro terminos con pesos lambda1=0.2, lambda2=0.04, lambda3=0.02 y lambda_eps=0.1: L1 (entropia cruzada sintetica), L2 (regularizacion de prototipos reales), L3 (regularizacion de prototipos sinteticos) y Leps (consistencia). Cada una de las cuatro ablaciones desactiva exactamente uno de estos terminos, manteniendo el resto, lo que permite aislar su contribucion. Los nombres de experimento incluyen un hash derivado de los hiperparametros, de modo que cualquier cambio de configuracion genera un experimento nuevo y los runs nunca mezclan configuraciones.

## Capacidades

- Generacion de embeddings multimodales (imagen y texto) a partir del backbone Qwen3-VL-Embedding-2B.
- Clasificacion y recuperacion sobre food101 mediante representaciones vectoriales.
- Ajuste fino eficiente con LoRA, sin necesidad de reentrenar el modelo base completo.
- Reanudacion de entrenamiento desde checkpoints `last.pt` con estado completo (optimizador, AMP, RNG, epoca y paso).
- Evaluacion reproducible con semillas fijas y nombres de experimento derivados de huellas de hiperparametros.
- Analisis de ablacion de funciones de perdida multi-componente.
- No se documentan capacidades de tool calling, agentes, thinking mode, vision generativa ni audio en la informacion disponible.

## Casos de uso

- Investigacion en funciones de perdida para embeddings: el repositorio permite comparar directamente el efecto de eliminar cada termino (L1, L2, L3, Leps) sobre la precision de recuperacion en food101, usando los `results.json` de cada run.
- Reproduccion de experimentos: con semillas fijas y nombres derivados de hiperparametros, un equipo puede replicar exactamente las cinco ejecuciones y verificar los resultados publicados.
- Desarrollo de clasificadores de imagenes de alimentos: los adaptadores LoRA entrenados sobre food101 pueden servir como punto de partida para sistemas de reconocimiento de platos en aplicaciones de nutricion o hosteleria.
- Estudio de regularizacion con prototipos: las ablaciones L2 y L3 permiten analizar como afecta la regularizacion de prototipos reales frente a sinteticos en la calidad del embedding.
- Aprendizaje con datos sinteticos: la configuracion (16 reales + 64 sinteticas por clase) sirve de referencia para evaluar el impacto de aumentar el dataset con imagenes generadas.
- Reanudacion de entrenamientos largos: el esquema de checkpoints con `last.pt` y `best.pt` es util para equipos que entrenan en infraestructura interrumpible y necesitan retomar sin perder estado.
- Base para fine-tuning de embeddings en otros dominios: la receta LoRA y la estructura de perdida pueden trasladarse a otros datasets de clasificacion o recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la estructura de las ablaciones y la configuracion, sin incluir metricas numericas de precision, recall o mAP para ninguno de los cinco runs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 2B parametros, por lo que en precision completa requeriria del orden de 8-10 GB, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 2B podria caber en GPUs consumer, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio esta orientado a entrenamiento con PEFT y PyTorch.
- Latencia y throughput: no disponible.
- Nota: el repositorio ocupa 289,8 GB, lo que implica requisitos de almacenamiento considerables para descargar los checkpoints completos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables, y este repositorio es un artefacto de ablacion mas que un modelo desplegable, por lo que la comparacion directa con alternativas no esta justificada con los datos disponibles.

## Limitaciones y advertencias

- No es un modelo listo para produccion: contiene adaptadores LoRA y estados de entrenamiento, no pesos de inferencia empaquetados para despliegue.
- Licencia no especificada: no se puede confirmar el uso comercial del repositorio ni del modelo base.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Dominio limitado: el entrenamiento se circunscribe a food101, por lo que la generalizacion a otras tareas no esta validada.
- Sin benchmarks publicados: no hay metricas que permitan evaluar la calidad de los embeddings resultantes.
- Riesgo de sobreajuste a datos sinteticos: la configuracion usa 64 imagenes sinteticas por clase frente a 16 reales, lo que puede introducir sesgos del generador de imagenes.
- Tamano del repositorio: 289,8 GB dificulta la descarga y el almacenamiento en entornos con recursos limitados.
- Sin pipeline declarado: la ausencia de `pipeline` en los metadatos impide el uso directo con las utilidades estandar de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/whereismyusername/qwen3-vl-embedding-loss-ablations
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
