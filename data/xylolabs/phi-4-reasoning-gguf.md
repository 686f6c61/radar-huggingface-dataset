# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Phi-4-reasoning-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning, publicadas por Xylolabs para su uso con llama.cpp. El modelo original es un transformer denso de aproximadamente 14.660 millones de parametros, desarrollado por Microsoft Research como parte de la familia Phi-4, orientado especificamente a tareas de razonamiento de varios pasos. Esta publicacion no entrena un modelo nuevo, sino que distribuye una escalera de cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0, evaluadas contra una referencia BF16 mediante divergencia KL y acuerdo top-1.

La relevancia de esta ficha es practica: permite ejecutar un modelo de razonamiento de casi 15.000 millones de parametros en hardware de consumo, desde tarjetas con 24 GB de VRAM (RTX 4090/3090) hasta estaciones con memoria unificada. La cuantizacion Q4_K_M ocupa 9,06 GB y mantiene un 95,07% de acuerdo top-1 con la referencia en WikiText-2, lo que la convierte en el punto de equilibrio habitual entre calidad y huella de memoria.

El modelo base esta liberado bajo licencia MIT, lo que facilita su uso comercial sin restricciones adicionales. La model card de esta publicacion no documenta los idiomas soportados ni los datos de entrenamiento del modelo original, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning de Microsoft) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (calibrado con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4 de Microsoft, con 14.659.507.200 parametros. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original microsoft/Phi-4-reasoning y no se incluye en la informacion disponible. La orientacion declarada del modelo es el razonamiento de varios pasos, lo que en la practica implica la generacion de cadenas de pensamiento extensas antes de la respuesta final.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion: se han generado ocho variantes GGUF calibradas con imatrix, lo que mejora la preservacion de la calidad frente a cuantizaciones sin calibracion en los niveles bajos. La model card reporta metricas de fidelidad frente a una referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y un corpus de prosa reservado, lo que permite elegir el nivel de cuantizacion con datos objetivos en lugar de estimaciones. No se documentan innovaciones arquitectonicas propias de esta publicacion, ya que se limita a la conversion de formato.

## Capacidades

- Generacion de texto conversacional y de formato largo, con soporte de plantillas de chat.
- Razonamiento de varios pasos: el modelo base esta disenado para producir cadenas de razonamiento antes de la respuesta final (etiquetas think en la model card original).
- Razonamiento matematico y resolucion de problemas, herencia del entrenamiento del modelo base Phi-4-reasoning.
- Generacion y comprension de codigo, segun las capacidades declaradas del modelo base.
- Compatibilidad con endpoints y con el ecosistema llama.cpp, incluida la ejecucion mediante `llama-cli -hf`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de varios pasos mostrando la cadena de razonamiento. La cuantizacion Q5_K_M o superior (97% de acuerdo top-1) es adecuada cuando la precision del razonamiento es critica y se dispone de 10,5 GB o mas de memoria.
- Ejecucion local en estaciones de trabajo con GPU de consumo: con Q4_K_M (9,06 GB) el modelo cabe en una RTX 4090 o 3090 de 24 GB junto con 32K de contexto, lo que permite prototipado y evaluacion sin depender de la nube.
- Analisis de documentos largos: la ventana de 32K tokens permite procesar informes, articulos o expedientes completos en una sola pasada, con la cuantizacion Q8_0 si se busca maxima fidelidad.
- Asistencia a la investigacion y generacion de hipotesis: el modelo puede descomponer preguntas complejas en subproblemas y razonar sobre ellos, util para revision de literatura o exploracion de ideas.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, el codigo y los datos no salen de la maquina, lo que encaja en entornos con restricciones de confidencialidad.
- Despliegue en estaciones Apple Silicon: la tabla de hardware indica que un Mac Studio M5 Max con 128 GB puede ejecutar Q8_0 con 32K de contexto, lo que habilita un puesto de trabajo de razonamiento sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo elegir el nivel de cuantizacion segun su presupuesto de memoria y su tolerancia a la degradacion, sin necesidad de re-evaluar cada variante.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si publica son metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,127839 | 84,05% | 0,117074 | 84,81% |
| Q3_K_M | 7,37 GB | 0,034101 | 91,45% | 0,029508 | 91,85% |
| IQ4_XS | 8,19 GB | 0,013877 | 94,39% | 0,011266 | 94,69% |
| Q4_K_S | 8,46 GB | 0,014195 | 94,56% | 0,011928 | 94,84% |
| Q4_K_M | 9,06 GB | 0,011360 | 95,07% | 0,009634 | 95,48% |
| Q5_K_M | 10,50 GB | 0,003980 | 96,98% | 0,003024 | 97,54% |
| Q6_K | 12,03 GB | 0,001405 | 98,23% | 0,001054 | 98,38% |
| Q8_0 | 15,58 GB | 0,000336 | 99,16% | 0,000248 | 99,11% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 5,92 GB (Q2_K) hasta 15,58 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV, que con 32K tokens requiere varios GB adicionales.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB) con Q8_0 y 32K de contexto; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: si, con Q4_K_M (9,06 GB) o Q5_K_M (10,50 GB) en tarjetas de 16 GB o mas; Q8_0 requiere 24 GB o mas.
- Memoria unificada: Mac Studio M5 Max con 128 GB puede ejecutar Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, cualquier frontend que lo soporte (Ollama, LM Studio, etc.). vLLM y TGI no consumen GGUF de forma nativa en su configuracion estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento de tareas que permitan una comparativa cuantitativa fiable con otros modelos. Se ofrece una comparativa estructural:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---:|---|---|---|
| Phi-4-reasoning (Xylolabs GGUF) | 14,66B | 32K | GGUF | MIT |
| Phi-4-reasoning (Microsoft, original) | 14,66B | no disponible en esta ficha | safetensors | MIT |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo de Microsoft, se recomienda consultar la model card original para advertencias de sesgo y seguridad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas de razonamiento, las cadenas de pensamiento largas pueden contener pasos erroneos que conduzcan a respuestas incorrectas con aparente seguridad.
- La cuantizacion introduce degradacion: Q2_K pierde aproximadamente un 16% de acuerdo top-1 frente a BF16, lo que puede afectar a tareas de razonamiento sensibles; para produccion se recomienda Q4_K_M o superior.
- Idiomas soportados no documentados en esta publicacion; verificar el comportamiento multilingue antes de desplegar en produccion.
- Contexto limitado a 32K tokens segun la tabla de hardware; no se documenta si el modelo base soporta ventanas mayores.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base original para confirmar que la cuantizacion derivada mantiene los mismos terminos.
- El rendimiento real depende del backend de inferencia y de la gestion del contexto KV; los requisitos de memoria de la tabla de hardware asumen pesos mas contexto y no deben interpretarse como minimos absolutos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
