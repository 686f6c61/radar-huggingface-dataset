# omko-ai/Qwen4-35B-A3B-QNN

## Resumen

Qwen4-35B-A3B-QNN es una compilacion cuantizada a 2 bits del modelo Qwen4-35B-A3B (un MoE de 35.000 millones de parametros desarrollado por el equipo Qwen) realizada por omko-ai, orientada especificamente a ejecutarse en la NPU Hexagon del SoC Snapdragon 8 Elite Gen 5 (SM8850) de Qualcomm, presente en telefonos Android de gama alta. El modelo base no lo distribuye omko-ai: este repositorio contiene unicamente los pesos cuantizados y el runtime necesario para inferencia en dispositivo movil.

El problema que resuelve es la ejecucion local de un modelo de gran tamano (35B, arquitectura MoE) en hardware movil sin conexion a la nube, empleando cuantizacion agresiva a 2 bits y el runtime QAIRT 2.51.200 de Qualcomm. Segun la model card, alcanza 17,6 tokens por segundo en la NPU del Snapdragon 8 Elite Gen 5, con un tamano de 12,2 GB y un pico de memoria de 10,5 GB.

Es relevante porque demuestra que un MoE de 35B puede ejecutarse de forma conversacional en un telefono, con una fidelidad respecto al modelo original BF16 notablemente superior a otras cuantizaciones de 2 bits del mismo modelo (86,9 % de coincidencia en el token superior y KLD medio de 0,189 frente a, por ejemplo, 80,3 % y 0,421 de bartowski IQ2_XS). La licencia es OOML (licencia propia del autor, distinta de la del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) del modelo base Qwen4-35B-A3B; compilada para NPU Hexagon (runtime QNN/QAIRT) |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | no disponible (el modelo base es MoE; el numero de parametros activos no se indica en la informacion proporcionada) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | 2 bits (build "omko-2bit"); el repo incluye una tabla de comparacion con IQ2_XS, IQ2_S, IQ2_M, Q2_K_XL, pero este repositorio concreto es 2-bit |
| Idiomas soportados | no disponible |
| Licencia | OOML (license_name: ooml; license: other) |
| Formato de pesos | Formato propietario para runtime QNN/QAIRT (libreria `qnn`); existe una build alternativa en GGUF en otro repositorio del mismo autor |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts de 35.000 millones de parametros, desarrollado por el equipo Qwen. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos corresponden a la model card del modelo original, que no se incluye en la informacion disponible.

La innovacion tecnica de este repositorio no reside en el entrenamiento sino en la cuantizacion y el despliegue: omko-ai aplica una cuantizacion a 2 bits (denominada omko-2bit) y compila el modelo para la NPU Hexagon del Snapdragon 8 Elite Gen 5 mediante QAIRT 2.51.200. El modelo incluye una tabla de embeddings n-gram de 11,5 GB que no se contabiliza en los tamanos de build reportados. La evaluacion de fidelidad se realizo sobre 854.335 tokens comparando cada build con el modelo original en BF16, midiendo coincidencia en el token superior y divergencia KLD media.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la etiqueta del repo es "conversational".
- Entrada exclusivamente de texto en esta build: la model card indica explicitamente que el modelo original tambien acepta imagenes, pero esta version QNN es solo texto.
- Razonamiento y generacion de codigo: heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion proporcionada).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.
- Ejecucion local en dispositivo movil sin conexion: capacidad diferencial de esta build, gracias al runtime omko y la NPU Hexagon.

## Casos de uso

- Asistente conversacional offline en telefono: el modelo se ejecuta integramente en la NPU del Snapdragon 8 Elite Gen 5, sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad estricta en dispositivos Android.
- Chatbot embebido en aplicaciones Android de productividad: con 16.384 tokens de contexto puede mantener conversaciones multi-turno con historial moderado directamente en el dispositivo.
- Procesamiento de documentos locales: resumenes y extraccion de informacion de textos de hasta 16K tokens sin salir del telefono, util en entornos corporativos con requisitos de confidencialidad.
- Prototipado de agentes moviles: la build permite validar flujos conversacionales sobre hardware real antes de migrar a despliegues en servidor con el modelo original.
- Demostraciones y evaluacion de cuantizacion extrema: investigadores pueden comparar la fidelidad de omko-2bit frente a otras builds de 2 bits (IQ2_XS, IQ2_S, Q2_K_XL) usando las metricas publicadas (coincidencia de token superior y KLD).
- Asistencia en campo sin conectividad: tecnicos o personal en zonas sin cobertura pueden usar el modelo para consultas de texto en el propio dispositivo.
- Educacion y accesibilidad: aplicaciones de apoyo a la escritura o tutoria conversacional que funcionan sin coste de inferencia en la nube.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo original BF16 (854.335 tokens evaluados) y velocidad de generacion en la NPU del Snapdragon 8 Elite Gen 5:

| Build | Tamano (GB) | Coincidencia token superior | KLD medio | Velocidad (tok/s) |
|---|---|---|---|---|
| bartowski IQ2_XS | 12,1 | 80,3 % | 0,421 | no disponible |
| omko-2bit (esta build) | 12,2 | 86,9 % | 0,189 | 17,6 |
| Unsloth UD-IQ2_XS | 13,0 | 85,5 % | 0,223 | 0,8 |
| ISTA IQ2_S | 13,4 | 84,8 % | 0,274 | no disponible |
| bartowski IQ2_M | 14,0 | 83,6 % | 0,310 | no disponible |
| Unsloth UD-IQ2_S | 14,0 | 86,8 % | 0,185 | no disponible |
| ISTA Q2_K_XL | 14,5 | 86,8 % | 0,212 | no disponible |

Otros datos de rendimiento reportados: primer token en 49,69 s para un prompt de 2.000 tokens; pico de memoria de 10,5 GB; tamano del modelo de 12,2 GB. No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: telefono Android con SoC Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon.
- Memoria: pico de 10,5 GB durante la inferencia; el modelo ocupa 12,2 GB (sin contar la tabla de embeddings n-gram de 11,5 GB que todos los builds incorporan).
- Almacenamiento: la descarga completa del repositorio es de 31,2 GB; el modelo se instala en el telefono en `/data/local/tmp/omko` por defecto.
- Runtime: QAIRT 2.51.200 de Qualcomm (no redistribuible por licencia; debe descargarse aparte del software center de Qualcomm).
- Sistema: Android con depuracion USB activada, y un ordenador con Linux, macOS o Windows con `adb`, `pipx` y la CLI de Hugging Face.
- Despliegue: herramienta `omko` (paquete pip `omko-0.5.2-py3-none-any.whl` incluido en el repo); comandos `omko chat`, `omko device install` y `omko doctor` para diagnostico.
- Alternativa fuera de movil: existe una build GGUF del mismo autor para llama.cpp en GPUs, CPUs y Macs (cuatro variantes, de IQ2_XS a Q4_K_M).
- Latencia y throughput: 17,6 tok/s de generacion en la NPU; 49,69 s hasta el primer token con prompt de 2.000 tokens.
- GPU de escritorio: no aplica a esta build QNN; para GPUs se debe usar la build GGUF alternativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Coincidencia token superior / KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omko-2bit (esta build) | 35B MoE (base) | 16.384 | 86,9 % / 0,189 | OOML | Hugging Face, runtime omko + QAIRT |
| Unsloth UD-IQ2_S | 35B MoE (base) | no disponible | 86,8 % / 0,185 | segun build | Hugging Face (build GGUF) |
| ISTA Q2_K_XL | 35B MoE (base) | no disponible | 86,8 % / 0,212 | segun build | Hugging Face (build GGUF) |
| bartowski IQ2_XS | 35B MoE (base) | no disponible | 80,3 % / 0,421 | segun build | Hugging Face (build GGUF) |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen4-35B-A3B; la diferencia principal de esta build es su compilacion para NPU Hexagon con runtime omko, que le permite alcanzar 17,6 tok/s en telefono frente a los 0,8 tok/s reportados para Unsloth UD-IQ2_XS. No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrada solo de texto: esta build no procesa imagenes, a diferencia del modelo base original.
- Contexto limitado a 16.384 tokens, inferior al que puede ofrecer el modelo base sin cuantizar.
- Cuantizacion a 2 bits: aunque la fidelidad es alta (86,9 % de coincidencia en el token superior), existe degradacion medible respecto al BF16; el KLD medio de 0,189 implica divergencia en la distribucion de probabilidad.
- Hardware muy restringido: solo funciona en telefonos con Snapdragon 8 Elite Gen 5; no es ejecutable en GPU de escritorio ni en CPU convencional (para ello existe la build GGUF).
- Dependencia de QAIRT 2.51.200: la licencia de Qualcomm impide redistribuirlo, por lo que el usuario debe obtenerlo por su cuenta; versiones distintas hacen que `omko` se detenga.
- Primer token lento en prompts largos: 49,69 s para 2.000 tokens, lo que limita su uso en escenarios interactivos con contextos extensos.
- Licencia OOML propia del autor, distinta de la del modelo base Qwen; es necesario revisar los terminos del archivo LICENSE antes de uso comercial.
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; son heredados del modelo base y pueden verse amplificados por la cuantizacion.
- Instalacion compleja: requiere `adb`, `pipx`, depuracion USB y espacio suficiente en el dispositivo (31,2 GB de descarga).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-QNN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF alternativa del mismo autor: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Equipo Qwen en Hugging Face: https://huggingface.co/Qwen
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/
