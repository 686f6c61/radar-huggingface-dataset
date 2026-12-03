# QUASAR-QAT/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines. La publica el usuario QUASAR-QAT bajo licencia Apache 2.0, con un enfoque declarado en la model card sobre la calidad de la cuantizacion: el autor afirma que sus ficheros presentan entre un 8 y un 56 % menos de divergencia KL que los de bartowski al mismo tamano, y entre un 6 y un 48 % menos que los de Atomic Chat.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision (pipeline image-text-to-text) y 26.070.385.152 parametros totales segun los safetensors del modelo original. El repositorio GGUF ocupa 178,6 GB e incluye 12 cuantizaciones que van de 7,76 GB (IQ1_S) a 27,82 GB (Q8_0), ademas de dos proyectores de vision (mmproj) en Q8_0 y F16.

La relevancia practica de esta ficha esta en que permite ejecutar un MoE multimodal de ~26B parametros en GPUs de consumo (desde 10-12 GB con IQ1/IQ2) y en Macs con Apple Silicon a partir de 16 GB de memoria unificada, usando cualquier build estandar de llama.cpp desde b12600. Todos los tensores usan tipos de cuantizacion clasicos de GGUF (K-quants e I-quants, sin NVFP4), de modo que ningun tensor cae a CPU por falta de soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M (por defecto), Q4_K_XL, Q5_K_M, Q6_K, Q8_0; proyectores de vision en Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura mixture-of-experts y capacidad multimodal de entrada imagen-texto. La model card del GGUF identifica la arquitectura como MoE y etiqueta el modelo con `inkling2` e `inkling2_loop`, lo que sugiere algun mecanismo de bucle o iteracion interna, aunque el autor no detalla su funcionamiento. El modelo incorpora un proyector de vision separado (`mmproj`) que se distribuye como fichero independiente en Q8_0 (0,35 GB) o F16 (0,64 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o RL posterior. Si se documenta en la model card un parametro de "thinking effort" configurable en la plantilla de chat (rango 0-1) y la recomendacion de fijar un limite de tokens de salida, lo que apunta a un modo de razonamiento con presupuesto de computo ajustable. La cuantizacion se realizo con tipos clasicos de GGUF para garantizar compatibilidad total con llama.cpp estandar en Metal, CUDA, Vulkan y CPU.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" y esfuerzo configurable (0-1) en la plantilla de chat.
- Comprension de imagenes y respuesta en texto (image-text-to-text) mediante el proyector mmproj.
- Razonamiento matematico: GSM8K entre 96,4 y 97,3 en todas las cuantizaciones de 7,8 a 21,8 GB.
- Generacion de codigo: HumanEval+ entre 92,7 y 95,7 y MBPP+ entre 81,0 y 83,6 en las cuantizaciones evaluadas.
- Conocimiento general y experto: MMLU-Pro ~82 y GPQA-D ~80 en las cuantizaciones de 13,6 GB en adelante.
- Seguimiento de instrucciones: IFEval (prompt strict) entre 91,1 y 93,2.
- Compatibilidad con endpoints y plantillas tipo chat (tag `endpoints_compatible`, `--jinja` en llama-server).
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con Q4_K_M (16,61 GB) el modelo cabe en GPUs de 20 GB y en Macs de 32 GB, permitiendo un asistente multimodal completo sin depender de la nube.
- Asistencia sobre capturas y documentos escaneados: el pipeline image-text-to-text con mmproj permite extraer y razonar sobre contenido de imagenes en flujos de digitalizacion de facturas, tickets o formularios.
- Razonamiento matematico y verificacion de calculos: los resultados de GSM8K por encima de 96 en todas las tallas hacen viable su uso como tutor o validador de problemas aritmeticos en entornos educativos.
- Generacion y revision de codigo en local: HumanEval+ superior a 92 permite integrarlo en editores o pipelines de revision previa al commit, ejecutandose en una sola GPU de 24 GB con Q5_K_M o Q6_K.
- Analisis de imagenes tecnicas en soporte de producto: un operador envia una foto de un componente y el modelo describe el estado, identifica etiquetas y sugiere pasos de diagnostico, todo en local para evitar enviar datos a terceros.
- Prototipado de agentes con presupuesto de razonamiento ajustable: el parametro de thinking effort (0-1) permite usar el mismo modelo en modo rapido para tareas simples y en modo profundo para tareas complejas, optimizando coste de inferencia.
- Evaluacion de investigacion sobre cuantizacion: el repositorio publica metricas de divergencia KL y de benchmarks por fichero, lo que lo convierte en un banco de pruebas util para estudiar el impacto de la cuantizacion en modelos MoE multimodales.
- Despliegue en Apple Silicon: con 16 GB de memoria unificada y la cuantizacion IQ2_XXS o Q2_K, el modelo corre integramente en la GPU via Metal, habilitando asistentes privados en portatiles.

## Benchmarks y rendimiento

Resultados publicados en la model card del GGUF: zero-shot, plantilla de chat, thinking effort 0,7, hasta 8.192 tokens por pregunta, misma semilla por pregunta.

| Fichero | Tamano | GSM8K | MMLU-Pro | IFEval (prompt strict) | HumanEval+ | MBPP+ | GPQA-D (5 semillas) |
|---|---|---|---|---|---|---|---|
| Q6_K | 21,83 GB | 96,5 ± 0,5 | 82,1 ± 1,0 | 91,7 ± 1,2 | 93,9 ± 1,9 | 82,5 ± 2,0 | 79,9 ± 2,4 |
| Q5_K_M | 19,37 GB | 96,4 ± 0,5 | 82,0 ± 1,0 | 91,1 ± 1,2 | 93,9 ± 1,9 | 81,0 ± 2,0 | 80,7 ± 2,3 |
| Q4_K_XL | 17,63 GB | 97,0 ± 0,5 | 82,3 ± 1,0 | 91,3 ± 1,2 | 92,7 ± 2,0 | 83,6 ± 1,9 | 80,2 ± 2,4 |
| Q4_K_M | 16,61 GB | 96,7 ± 0,5 | 80,7 ± 1,0 | 92,2 ± 1,2 | 95,7 ± 1,6 | 81,5 ± 2,0 | 80,8 ± 2,2 |
| IQ4_XS | 15,68 GB | 97,3 ± 0,4 | 82,8 ± 1,0 | 91,7 ± 1,2 | 93,3 ± 2,0 | 81,2 ± 2,0 | 80,5 ± 2,3 |
| Q3_K_M | 13,63 GB | 97,0 ± 0,5 | 81,8 ± 1,0 | 93,2 ± 1,1 | 93,3 ± 2,0 | 81,7 ± 2,0 | 79,7 ± 2,4 |

Divergencia KL y velocidad de decodificacion (RTX A6000):

| Fichero | Tamano | KLD wikitext | KLD chat | Same top-1 | tok/s |
|---|---|---|---|---|---|
| IQ1_S | 7,76 GB | 0,1298 | 0,1261 | 85,5 % | 62,4 |
| IQ1_M | 8,02 GB | 0,1183 | 0,1109 | 86,2 % | 62,7 |
| IQ2_XXS | 8,49 GB | 0,0990 | 0,1002 | 86,9 % | 62,1 |
| Q2_K | 9,14 GB | 0,0756 | 0,0779 | 88,9 % | 61,5 |
| IQ3_XXS | 11,66 GB | 0,0271 | 0,0410 | 93,1 % | 59,3 |
| Q3_K_M | 13,63 GB | 0,0159 | 0,0267 | 94,5 % | 59,1 |
| IQ4_XS | 15,68 GB | 0,0095 | 0,0212 | 95,7 % | 57,2 |
| Q4_K_M | 16,61 GB | 0,0079 | 0,0201 | 96,2 % | 56,7 |
| Q4_K_XL | 17,63 GB | 0,0071 | 0,0179 | 96,5 % | 56,5 |
| Q5_K_M | 19,37 GB | 0,0050 | 0,0168 | 96,9 % | 55,4 |
| Q6_K | 21,83 GB | 0,0043 | 0,0153 | 97,4 % | 53,9 |
| Q8_0 | 27,82 GB | 0,0033 | 0,0154 | 97,5 % | 50,5 |

La model card destaca que el fichero IQ1_S de 7,8 GB obtiene 96,9 en GSM8K, el mismo valor que Q8_0 con 3,6 veces mas tamano.

## Requisitos de hardware

- VRAM estimada: de 10 GB (IQ1_S) a 32 GB (Q8_0) para el modelo de texto; el proyector de vision anade 0,35 GB (Q8_0) o 0,64 GB (F16).
- GPU recomendadas: RTX A6000 como referencia de las mediciones publicadas (56,7 tok/s con Q4_K_M); cualquier GPU con 12 GB o mas permite IQ1/IQ2/Q2_K, 16 GB permite IQ3_XXS y Q3_K_M, 20 GB permite IQ4_XS, Q4_K_M y Q4_K_XL, 24 GB permite Q5_K_M y Q6_K, 32 GB permite Q8_0.
- Cabe en GPU de consumo: si, desde tarjetas de 12 GB con las cuantizaciones bajas y hasta 24-32 GB con las altas. En Apple Silicon requiere 16 GB de memoria unificada como minimo y 48 GB para Q8_0.
- Opciones de despliegue: llama.cpp (build b12600 o superior), llama-server con `--jinja`, LM Studio, Ollama 0.40.18 o superior, y descarga directa con `-hf` o `lms get`.
- Latencia y throughput: 62,7 tok/s en IQ1_M y 50,5 tok/s en Q8_0 sobre RTX A6000, segun las mediciones del autor; el autor afirma que la velocidad es equivalente (dentro del 3 %) a las cuantizaciones de bartowski al mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (Q4_K_M, este repo) | ~26,07 B (MoE) | no disponible | Si (vision) | Apache 2.0 | GGUF en HF, llama.cpp, LM Studio, Ollama |
| Inkling-2-Mini (bartowski, mismo tamano) | ~26,07 B (MoE) | no disponible | Si (vision) | Apache 2.0 (heredada) | GGUF en HF; KLD entre 8 y 56 % superior segun el autor |
| Inkling-2-Mini (Atomic Chat, mismo tamano) | ~26,07 B (MoE) | no disponible | Si (vision) | Apache 2.0 (heredada) | GGUF en HF; KLD entre 6 y 48 % superior segun el autor |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada, por lo que no se incluyen comparaciones adicionales.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se publican tasas de alucinacion ni evaluaciones de fidelidad.
- Las cuantizaciones por debajo de Q3_K_M muestran una divergencia KL notablemente superior (0,0756-0,1298 en wikitext frente a 0,0033 en Q8_0) y una coincidencia top-1 de solo 85-89 %, lo que puede degradar tareas sensibles a la precision.
- La longitud de contexto no esta documentada; el autor limita las evaluaciones a 8.192 tokens por pregunta, pero no confirma que ese sea el maximo del modelo.
- No se especifican los idiomas soportados; la model card esta en ingles y no incluye evaluaciones multilingues.
- El modelo base requiere temperatura 1.0 y un limite de tokens de salida; ignorar estos ajustes puede producir respuestas degeneradas o truncadas.
- El modo de razonamiento se controla mediante la plantilla de chat (thinking effort 0-1); un runtime sin soporte de plantilla Jinja puede no aplicarlo correctamente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original en thinkingmachines/Inkling-2-Mini antes de un uso comercial.
- Las metricas de KLD y velocidad comparativas son afirmaciones del autor del repositorio y no se acompanan de una evaluacion independiente en la informacion disponible.
- El repositorio ocupa 178,6 GB; descargar el conjunto completo no es necesario, pero conviene planificar el almacenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Instalador de llama.cpp usado en el ejemplo: https://llama.app/install.sh
- Cuantizaciones de referencia (bartowski): no disponible como enlace directo en la informacion proporcionada
- Cuantizaciones de referencia (Atomic Chat): no disponible como enlace directo en la informacion proporcionada
