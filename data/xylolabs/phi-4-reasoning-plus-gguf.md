# Xylolabs/Phi-4-reasoning-plus-GGUF

## Resumen

Phi-4-reasoning-plus-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning-plus, publicadas por Xylolabs para su uso con llama.cpp. El modelo original es un transformer denso de aproximadamente 14.660 millones de parametros, desarrollado por Microsoft Research como parte de la familia Phi-4, orientado especificamente a tareas de razonamiento de varios pasos. Esta publicacion no introduce pesos nuevos: su valor esta en ofrecer una escalera de cuantizaciones calibradas con imatrix, desde Q2_K hasta Q8_0, con evaluacion de divergencia KL frente a la referencia BF16.

El interes practico de esta ficha es doble. Por un lado, permite ejecutar un modelo de razonamiento de casi 15.000 millones de parametros en hardware de consumo, desde tarjetas con 8 GB de VRAM en cuantizaciones agresivas hasta 24 GB en Q8_0. Por otro, la model card documenta con detalle las perdidas de fidelidad de cada nivel de cuantizacion, algo poco habitual y muy util para decidir que fichero desplegar en produccion.

La relevancia actual radica en que los modelos de razonamiento con modo de pensamiento extendido suelen requerir contextos largos y muchas GPU, mientras que estas cuantizaciones acercan ese perfil de capacidad a estaciones de trabajo y equipos personales con llama.cpp, manteniendo licencia MIT tanto en el modelo base como en la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-reasoning-plus de Microsoft) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); repositorio de 77,1 GB |

## Arquitectura y entrenamiento

El modelo base es Phi-4-reasoning-plus, un transformer denso de Microsoft Research entrenado para razonamiento de varios pasos. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo original y no se reproduce aqui. Lo que si se documenta es el proceso de cuantizacion: las ocho variantes se generaron con calibracion imatrix sobre el commit `69baf852` del modelo base y se evaluaron contra una referencia BF16 en formato GGUF.

La innovacion tecnica de esta publicacion es la evaluacion de fidelidad. Para cada cuantizacion se reportan la divergencia KL media y la tasa de acuerdo top-1 frente a BF16, medidas sobre WikiText-2 y sobre prosa reservada. Esto permite cuantificar cuanto se degrada el modelo en cada nivel: Q2_K baja a 83,69% de acuerdo top-1 en WikiText-2, mientras que Q8_0 alcanza 99,05%. La escalera incluye tambien IQ4_XS, una cuantizacion de 4 bits con mezcla de tipos que ofrece un tamano ligeramente inferior a Q4_K_S con mejor KL en WikiText-2 (0,016618 frente a 0,017551).

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de plantilla de chat (tag `conversational`).
- Razonamiento de varios pasos en modo de pensamiento extendido, heredado del modelo base Phi-4-reasoning-plus; el modelo emplea etiquetas think para delimitar el razonamiento interno.
- Razonamiento matematico y resolucion de problemas, capacidad central del modelo base.
- Generacion y explicacion de codigo, coherente con el perfil de la familia Phi-4.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`) y con llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de varios pasos en un portatil con GPU de 8-12 GB usando Q4_K_M (9,06 GB), util para prototipos educativos o herramientas de estudio sin depender de la nube.
- Analisis de documentos largos: con contexto de 32K, Q8_0 en una RTX 4090 permite procesar informes o articulos completos y generar resumenes razonados, manteniendo la maxima fidelidad frente al modelo original.
- Asistente de codigo en estacion de trabajo: Q5_K_M (10,50 GB) ofrece un equilibrio razonable entre calidad (96,86% de acuerdo top-1) y huella de memoria para integrarse en editores o scripts de revision via llama.cpp.
- Despliegue en entornos con GPU de 24 GB: la model card recomienda Q8_0 con contexto de 32K en RTX 4090, 3090 y RTX 5090, lo que facilita servir el modelo en una sola tarjeta de consumo para equipos pequenos.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 permiten a un equipo de infraestructura elegir el fichero adecuado segun su presupuesto de memoria y su tolerancia a la degradacion, sin necesidad de repetir la evaluacion.
- Procesamiento por lotes en servidores H100: Q8_0 con 32K de contexto cabe en 80 GB y permite ejecutar el modelo en llama.cpp para pipelines de generacion de texto donde no se dispone de vLLM o TGI.
- Uso en Apple Silicon: la model card indica que Q8_0 con 32K de contexto funciona en un Mac Studio M5 Max de 128 GB, habilitando razonamiento local en equipos sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Lo que si ofrece es una evaluacion de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,143677 | 83,69% | 0,130583 | 84,62% |
| Q3_K_M | 7,37 GB | 0,039850 | 90,81% | 0,034512 | 91,94% |
| IQ4_XS | 8,19 GB | 0,016618 | 93,95% | 0,013888 | 94,66% |
| Q4_K_S | 8,46 GB | 0,017551 | 93,71% | 0,012843 | 94,75% |
| Q4_K_M | 9,06 GB | 0,014306 | 94,41% | 0,010237 | 95,28% |
| Q5_K_M | 10,50 GB | 0,004569 | 96,86% | 0,003716 | 97,20% |
| Q6_K | 12,03 GB | 0,001739 | 97,81% | 0,002206 | 98,25% |
| Q8_0 | 15,58 GB | 0,000406 | 99,05% | 0,000282 | 99,28% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 6 GB para Q2_K hasta unos 16 GB para Q8_0, sin contar el espacio adicional para el contexto KV segun la longitud de ventana utilizada.
- GPU recomendadas segun la model card: RTX 4090, RTX 3090 y RTX 5090 con Q8_0 y contexto de 32K; RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB) tambien con Q8_0 y 32K.
- Cabe en GPU de consumo: si. Q2_K y Q3_K_M en tarjetas de 8 GB; IQ4_XS y Q4_K_S en 8-10 GB; Q4_K_M y Q5_K_M en 12 GB; Q6_K en 16 GB; Q8_0 en 24 GB.
- Apple Silicon: Q8_0 con 32K de contexto en Mac Studio M5 Max de 128 GB, segun la model card.
- Opciones de despliegue: llama.cpp mediante `llama-cli -hf Xylolabs/Phi-4-reasoning-plus-GGUF:Q4_K_M`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---:|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-GGUF | 14,66 B | 32K | GGUF (8 cuantizaciones) | MIT |
| microsoft/Phi-4-reasoning-plus | 14,66 B | no disponible | safetensors | MIT |
| Otras cuantizaciones GGUF de Phi-4-reasoning-plus | 14,66 B | no disponible | GGUF | segun autor |

La comparativa con modelos de otros desarrolladores (por ejemplo, alternativas de razonamiento de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: Q2_K solo conserva el 83,69% de acuerdo top-1 con BF16 en WikiText-2, lo que puede afectar a tareas de razonamiento sensibles a la precision.
- El modelo base es de razonamiento con modo de pensamiento extendido, lo que implica respuestas mas largas y mayor consumo de tokens; conviene ajustar los limites de generacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se debe asumir un rendimiento multilingue sin verificacion.
- Licencia MIT: permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio por si incluyen avisos adicionales.
- El repositorio ocupa 77,1 GB en total; descargar solo el fichero de cuantizacion necesario.
- No se publican benchmarks de tareas del modelo base en esta ficha; las cifras de KL y top-1 miden fidelidad de cuantizacion, no calidad absoluta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
