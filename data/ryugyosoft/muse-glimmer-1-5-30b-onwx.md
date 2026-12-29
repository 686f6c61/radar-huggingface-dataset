# ryugyosoft/Muse-Glimmer-1.5-30B-onwx

## Resumen

Muse Glimmer 1.5 30B onwx es una conversión no oficial del modelo Meta Muse-Glimmer-1.5-30B, realizada por ryugyosoft, para ejecutarse en la NPU AMD XDNA2 integrada en procesadores AMD Ryzen AI (series Ryzen AI Max y Ryzen AI 300). El modelo mantiene la arquitectura original de 52 capas y 30.000 millones de parámetros, sin mezcla de expertos (MoE), y se distribuye en formato int4 con GPTQ para caber en la memoria de un PC con 18 GB libres.

Su relevancia radica en que permite ejecutar un modelo de 30.000 millones de parámetros en un portátil o mini-PC con NPU AMD, sin GPU dedicada, con velocidades de generación de entre 5 y 26 tok/s según la tarea y mediante un decodificador especulativo (DFlash 2) que agrupa 16 verificaciones por paso. Incluye programas NPU precompilados, un servidor con API compatible con OpenAI en `http://127.0.0.1:8100/v1` y una interfaz de chat en la aplicación onwx, que requiere la versión 2.6.0 o superior. Los idiomas confirmados son japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas; una de cada 4 capas atiende el contexto completo y el resto los últimos 2.048 tokens |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (la longitud nativa del modelo base era 1.048.576; medidas de velocidad hasta 32K) |
| Tipos de cuantizacion | int4 con escalas y mínimos en bf16 cada 128 entradas, calibrado con GPTQ; LM head en int4; embeddings en bf16 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Blobs propios `.wgt` (int4, disposición para NPU), `embed.bf16`, planes NPU compilados y modelo borrador `dflash/` en int4; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Meta Muse-Glimmer-1.5-30B: una pila de 52 capas transformer cerrada sobre sí misma, en la que una de cada cuatro capas atiende al contexto completo y las restantes solo a los últimos 2.048 tokens. Este diseño híbrido de atención limita el crecimiento de memoria con la longitud del contexto y encaja con la ventana usada para el procesamiento de prompts. La conversión ha mantenido las 52 capas y ha cuantizado las matrices y la atención a int4, dejando las embeddings en bf16.

La inferencia se reparte entre la NPU y la CPU: la NPU (32 motores de IA) ejecuta las multiplicaciones de matrices y la atención en bloques de 1.024 y 512 tokens para el prompt, y la CPU asume normalizaciones, activaciones, puertas, muestreo y la atención del pequeño modelo borrador (unos 0,5 ms). El decodificador especulativo DFlash 2 (modelo borrador Muse-Glimmer-1.5-30B-assistant, 1,7 GB en int4) propone los siguientes 15 tokens en unos 45 ms y el modelo principal verifica 16 posiciones de una vez en unos 320 ms, frente a unos 310 ms para verificar un solo token. No consta información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, que dependen del modelo base y no se documentan en la ficha.

## Capacidades

- Generación de texto en japonés e inglés y conversación multirrorturno.
- Razonamiento y matemáticas, con modo de pensamiento obligatorio y control de la cantidad de razonamiento.
- Generación de código.
- Soporte de tool calling (llamadas a funciones): la ficha reporta velocidades específicas para esta tarea.
- Tareas de resumen en inglés.
- Decodificación especulativa opcional mediante DFlash 2, desactivable con la variable de entorno `ONWX_DFLASH=0`.
- Procesamiento de prompts largos por bloques (1.024 y 512 tokens) con solapamiento entre CPU y NPU.
- API compatible con OpenAI en local (`http://127.0.0.1:8100/v1`) para integrar el modelo en aplicaciones externas.
- Sin capacidad de visión: la ficha indica explícitamente que no lee imágenes.

## Casos de uso

- Atención al cliente automatizada en japonés e inglés: el modelo mantiene conversaciones de varios turnos con una ventana de 131.072 tokens y soporte de tool calling, por lo que puede consultar sistemas externos (estado de pedidos, catálogo) desde la API OpenAI compatible.
- Asistente de resumen de documentos en inglés: con velocidades de 8-10 tok/s en resumen y 402-449 tok/s de lectura de prompt, un documento de varios miles de tokens se resume en segundos.
- Generación de código asistida en portátiles con NPU AMD: el código se genera a 12-18 tok/s y puede servirse mediante la API local a editores o plugins sin depender de la nube.
- Automatización de flujos con llamadas a herramientas: es el caso más rápido reportado (23-26 tok/s), adecuado para pipelines donde el modelo decide qué función invocar y con qué argumentos.
- Razonamiento matemático revisado paso a paso: con modo de pensamiento obligatorio y unos 10-14 tok/s en matemáticas, sirve para resolver problemas donde la explicación del proceso importa más que la latencia.
- Procesamiento de contexto largo en local: la atención híbrida (una capa completa cada cuatro) limita el consumo de memoria en contextos de hasta 32K tokens medidos, útil para analizar registros o expedientes extensos.
- Influencia en entornos privados o de oficina: al ejecutarse completamente en la NPU local y sin conexión, permite tareas con datos confidenciales que no pueden salir de la máquina.

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---|---|
| KL frente a BF16 original | ≈ 0,035 | 8 textos, 1.046 posiciones, en datos distintos a la calibración |
| Coincidencia de token más probable | ≈ 94 % | Misma evaluación |
| Prompts: lectura (1K / 2K / 4K / 8K / 16K / 32K) | 440 / 449 / 427 / 414 / 402 / 377 tok/s | Ryzen AI Max+ 395, onwx 2.6.0 |
| Generación, matemáticas | ≈ 10-14 tok/s (hasta ≈ 17 con temperatura 0) | 200 tokens por muestra, 3 semillas, temperatura 1,0 (top_p 0,95, top_k 64) |
| Generación, código | ≈ 12-18 tok/s (≈ 15 con temperatura 0) | Mismas condiciones |
| Generación, resumen en inglés | ≈ 8-10 tok/s | Mismas condiciones |
| Generación, conversación y texto en japonés/chino | ≈ 5-6 tok/s | Mismas condiciones |
| Generación, llamadas a herramientas | ≈ 23-26 tok/s | Mismas condiciones |
| Generación sin decodificación especulativa | ≈ 3,2 tok/s | Línea base |
| Coste por paso verificado | ≈ 320 ms para 16 posiciones; ≈ 310 ms para 1 | En el Ryzen AI Max+ 395 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: unos 17 GB de RAM más aproximadamente 7 MB por cada 1.000 tokens de contexto; se requiere un mínimo de 18 GB libres antes de cargar, y el programa lo comprueba. En equipos de 32 GB puede ser necesario cerrar otras aplicaciones (no verificado).
- NPU requerida: AMD XDNA2 (Ryzen AI Max, p. ej. Ryzen AI Max+ 395, o Ryzen AI 300, p. ej. Ryzen AI 9 HX 370); probado únicamente en Ryzen AI Max+ 395.
- Requisitos de sistema: Windows 11 con controlador NPU de AMD, o Ubuntu con controlador `amdxdna` y XRT; CPU con AVX-512.
- GPU: no se usa GPU dedicada; no se reportan requisitos de VRAM porque la ejecución es sobre NPU integrada.
- Despliegue: aplicación onwx 2.6.0 o superior con servidor OpenAI compatible en local; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que los pesos están en formato propietario `.wgt`.
- Latencia y throughput: ver tabla de benchmarks; en Ubuntu no se ha verificado ni el funcionamiento ni la velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ejecución | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-onwx (esta ficha) | 30B, no MoE | 131.072 tokens (modelo base: 1.048.576) | NPU AMD XDNA2 | Apache-2.0 | int4 GPTQ, decodificación especulativa DFlash 2; 5-26 tok/s |
| Muse-Glimmer-1.5-30B (base Meta) | 30B, no MoE | 1.048.576 tokens | GPU/CPU genéricos (presumible) | Apache-2.0 | Precisión BF16; requerimiento de memoria muy superior |
| Muse-Glimmer-1.5-30B-assistant (borrador) | No disponible | No disponible | Incluido en el paquete | Apache-2.0 | Modelo de decodificación especulativa, 1,7 GB en int4 |
| Otros modelos de 30B para NPU AMD | No disponible | No disponible | XDNA2 | — | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Meta; los datos de precisión (KL ≈ 0,035, 94 % de coincidencia) provienen del propio autor.
- La cuantización int4 introduce desviaciones: con decodificación especulativa activa, el orden de suma difiere del modo token a token y puede elegirse otra palabra entre candidatos casi empatados, incluso con temperatura 0.
- Contexto reducido respecto al modelo base: 131.072 frente a 1.048.576 tokens. La velocidad solo se ha medido hasta 32K.
- Idiomas: solo japonés e inglés según la ficha; el comportamiento en castellano no está documentado.
- Sin visión: el modelo no procesa imágenes.
- Hardware y sistema: solo se ha probado en Ryzen AI Max+ 395 con Windows 11 y onwx 2.6.0; Ubuntu y Ryzen AI 300 no están verificados.
- Memoria: exige unos 18 GB libres; en equipos de 32 GB puede requerir cerrar aplicaciones.
- Licencia Apache-2.0 con avisos de propiedad de código de terceros (aie2p-launchlib de FastFlowLM) documentados en `NOTICE`; se incluye un `USAGE_POLICY.md` de Meta que conviene revisar.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación disponible; son los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/Muse-Glimmer-1.5-30B-onwx
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Script de instalación de onwx: https://huggingface.co/ryugyosoft/onwx/resolve/main/install.ps1
