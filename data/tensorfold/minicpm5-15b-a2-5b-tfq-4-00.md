# TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.00

## Resumen

MiniCPM5-15B-A2.5B-TFQ-4.00 es un checkpoint cuantizado del modelo openbmb/MiniCPM5-15B-A2.5B, publicado por TensorFold. Se trata de una arquitectura Mixture-of-Experts (MoE) con 28 capas de decodificador: una capa densa inicial (L00) y 27 capas MoE (L01 a L27), cada una con 160 expertos enrutados con activacion top-16 y un experto compartido. El modelo base declara 15B parametros totales con 2,5B activos por token, aunque el repositorio safetensors real reporta 1.328.077.024 parametros, dato que no cuadra con la nomenclatura del modelo y que conviene verificar.

La contribucion de esta ficha es la cuantizacion TFQ (TensorFold Quantization) en formato TFP6 v6, que reduce el checkpoint de 30,02 GB en BF16 a 9,58 GB (una reduccion del 68,1%) manteniendo intactos en BF16 los pesos no pertenecientes a las capas MoE: embeddings, lm_head, capa densa, atencion GQA y normalizaciones. Esta pensado para ejecutarse en GPU de 12 GB o Mac con 16 GB de memoria unificada.

Es relevante para desarrolladores que quieran desplegar un modelo MoE de gran tamano en hardware de consumo, aunque la model card no documenta capacidades funcionales ni benchmarks de tareas: solo metricas de fidelidad de la cuantizacion respecto al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas: 1 densa + 27 MoE), atencion GQA con puertas, SwiGLU |
| Parametros totales | 15B segun nomenclatura del modelo base; 1.328.077.024 segun safetensors del repo (dato inconsistente) |
| Parametros activos | 2,5B por token (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 nativo con FLAG_A8_HADAMARD), 2,5 a 6,0 bpw en expertos enrutados; pesos no MoE en BF16 sin tocar; linea completa TFQ 4.50, 4.00, 3.00, 2.50 y 2.00 |
| Idiomas soportados | no disponible (el dataset de calibracion incluye un 22% multilingue, pero no se especifican idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con codec TFQ TFP6 v6 (shards .tffp6 para MoE); no compatible con GGUF ni con llama.cpp estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas de decodificador, atencion GQA con puertas, dimension oculta H=2048 y dimension intermedia I=512, ambas multiplos exactos de 128. Cada capa MoE contiene 160 expertos enrutados con activacion top-16 mas un experto compartido, con enrutadores en FP32. El vocabulario es de 130.560 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de este checkpoint es el metodo de cuantizacion: un codec TFP6 v6 de tipo trellis con enteros con signo de 8 bits, sin tablas de busqueda (zero-LUT) y aritmetica pura de ALU. La asignacion de bits por capa usa un problema de mochila multiple (MCKP) con Jacobiano SwiGLU temperado (power=0,75, floor_frac=0,10), refuerzo de +0,35 bpw en las capas extremas L01 y L27, y water-filling por relacion senal-ruido inversa. La calibracion emplea 1.048.576 tokens diversos en cinco dominios (22% multilingue, 22% codigo, 18% matematicas y cadena de pensamiento, 18% chat y tool calling, 20% prosa FineWeb-Edu), con propagacion cruzada A8 secuencial y LDLQ-H en dos etapas. Los 27 shards MoE estan verificados con XXH64.

## Capacidades

- Generacion de texto conversacional, segun el pipeline text-generation y las etiquetas del repositorio.
- Generacion de codigo, indicada por la etiqueta coding y por el 22% de codigo en el dataset de calibracion.
- Razonamiento matematico y cadena de pensamiento, inferido del 18% de calibracion en math/CoT (no confirmado en la model card).
- Tool calling y function calling, inferido del 18% de calibracion en chat/tool-calling.
- Capacidades multilingues, inferidas del 22% de calibracion multilingue, sin lista de idiomas.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Despliegue en GPU de consumo: el checkpoint de 9,58 GB cabe en una GPU de 12 GB o en un Mac de 16 GB, lo que permite ejecutar un modelo MoE de gran tamano en estaciones de trabajo sin aceleradores de datacenter.
- Prototipado de asistentes conversacionales: el pipeline text-generation y la calibracion en chat permiten montar un chatbot multi-turno local para pruebas de producto antes de escalar a un modelo mayor.
- Generacion de codigo en local: la etiqueta coding y el 22% de calibracion en codigo lo hacen adecuado para autocompletado o generacion de funciones en entornos sin conexion.
- Experimentacion con tool calling: el 18% de calibracion en tool-calling sugiere que puede integrarse en flujos que invocan funciones externas, aunque requiere validacion propia porque no hay benchmarks publicados.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto del codec TFP6 v6 frente al BF16 original mediante las metricas KL y Top-1 publicadas.
- Evaluacion de fidelidad en produccion: las metricas de KL y perplejidad permiten decidir si la perdida de calidad es aceptable antes de sustituir el modelo BF16 por esta version.
- Educacion y demos: el tamano reducido facilita talleres y demostraciones en portatiles con Apple Silicon o GPU de gama media.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16, no resultados en tareas estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Benchmark de fidelidad | Tokens evaluados | KL (gold \|\| cand) | Top-1 | Top-5 | PPL (gold a cand) | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| WikiText-2 64x4K | 262.080 | 0,019172 | 93,87% | 99,925% | 8,8518 a 8,9080 | +0,636% |
| WT2 16x2K | no disponible | 0,019745 | 93,50% | no disponible | no disponible | no disponible |
| 40x4K 5 dominios | no disponible | 0,009553 | 96,30% | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,58 GB de checkpoint (8,93 GiB); con overhead de runtime, se recomienda al menos 12 GB de VRAM.
- GPU recomendadas: cualquier GPU con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100); el autor indica compatibilidad con CUDA y Apple Silicon.
- Cabe en GPU de consumo: si, en modelos de 12 GB o superiores; en Mac, con 16 GB de memoria unificada.
- Opciones de despliegue: el formato TFQ TFP6 v6 requiere el runtime de TensorFold (repositorio TFQ en GitHub); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su forma estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-TFQ-4.00 (este) | 15B totales / 2,5B activos (segun nombre) | no disponible | TFQ TFP6 v6, 9,58 GB | Apache-2.0 | Hugging Face, runtime TFQ |
| MiniCPM5-15B-A2.5B-TFQ-4.50 | idem | no disponible | TFQ TFP6 v6, 10,43 GB | Apache-2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B-TFQ-3.00 | idem | no disponible | TFQ TFP6 v6, 7,89 GB | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | idem | no disponible | safetensors BF16, 30,02 GB | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otras familias; las unicas diferencias documentadas son el tamano y las metricas de fidelidad KL/Top-1 dentro de la propia linea TFQ.

## Limitaciones y advertencias

- El numero de parametros del safetensors (1.328.077.024) no coincide con la nomenclatura de 15B totales; conviene verificar el modelo base antes de usarlo en produccion.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados; el rendimiento real en codigo, matematicas o tool calling no esta validado.
- La cuantizacion introduce perdida de fidelidad: KL de 0,019172 y Top-1 del 93,87% en WikiText-2, con un aumento de perplejidad del 0,636%; en dominios fuera de calibracion la degradacion puede ser mayor.
- El formato TFQ TFP6 v6 requiere un runtime especifico y no funciona con las herramientas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su portabilidad.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar un comportamiento correcto en espanol o en conversaciones largas.
- Riesgo de sesgos y alucinacion: no documentado en la model card; debe evaluarse con pruebas propias.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime TFQ pueden tener condiciones adicionales que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.00
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante TFQ 4.50: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.50
- Variante TFQ 3.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
