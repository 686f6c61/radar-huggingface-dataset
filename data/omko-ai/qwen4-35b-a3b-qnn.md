# omko-ai/Qwen4-35B-A3B-QNN

## Resumen

Qwen4-35B-A3B-QNN es una cuantizacion de 2 bits (denominada omko-2bit) del modelo Qwen4-35B-A3B de 35.000 millones de parametros con arquitectura MoE (Mixture of Experts), desarrollada por omko-ai para ejecutarse en la NPU Hexagon del Snapdragon 8 Elite Gen 5 (SM8850) de telefonos Android. El modelo base pertenece al equipo Qwen y esta pensado para generacion de texto conversacional.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 35B puede ejecutarse en un dispositivo movil con 9,5 GB de memoria pico y 12,2 GB de tamano de modelo, alcanzando 24,3 tokens por segundo en la NPU. Frente a otras cuantizaciones de 2 bits del mismo modelo base (bartowski, Unsloth, ISTA), omko-2bit reporta el mejor equilibrio entre fidelidad (86,9% de mismo token top y KLD media de 0,189) y velocidad.

El repositorio incluye el runtime Omko para el telefono, la herramienta `omko` como paquete pip y los pesos en `weights.bin`, con un contexto maximo de 16.384 tokens y entrada exclusivamente de texto (el modelo original tambien acepta imagenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; cuantizacion omko-2bit para NPU Hexagon |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | no disponible (modelo base MoE A3B, ~3B activos segun nomenclatura) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit); otras builds del mismo autor en GGUF: IQ2_XS a Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | weights.bin (formato propio Omko/QNN) + codigo compilado por chip; runtime QAIRT 2.51.200 |
| Tamano del modelo | 12,2 GB (sin contar la tabla de embeddings n-gram de 11,5 GB) |
| Memoria pico | 9,5 GB |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Runtime | QAIRT 2.51.200, herramienta omko 0.6.7 |
| Entrada | Solo texto (el modelo original tambien acepta imagenes) |
| Primer token | 18,31 s para un prompt de 2.000 tokens |
| Velocidad de generacion | 24,3 tok/s en NPU |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parametros totales y aproximadamente 3B activos (segun la nomenclatura A3B), desarrollado por el equipo Qwen. Esta build concreta aplica una cuantizacion de 2 bits llamada omko-2bit, generada con la receta Omko Fit v1, y compila el modelo para la NPU Hexagon del Snapdragon 8 Elite Gen 5 mediante QAIRT 2.51.200.

Los pesos se almacenan en `weights.bin`, compartidos entre chips, mientras que cada chip tiene su propio archivo de codigo compilado. El repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion principal de esta build es la cuantizacion de 2 bits especifica para NPU movil: frente a otras builds de 2 bits del mismo modelo, omko-2bit obtiene 86,9% de coincidencia en el token top y una KLD media de 0,189 con un tamano de 12,2 GB, comparable a Unsloth UD-IQ2_S (86,8% y 0,185, 14,0 GB) pero con menor tamano y con velocidad medida en NPU (24,3 tok/s frente a 0,8 tok/s de Unsloth UD-IQ2_XS en el entorno comparado).

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades concretas en la model card).
- Entrada exclusivamente de texto: la capacidad de vision del modelo original no esta disponible en esta build.
- Contexto de 16.384 tokens, suficiente para conversaciones multi-turno y documentos de longitud media.
- Ejecucion en dispositivo movil Android mediante la herramienta `omko` y QAIRT 2.51.200.
- No se menciona soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional en el telefono: el modelo puede gestionar conversaciones multi-turno con hasta 16.384 tokens de contexto directamente en la NPU del Snapdragon 8 Elite Gen 5, sin depender de la nube, con 24,3 tok/s de generacion.
- Chat offline en movilidad: al ejecutarse localmente en el dispositivo con 9,5 GB de memoria pico, es adecuado para escenarios sin conectividad o con requisitos de privacidad, como consultas personales o notas.
- Prototipado de aplicaciones Android con IA generativa: los desarrolladores pueden integrar el runtime Omko y la herramienta `omko` para probar un modelo de 35B en hardware movil antes de decidir una arquitectura de despliegue.
- Evaluacion de cuantizacion de 2 bits: investigadores pueden comparar la fidelidad de omko-2bit frente a builds GGUF de bartowski, Unsloth e ISTA usando las metricas de mismo token top y KLD media publicadas.
- Generacion de texto en entornos con restricciones de memoria: con 12,2 GB de modelo y 9,5 GB de pico, encaja en dispositivos con 12-16 GB de RAM que no pueden cargar el modelo original en precision completa.
- Demostraciones de inferencia en NPU: el repositorio sirve como referencia para compilar y ejecutar modelos MoE en la NPU Hexagon con QAIRT 2.51.200, util para equipos que desarrollan sobre Snapdragon.

## Benchmarks y rendimiento

La model card publica una comparativa de fidelidad y velocidad frente a otras builds de 2 bits del mismo modelo base:

| Build | Tamano (GB) | Mismo token top | KLD media | Velocidad (tok/s) |
|---|---|---|---|---|
| bartowski IQ2_XS | 12,1 | 80,3% | 0,421 | no disponible |
| omko-2bit (esta build) | 12,2 | 86,9% | 0,189 | 24,3 |
| Unsloth UD-IQ2_XS | 13,0 | 85,5% | 0,223 | 0,8 |
| ISTA IQ2_S | 13,4 | 84,8% | 0,274 | no disponible |
| bartowski IQ2_M | 14,0 | 83,6% | 0,310 | no disponible |
| Unsloth UD-IQ2_S | 14,0 | 86,8% | 0,185 | no disponible |
| ISTA Q2_K_XL | 14,5 | 86,8% | 0,212 | no disponible |

Los tamanos no incluyen la tabla de embeddings n-gram de 11,5 GB que llevan todas las builds. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM en dispositivo: 9,5 GB de memoria pico y 12,2 GB de tamano de modelo (mas 11,5 GB de tabla de embeddings n-gram segun la model card), por lo que se necesita un telefono con al menos 16 GB de RAM.
- GPU/NPU recomendada: NPU Hexagon del Snapdragon 8 Elite Gen 5 (SM8850). No esta soportado en GPUs de escritorio en este formato.
- Cabe en GPU consumer: no, esta build es especifica para NPU movil; para GPUs, CPUs y Macs el autor ofrece la build GGUF `omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF` con cuatro cuantizaciones de IQ2_XS a Q4_K_M.
- Opciones de despliegue: herramienta `omko` (pipx) con QAIRT 2.51.200 en Android con depuracion USB y `adb`; para otros entornos, llama.cpp con la build GGUF.
- Latencia y throughput: 24,3 tok/s de generacion y 18,31 s hasta el primer token con un prompt de 2.000 tokens en la NPU del Snapdragon 8 Elite Gen 5.
- Requisitos de software: QAIRT 2.51.200 (no redistribuido por el autor por restricciones de licencia de Qualcomm), `omko` 0.6.7, `pipx` y el CLI de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QNN (omko-2bit) | 35B MoE (2 bits) | 16.384 | 86,9% mismo token top, KLD 0,189, 24,3 tok/s en NPU | OOML | Hugging Face, requiere QAIRT 2.51.200 |
| Qwen4-35B-A3B (original) | 35B MoE | no disponible | referencia | no disponible | Hugging Face, texto e imagen |
| bartowski IQ2_XS (GGUF) | 35B MoE (2 bits) | no disponible | 80,3% mismo token top, KLD 0,421 | no disponible | GGUF para llama.cpp |
| Unsloth UD-IQ2_S (GGUF) | 35B MoE (2 bits) | no disponible | 86,8% mismo token top, KLD 0,185 | no disponible | GGUF para llama.cpp |

La comparativa se limita a builds del mismo modelo base; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits introduce perdida de fidelidad: 86,9% de coincidencia en el token top y KLD media de 0,189 frente al modelo original, lo que puede degradar tareas sensibles a precision.
- La entrada es solo texto; la capacidad de vision del modelo original no esta disponible en esta build.
- El contexto maximo es de 16.384 tokens, inferior al de muchas implementaciones de modelos comparables.
- Requiere QAIRT 2.51.200 de Qualcomm, que no se redistribuye en el repositorio por restricciones de licencia; sin el, el modelo no funciona.
- La licencia OOML es una licencia propia del autor; deben revisarse sus terminos antes de cualquier uso comercial.
- El modelo esta restringido al Snapdragon 8 Elite Gen 5 (SM8850); para otros chips hay que usar la build GGUF con llama.cpp.
- No se detallan sesgos conocidos, idiomas soportados ni riesgos de alucinacion en la informacion disponible.
- El primer token tarda 18,31 s con un prompt de 2.000 tokens, lo que limita su uso en aplicaciones interactivas con prompts largos.
- El tiempo de carga inicial incluye la descarga e instalacion del modelo (24,37 GB) en el telefono.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-QNN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Equipo Qwen: https://huggingface.co/Qwen
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Licencia OOML: LICENSE (en el repositorio)
