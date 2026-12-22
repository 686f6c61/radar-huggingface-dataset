# revy1/CodeV-T1-32B-SFT

## Resumen

CodeV-T1-32B-SFT es un checkpoint de ajuste fino supervisado (SFT) del modelo Qwen3-32B, desarrollado por el usuario revy1 en el marco del trabajo "QiMeng-CodeV-T1: Training EDA-Interactive Models for Multi-Task RTL Design" (ICLR 2027). El modelo esta especializado en diseno de circuitos digitales: generacion de codigo Verilog/RTL, completado de codigo, optimizacion (lint y PPA, es decir, potencia, rendimiento y area) e invocacion autonoma de herramientas EDA con revision guiada por la realimentacion de esas herramientas.

Se trata de un checkpoint de la segunda etapa de entrenamiento (Stage-2 Multi-Task TIR SFT), partiendo de una fase previa de CoT con 87K ejemplos y pasando a un conjunto multi-tarea de 13.5K ejemplos de razonamiento e interaccion con herramientas (TIR, tool-integrated reasoning). Su relevancia radica en cubrir un nicho poco atendido por los modelos generalistas: el flujo de trabajo de diseno RTL, donde el modelo no solo escribe Verilog, sino que tambien ejecuta herramientas de simulacion y sintesis y corrige su propio codigo a partir de los errores devueltos.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, con un tamano de repositorio de 65.5 GB y un recuento de parametros no verificado (el identificador del modelo indica 32B, pero no se ha confirmado). El numero de descargas y likes es muy bajo (5 y 0, respectivamente), lo que sugiere un lanzamiento reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-32B; detalles internos no disponibles) |
| Parametros totales | No verificado (el nombre indica 32B; recuento sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-32B, un transformer denso de la familia Qwen3, y se ajusta mediante SFT en una segunda etapa denominada Stage-2 Multi-Task TIR SFT. El proceso arranca de una fase de chain-of-thought (CoT) con 87K ejemplos y continua con un conjunto multi-tarea de 13.5K ejemplos de razonamiento integrado con herramientas (TIR). La model card no detalla la composicion del dataset, el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; las etiquetas incluyen "reinforcement-learning", pero no se especifica el algoritmo ni la etapa en la que se aplico.

La innovacion tecnica destacable es el enfoque EDA-interactivo: el modelo aprende a invocar herramientas del flujo de diseno electronico (simuladores, linters, herramientas de sintesis) y a usar su salida como realimentacion para revisar el codigo RTL generado. La model card menciona explicitamente "autonomous EDA tool invocation" y "feedback-driven revision" como capacidades entrenadas. No se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo Verilog/RTL multi-tarea: diseno de modulos, testbenches y bloques RTL.
- Completado de codigo (code completion) en el dominio RTL.
- Optimizacion de diseno: lint y mejora de PPA (potencia, rendimiento, area).
- Invocacion autonoma de herramientas EDA (tool calling orientado al flujo de diseno electronico).
- Revision guiada por realimentacion: el modelo corrige su codigo a partir de errores de simulacion o sintesis.
- Razonamiento integrado con herramientas (TIR, tool-integrated reasoning) y cadenas de pensamiento (CoT) heredadas del ajuste.
- Capacidades generales de Qwen3-32B (generacion de texto, codigo, matematicas) presumiblemente conservadas, aunque no se documentan en la model card.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de modulos RTL en produccion: el modelo escribe Verilog a partir de una especificacion funcional y, gracias a su entrenamiento en TIR, puede ejecutar un simulador para validar el resultado y corregir errores antes de entregar el codigo, lo que reduce el ciclo de iteracion manual del ingeniero.
- Revision y correccion de codigo RTL existente: ante un modulo que falla en simulacion, el modelo recibe el log de error como realimentacion y propone una version corregida, aprovechando su capacidad de "feedback-driven revision".
- Optimizacion PPA asistida: el modelo puede analizar un diseno y sugerir cambios orientados a reducir area o mejorar temporizacion, usando herramientas de lint y sintesis para verificar las mejoras.
- Completado de codigo en editores para ingenieros de diseno: integrado como asistente en un IDE, completa bloques RTL y testbenches a partir del contexto del fichero, acelerando la escritura de codigo repetitivo.
- Automatizacion de pipelines EDA: el modelo puede orquestar llamadas a herramientas (simulacion, sintesis, lint) dentro de un flujo automatizado, interpretando las salidas y decidiendo el siguiente paso, lo que encaja con su entrenamiento en invocacion autonoma de herramientas.
- Generacion de testbenches y verificacion: a partir de un modulo RTL, el modelo puede producir testbenches y ejecutarlos para comprobar el comportamiento, usando el bucle de realimentacion entrenado.
- Docencia y formacion en diseno digital: como asistente que explica decisiones de diseno y corrige ejercicios de Verilog con justificacion basada en la salida de herramientas.

## Benchmarks y rendimiento

Resultados publicados en la model card (Pass@1 / Pass@5):

| Benchmark | Pass@1 | Pass@5 |
|---|---|---|
| CVDP (N=302) | 42.5% | 64.6% |
| VerilogEval v2 CC (N=156) | 76.7% | 86.5% |
| VerilogEval v2 SR (N=156) | 72.7% | 86.5% |
| RTLLM v2 (N=50, VCS) | 76.0% | 88.0% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de ~32B en safetensors, la inferencia en precision completa requeriria del orden de 64 GB o mas, y en cuantizacion de 4 bits del orden de 16-20 GB, pero estos valores son estimaciones genericas y no estan confirmados para este checkpoint.
- GPU recomendadas: no disponible. Por tamano, cabria esperar despliegue en A100 80GB, H100 80GB o configuraciones multi-GPU; no se documenta.
- Cabe en GPU de consumo: no disponible. Un modelo de ~32B cuantizado a 4 bits podria caber en GPUs de 24 GB (por ejemplo, RTX 4090), pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: no disponible. El repositorio solo publica safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo base es Qwen/Qwen3-32B; no se dispone de datos de otros modelos especializados en RTL/Verilog para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un ajuste fino de Qwen3-32B, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no disponible; en generacion de RTL, el riesgo de codigo sintacticamente valido pero funcionalmente incorrecto es relevante, aunque no se cuantifica.
- Limitaciones de contexto o idioma: no disponible. No se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el recuento de parametros no esta verificado; el modelo tiene muy pocas descargas (5) y ningun like, lo que sugiere que no ha sido ampliamente validado por la comunidad; la model card no documenta datos de entrenamiento, composicion del dataset ni detalles de la fase de reinforcement learning; el tamano del repositorio (65.5 GB) es elevado para despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/revy1/CodeV-T1-32B-SFT
- Coleccion en Hugging Face: https://huggingface.co/collections/revy1/codev-t1-6b2531674f1db1e72dff949b
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
