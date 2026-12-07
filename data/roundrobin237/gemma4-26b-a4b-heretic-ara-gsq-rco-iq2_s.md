# RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S

## Resumen

Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S es una cuantizacion GGUF de baja precision del modelo Google Gemma 4 26B A4B IT, un transformer con arquitectura de mezcla de expertos (MoE) desarrollado por Google. El autor de esta version cuantizada es RoundRobin237, que aplica una modificacion denominada Heretic ARA sobre el checkpoint BF16 oficial antes de comprimirlo. El modelo resuelve el problema de desplegar un MoE de 25.233 millones de parametros totales en hardware con recursos limitados, reduciendo el peso de los tensores de texto a 2,75 bits por peso (BPW) de media y generando un archivo GGUF de 8,69 GB.

La relevancia de esta ficha radica en que combina tres tecnicas poco habituales en un mismo artefacto: una cuantizacion de precision mixta guiada por busqueda Gumbel-Softmax (GSQ) y una asignacion inspirada en RCO bajo un presupuesto fijo de bytes, una intervencion de edicion de pesos (Heretic ARA) orientada a reducir rechazos, y un empaquetado en safetensors que conserva los bloques cuantizados nativos. El resultado es un modelo conversacional con capacidad de razonamiento maximo, tool calling y soporte multimodal a traves de un proyector de vision separado.

El modelo base es Gemma 4 26B A4B IT, con licencia Apache 2.0, y esta pensado para generacion de texto y conversacion. Esta variante concreta no incluye el proyector de vision ni el draft MTP en el propio GGUF: ambos deben descargarse del repositorio oficial de ggml-org para habilitar vision y decodificacion especulativa. El repo ocupa 56,5 GB e incluye tanto los GGUF como los shards safetensors empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del modelo base Gemma 4 |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (el nombre A4B sugiere ~4B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (2,75 BPW) e IQ3_S (3,44 BPW), precision mixta con IQ2_XXS, IQ2_XS, IQ2_S, Q2_0, Q3_K, IQ3_S, Q4_0, IQ4_NL, Q5_0, Q6_K, Q8_0, BF16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (principal) y safetensors empaquetados con bloques cuantizados nativos |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de Google, identificado en los tags como `mixture-of-experts` y con 25.233 millones de parametros totales. La nomenclatura A4B del nombre indica que se activan aproximadamente 4.000 millones de parametros por token, aunque este dato no se confirma de forma explicita en la informacion proporcionada. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

Sobre esa base, el autor aplica Heretic ARA, una tecnica de edicion de pesos (abliteration) que modifica 32 tensores de peso: ejecuta una intervencion de rango 16 sobre las proyecciones de salida de atencion y las proyecciones down del MLP compartido en las capas 14 a 29 (indexadas desde cero). El objetivo declarado es reducir la tasa de rechazos preservando las respuestas normales. Los cambios quedan integrados en ambos GGUF.

La cuantizacion emplea una adaptacion local de GSQ (Gumbel-Softmax Search) para optimizar los bloques de expertos en baja precision, seguida de una asignacion inspirada en RCO que elige entre formatos GGUF bajo un presupuesto fijo de bytes, usando el error de calibracion para priorizar las proyecciones mas sensibles. En la variante IQ2_S, 26 de los 30 tensores gate/up de expertos usan IQ2_XXS, mientras que 26 de las 30 proyecciones down usan Q2_0. Los embeddings de tokens se mantienen en Q8_0, ocho proyecciones down compartidas sensibles en BF16 y 392 tensores en F32 (normalizacion y auxiliares).

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento maximo segun las pruebas de validacion del autor.
- Razonamiento multi-paso: las pruebas cubren cuatro turnos consecutivos de razonamiento maximo sobre dominios tecnicos (ESCs de drones, codigo de ESC, CAN automotriz y codigo CAN).
- Generacion de codigo, incluyendo codigo embebido y de sistemas, segun los casos de validacion.
- Soporte de tool calling / function calling, inferido del modelo base IT y del tag `endpoints_compatible`.
- Capacidades de agente y razonamiento multi-paso.
- Vision: soportada mediante un proyector de vision BF16 separado del repositorio ggml-org; el GGUF de texto por si solo no incluye vision. En la prueba de humo con PNG ambos builds identificaron el color correcto.
- Decodificacion especulativa mediante un draft MTP Q8_0 separado; ambos builds aceptaron tokens draft bajo MTP4.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Razonamiento tecnico asistido en dominios de ingenieria: el modelo ha sido validado en turnos consecutivos sobre ESCs de drones y buses CAN automotrices, por lo que encaja en asistentes de diagnostico o documentacion tecnica donde se requiere mantener contexto entre preguntas.
- Generacion de codigo embebido y de sistemas: los casos de validacion incluyen codigo de ESC y codigo CAN, lo que lo hace adecuado para tareas de firmware y protocolos de comunicacion industrial en entornos con GPU de gama media.
- Despliegue en hardware de consumo: con 8,69 GB en IQ2_S, cabe en GPUs consumer de 12 GB o superiores y permite ejecutar un MoE de 25B en estaciones de trabajo sin aceleradores de datacenter.
- Asistente conversacional con tool calling: al ser un modelo IT con tag `endpoints_compatible`, puede integrarse en endpoints compatibles con OpenAI para agentes que invocan funciones externas.
- Analisis de imagenes tecnicas: combinado con el proyector de vision BF16 de ggml-org, sirve para tareas de inspeccion o descripcion de capturas y diagramas, aunque el proyector debe descargarse aparte.
- Servicio de inferencia de bajo coste con decodificacion especulativa: usando el draft MTP Q8_0 bajo MTP4 se reduce la latencia por token en despliegues con llama.cpp o motores compatibles con Gemma 4 GGUF.
- Investigacion sobre abliteration y cuantizacion extrema: el modelo es util como caso de estudio para medir el impacto de Heretic ARA y de la asignacion GSQ/RCO en la calidad de un MoE comprimido a 2,75 BPW.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta validacion cualitativa: cuatro turnos consecutivos de razonamiento maximo en ocho configuraciones por build, sin texto roto ni repeticion desbocada, y una prueba de humo de vision con identificacion correcta de color en PNG.

## Requisitos de hardware

- VRAM estimada para IQ2_S: aproximadamente 9-10 GB incluyendo overhead de contexto; el archivo GGUF pesa 8.689.685.440 bytes (8,69 GB).
- VRAM estimada para IQ3_S: aproximadamente 11-12 GB; el archivo pesa 10.866.062.016 bytes (10,87 GB).
- GPU consumer: IQ2_S cabe en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; IQ3_S requiere 12 GB o mas y deja poco margen en tarjetas de 12 GB.
- GPU de datacenter: A100, H100 y L40S ejecutan ambas variantes con holgura y permiten contextos largos y lotes mayores.
- Despliegue: llama.cpp y motores con soporte de Gemma 4 GGUF; Ollama si incorpora soporte del modelo base; vLLM y TGI solo si aceptan el formato GGUF o los safetensors empaquetados (estos ultimos requieren un lector consciente de GGML/GGUF y no cargan con el loader estandar de Transformers).
- Vision y decodificacion especulativa: requieren descargar el proyector BF16 y el draft MTP Q8_0 del repositorio ggml-org/gemma-4-26B-A4B-it-GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones numericas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S | 25,23B totales (MoE) | no disponible | GGUF IQ2_S / IQ3_S | Apache 2.0 | Hugging Face, 691 descargas |
| google/gemma-4-26B-A4B-it (base) | 25,23B totales (MoE) | no disponible | BF16 original | Apache 2.0 | Hugging Face oficial |
| ggml-org/gemma-4-26B-A4B-it-GGUF | 25,23B totales (MoE) | no disponible | GGUF estandar | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema Gemma 4 porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con otros MoE de tamano similar. La diferencia principal frente al GGUF oficial de ggml-org es la combinacion de Heretic ARA y la asignacion GSQ/RCO, que produce un archivo mas pequeno (8,69 GB frente a las cuantizaciones estandar) a costa de mayor perdida de precision en los expertos.

## Limitaciones y advertencias

- La cuantizacion a 2,75 BPW es agresiva: 26 de 30 tensores gate/up de expertos usan IQ2_XXS, lo que puede degradar tareas de conocimiento fino y matemáticas complejas.
- La edicion Heretic ARA modifica 32 tensores con el objetivo de reducir rechazos; el autor no publica mediciones de tasa de rechazo para estas dos cuantizaciones finales, por lo que el efecto real no esta cuantificado.
- Riesgo de alucinacion inherente a un modelo de 25B comprimido a 2 bits por peso; no hay evaluaciones de fidelidad factual en la informacion disponible.
- Los safetensors empaquetados no cargan con el loader estandar de Transformers: requieren un lector consciente de GGML/GGUF y el script restore_gguf.py para reconstruir el GGUF.
- El GGUF de texto no incluye vision ni draft MTP; sin los archivos separados de ggml-org no hay multimodalidad ni decodificacion especulativa.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Longitud de contexto no disponible; conviene verificar el limite real en el motor antes de usarlo en produccion con documentos largos.
- La licencia Apache 2.0 del modelo base aplica, pero el autor no detalla condiciones adicionales sobre la modificacion Heretic ARA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GGUF oficial de ggml-org: https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF
- Heretic ARA (codigo): https://github.com/p-e-w/heretic/tree/cd315cbceb0232755a1e4402ac42a5ffb10398e1
- GSQ (IST-DASLab): https://github.com/IST-DASLab/GSQ
- RCO (IST-DASLab): https://github.com/IST-DASLab/RCO
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
