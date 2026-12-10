# omko-ai/Inkling-2-Mini-QNN

## Resumen

Inkling-2-Mini-QNN es una distribucion cuantizada a 2 bits del modelo Inkling-2-Mini (26B de parametros en arquitectura MoE) desarrollado por Thinking Machines Lab, adaptada por Omko para ejecutarse en la NPU Hexagon del SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850) presente en telefonos Android de gama alta. El paquete incluye tanto los pesos en formato propietario para la NPU como el runtime `omko` (distribuido como wheel de Python) y depende del SDK QAIRT 2.50.40 de Qualcomm, que no se redistribuye en el repositorio por restricciones de licencia.

El objetivo del proyecto es llevar un modelo de razonamiento de 26B parametros a inferencia local en un telefono, con un tamano de 9,2 GB, un pico de memoria de 10,5 GB y una velocidad de generacion de 21,8 tokens por segundo, muy superior a las alternativas GGUF ejecutadas en CPU del mismo dispositivo (entre 5,3 y 6,8 tok/s). La cuantizacion propietaria omko-2bit alcanza un 82,4% de precision media en seis benchmarks de razonamiento y codigo, frente al 86,9% del modelo original sin cuantizar.

La relevancia actual del modelo reside en su propuesta de inferencia en dispositivo (on-device) para modelos de gran tamano: demuestra que un MoE de 26B puede mantener una calidad cercana al original con solo 9,2 GB de almacenamiento y ejecutarse de forma interactiva en hardware movil de 2025-2026. No obstante, la licencia OOML, el caracter propietario del formato y la dependencia de QAIRT limitan su uso fuera del ecosistema Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, modelo base Inkling-2-Mini |
| Parametros totales | 26B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | omko-2bit (formato propietario para NPU Hexagon); builds alternativos Omko IQ2_XXS (10,1 GB) y Omko Q2_K (9,1 GB) en GGUF |
| Idiomas soportados | ingles (segun metadatos del repositorio) |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base bajo Apache 2.0 |
| Formato de pesos | formato propietario QNN para NPU Hexagon; GGUF en repositorios alternativos |
| Tamano del repositorio | 9,2 GB |
| Pico de memoria | 10,5 GB |
| Runtime | QAIRT 2.50.40 (Qualcomm) |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Sistema operativo | Android, con ordenador Linux, macOS o Windows y `adb` |
| Entrada | solo texto (el modelo original acepta imagenes) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos (MoE) de 26B parametros desarrollado por Thinking Machines Lab. La model card del repositorio cuantizado no detalla el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; estos datos corresponden a la model card del modelo original, no incluida en la informacion disponible. El modelo original acepta entrada multimodal de texto e imagen, capacidad que se pierde en esta distribucion, limitada a texto.

La innovacion tecnica principal de esta ficha es el esquema de cuantizacion omko-2bit, disenado especificamente para la NPU Hexagon y ejecutado mediante el runtime `omko` sobre QAIRT 2.50.40. Segun la model card, esta combinacion logra 21,8 tok/s frente a 5,3-6,8 tok/s de los builds GGUF ejecutados en CPU en llama.cpp sobre el mismo dispositivo (Xiaomi 17 Ultra), con una precision media de 82,4% frente al 86,9% del modelo original. El tiempo hasta el primer token es de 1,68 s para un prompt de 512 tokens. No se dispone de informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones internas del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Razonamiento avanzado: el modelo base se evalua en GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT (febrero 2025 y febrero 2026), lo que indica capacidad de razonamiento cientifico y matematico de competicion.
- Generacion de codigo: evaluado en LiveCodeBench v6, adecuado para tareas de programacion.
- Razonamiento matematico: entrenado y evaluado en problemas de olimpiadas (AIME, HMMT).
- Inferencia local en dispositivo movil sin conexion a servidores externos.
- Sin soporte multimodal en esta distribucion: la entrada es solo texto, aunque el modelo original acepta imagenes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la model card.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.

## Casos de uso

- Asistente conversacional offline en telefono: el modelo se ejecuta integramente en la NPU del Snapdragon 8 Elite Gen 5, con 9,2 GB de almacenamiento y 10,5 GB de pico de memoria, lo que permite conversaciones privadas sin enviar datos a la nube.
- Razonamiento matematico y cientifico en movilidad: con contexto de 32.768 tokens y evaluacion en AIME y HMMT, es adecuado para resolver problemas paso a paso en entornos sin conectividad, como aulas o trabajo de campo.
- Ayuda a la programacion en dispositivo: su evaluacion en LiveCodeBench v6 y su ventana de contexto permiten revisar fragmentos de codigo, explicar errores y sugerir correcciones desde el propio telefono.
- Prototipado de aplicaciones Android con IA local: los desarrolladores pueden integrar el runtime `omko` y el modelo en aplicaciones que requieran generacion de texto sin depender de APIs externas, usando `adb` para el despliegue durante el desarrollo.
- Evaluacion de hardware movil: sirve como referencia para medir el rendimiento real de la NPU Hexagon en cargas de inferencia de modelos grandes, con metricas concretas de latencia (1,68 s al primer token) y throughput (21,8 tok/s).
- Demostraciones y pruebas de concepto de cuantizacion extrema: util para investigadores que estudien el compromiso entre precision (82,4% frente a 86,9% del original) y tamano (9,2 GB frente a 20,2 GB) en modelos MoE de 26B.
- Uso educativo sin infraestructura: estudiantes pueden ejecutar un modelo de razonamiento de 26B en un telefono compatible, sin GPU dedicada ni servidores.

## Benchmarks y rendimiento

La model card proporciona una comparativa de precision media en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6), medida en un Xiaomi 17 Ultra:

| Build | Tamano (GB) | Velocidad (tok/s) | Precision media |
|---|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 6,8 | 72,7% |
| Unsloth UD-Q2_K_XL | 9,1 | 6,5 | 75,7% |
| omko-2bit (este repositorio) | 9,2 | 21,8 | 82,4% |
| bartowski IQ2_XXS | 10,3 | 5,3 | 81,4% |
| Modelo original | 20,2 | no disponible | 86,9% |

La velocidad de omko-2bit se midio en la NPU; la de los builds GGUF, en la CPU del mismo dispositivo con llama.cpp. No se desglosan los resultados por benchmark individual ni se comparan con modelos de otros laboratorios en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 9,2 GB de pesos y 10,5 GB de pico de memoria en el dispositivo.
- Hardware obligatorio: telefono Android con SoC Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon; no funciona en otras GPU o CPU.
- No cabe en GPU de consumo convencional en este formato: el paquete QNN es especifico de la NPU Hexagon. Para RTX 4090, A100, H100, CPUs o Macs, Omko publica builds GGUF alternativos (Omko IQ2_XXS de 10,1 GB y Omko Q2_K de 9,1 GB) ejecutables con llama.cpp.
- Existe tambien un build para la GPU Arc B390 de Intel Panther Lake en Linux (repositorio Inkling-2-Mini-PTL-OV).
- Despliegue: runtime `omko` (wheel de Python 0.5.2) sobre QAIRT 2.50.40, con un ordenador Linux, macOS o Windows y `adb` para instalar en el telefono.
- Latencia: 1,68 s hasta el primer token con un prompt de 512 tokens; generacion a 21,8 tok/s.
- Herramienta de diagnostico: `omko doctor` verifica el ordenador y el telefono e imprime soluciones para cada problema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-QNN (omko-2bit) | 26B MoE | 32.768 | 82,4% | OOML v1.0 | Hugging Face, requiere QAIRT |
| Inkling-2-Mini (original) | 26B MoE | no disponible | 86,9% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-llama_cpp-GGUF (Omko IQ2_XXS / Q2_K) | 26B MoE | 32.768 (segun build QNN) | no disponible | OOML v1.0 | Hugging Face, llama.cpp |
| AtomicChat AD-IQ2_M (build de terceros) | 26B MoE | no disponible | 72,7% | no disponible | Hugging Face |
| Unsloth UD-Q2_K_XL (build de terceros) | 26B MoE | no disponible | 75,7% | no disponible | Hugging Face |
| bartowski IQ2_XXS (build de terceros) | 26B MoE | no disponible | 81,4% | no disponible | Hugging Face |

No se dispone de comparaciones con modelos de otros laboratorios (por ejemplo, Llama, Qwen o Gemma de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia OOML v1.0: aunque el modelo base es Apache 2.0, esta distribucion cuantizada se rige por la Omko Open Model License, cuyos terminos de uso comercial deben revisarse en los ficheros LICENSE y NOTICE antes de cualquier despliegue en produccion.
- Dependencia de QAIRT 2.50.40: Qualcomm no permite redistribuir el SDK, por lo que el usuario debe obtenerlo por su cuenta desde el centro de software de Qualcomm; el runtime `omko` se detiene si la version no coincide.
- Hardware muy restringido: solo funciona en telefonos con Snapdragon 8 Elite Gen 5 (SM8850); no es portable a otras NPU, GPU o CPU en este formato.
- Perdida de precision: la cuantizacion a 2 bits reduce la precision media del 86,9% al 82,4%, una caida de 4,5 puntos porcentuales que puede afectar a tareas de razonamiento complejo.
- Perdida de multimodalidad: el modelo original acepta imagenes; esta distribucion solo procesa texto.
- Idioma: soporte limitado al ingles, lo que restringe su uso en aplicaciones en castellano u otras lenguas.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de veracidad en la model card; como todo modelo generativo, puede producir contenido incorrecto con apariencia de verosimilitud.
- Sesgos: no se proporciona informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.
- Proceso de instalacion complejo: requiere USB debugging activado, `adb`, `pipx`, la CLI de Hugging Face y QAIRT; no es un despliegue de un solo paso.
- La primera ejecucion descarga 9,2 GB e instala el modelo en `/data/local/tmp/omko`, reemplazando lo que hubiera en esa carpeta.
- Sin soporte documentado de tool calling ni de razonamiento agéntico multi-paso, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Thinking Machines Lab en Hugging Face: https://huggingface.co/thinkingmachines
- Centro de software de Qualcomm (QAIRT): https://softwarecenter.qualcomm.com/
- Perfil del autor Omko: https://huggingface.co/omko-ai
