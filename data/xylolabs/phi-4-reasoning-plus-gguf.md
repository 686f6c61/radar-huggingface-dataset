# Xylolabs/Phi-4-reasoning-plus-GGUF

## Resumen

Phi-4-reasoning-plus-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo microsoft/Phi-4-reasoning-plus, publicado por Xylolabs para su uso con llama.cpp y otros motores compatibles con el formato GGUF. El modelo base es un transformer denso de aproximadamente 14.660 millones de parametros, orientado a tareas de razonamiento y generacion de texto conversacional, con un enfoque particular en modos de pensamiento extendido.

El repositorio ofrece un rango completo de cuantizaciones que va desde Q2_K (5,92 GB) hasta Q8_0 (15,58 GB), calibradas con imatrix para minimizar la perdida de calidad frente a la referencia en BF16. Esta es su relevancia principal: permite ejecutar un modelo de razonamiento de ~14,7B en GPUs de consumo de 24 GB o en Apple Silicon con hasta 32K de contexto, algo inviable con los pesos originales en BF16.

El autor mantiene el repositorio con actualizaciones recientes y publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que facilita al desarrollador elegir el nivel de cuantizacion segun sus restricciones de memoria y tolerancia a perdida de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 (~14,7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 32K segun el autor (con Q8_0 en 24 GB+ o Apple Silicon) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 77,1 GB |
| Descargas | 2.943 |
| Revision del modelo base | 69baf852 |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning-plus, un transformer denso de ~14,7B de parametros especializado en razonamiento. La informacion proporcionada no detalla la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; esos datos deben consultarse en la model card del modelo base de Microsoft.

La contribucion tecnica de este repositorio es la cuantizacion con calibracion imatrix, que ajusta los factores de cuantizacion usando estadisticas de activacion sobre un corpus de calibracion. El autor reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que permite cuantificar la degradacion de cada nivel. Las cuantizaciones Q4_K_M y superiores mantienen un acuerdo top-1 por encima del 94% en WikiText-2, y Q8_0 supera el 99%.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento multi-paso y modo de pensamiento extendido (el modelo base emplea etiquetas think para estructurar la cadena de razonamiento).
- Resolucion de problemas matematicos y de logica, segun el enfoque del modelo base Phi-4-reasoning-plus.
- Generacion y comprension de codigo (capacidad heredada del modelo base; no se detalla en esta ficha).
- Compatibilidad con endpoints de inferencia y con llama.cpp.
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo de razonamiento en estaciones de trabajo con GPU de 24 GB: usar Q4_K_M (9,06 GB) o Q5_K_M (10,50 GB) con llama.cpp permite mantener el modelo en VRAM junto con contexto extendido, con una perdida de acuerdo top-1 inferior al 6% frente a BF16.
- Despliegue en Apple Silicon: el autor indica que Q8_0 cabe en Macs con memoria unificada suficiente y soporta hasta 32K de contexto, lo que habilita asistentes de razonamiento locales sin conexion.
- Prototipado rapido de agentes conversacionales: el formato GGUF y la integracion con llama-cli (`llama-cli -hf Xylolabs/Phi-4-reasoning-plus-GGUF:Q4_K_M`) permiten levantar un endpoint local en minutos para pruebas de prompts y cadenas de razonamiento.
- Evaluacion de trade-offs de cuantizacion: las metricas KL y top-1 publicadas por el autor permiten a un equipo de investigacion seleccionar la cuantizacion optima para su presupuesto de memoria sin recompilar ni recalibrar.
- Generacion de contenido tecnico y explicaciones paso a paso: el modo de razonamiento del modelo base es adecuado para tareas que requieren descomposicion explicita, como tutoriales, analisis de problemas o resumenes estructurados.
- Integracion en pipelines de CI/CD para pruebas de regresion de prompts: al ser un GGUF ligero y determinista en modo greedy, puede usarse como modelo de referencia en tests automatizados de calidad de respuestas.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a la referencia BF16 en GGUF) sobre WikiText-2 y prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,143677 | 83,69% | 0,130583 | 84,62% |
| Q3_K_M | 7,37 GB | 0,039850 | 90,81% | 0,034512 | 91,94% |
| IQ4_XS | 8,19 GB | 0,016618 | 93,95% | 0,013888 | 94,66% |
| Q4_K_S | 8,46 GB | 0,017551 | 93,71% | 0,012843 | 94,75% |
| Q4_K_M | 9,06 GB | 0,014306 | 94,41% | 0,010237 | 95,28% |
| Q5_K_M | 10,50 GB | 0,004569 | 96,86% | 0,003716 | 97,20% |
| Q6_K | 12,03 GB | 0,001739 | 97,81% | 0,002206 | 98,25% |
| Q8_0 | 15,58 GB | 0,000406 | 99,05% | 0,000282 | 99,28% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio remite a un archivo BENCHMARKS.md con comparativas adicionales frente a otros repositorios de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~6 GB (Q2_K) hasta ~16 GB (Q8_0) solo para pesos; anadir KV cache segun contexto (el autor indica hasta 32K de contexto con Q8_0 en 24 GB+).
- GPU recomendadas: GPUs de 24 GB o mas (RTX 3090, RTX 4090, A5000, L4, A10G) para Q6_K y Q8_0 con contexto extendido; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, T4) para Q4_K_M o Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q8_0 y hasta 32K de contexto segun el autor; en GPUs de 12-16 GB con cuantizaciones Q4/Q5.
- Apple Silicon: soportado, con Q8_0 y hasta 32K de contexto en Macs con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui, entre otros).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-GGUF | ~14,7B | hasta 32K | GGUF (Q2_K–Q8_0) | MIT | Cuantizaciones imatrix con metricas KL publicadas |
| microsoft/Phi-4-reasoning-plus | ~14,7B | no disponible en esta ficha | safetensors (BF16) | MIT | Modelo base original; requiere mas memoria |
| Otras cuantizaciones GGUF de Phi-4-reasoning-plus | ~14,7B | depende del runtime | GGUF | MIT | El autor incluye comparativas en BENCHMARKS.md |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otros fabricantes (por ejemplo, Qwen o Llama de tamano similar) en terminos de rendimiento o benchmarks de tareas.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: Q2_K y Q3_K_M muestran un acuerdo top-1 claramente inferior (83,69% y 90,81% en WikiText-2), por lo que no se recomiendan para tareas sensibles a la fidelidad.
- Riesgo de alucinacion inherente al modelo base; las cuantizaciones agresivas pueden incrementarlo.
- Los idiomas soportados no estan documentados en la informacion disponible; no se garantiza un rendimiento multilingue uniforme.
- La licencia MIT del repositorio de cuantizacion debe verificarse contra la licencia del modelo base microsoft/Phi-4-reasoning-plus antes de uso comercial en produccion.
- El contexto maximo de 32K se indica para Q8_0 en hardware de 24 GB+ o Apple Silicon; en cuantizaciones menores o hardware mas limitado el contexto efectivo puede reducirse.
- No se documentan capacidades de tool calling, vision ni audio; no asumir su disponibilidad.
- El repositorio tiene 0 likes y un numero moderado de descargas (2.943); conviene validar la calidad de las cuantizaciones en el caso de uso concreto antes de adoptarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF/blob/main/NOTICE
