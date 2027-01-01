# snupilab/ActionDiT-Asymmetric-MMDiT-4B-Pretrained-100k-seed0

## Resumen
ActionDiT-Asymmetric-MMDiT-4B-Pretrained-100k-seed0 es un modelo de difusion para acciones (ActionDiT) con una torre multimodal asimetrica MMDiT, publicado por el usuario snupilab en Hugging Face. Por las etiquetas del repositorio (robotics, actiondit, rep4act, pretraining) se trata de un modelo de pretraining para politica robotica basada en difusion, es decir, un modelo que genera trayectorias o acciones de robot condicionadas por observaciones y lenguaje. Tiene 4.003.372.672 parametros almacenados en pesos completos segun los metadatos del Hub y un repositorio de 35,7 GB. El nombre indica que se ha entrenado con 100 000 pasos o muestras y la semilla 0, aunque los datos concretos de entrenamiento no se detallan en la informacion disponible. Es relevante para quienes experimentan con politicas de robot basadas en transformers de difusion y quieren partir de un checkpoint preentrenado en lugar de entrenar desde cero. El acceso esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ActionDiT con backbone MMDiT asimetrico (transformer de difusion multimodal) |
| Parametros totales | 4.003.372.672 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea (pipeline) | robotics |
| Tamano del repositorio | 35,7 GB |
| Acceso | restringido (gated) |
| Version / semilla | 100k, seed0 |

## Arquitectura y entrenamiento
La informacion del repositorio sugiere un modelo de difusion de acciones (ActionDiT, Diffusion Transformer para acciones) con un tronco multimodal de tipo MMDiT (Multimodal Diffusion Transformer) con diseno asimetrico. En este esquema, las modalidades de entrada (por ejemplo, imagen y texto) y la salida de accion se procesan conjuntamente mediante bloques de atencion, generando la accion por desruido iterativo. La asimetria del MMDiT suele implicar que las dos ramas no comparten exactamente el numero de bloques ni el ancho de atencion, lo que reduce coste de computo manteniendo la interaccion multimodal. Se desconoce el detalle exacto de dimensiones, capas y configuracion de atencion.

No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO ni sobre innovaciones especificas. El identificador indica un entrenamiento de 100 000 pasos o unidades (segun convencion, no confirmado) para la semilla 0, lo que sugiere que existen o existiran variantes con otras semillas. No hay model card descriptiva ni publicacion asociada en los datos disponibles.

## Capacidades
- Generacion de acciones o trayectorias para control de robot condicionada por observaciones y, previsiblemente, por instrucciones, segun el formato de entrada que el modelo espere.
- Carga de pesos en formato safetensors apta para inferencia con librerias de transformers o de difusion en Python.
- Integracion en pipelines de investigacion de robotica clasificados bajo el pipeline "robotics" de Hugging Face.
- Posibilidad de preentrenamiento de politicas (las etiquetas indican "pretraining"), lo que sugiere capacidad de ser adaptado a tareas especificas con fine-tuning.
- No consta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision explicita independiente del control ni modo reflexivo (etiquetas think).
- No consta capacidad multilingue declarada.

## Casos de uso
- Pretraining base para politicas de robot manipulador: partir de este checkpoint para fine-tuning supervisado en teleoperacion de brazos robots, reduciendo el numero de demostraciones necesarias frente a entrenar una politica desde cero.
- Generacion de trayectorias de alcance (reach): usar el modelo como politica de difusion para producir secuencias de acciones de efectores finales en simulacion, evaluando la calidad de la politica antes de entrenar con RL.
- Imitacion multivista en entornos simulados: integrar el MMDiT asimetrico para condicionar acciones a observaciones de camaras, aprovechando la eficiencia del diseno asimetrico.
- Investigacion sobre escalado de modelos de difusion para control: comparar con 100 000 pasos y semilla 0 como punto de partida para experimentos de escalado de parametros y datos.
- Reproducibilidad de experimentos: al estar etiquetado con seed0, sirve como referencia reproducible en estudios comparativos de ActionDiT frente a otros backbones.
- Linea base de evaluacion en benchmarks de robotica: cargar el modelo en un entorno estandarizado para medir tasas de exito en tareas de manipulacion y comparar contra implementaciones entrenadas desde cero.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: 4B parametros implican aproximadamente 8-9 GB solo de pesos; con cache de activaciones y demas estados podria requerir 12-16 GB, aunque no se confirma porque se desconoce la longitud de secuencia y el numero de pasos de desruido.
- En INT8: aproximadamente 4-5 GB de pesos.
- En INT4 (si soportado, no confirmado): aproximadamente 2-3 GB de pesos.
- GPU recomendadas: H100, A100 40/80 GB para entrenamiento o fine-tuning; A100 40 GB y L40S para inferencia con lotes grandes.
- GPU de consumo: es plausible que pueda cargarse en RTX 4090 24 GB o RTX 4080 16 GB en FP16 segun el tamano de los tensores y el batch, aunque no consta soporte oficial.
- Opciones de despliegue: no se documentan; al ser safetensors de un modelo de difusion para robotica, se esperaria cargarlo desde Python con transformers o scripts propios. No hay evidencia de integracion con vLLM, llama.cpp, Ollama o TGI, que no estan pensados para este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActionDiT-Asymmetric-MMDiT-4B-Pretrained-100k-seed0 | 4,0 B | no disponible | no disponible | no disponible | gated |
| Modelos ActionDiT/Mmdit roboticos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas ni de benchmarks en la informacion proporcionada para contrastar frente a alternativas.

## Limitaciones y advertencias
- No hay model card con detalles de datos, sesgos ni dominio de entrenamiento.
- Riesgo de alucinacion y de comportamiento errático fuera de la distribucion de las observaciones usadas en pretraining, como en cualquier politica de difusion.
- Se desconoce la licencia, por lo que no se puede garantizar uso comercial: el acceso esta restringido y obliga a aceptar condiciones.
- No se declaran idiomas; el soporte de lenguaje natural, si lo hay, no esta verificado.
- El checkpoint esta asociado a una semilla concreta (seed0) y a 100 000 pasos; los resultados pueden no ser representativos de un modelo plenamente convergido.
- El peso total de 35,7 GB para 4B parametros podria incluir optimizadores o copias en incremento de precision; conviene revisar el contenido antes de planificar el despliegue.
- No consta soporte de cuantizacion, por lo que reducir el modelo a INT4 o INT8 puede requerir herramientas propias y podria degradar la calidad de la politica.
- No hay garantias de seguridad para robotica fisica: no usar en entornos reales sin validacion y sistemas de parada de emergencia.

## Enlaces
- [Hugging Face: snupilab/ActionDiT-Asymmetric-MMDiT-4B-Pretrained-100k-seed0](https://huggingface.co/snupilab/ActionDiT-Asymmetric-MMDiT-4B-Pretrained-100k-seed0)
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
