# vinayak113/CartEdit-4B-AutoScientist

## Resumen

CartEdit-4B-AutoScientist es un adaptador LoRA publicado por vinayak113 sobre el modelo base Qwen/Qwen3.5-4B. Su tarea es el parsing semantico de instrucciones de edicion de carrito de compra: a partir de tres productos con cantidades y hasta tres turnos de cliente, predice ediciones en formato JSON que pueden reproducirse y deshacerse localmente. El modelo no realiza pedidos; genera propuestas que el sistema anfitrion debe previsualizar antes de aplicar.

El adaptador fue entrenado por Adaption AutoScientist con 4.800 ejemplos sinteticos V2 generados por un simulador de carrito, excluyendo los prompts de evaluacion. La receta seleccionada usa rango 64, alpha 128, learning rate 0,00015 y 5 epocas. El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no los pesos fusionados.

Es relevante porque aborda un problema acotado y verificable (edicion estructurada de estado con salida JSON reejecutable) en un modelo pequeno de 4B parametros, con soporte multilingue en ingles, hindi, marathi y scripts mixtos, y con evaluacion publica de precision de estado ejecutado. El autor lo declara explicitamente como material de investigacion y previsualizacion manual, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 64, alpha 128 (numero de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor evalua con MLX en precision del modelo fusionado) |
| Idiomas soportados | en, hi, mr (ingles, hindi, marathi) y scripts mixtos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere fusion con el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (library_name: peft) montado sobre Qwen/Qwen3.5-4B. El adaptador se entrena con Adaption AutoScientist sobre 4.800 ejemplos sinteticos V2 generados por un simulador de carrito. Los prompts de evaluacion fueron excluidos del entrenamiento, y no se usaron el posterior job Expand ni los candidatos de preferencia Invent. La receta final usa rango 64, alpha 128, learning rate 0,00015 y 5 epocas.

La configuracion del adaptador fija la revision publica del base usada en evaluacion (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). El flujo de uso implica descargar el base y el adaptador, fusionarlos con `merge_hosted.py` y servir el modelo fusionado con `serve.py`. La evaluacion se realizo con decodificacion greedy en MLX, con el modo de razonamiento desactivado (etiquetas think deshabilitadas), limite de 64 tokens y batch size 4 en el conjunto principal. No se menciona uso de RLHF ni DPO; el autor reporta un 78,06% de preference win rate de Adaption, metrica separada de la precision de estado ejecutado.

## Capacidades

- Parsing semantico de instrucciones de edicion de carrito: lee tres productos con cantidades y hasta tres turnos de cliente.
- Generacion de ediciones en JSON reejecutables y reversibles localmente.
- Decision de aclaracion: el modelo puede optar por pedir aclaracion en lugar de emitir una edicion.
- Multilingue: ingles, hindi, marathi y scripts mixtos.
- Salida estructurada JSON (con riesgo de JSON malformado segun el propio autor).
- No realiza pedidos ni ejecuta acciones: solo propone ediciones para previsualizacion.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Asistente de edicion de carrito en comercio electronico: el modelo interpreta instrucciones como cambiar cantidades, eliminar productos o sustituirlos y devuelve ediciones JSON que el backend aplica tras previsualizacion. Es adecuado porque la salida es reejecutable y reversible, y el modelo decide cuando pedir aclaracion.
- Previsualizacion de cambios antes de confirmar: el servidor expone la propuesta cruda y una previsualizacion verificada por separado, de modo que el usuario revisa el efecto antes de aplicar la edicion.
- Soporte multilingue en atencion al cliente: cubre consultas en ingles, hindi y marathi, incluidos scripts mixtos, en un dominio acotado de carrito.
- Investigacion en parsing semantico y adaptacion LoRA: el repositorio publica codigo, ejemplos sinteticos y resultados por fila, lo que permite reproducir y comparar recetas de adaptacion.
- Evaluacion de robustez en dominios estructurados: los splits challenge, stress, fresh, order y blind permiten medir precision de estado ejecutado y cambios no relacionados bajo condiciones controladas.
- Prototipado de agentes de compra con salvaguardas: el modelo propone ediciones y un verificador separado las valida, util como componente de un pipeline de investigacion con revision manual obligatoria.

## Benchmarks y rendimiento

El autor publica resultados de decodificacion directa (sin checker ni decodificador restringido) en seis splits. "Valido" indica salidas JSON validas; "Estado correcto" indica que coinciden todos los conteos y la decision de aclarar; "Ambos lados" mide el credito de par en contrastes; "Cambios no relacionados" cuenta ediciones ejecutadas fuera de lo pedido.

| Split | Valido | Estado correcto | Ambos lados | Cambios no relacionados |
|---|---:|---:|---:|---:|
| test | 600/600 | 581/600 | 281/300 | 7 |
| challenge | 299/300 | 198/300 | 86/150 | 19 |
| stress | 40/40 | 37/40 | 18/20 | 0 |
| fresh | 402/408 | 369/408 | 165/204 | 25 |
| order | 200/200 | 168/200 | 82/100 | 29 |
| blind | 237/240 | 198/240 | 78/120 | 33 |

El autor reporta ademas un 78,06% de preference win rate de Adaption, metrica distinta de la precision de estado ejecutado. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 4B fusionado, la huella depende de la precision y cuantizacion elegidas.
- GPU recomendadas: no disponible; el autor evalua con MLX, lo que sugiere ejecucion en hardware Apple Silicon.
- Cabe en GPU consumer: no confirmado en la informacion disponible; un modelo de 4B fusionado es compatible en principio con GPUs consumer, pero no se aportan medidas.
- Opciones de despliegue: el repositorio incluye `merge_hosted.py` y `serve.py` para fusionar y servir el modelo; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion usa batch size 4 y limite de 64 tokens con decodificacion greedy en MLX.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo es un adaptador LoRA especifico de dominio sobre Qwen/Qwen3.5-4B, por lo que la comparacion natural seria con el base sin adaptar, pero no se aportan metricas del base en la model card.

## Limitaciones y advertencias

- El autor lo declara para investigacion y previsualizacion manual, no para produccion.
- Puede elegir el producto equivocado, malinterpretar negaciones y emitir JSON malformado.
- Los cambios no relacionados llegan a 33 en el split blind y 29 en order, lo que implica riesgo de ediciones no solicitadas.
- El conjunto blind se escribio tras congelar los datos de entrenamiento, contiene 20 escenarios sinteticos en seis ordenes de items y no cuenta con revision independiente de hablantes nativos.
- El conjunto fresh repite 34 escenarios y las plantillas estan correlacionadas, lo que limita la generalizacion de las metricas.
- El modelo no realiza pedidos ni ejecuta acciones; cualquier integracion debe mantener la previsualizacion y verificacion separadas.
- Licencia apache-2.0 en el adaptador; las condiciones del modelo base Qwen/Qwen3.5-4B deben consultarse por separado.
- No hay datos sobre sesgos, contexto maximo ni comportamiento fuera del dominio de carrito.

## Enlaces

- Hugging Face: https://huggingface.co/vinayak113/CartEdit-4B-AutoScientist
- Codigo y ejemplos sinteticos: https://github.com/Vinayak150/CartEdit
- Detalles de ejecucion: https://github.com/Vinayak150/CartEdit/blob/main/results/autoscientist-hosted4.json
- Resultados por fila: https://github.com/Vinayak150/CartEdit/tree/main/results
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
