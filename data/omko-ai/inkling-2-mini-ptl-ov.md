# omko-ai/Inkling-2-Mini-PTL-OV

## Resumen

Inkling-2-Mini-PTL-OV es una distribucion optimizada del modelo Inkling-2-Mini de Thinking Machines Lab, adaptada por Omko para ejecutarse en la GPU integrada Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake). El modelo base es un MoE de 26.000 millones de parametros totales, y esta build concreta lo comprime a 2 bits mediante una cuantizacion propia denominada omko-2bit, reduciendo el peso en disco a 8,9 GB frente a los 20,2 GB del modelo original.

El objetivo del proyecto es hacer viable la inferencia de un modelo de razonamiento de gran tamano en hardware de consumo integrado, sin GPU dedicada. Para ello se apoya en el runtime OpenVINO 2026.4.1 y en el ejecutable propietario omko-run, que se distribuye como paquete pip junto con el driver de GPU de Intel necesario.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de 26B, una cuantizacion agresiva a 2 bits con perdida de precision moderada (82,4 % de precision media frente al 86,9 % del original en seis benchmarks) y un despliegue pensado para Linux sobre iGPU. La licencia es la Omko Open Model License (OOML) v1.0, distinta de la Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26B (segun model card del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | omko-2bit (2 bits, build de este repo); variantes GGUF Omko IQ2_XXS y Omko Q2_K en repo hermano |
| Idiomas soportados | en (ingles) |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base Apache 2.0 |
| Formato de pesos | OpenVINO IR (runtime OpenVINO); GGUF en repo alternativo |
| Tamano en disco | 8,9 GB |
| Memoria pico en inferencia | 17,2 GB |
| Runtime | OpenVINO 2026.4.1 con omko-run 0.5.1 |
| Hardware objetivo | Intel Core Ultra serie 3 (Panther Lake), GPU Arc B390 |
| Sistema operativo | Linux, Ubuntu 24.04 o superior |
| Driver GPU incluido | Intel compute runtime 26.22.38646.4 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos (MoE) de 26.000 millones de parametros totales, desarrollado por Thinking Machines Lab. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el numero de parametros activos por token ni la innovacion concreta del enrutado de expertos.

Esta build concreta no reentrena el modelo, sino que lo cuantiza a 2 bits mediante el esquema omko-2bit y lo exporta a formato OpenVINO IR para su ejecucion en la iGPU Arc B390. La model card reporta que la cuantizacion preserva el 82,4 % de precision media (promedio de seis benchmarks) frente al 86,9 % del modelo original, una perdida de 4,5 puntos porcentuales con una reduccion de tamano del 56 % (de 20,2 GB a 8,9 GB). El repo incluye tambien el runtime omko-run como wheel de Python y el driver de GPU de Intel para maquinas que no lo tengan instalado.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento de nivel avanzado: la evaluacion del modelo incluye GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT, lo que indica capacitad para matematicas de competicion y preguntas cientificas de posgrado.
- Generacion de codigo: evaluado en LiveCodeBench v6, lo que sugiere competencia en tareas de programacion.
- Contexto largo de 65.536 tokens, adecuado para conversaciones multi-turno extensas o documentos largos.
- Ejecucion local en iGPU Intel sin GPU dedicada, con un consumo de memoria pico de 17,2 GB.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Asistente de razonamiento local en portatiles Panther Lake: un desarrollador puede ejecutar el modelo en su propio equipo sin conexion a la nube, aprovechando los 65.536 tokens de contexto para mantener conversaciones tecnicas largas con historial completo.
- Resolucion de problemas matematicos y cientificos: dado que el modelo se evalua en AIME, HMMT y GPQA Diamond, es adecuado para tutoria o verificacion de problemas de competicion y preguntas de nivel universitario en local.
- Generacion y revision de codigo en entornos sin GPU dedicada: con evaluacion en LiveCodeBench v6, puede integrarse en flujos de trabajo de desarrollo en equipos con iGPU Intel, por ejemplo para autocompletar o explicar fragmentos en un IDE.
- Prototipado de aplicaciones conversacionales en ingles: el pipeline text-generation y el contexto de 65k permiten construir chatbots de dominio especifico con documentos largos inyectados, todo en local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo (8,9 GB en disco, 17,2 GB de pico de memoria), los datos no salen de la maquina, lo que encaja en escenarios con datos sensibles.
- Evaluacion comparativa de cuantizaciones: el repo publica una tabla de precision frente a tamano con cinco builds GGUF alternativos, util para investigadores que quieran medir el impacto de la cuantizacion a 2 bits en modelos MoE.
- Pruebas de concepto de inferencia en iGPU: sirve como banco de pruebas para medir latencia y viabilidad de modelos de 26B en hardware integrado antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

La model card reporta la precision media en seis benchmarks: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6. No se desglosan los resultados por benchmark individual, solo el promedio.

| Build | Tamano (GB) | Precision media (%) |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 |
| **omko-2bit (esta build)** | **8,9** | **82,4** |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 |
| bartowski IQ2_XXS | 10,3 | 81,4 |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 |
| ISTA IQ3_XXS | 10,6 | 81,4 |
| Modelo original | 20,2 | 86,9 |

No se han publicado resultados desglosados por benchmark ni comparaciones con modelos de la competencia en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: pico de 17,2 GB durante la inferencia; el modelo pesa 8,9 GB en disco.
- GPU objetivo: Intel Arc B390 integrada en procesadores Intel Core Ultra serie 3 (Panther Lake). No se soportan otras GPU en esta build.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta build; para esas plataformas el autor remite al repo GGUF para llama.cpp.
- Consumer GPU: la build esta disenada especificamente para la iGPU Arc B390; no se indica compatibilidad con GPU de escritorio.
- Sistema operativo: Linux, Ubuntu 24.04 o superior.
- Runtime: OpenVINO 2026.4.1 y omko-run 0.5.1 (paquete pip con extra [openvino]).
- Instalacion: `hf download` del wheel, `pipx install` y `omko chat`; el driver de GPU se instala automaticamente en el directorio home si falta.
- Tiempo de carga: aproximadamente 50 segundos la primera vez y unos 10 segundos en arranques posteriores.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Herramienta de diagnostico: `omko doctor` verifica el sistema y sugiere correcciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (6 benchmarks) | Licencia | Hardware |
|---|---|---|---|---|---|
| Inkling-2-Mini-PTL-OV (omko-2bit) | 26B MoE | 65.536 | 82,4 % | OOML v1.0 | Arc B390 (Panther Lake) |
| Inkling-2-Mini original | 26B MoE | no disponible | 86,9 % | Apache 2.0 | GPU dedicada |
| Omko IQ2_XXS (GGUF) | 26B MoE | no disponible | no disponible | OOML v1.0 | llama.cpp en GPU/CPU/Mac |
| Omko Q2_K (GGUF) | 26B MoE | no disponible | no disponible | OOML v1.0 | llama.cpp en GPU/CPU/Mac |

No se dispone de datos de otros modelos de la competencia (por ejemplo, alternativas MoE de tamano similar de otros laboratorios) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La cuantizacion a 2 bits degrada la precision en 4,5 puntos porcentuales respecto al original (82,4 % frente a 86,9 %), con mayor riesgo de errores en tareas de razonamiento complejo.
- La licencia OOML v1.0 es distinta de la Apache 2.0 del modelo base; es necesario revisar los terminos de uso comercial en el fichero LICENSE y NOTICE antes de desplegar en produccion.
- Depende de un runtime propietario (omko-run) y de una version concreta de OpenVINO (2026.4.1); no es compatible con vLLM, TGI, llama.cpp ni Ollama en esta build.
- Requiere hardware muy especifico: GPU Arc B390 en Panther Lake y Ubuntu 24.04 o superior; no funciona en otras GPU ni en macOS o Windows.
- El consumo pico de 17,2 GB puede exceder la memoria disponible en configuraciones de portatil con poca RAM compartida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o robustez en la informacion disponible.
- El modelo base esta etiquetado como Apache 2.0, pero la build derivada cambia de licencia; conviene verificar la compatibilidad para usos comerciales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF alternativa: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Perfil del autor Omko: https://huggingface.co/omko-ai
- Thinking Machines Lab: https://huggingface.co/thinkingmachines
- OpenVINO (repositorio): https://github.com/openvinotoolkit/openvino
- Intel compute runtime (driver GPU): https://github.com/intel/compute-runtime
