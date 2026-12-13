# PoisonousMarkers/verilog-rl-qwen2.5-coder-1.5b-grpo

## Resumen

verilog-rl-qwen2.5-coder-1.5b-grpo es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct orientado a la generacion de codigo Verilog sintetizable. Lo desarrolla el usuario PoisonousMarkers y aplica un pipeline de dos fases: primero un ajuste supervisado (SFT) sobre ejemplos de descripciones funcionales y sus implementaciones, y despues un entrenamiento con aprendizaje por refuerzo GRPO (Group Relative Policy Optimization) cuyo reward es binario: si el modulo generado supera la simulacion con Icarus Verilog contra un testbench, recibe recompensa. Todo el entrenamiento se realizo en una unica GPU RTX 4060 de 8 GB.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only denso) con 1.543.714.304 parametros, contexto nativo de 32.768 tokens heredado del modelo base y licencia Apache 2.0. Su relevancia radica en que demuestra que es posible mejorar de forma medible la generacion de RTL (register-transfer level) con un presupuesto de hardware minimo: el pass@1 en VerilogEval v2 pasa del 10,3 % del base al 24,1 % tras SFT + GRPO, con intervalos de confianza bootstrap del 95 %.

Los pesos publicados corresponden al checkpoint "rl-500", seleccionado sobre un conjunto de validacion y no sobre el benchmark. Es un modelo de nicho, en ingles, pensado para experimentacion e integracion en flujos de diseno de hardware asistido, no para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), denso |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers (fp16, int8, int4 via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y GQA, entrenado originalmente por Alibaba Qwen sobre corpus de codigo y texto. Sobre esa base se aplico primero un ajuste supervisado con pares de especificacion funcional e implementacion Verilog, y despues GRPO: se generan varias muestras por prompt, se simulan con Icarus Verilog contra un testbench y la recompensa es 1 si compila y pasa la simulacion, 0 en caso contrario. La ventaja relativa de cada muestra dentro del grupo se usa para actualizar la politica, sin necesidad de un modelo critico separado.

El pipeline completo (codigo, datos y resultados) esta en el repositorio de GitHub del autor. El entrenamiento cupo en una RTX 4060 de 8 GB, lo que implica tecnicas de ahorro de memoria (probablemente cuantizacion del modelo de referencia y/o gradient checkpointing, aunque la model card no lo detalla). El checkpoint publicado es el "rl-500", elegido por rendimiento en validacion. VerilogEval v2 no se uso ni para entrenamiento ni para seleccion de checkpoint, lo que da cierta garantia de que las cifras del benchmark son honestas.

## Capacidades

- Generacion de modulos Verilog/SystemVerilog-2012 sintetizables a partir de especificaciones en lenguaje natural con formato VerilogEval (modulo llamado `TopModule`).
- Razonamiento sobre logica digital combinacional: conteo de bits, multiplexores, decodificadores, sumadores y operaciones aritmeticas basicas.
- Generacion de logica secuencial simple (registros, contadores), aunque el propio autor advierte que las maquinas de estados siguen siendo un punto debil.
- Soporte de chat multi-turno gracias a la plantilla de Qwen2.5 y al entrenamiento instruct del base.
- Capacidades de codigo general heredadas del base (Python, C, etc.), aunque el ajuste RL puede haber desplazado ligeramente la distribucion hacia Verilog.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion asistida de RTL en prototipado: dado un spec de interfaz y comportamiento, el modelo produce un modulo `TopModule` listo para simular con Icarus Verilog; util para acelerar la escritura de bloques combinacionales pequenos y medianos.
- Educacion en diseno digital: sirve como generador de ejemplos y soluciones de referencia para ejercicios tipo VerilogEval, con la ventaja de que el estudiante puede simular y verificar la salida inmediatamente.
- Integracion en pipelines de CI para hardware: el modelo puede generar candidatos de modulo que un script de CI simula automaticamente; los que pasan el testbench se promueven, los que no se descartan, aprovechando el mismo bucle de recompensa usado en entrenamiento.
- Aumento de datos para entrenamiento de modelos mayores: generar implementaciones Verilog correctas (verificadas por simulacion) para ampliar datasets de SFT o RL en dominios de hardware.
- Pruebas de concepto en entornos con hardware limitado: al caber en 8 GB de VRAM y en fp16 (~3 GB), se puede desplegar en una unica GPU consumer para experimentacion local sin infraestructura cloud.
- Generacion de testbenches auxiliares: aunque el modelo esta entrenado para producir el modulo, su base de codigo le permite tambien redactar testbenches sencillos que el ingeniero puede revisar y completar.
- Automatizacion de tareas repetitivas de traduccion spec-a-RTL en equipos pequenos de diseno, siempre con revision humana y simulacion obligatoria antes de sintesis.

## Benchmarks y rendimiento

Datos publicados por el autor. pass@1 sobre tres semillas de entrenamiento; entre corchetes, intervalos bootstrap del 95 % sobre los problemas. Este repositorio contiene la primera semilla.

| Benchmark | Base | SFT | SFT + GRPO |
|---|---:|---:|---:|
| VerilogEval v2 (152 problemas held-out) | 10,3 % [7,0; 14,0] | 20,9 % [16,0; 26,1] | 24,1 % [18,7; 29,7] |
| Validacion (64 problemas) | 14,5 % [9,5; 20,1] | 47,2 % [37,3; 57,2] | 52,4 % [41,6; 63,1] |

El autor advierte que GRPO aumenta la frecuencia de respuestas correctas en problemas ya alcanzables, pero no resuelve tipos nuevos de problemas, y que las maquinas de estados siguen siendo debiles. Entrenar con disenos mas pequenos no aporto ganancia.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-5 GB para contexto moderado.
- VRAM estimada en int8: alrededor de 1,6 GB de pesos; en int4, unos 0,9 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070); el propio autor entreno en una RTX 4060 de 8 GB.
- Cabe en GPU consumer sin problema; tambien en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM, TGI (el modelo lleva tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera decodificacion interactiva en GPU consumer y alta concurrencia en A100/H100 con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VerilogEval v2 pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| verilog-rl-qwen2.5-coder-1.5b-grpo | 1,54 B | 32.768 | 24,1 % | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54 B | 32.768 | 10,3 % | Apache 2.0 | Hugging Face |
| Modelos especializados en Verilog de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el base es la mas informativa: el ajuste SFT + GRPO mas que duplica el pass@1 en VerilogEval v2. No se dispone en la informacion proporcionada de cifras de otros modelos especializados en Verilog para una comparativa mas amplia.

## Limitaciones y advertencias

- El propio autor senala que GRPO no generaliza a tipos de problema nuevos y que las maquinas de estados siguen siendo un punto debil.
- El codigo Verilog generado no esta verificado hasta que se simula; el modelo puede producir modulos que compilan pero no cumplen el comportamiento especificado.
- Entrenado unicamente en ingles y con el formato de prompt de VerilogEval (modulo `TopModule`); fuera de ese formato el rendimiento puede degradarse.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen2.5-Coder hereda los sesgos del corpus original de codigo y texto.
- Riesgo de alucinacion: alto en especificaciones ambiguas o disenos complejos; la verificacion por simulacion es obligatoria antes de cualquier uso en sintesis o produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion del RTL generado; la responsabilidad de validacion recae en el usuario.
- El checkpoint publicado es una sola semilla ("rl-500"); las cifras medias sobre tres semillas no estan disponibles en este repositorio.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/PoisonousMarkers/verilog-rl-qwen2.5-coder-1.5b-grpo
- Repositorio GitHub (codigo, datos y resultados): https://github.com/PoisonousMarkers/verilog-rl
- Demo en vivo (junto al modelo base): https://huggingface.co/spaces/PoisonousMarkers/verilog-rl-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
