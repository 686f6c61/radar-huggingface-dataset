# vinayak113/CartEdit-2B-V3-AutoScientist

## Resumen

CartEdit 2B V3 AutoScientist es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario vinayak113, especializado en edicion estructurada de carritos de compra mediante parsing semantico. El modelo recibe hasta tres productos con cantidades y hasta tres turnos de cliente en ingles, hindi, marathi y scripts mixtos, y predice ediciones en formato JSON que pueden reproducirse y deshacerse localmente. No puede realizar pedidos ni ejecutar acciones externas: genera propuestas que el sistema anfitrion debe validar y previsualizar.

La relevancia del modelo radica en su enfoque de "edicion reversible": cada cambio propuesto es una operacion determinista y auditable, lo que lo hace adecuado para entornos de investigacion sobre agentes conversacionales de comercio electronico. Fue entrenado con el sistema Adaption AutoScientist sobre 8.000 ejemplos sinteticos generados por un simulador de carrito, con un rango LoRA de 16, alpha 32, tasa de aprendizaje 5e-05 y 2 epocas. El adaptador se distribuye bajo licencia Apache 2.0 y solo incluye los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, mr (incluye scripts mixtos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 montado sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. El entrenamiento lo realizo Adaption AutoScientist sobre 8.000 ejemplos V3 generados por un simulador de carrito, que incluyen inversiones de clausulas, productos similares, distinciones de cantidad y direccion de copia. Los prompts de evaluacion se excluyeron del entrenamiento, y no se utilizaron los trabajos posteriores de Expand ni los candidatos de preferencia Invent.

El entrenamiento empleo una tasa de aprendizaje de 5e-05 durante 2 epocas. Adaption reporto un 97,76% de tasa de victoria en preferencias, metrica separada de la precision de estado ejecutado. La evaluacion se realizo con decodificacion greedy en MLX, modo de pensamiento desactivado, limite de 64 tokens y tamano de lote 6. El adaptador fija la revision publica del modelo base usada en la evaluacion (15852e8c16360a2fea060d615a32b45270f8a8fc).

## Capacidades

- Prediccion de ediciones JSON sobre un carrito de compra con hasta tres productos y cantidades.
- Procesamiento de hasta tres turnos de cliente por caso.
- Comprension multilingue en ingles, hindi y marathi, incluyendo scripts mixtos.
- Manejo de negacion, inversiones de clausulas y productos similares.
- Distincion de cantidades y direccion de copia en las ediciones.
- Decision explicita de solicitar aclaracion cuando el caso es ambiguo.
- Generacion de ediciones reversibles y reproducibles localmente.
- No soporta tool calling, agentes multi-paso ni vision segun la informacion disponible.
- No puede realizar pedidos ni ejecutar acciones externas.

## Casos de uso

- Investigacion sobre parsing semantico de carritos: el modelo sirve como banco de pruebas para estudiar como un LLM de 2B interpreta instrucciones de edicion en varios idiomas y produce operaciones JSON auditables.
- Asistentes de compra con previsualizacion: integrado en un servidor que expone la propuesta cruda y una previsualizacion validada por separado, permite al usuario revisar cada edicion antes de aplicarla.
- Edicion multilingue de pedidos: al cubrir ingles, hindi, marathi y scripts mixtos, puede emplearse en mercados del sur de Asia donde los usuarios alternan idiomas en una misma conversacion.
- Sistemas de deshacer/rehacer en interfaces de carrito: como cada edicion es reversible, el modelo encaja en arquitecturas que registran operaciones y permiten deshacer cambios sin reejecutar el modelo.
- Evaluacion de robustez en condiciones controladas: los conjuntos test, challenge, stress, fresh, order y blind permiten medir precision de estado, cambios no relacionados y fallos de formato en entornos reproducibles.
- Generacion de datos sinteticos de entrenamiento: el simulador de carrito y los ejemplos V3 pueden reutilizarse para generar nuevos conjuntos de edicion con inversiones y negaciones.
- Filtrado previo en pipelines de comercio electronico: el modelo puede actuar como primer paso que propone ediciones estructuradas que un sistema posterior valida antes de tocar el estado real del carrito.

## Benchmarks y rendimiento

Resultados de decodificacion directa publicados en la model card (sin checker ni decodificador restringido):

| Split | Validos | Estado correcto | Ambos lados | Cambios no relacionados |
|---|---:|---:|---:|---:|
| test | 585/600 | 482/600 | 195/300 | 54 |
| challenge | 288/300 | 180/300 | 62/150 | 28 |
| stress | 39/40 | 25/40 | 8/20 | 3 |
| fresh | 400/408 | 318/408 | 124/204 | 44 |
| order | 200/200 | 165/200 | 80/100 | 22 |
| blind | 240/240 | 188/240 | 71/120 | 21 |

Adaption reporto un 97,76% de tasa de victoria en preferencias, metrica separada de la precision de estado ejecutado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre un modelo de 2B, la huella depende de la cuantizacion del modelo base.
- GPU recomendadas: no disponible; el modelo base de 2B es compatible con GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base (2B), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el repositorio incluye `merge_hosted.py` para fusionar base y adaptador, y `serve.py` para servir el modelo fusionado con etiqueta configurable. La evaluacion uso MLX con decodificacion greedy y lote 6.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. El modelo es un adaptador LoRA especializado sobre Qwen/Qwen3.5-2B; no se dispone de datos de alternativas de la misma categoria (edicion estructurada de carritos) para comparar parametros, contexto, rendimiento, licencia o disponibilidad.

## Limitaciones y advertencias

- Puede elegir el producto equivocado, malinterpretar negaciones o emitir JSON mal formado.
- El conjunto blind se escribio tras congelar los datos de entrenamiento, pero contiene 20 escenarios sinteticos en seis ordenes de items sin revision por hablantes nativos independientes.
- El conjunto fresh repite 34 escenarios; las plantillas estan correlacionadas.
- Los prompts de entrenamiento y evaluacion son sinteticos, no datos reales de usuarios.
- El modelo esta destinado solo a investigacion y previsualizaciones manuales; requiere revision humana antes de cualquier accion.
- No puede realizar pedidos ni ejecutar acciones externas.
- La evaluacion previa informo del desarrollo; algunos conjuntos pueden estar influidos por decisiones de diseno.
- El repositorio solo incluye los pesos del adaptador; es necesario descargar el modelo base Qwen/Qwen3.5-2B en la revision fijada.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso a investigacion y previsualizacion manual.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto real ni comportamiento fuera de los idiomas declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinayak113/CartEdit-2B-V3-AutoScientist
- Codigo y ejemplos sinteticos: https://github.com/Vinayak150/CartEdit
- Detalles de ejecucion: https://github.com/Vinayak150/CartEdit/blob/main/results/autoscientist-v3.json
- Salidas a nivel de fila: https://github.com/Vinayak150/CartEdit/tree/main/results
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
