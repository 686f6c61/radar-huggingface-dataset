# novetic/nano-r1

## Resumen

Novetic Nano R1 es un adaptador LoRA experimental publicado por novetic sobre el modelo base Qwen/Qwen3-0.6B. Se trata de un lanzamiento de investigacion que documenta un resultado negativo: tras 24 pasos de entrenamiento LoRA sobre 96 ejemplos sinteticos, el adaptador muestra fallos de terminacion de respuesta (stopping failures), repeticion y sensibilidad al enunciado. El propio autor lo declara no apto como asistente de razonamiento.

El adaptador pesa 4,6 MB y se distribuye en formato safetensors bajo la libreria PEFT, con licencia Apache 2.0. Requiere descargar por separado los pesos y el tokenizador de Qwen3-0.6B. Su interes es metodologico: sirve como caso de estudio reproducible de modos de fallo en adaptaciones LoRA pequenas sobre modelos de menos de mil millones de parametros.

No es un modelo para produccion ni para uso general. Su valor esta en la evaluacion controlada de fallos de parada y en la reproducibilidad del experimento, con un ejemplo ejecutable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-0.6B |
| Parametros totales | no disponible (adaptador de 4,6 MB; base Qwen3-0.6B de 0,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros. El entrenamiento consistio en 24 pasos de LoRA sobre 96 ejemplos sinteticos, una configuracion muy reducida que el autor presenta explicitamente como experimento de investigacion sobre terminacion de respuestas.

No se documenta el dataset mas alla de su caracter sintetico, ni se indica si hubo RLHF, DPO u otras tecnicas de alineamiento. El paquete incluye parametros de inferencia en SafeTensors y un fichero SHA256SUMS para verificacion de integridad, y omite el estado del optimizador. El autor advierte que el adaptador debe combinarse con los pesos y el tokenizador originales de Qwen3-0.6B.

## Capacidades

- Generacion de texto sobre el modelo base Qwen3-0.6B, condicionada por el adaptador LoRA.
- El ejemplo incluido ejecuta inferencia local en CPU con Python 3.12.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- El autor senala explicitamente que el checkpoint no es adecuado como asistente de razonamiento.
- En la evaluacion descrita, el recorte de la primera linea solo cambia la presentacion, no corrige los fallos de terminacion.

## Casos de uso

- Estudio de modos de fallo en LoRA: reproducir el experimento con los 96 ejemplos sinteticos y 24 pasos para analizar repeticion y fallos de parada en adaptaciones de bajo rango.
- Evaluacion de terminacion de respuestas: usar el conjunto de 40 tareas sinteticas en dos enunciados para medir coincidencia de primera linea (19/80) y de respuesta completa (0/80).
- Investigacion de sensibilidad al enunciado: comparar el comportamiento del adaptador ante dos redacciones de la misma tarea y cuantificar la variacion de salida.
- Prueba de integracion PEFT: validar pipelines de carga de adaptadores LoRA en safetensors con verificacion SHA256 y requisitos de dependencias.
- Docencia sobre resultados negativos: ilustrar en un curso o articulo por que un adaptador pequeno con pocos pasos no debe desplegarse sin evaluacion independiente.
- Referencia de reproducibilidad: servir como snapshot publico con instrucciones de descarga fijadas a una revision concreta del modelo base.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| 40 tareas sinteticas en dos enunciados, primera respuesta | 19/80 coincidencias |
| 40 tareas sinteticas en dos enunciados, respuesta completa | 0/80 coincidencias |
| Sonda de suma de un digito, primera linea | 16/16 coincidencias |
| Sonda de suma de un digito, respuesta completa | 0/16 coincidencias |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a la evaluacion limitada descrita por el autor.

## Requisitos de hardware

- Inferencia en CPU: el ejemplo incluido esta pensado para ejecutarse localmente en CPU.
- VRAM estimada: no disponible; el adaptador ocupa 4,6 MB y el modelo base Qwen3-0.6B es de 0,6 mil millones de parametros, por lo que cabe en GPU consumer, aunque no se publican cifras de memoria.
- GPU recomendadas: no disponibles.
- Despliegue: carga mediante PEFT y Hugging Face Transformers; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novetic/nano-r1 | Adaptador LoRA sobre Qwen3-0.6B | no disponible | Resultado negativo (19/80 y 0/80) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de 0,5-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con su modelo base Qwen3-0.6B, del que hereda arquitectura y licencia. No se dispone de datos de rendimiento del base en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: repeticion, sensibilidad al enunciado y fallos de terminacion hacen el checkpoint no apto como asistente de razonamiento.
- Evaluacion muy limitada: 96 ejemplos sinteticos y 24 pasos de entrenamiento; se requiere prueba independiente antes de cualquier despliegue.
- El recorte de la primera linea del ejemplo solo altera la presentacion, no corrige la salida completa.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0 en adaptador y base, con obligacion de conservar los avisos upstream de Qwen.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB, coherente con un snapshot de investigacion recien publicado.
- No debe usarse en produccion ni como componente de sistemas de decision sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/nano-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
