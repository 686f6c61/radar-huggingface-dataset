# SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.0bpw es una cuantizacion EXL3 calibrada del checkpoint post-entrenado Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La conversion la firma SourceHat-Labs y su objetivo es reducir el peso del modelo hasta unos 2,82 bits efectivos por parametro para poder servirlo en GPUs de 16 GiB, algo inviable con el checkpoint original en BF16. No se ha aplicado entrenamiento adicional ni modificacion de comportamiento: solo cambia la precision de determinados tensores.

El modelo base declara 35B de parametros totales con 3B activos por token, aunque el recuento real de safetensors de esta conversion es de 27.959.512.211 parametros (unos 27,96B), dato que conviene tener en cuenta al planificar el despliegue. Mantiene la configuracion nativa de contexto de 1.048.576 tokens y el mismo esquema RoPE del original, con atencion lineal en 30 capas y expertos enrutados en 40 capas.

La relevancia de esta ficha es practica: demuestra que un MoE de gran contexto puede caber en una GPU de consumo mediante cuantizacion agresiva con escalas calibradas, a costa de una perdida de calidad que el autor no ha cuantificado. Es una opcion para experimentacion e inferencia local con exllamav3, no una recomendacion para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (qwen4_moe), 30 capas de atencion lineal y 40 capas con expertos enrutados |
| Parametros totales | 27.959.512.211 segun safetensors (el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos; el autor apunta a 262.144 tokens por peticion de texto en el objetivo de 16 GiB |
| Tipos de cuantizacion | EXL3 a 2,819 bpw efectivos; expertos enrutados a 2,0 bpw antes de escalas (2,039 bpw almacenados); cabeza de salida K8; proyecciones QKV, Z y salida en K8 en las 30 capas de atencion lineal; resto de tensores no experto en precision original; tabla Engram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 archivos, 55.935.321.092 bytes) para el runtime exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados en cada una de las 40 capas objetivo, combinado con 30 capas de atencion lineal. La configuracion incluye una tabla Engram nativa en BF16 de 128 tensores, modulos de vision y MTP (multi-token prediction) que esta conversion conserva a precision original. El contexto nativo es de 1.048.576 tokens con RoPE sin modificar.

Esta publicacion no entrena nada: es una conversion de cuantizacion calibrada de un checkpoint ya post-entrenado (el enlace fijado apunta al commit 849378c8db0d4537b7c6731738147378729d8920 de Qwen/Qwen4-35B-A3B). El autor no documenta el dataset de calibracion, el numero de tokens de entrenamiento del modelo original ni las etapas de RLHF o DPO, por lo que esos datos deben consultarse en la model card de Qwen. La innovacion tecnica de esta version es el esquema de precision mixta: expertos a 2 bits con escalas calibradas, proyecciones criticas a K8 y el resto en precision de origen, ademas de la carga bajo demanda de la tabla Engram desde NVMe para no inflar la VRAM.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y codigo: heredados del modelo base Qwen4-35B-A3B; esta conversion no los altera de forma deliberada, pero la cuantizacion a 2 bits puede degradarlos.
- Soporte de contexto largo: hasta 262.144 tokens por peticion en el objetivo de 16 GiB, con techo nativo de 1.048.576 tokens.
- Capacidades multimodales: los pesos de vision se conservan a precision original, aunque el autor no documenta el soporte de imagen en este runtime.
- Multi-token prediction (MTP): los tensores se mantienen, pero no se garantiza que el loader EXL3 los explote.
- Tool calling y uso como agente: no documentado en la informacion disponible; depende del modelo base y del runtime.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de 16 GiB: el objetivo declarado del release permite ejecutar un MoE de ~28B reales en una RTX 4080, 4060 Ti de 16 GB o similar, algo imposible con el checkpoint BF16.
- Procesamiento de documentos largos: con 262.144 tokens por peticion se pueden ingerir contratos, expedientes o bases de codigo completas en una sola pasada sin trocear.
- Analisis de repositorios y generacion de codigo en local: util para entornos con requisitos de privacidad donde no se puede enviar codigo a una API externa.
- Prototipado de asistentes conversacionales: el formato conversacional y la licencia Apache 2.0 permiten iterar sin restricciones de uso comercial.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la degradacion real de un MoE a 2 bpw frente al original en tareas de razonamiento y codigo.
- Experimentacion con atencion lineal y contexto extremo: banco de pruebas para estudiar el comportamiento de las 30 capas lineales con ventanas de cientos de miles de tokens.
- Despliegue en estaciones de trabajo con NVMe: la carga bajo demanda de la tabla Engram desde disco permite separar memoria y almacenamiento en equipos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se evaluaron el ajuste de memoria, la longitud de contexto ni la calidad de esta release.

## Requisitos de hardware

- VRAM objetivo: 16 GiB segun el autor, con 262.144 tokens totales en una peticion de texto y cache entera Q6.
- Pesos en disco: 55,94 GB en 64 safetensors; la tabla Engram en BF16 puede leerse desde NVMe bajo demanda, lo que reduce la VRAM necesaria a costa de latencia de disco.
- GPU de consumo: cabe en RTX 4080, RTX 4060 Ti 16 GB, RTX 4070 Ti Super y similares de 16 GiB; en GPUs de 24 GiB (RTX 3090, 4090) hay margen para caches mayores o contexto mas amplio.
- GPU de datacenter: A100, H100 y L40S son validas, aunque el interes de esta cuantizacion es precisamente el segmento consumer.
- Runtime: exclusivamente exllamav3; se necesita un loader que soporte Qwen4 MoE y el streaming de Engram desde disco. No hay GGUF ni compatibilidad con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; dependen del ancho de banda de la GPU, del disco para Engram y de la longitud de contexto solicitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.0bpw (esta ficha) | ~28B reales / 3B activos | 1.048.576 nativo, 262.144 por peticion en 16 GiB | EXL3 2,82 bpw | Apache 2.0 | Hugging Face, solo exllamav3 |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B activos | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 35B / 3B activos | Segun runtime | 4-8 bits tipicamente | Apache 2.0 | Depende del publicador |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada; la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La cuantizacion a 2 bpw en los 256 expertos de las 40 capas es agresiva; es esperable degradacion en tareas de razonamiento y codigo, aunque el autor no la ha medido.
- El autor declara que no se evaluaron calidad, ajuste de memoria ni longitud de contexto: no hay garantia empirica de que el objetivo de 16 GiB y 262.144 tokens se cumpla en todos los equipos.
- Dependencia total de exllamav3: no hay pesos GGUF ni soporte en vLLM, TGI o llama.cpp, lo que limita el despliegue en infraestructura estandar de servidores.
- La carga de Engram desde NVMe introduce latencia dependiente del almacenamiento y puede degradar el throughput en discos lentos.
- Riesgo de alucinacion inherente al modelo base, no mitigado ni caracterizado en esta release.
- Sesgos del modelo original no documentados en la informacion disponible.
- Diferencias entre el nombre comercial (35B-A3B) y el recuento real de parametros (~28B): conviene verificar el reparto de expertos antes de dimensionar hardware.
- Aunque la licencia es Apache 2.0, el uso comercial exige validar por cuenta propia la calidad tras la cuantizacion, ya que el publicador no ofrece ninguna garantia.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue concreto sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit fijado del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Repositorio del autor: https://huggingface.co/SourceHat-Labs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
