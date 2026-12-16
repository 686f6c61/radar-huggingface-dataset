# omko-ai/Inkling-2-Mini-PTL-OV

## Resumen

Inkling-2-Mini-PTL-OV es una build cuantizada a 2 bits (denominada omko-2bit) del modelo Inkling-2-Mini de Thinking Machines Lab, un modelo MoE de 26.000 millones de parametros, empaquetada especificamente para ejecutarse en la GPU Arc B390 integrada en los procesadores Intel Core Ultra serie 3 (arquitectura Panther Lake). La build la publica omko-ai y se distribuye en formato OpenVINO, junto con el runtime `omko` 0.6.4 y los kernels GPU propios del autor.

El problema que resuelve es la inferencia local de un modelo de 26B en hardware de consumo integrado, donde el modelo original ocupa 20,2 GB y no cabe de forma practica. Esta build reduce el peso a 8,9 GB con un pico de memoria de 17,2 GB y mantiene un 82,4 % de precision media en seis benchmarks frente al 86,9 % del original, superando a otras builds de 2 y 3 bits de terceros (Unsloth, bartowski, AtomicChat, ISTA) en la comparativa publicada por el autor.

Es relevante porque demuestra que un MoE de 26B puede ejecutarse en un portatil con GPU integrada Intel, con un contexto de 65.536 tokens y un tiempo de carga de unos 10 segundos tras la primera ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); arquitectura interna del base no detallada |
| Parametros totales | 26B (segun el autor, 26.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit); el repo GGUF hermano ofrece Omko IQ2_XXS y Omko Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base bajo Apache 2.0 |
| Formato de pesos | OpenVINO (repo con runtime `omko` 0.6.4 y driver GPU Intel 26.22.38646.4) |
| Tamano del repo | 9,0 GB |
| Memoria pico | 17,2 GB |
| Entrada | Solo texto (el modelo original tambien acepta imagenes) |
| Hardware objetivo | Intel Core Ultra serie 3 (Panther Lake), GPU Arc B390 |
| Sistema operativo | Linux, Ubuntu 24.04 o posterior |
| Runtime | omko 0.6.4, instala OpenVINO 2026.4.1 |
| Receta de cuantizacion | Omko Fit v1 |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines Lab, un transformer con arquitectura de mezcla de expertos (MoE) de 26B parametros totales. No se dispone de informacion sobre el numero de parametros activos por token, el numero de capas, la dimension del modelo ni la composicion del dataset de entrenamiento o si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el modelo original emplea mecanismos como atencion lineal, decodificacion especulativa o modos de razonamiento extendido.

La contribucion tecnica de esta build concreta es la cuantizacion a 2 bits mediante la receta Omko Fit v1, que reduce el peso de 20,2 GB a 8,9 GB manteniendo el 82,4 % de precision media frente al 86,9 % del original. La build se empaqueta con kernels GPU propios de Omko para OpenVINO, orientados a la GPU Arc B390 de Panther Lake, e incluye el driver GPU de Intel para maquinas que no lo tengan instalado, sin requerir permisos de administrador.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Razonamiento y matematicas: evaluado en GPQA Diamond, MMLU-Pro, AIME 2025, HMMT (febrero 2025 y febrero 2026).
- Generacion de codigo: evaluado en LiveCodeBench v6.
- Contexto largo de 65.536 tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Entrada solo texto en esta build; el modelo original acepta tambien imagenes.
- No se documenta soporte de tool calling, function calling ni uso en agentes multi-paso.
- Modelo base de Thinking Machines Lab con etiquetas think en el original; esta build no documenta modo de razonamiento explicito.

## Casos de uso

- Asistente de programacion local en portatil: con 65.536 tokens de contexto y un peso de 8,9 GB, el modelo cabe en una GPU integrada Arc B390 y permite autocompletado y explicacion de codigo sin conexion a la nube, con un pico de 17,2 GB de memoria.
- Razonamiento matematico y cientifico offline: la build mantiene el 82,4 % de precision media en GPQA Diamond, MMLU-Pro, AIME y HMMT, lo que la hace util para resolver problemas de competicion y preguntas de dominio cientifico en entornos sin red.
- Analisis de documentos largos en local: el contexto de 65.536 tokens permite procesar informes, contratos o expedientes completos en una sola pasada en un equipo de sobremesa o portatil Panther Lake.
- Prototipado de aplicaciones conversacionales: el runtime `omko` expone el modelo con un comando `omko chat`, lo que facilita iterar sobre prompts y flujos conversacionales antes de desplegar en produccion.
- Evaluacion de cuantizaciones de bajo bit: el repositorio publica una comparativa con cinco builds de terceros (Unsloth, bartowski, AtomicChat, ISTA) y el modelo original, por lo que sirve como referencia para estudiar el impacto de la cuantizacion a 2 bits en un MoE de 26B.
- Despliegue en entornos con restricciones de conectividad: al incluir el runtime, los kernels y el driver GPU en el propio repositorio, la instalacion se puede realizar con `hf download` y `pipx` en maquinas aisladas, sin acceso a repositorios externos.
- Generacion de codigo en pipelines locales de CI: para equipos con hardware Panther Lake, el modelo puede integrarse en tareas de revision de codigo o generacion de tests ejecutadas en local, sin depender de APIs externas.

## Benchmarks y rendimiento

El autor publica una comparativa de precision media en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6) frente a otras builds de bajo bit y al modelo original:

| Build | Tamano (GB) | Precision media |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 % |
| omko-2bit (esta build) | 8,9 | 82,4 % |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 % |
| bartowski IQ2_XXS | 10,3 | 81,4 % |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 % |
| ISTA IQ3_XXS | 10,6 | 81,4 % |
| Modelo original | 20,2 | 86,9 % |

No se publican resultados desglosados por benchmark individual en la informacion disponible. Tampoco se publican metricas de latencia ni de throughput (tokens por segundo) para esta build.

## Requisitos de hardware

- VRAM/memoria: la build pesa 8,9 GB y el pico de memoria documentado es de 17,2 GB.
- GPU objetivo: Intel Arc B390 integrada en procesadores Intel Core Ultra serie 3 (Panther Lake).
- GPU dedicadas: no se documenta soporte para A100, H100, RTX 4090 ni otras GPU dedicadas en esta build; para esas plataformas el autor remite a la build GGUF en `omko-ai/Inkling-2-Mini-llama_cpp-GGUF` (Omko IQ2_XXS de 10,1 GB y Omko Q2_K de 9,1 GB), que funciona con llama.cpp en otras GPU, CPU y Mac.
- Sistema operativo: Linux, Ubuntu 24.04 o posterior.
- Runtime: `omko` 0.6.4 con OpenVINO 2026.4.1; instalacion via `pipx` y `huggingface_hub`. El driver GPU de Intel 26.22.38646.4 se instala en la carpeta del usuario sin permisos de administrador si no esta presente.
- Tiempo de carga: aproximadamente 50 segundos la primera vez y unos 10 segundos en ejecuciones posteriores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La comparativa natural es con las otras builds de bajo bit del mismo modelo base, publicadas por el autor:

| Build | Tamano (GB) | Precision media | Formato | Notas |
|---|---|---|---|---|
| omko-2bit (esta build) | 8,9 | 82,4 % | OpenVINO | Solo Arc B390 / Panther Lake, Linux |
| Omko IQ2_XXS (GGUF) | 10,1 | no disponible | GGUF | llama.cpp, otras GPU, CPU y Mac |
| Omko Q2_K (GGUF) | 9,1 | no disponible | GGUF | llama.cpp, otras GPU, CPU y Mac |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 % | GGUF | Build de terceros |
| bartowski IQ2_XXS | 10,3 | 81,4 % | GGUF | Build de terceros |
| ISTA IQ3_XXS | 10,6 | 81,4 % | GGUF | Build de terceros |
| Modelo original | 20,2 | 86,9 % | no disponible | Entrada texto e imagen, Apache 2.0 |

No se dispone de datos de modelos comparables de otros autores con la misma arquitectura MoE de 26B en la informacion proporcionada.

## Limitaciones y advertencias

- La build solo funciona en GPU Arc B390 de procesadores Intel Core Ultra serie 3 (Panther Lake) bajo Linux (Ubuntu 24.04 o posterior) con el runtime `omko`; no es portable a otras GPU ni a macOS o Windows.
- La entrada es solo texto: se pierde la capacidad de vision del modelo original.
- El idioma soportado es unicamente ingles; no se garantiza un rendimiento adecuado en castellano.
- La cuantizacion a 2 bits reduce la precision media del 86,9 % al 82,4 %, una perdida de 4,5 puntos porcentuales; en tareas sensibles a la precision conviene validar el comportamiento antes de usar en produccion.
- La licencia OOML v1.0 no es una licencia open source estandar: antes de un uso comercial hay que revisar los terminos de LICENSE y NOTICE del repositorio. El modelo base es Apache 2.0, pero la build cuantizada se distribuye bajo OOML.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuada para flujos que dependan de llamadas a funciones.
- El pico de memoria de 17,2 GB limita el despliegue a equipos con esa cantidad de memoria disponible, lo que puede ser restrictivo en portatiles con 16 GB de RAM compartida.
- Riesgo de alucinacion: no se publican evaluaciones especificas de fidelidad o tasa de alucinacion para esta build.
- No se han documentado sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Perfil del autor: https://huggingface.co/omko-ai
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Intel compute runtime (driver GPU incluido): https://github.com/intel/compute-runtime
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
