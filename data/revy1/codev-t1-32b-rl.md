# revy1/CodeV-T1-32B-RL

## Resumen

CodeV-T1-32B-RL es un checkpoint de ajuste fino con aprendizaje por refuerzo del modelo base Qwen/Qwen3-32B, publicado por el usuario revy1 como parte del trabajo titulado "QiMeng-CodeV-T1: Training EDA-Interactive Models for Multi-Task RTL Design" (ICLR 2027). El modelo esta especializado en generacion de codigo Verilog y diseno RTL (Register Transfer Level), asi como en la invocacion autonoma de herramientas EDA (Electronic Design Automation) y la revision iterativa de disenos a partir de la retroalimentacion de esas herramientas.

La relevancia del modelo radica en su enfoque en un nicho tecnico muy concreto: el diseno de circuitos digitales asistido por IA, donde los modelos generalistas suelen tener un rendimiento limitado. Al partir de un modelo de 32.000 millones de parametros y aplicar un entrenamiento de refuerzo multi-tarea (PAPO RL) de 499 pasos con 7K tareas funcionales y 1K de optimizacion, el modelo busca cubrir generacion de RTL, completado de codigo, optimizacion (lint y PPA, es decir, potencia, rendimiento y area) y revision guiada por feedback de herramientas.

El checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 65,5 GB. El numero de descargas (88) y de likes (0) es bajo, lo que sugiere que se trata de una publicacion reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3-32B (arquitectura del modelo base; detalles especificos de capas no disponibles) |
| Parametros totales | 32B (segun el nombre del modelo y el modelo base Qwen3-32B; alcance del recuento de parametros sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen/Qwen3-32B y se somete a una etapa de ajuste fino mediante aprendizaje por refuerzo multi-tarea denominada PAPO RL (Multi-Task PAPO RL), con 499 pasos de entrenamiento y una mezcla de 7K tareas funcionales y 1K tareas de optimizacion. El model card no detalla la composicion exacta del dataset, el numero total de tokens de entrenamiento ni si se emplearon tecnicas adicionales como DPO o RLHF convencional.

La innovacion tecnica destacable es el caracter interactivo del entrenamiento: el modelo aprende a invocar herramientas EDA de forma autonoma y a revisar sus propios disenos RTL a partir de la retroalimentacion que devuelven esas herramientas. Esto lo diferencia de un ajuste fino supervisado estandar, ya que el refuerzo se aplica sobre un bucle de interaccion con el entorno EDA. No se proporcionan detalles sobre la funcion de recompensa, el algoritmo PAPO ni la infraestructura de entrenamiento.

## Capacidades

- Generacion de codigo RTL en Verilog para disenos digitales.
- Completado de codigo (code completion) en el contexto de RTL.
- Optimizacion de disenos RTL, incluyendo comprobaciones de lint y metricas PPA (potencia, rendimiento y area).
- Invocacion autonoma de herramientas EDA (tool use / function calling orientado a herramientas de diseno electronico).
- Revision iterativa de disenos a partir de feedback de herramientas (feedback-driven revision).
- Razonamiento multi-paso orientado a tareas de diseno de circuitos.
- Capacidades de codigo generales heredadas del modelo base Qwen3-32B (no verificadas especificamente en esta publicacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion automatica de modulos Verilog: el modelo puede producir modulos RTL a partir de una especificacion funcional, lo que acelera el prototipado de bloques digitales en equipos de diseno de hardware.
- Completado de codigo en entornos de edicion RTL: integrado en un IDE o editor, el modelo sugiere lineas y bloques de Verilog coherentes con el contexto del fichero, reduciendo el tiempo de escritura de codigo repetitivo.
- Revision y correccion de disenos RTL mediante feedback de herramientas: el modelo invoca un linter o un simulador, interpreta los errores devueltos y propone una version corregida del codigo, cerrando el bucle de revision sin intervencion manual.
- Optimizacion PPA de circuitos existentes: dado un modulo Verilog que funciona pero no cumple objetivos de area o temporizacion, el modelo puede proponer reescrituras orientadas a mejorar esas metricas.
- Asistente de diseno en pipelines de EDA: el modelo puede integrarse como un agente que orquesta llamadas a herramientas de sintesis, simulacion o lint dentro de un flujo de CI para hardware.
- Generacion de testbenches y verificacion: aunque no se detalla en el model card, el modelo puede emplearse para producir codigo de verificacion y comprobar el comportamiento de modulos RTL generados.
- Formacion y prototipado en entornos academicos: investigadores en diseno de circuitos pueden usar el modelo para explorar variantes de un diseno o para generar ejemplos de codigo RTL de forma rapida.

## Benchmarks y rendimiento

El model card reporta resultados de Pass@1 y Pass@5 en cuatro benchmarks de generacion de RTL:

| Benchmark | Pass@1 | Pass@5 |
|---|---|---|
| CVDP (N=302) | 48,7% | 68,9% |
| VerilogEval v2 CC (N=156) | 80,3% | 87,2% |
| VerilogEval v2 SR (N=156) | 77,2% | 86,5% |
| RTLLM v2 (N=50, VCS) | 77,2% | 88,0% |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks, ni resultados en benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 32B en safetensors, la inferencia en precision completa (bf16/fp16) requiere del orden de 64 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits se reduce aproximadamente a la mitad y a un cuarto respectivamente; estos calculos son estimaciones generales y no datos confirmados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo, cabria esperar despliegue en GPU de clase数据中心 como A100 80GB, H100 o multiples GPU consumer; no confirmado.
- Compatibilidad con GPU consumer: no confirmada. Un modelo de 32B en bf16 no cabe en una RTX 4090 de 24 GB sin cuantizacion; con cuantizacion de 4 bits podria ser viable, pero no hay datos del autor al respecto.
- Opciones de despliegue: no disponibles en la informacion proporcionada. Al ser un checkpoint safetensors basado en Qwen3-32B, seria tecnicamente compatible con frameworks estandar de inferencia (vLLM, TGI, llama.cpp tras conversion a GGUF, Ollama tras conversion), pero el autor no lo documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a modelos alternativos en la informacion proporcionada. Como referencia estructural, el modelo se basa en Qwen/Qwen3-32B, por lo que comparte tamano y arquitectura con ese modelo base, pero no se han publicado comparaciones de rendimiento con el mismo ni con otros modelos especializados en RTL (como CodeV, RTLCoder u otros) en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CodeV-T1-32B-RL | 32B | No disponible | Apache 2.0 | Hugging Face (revy1/CodeV-T1-32B-RL) |
| Qwen/Qwen3-32B (modelo base) | 32B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas especializadas en RTL | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al heredar el modelo base Qwen3-32B, podria arrastrar los sesgos de este, no evaluados en esta publicacion.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir Verilog sintacticamente valido pero funcionalmente incorrecto; el propio diseno del entrenamiento (revision con feedback de herramientas) mitiga parcialmente este riesgo, pero no lo elimina.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el enfoque del modelo es el codigo RTL, por lo que su rendimiento en tareas generales de lenguaje no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base Qwen3-32B tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: el numero de descargas (88) y likes (0) es bajo, y el checkpoint procede de un autor individual (revy1) sin documentacion extensa sobre reproducibilidad, datos de entrenamiento o evaluacion independiente. El alcance del recuento de parametros no esta verificado. Se recomienda validar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- El modelo esta especializado en RTL/Verilog; su uso fuera de ese dominio no esta respaldado por los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/revy1/CodeV-T1-32B-RL
- Coleccion en Hugging Face: https://huggingface.co/collections/revy1/codev-t1-6b2531674f1db1e72dff949b
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
