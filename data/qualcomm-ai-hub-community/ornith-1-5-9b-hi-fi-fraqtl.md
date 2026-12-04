# qualcomm-ai-hub-community/Ornith-1.5-9B-Hi-Fi-fraQtl

## Resumen

Ornith-1.5-9B-Hi-Fi-fraQtl es una cuantizacion GGUF del modelo base Ornith-1.5-9B, desarrollado originalmente por ornith-ai y convertido a formatos de 4 bits por el contribuidor fraQtl bajo el espacio de nombres qualcomm-ai-hub-community. El modelo resuelve un problema concreto: ofrecer una version de 4 bits que iguale o supere la precision del modelo original en tareas de tool calling, algo que las cuantizaciones convencionales suelen degradar. Con 8.953.803.264 parametros (aproximadamente 9B) y un tamano de fichero de 5,6 GB para la variante Q4_K_M, esta pensado para inferencia en dispositivos de borde y en GPUs de consumo.

La innovacion principal es el uso de redondeo GPTQ ponderado por Hessiano en lugar del redondeo al vecino mas cercano, con una matriz de importancia derivada de conversaciones de chat y uso de herramientas renderizadas con la plantilla de chat propia de Ornith. Se distribuyen dos ficheros: uno Q4_K_M para llama.cpp, Ollama y LM Studio, y otro Q4_0 optimizado para la NPU Hexagon de Snapdragon con el backend Hexagon de llama.cpp.

La relevancia actual radica en que el modelo base esta disenado para tool calling, y esta cuantizacion demuestra que es posible reducir el peso a la mitad sin perder capacidad de invocacion de funciones. En el benchmark BFCL v4 live, el fichero Q4_K_M obtiene 1.639 puntos frente a los 1.637 del modelo original en bf16, y reduce en un 38 % las respuestas correctas del original que la cuantizacion rompe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de texto, segun la model card) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5.629.109.184 bytes) y Q4_0 para NPU Hexagon (5.482.832.640 bytes) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Ornith-1.5-9B en la informacion proporcionada. La model card de esta cuantizacion se centra en el proceso de conversion y no describe la arquitectura del transformer original, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El proceso de cuantizacion si esta documentado con detalle. Se aplica redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) en lugar del redondeo al vecino mas cercano, usando una matriz de importancia construida a partir de una mezcla de calibracion de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat de Ornith. Para el fichero Q4_K_M se conserva el mapa de tipos por tensor del fichero original de ornith-ai (0 discrepancias de tipo sobre 250 tensores fijados), eliminando el bloque de prediccion del siguiente token que llama.cpp no utiliza. Para el fichero NPU Q4_0 se emplean unicamente tipos soportados por Hexagon, elevando un numero reducido de tensores a Q8_0 dentro del presupuesto de bytes de bartowski. Se probo una correccion de escala hacia el original que fue descartada por su guarda preestablecida, ya que el texto general se desviaba mas de lo permitido.

## Capacidades

- Generacion de texto conversacional, segun el pipeline text-generation y la etiqueta conversational.
- Tool calling y function calling: capacidad central del modelo base, validada con el benchmark oficial BFCL v4 live sobre 2.251 prompts, incluyendo llamadas simples, multiples, paralelas y paralelas multiples.
- Deteccion de irrelevancia: el modelo sabe cuando no debe invocar una herramienta, con 609 aciertos en el fichero Q4_K_M frente a 607 del original.
- Razonamiento y conocimiento general: evaluado con MMLU-Pro (12.032 preguntas) y GSM8K (1.319 problemas matematicos).
- Seguimiento de instrucciones: evaluado con IFEval strict (541 prompts).
- Generacion de codigo: evaluado con EvalPlus (563 problemas).
- Ejecucion en dispositivo de borde: soporte de la NPU Hexagon de Snapdragon 8 Elite Gen 6 mediante el backend Hexagon de llama.cpp.
- No se dispone de informacion sobre capacidades multimodales, de audio o de modo thinking explicito mas alla de la mencion "thinking off" en las evaluaciones.

## Casos de uso

- Agentes de tool calling en produccion: el modelo esta entrenado y evaluado especificamente para invocar funciones, con 1.639 puntos en BFCL v4 live. Se integraria en pipelines donde un agente debe decidir que herramienta llamar, con que argumentos y cuando abstenerse, con un coste de memoria de 5,6 GB en Q4_K_M.
- Asistentes en dispositivos moviles con Snapdragon: el fichero Q4_0 para NPU Hexagon permite ejecutar el modelo en un telefono con Snapdragon 8 Elite Gen 6 a 14,33 tokens por segundo en decodificacion y 993 tokens por segundo en prefill, sin operaciones rechazadas por la NPU. Adecuado para asistentes locales que no envian datos a la nube.
- Automatizacion de atencion al cliente con invocacion de herramientas: el modelo puede gestionar conversaciones multi-turno y decidir cuando consultar un sistema de ticketing, un CRM o una base de conocimiento, gracias a su capacidad de tool calling y a su deteccion de irrelevancia (609 aciertos sobre 607 del original).
- Generacion de codigo en entornos con recursos limitados: con 392 aciertos en EvalPlus en Q4_K_M, puede emplearse para autocompletado o generacion de funciones en portatiles con GPU de consumo, desplegado via llama.cpp u Ollama.
- Razonamiento y respuesta a preguntas sobre conocimiento general: los 5.714 puntos en MMLU-Pro en Q4_K_M (superiores a los 5.594 del Q4_K_M de ornith-ai) lo hacen util para asistentes de documentacion tecnica o bases de conocimiento internas.
- Evaluacion de instrucciones en asistentes virtuales: los 373 aciertos en IFEval strict indican un seguimiento de instrucciones fiable para tareas de formato, restricciones de longitud y transformaciones de texto.
- Despliegue en entornos de borde sin GPU dedicada: el formato GGUF y el soporte de llama.cpp permiten ejecutarlo en CPU en estaciones de trabajo o mini-PC, con un fichero de 5,6 GB que cabe en memoria RAM de 8 GB o superior.

## Benchmarks y rendimiento

Resultados de BFCL v4 live (2.251 prompts, greedy, thinking off):

| Fichero | Bytes | Total | Llamadas a herramientas | Sabe cuando no llamar | Respuestas del original rotas |
|---|---|---|---|---|---|
| Original bf16 (ornith-ai/Ornith-1.5-9B) | no disponible | 1.637 | 1.016 | 607 | no aplica |
| ornith-ai Q4_K_M | 5.780.090.816 | 1.564 | 1.005 | 545 | 162 |
| fraQtl Q4_K_M (este repo) | 5.629.109.184 | 1.639 | 1.016 | 609 | 101 |
| bartowski Q4_0 | 5.482.832.768 | 1.531 | 1.000 | 517 | 209 |
| fraQtl NPU Q4_0 (este repo) | 5.482.832.640 | 1.628 | 1.001 | 613 | 125 |

Resultados de precision (thinking off, greedy, correccion de Holm sobre 12 tests pareados):

| Benchmark | fraQtl Q4_K_M | ornith-ai Q4_K_M | fraQtl NPU Q4_0 | bartowski Q4_0 |
|---|---|---|---|---|
| MMLU-Pro (12.032) | 5.714 | 5.594 | 5.611 | 5.446 |
| GSM8K (1.319) | 1.221 | 1.205 | 1.218 | 1.192 |
| IFEval strict (541) | 373 | 353 | 369 | 368 |
| EvalPlus (563) | 392 | 387 | 370 | 366 |

Diferencias pareadas significativas: MMLU-Pro mejora +1,0 punto en Q4_K_M (Holm p = 0,012) y +1,37 puntos en NPU Q4_0 (Holm p = 0,0006). GSM8K, IFEval y EvalPlus no muestran diferencia significativa, es decir, no hay perdida. En BFCL, la diferencia frente a ornith-ai Q4_K_M es de +75 puntos totales (cota inferior unilateral del 95 %: +47,6), con +11 llamadas y +64 rechazos correctos.

Rendimiento en Snapdragon 8 Elite Gen 6 (SM8975) con backend Hexagon:

| Fichero | Decodificacion (tok/s) | Prefill (tok/s) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| bartowski Q4_0 | 14,29 | 1.000 | 0 |
| fraQtl NPU Q4_0 | 14,33 | 993 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB para el fichero Q4_K_M y 5,5 GB para el fichero NPU Q4_0, mas el overhead de la ventana de contexto y del runtime de llama.cpp.
- GPU recomendadas: no se especifican en la model card. Por tamano, cabe en GPUs de consumo con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o RTX 4090. En GPUs de datacenter como A100 o H100 se puede ejecutar con holgura, aunque el modelo esta orientado a borde.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (incluido llama-cli con descarga directa desde Hugging Face), Ollama, LM Studio y el backend Hexagon de llama.cpp para la NPU de Snapdragon.
- Latencia y throughput: en Snapdragon 8 Elite Gen 6, 14,33 tok/s de decodificacion y 993 tok/s de prefill con el fichero NPU Q4_0. No se proporcionan datos de throughput en GPU.
- Comando de inicio rapido: `llama-cli -hf fraQtl/Ornith-1.5-9B-Hi-Fi-GGUF:Q4_K_M -p "Explain what a hash map is in two sentences."`

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 live | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B original (bf16) | 8.953.803.264 | no disponible | 1.637 | no disponible | MIT | safetensors |
| ornith-ai Ornith-1.5-9B Q4_K_M | 8.953.803.264 | no disponible | 1.564 | 5.594 | MIT | GGUF |
| fraQtl Ornith-1.5-9B Hi-Fi Q4_K_M | 8.953.803.264 | no disponible | 1.639 | 5.714 | MIT | GGUF |
| bartowski Ornith-1.5-9B Q4_0 | 8.953.803.264 | no disponible | 1.531 | 5.446 | MIT | GGUF |
| fraQtl Ornith-1.5-9B NPU Q4_0 | 8.953.803.264 | no disponible | 1.628 | 5.611 | MIT | GGUF |

No se dispone de datos de benchmark de otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara explicitamente que el alcance de la evaluacion es limitado: un unico build de cada fichero, una sola ejecucion por test de precision, thinking off y solo modelo de texto. Los resultados no deben extrapolarse a otras configuraciones.
- La velocidad en dispositivo solo se midio para el fichero NPU Q4_0; no hay datos de rendimiento del fichero Q4_K_M en hardware concreto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- El modelo base no esta descrito en la informacion disponible, por lo que se desconoce su composicion de datos de entrenamiento y posibles sesgos heredados.
- Las diferencias de rendimiento en dispositivo entre el fichero NPU Q4_0 y bartowski Q4_0 estan dentro del ruido entre ejecuciones (14,33 frente a 14,29 tok/s), por lo que no debe interpretarse como una mejora de velocidad.
- La correccion de escala hacia el original no se aplico porque su guarda preestablecida detecto una desviacion excesiva en texto general; esto implica que puede haber diferencias de distribucion respecto al modelo original en dominios fuera de los evaluados.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base ornith-ai/Ornith-1.5-9B, ya que la model card solo declara la licencia de esta cuantizacion.
- El fichero Q4_0 para NPU solo es compatible con el backend Hexagon de llama.cpp y con hardware Snapdragon soportado; no es un fichero universal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Ornith-1.5-9B-Hi-Fi-fraQtl
- Repositorio canonico del contribuidor: https://huggingface.co/fraQtl/Ornith-1.5-9B-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Cuantizacion Q4_K_M de ornith-ai: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Referencia del metodo GPTQ: Frantar et al., 2022 (no se proporciona URL en la informacion disponible)
- llama.cpp y backend Hexagon: no se proporciona URL en la informacion disponible
