# omko-ai/Inkling-2-Mini-PTL-OV

## Resumen

Inkling-2-Mini-PTL-OV es una compilacion cuantizada a 2 bits (denominada omko-2bit) del modelo Inkling-2-Mini de Thinking Machines Lab, un modelo MoE de 26.000 millones de parametros, preparada por omko-ai para ejecutarse en la GPU Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake) mediante OpenVINO. El repositorio incluye el modelo en formato OpenVINO, la herramienta `omko` 0.6.8 como paquete pip con los kernels GPU propios y el controlador grafico de Intel 26.22.38646.4 para equipos que carezcan de el.

El objetivo es claro: llevar un MoE de 26B a un portatil con grafica integrada Intel, ocupando 8,9 GB en disco y con un pico de memoria de 17,2 GB, manteniendo una precision media del 82,4 % en seis benchmarks frente al 86,9 % del modelo original (que ocupa 20,2 GB). Es relevante porque demuestra que una cuantizacion de 2 bits bien disenada puede superar a builds de 3 bits de otros autores en relacion precision/tamano, habilitando inferencia local de un modelo de razonamiento en hardware de consumo Intel.

La ventana de contexto es de 65.536 tokens y la entrada es solo texto: el modelo original acepta imagenes, pero esta build las descarta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; cuantizado a 2 bits con receta Omko Fit v1 |
| Parametros totales | 26B (segun la model card del build) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | omko-2bit (2 bits); en el repo GGUF hermano: Omko IQ2_XXS (10,1 GB) y Omko Q2_K (9,1 GB) |
| Idiomas soportados | Ingles (tag `en` en Hugging Face) |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base bajo Apache 2.0 |
| Formato de pesos | OpenVINO (repositorio de 9,0 GB, modelo de 8,9 GB) |
| Runtime | omko 0.6.8 con OpenVINO 2026.4.1 |
| Hardware objetivo | Intel Core Ultra serie 3 (Panther Lake), GPU Arc B390 |
| Sistema operativo | Linux, Ubuntu 24.04 o posterior |
| Pico de memoria | 17,2 GB |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un Mixture of Experts de 26.000 millones de parametros desarrollado por Thinking Machines Lab, con capacidad multimodal (texto e imagen) en su version original. Esta build de omko-ai es una cuantizacion a 2 bits de ese modelo, generada con la receta propietaria "Omko Fit v1", y compilada para el backend OpenVINO con kernels GPU especificos de omko para la arquitectura Arc B390 de Panther Lake.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones especificas de atencion o decodificacion del modelo base. La cuantizacion a 2 bits es el elemento tecnico destacable de esta build: segun la tabla publicada por el autor, omko-2bit (8,9 GB, 82,4 % de precision media) supera en precision a todas las builds de 2 y 3 bits comparadas, incluidas IQ2_XXS de bartowski (10,3 GB, 81,4 %) e IQ3_XXS de ISTA (10,6 GB, 81,4 %), acercandose al modelo original (20,2 GB, 86,9 %) con menos de la mitad del tamano.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso (el modelo base esta orientado a tareas de razonamiento, segun los benchmarks reportados: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT y LiveCodeBench v6).
- Generacion de codigo, evaluada mediante LiveCodeBench v6 en la tabla de precision del autor.
- Matematicas competitivas: el conjunto de evaluacion incluye AIME 2025, HMMT febrero 2025 y HMMT febrero 2026.
- Entrada solo texto en esta build; el modelo original acepta imagenes, pero la version OpenVINO para Panther Lake no.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun el tag de idioma del repositorio.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil con Panther Lake: el modelo corre integramente en la GPU Arc B390 con un pico de 17,2 GB de memoria, lo que permite mantener conversaciones multi-turno de hasta 65.536 tokens sin conexion a la nube ni GPU dedicada.
- Razonamiento tecnico y resolucion de problemas en el puesto de trabajo: los benchmarks de evaluacion (GPQA Diamond, MMLU-Pro) indican competencia en preguntas cientificas y de conocimiento avanzado, util para consultas tecnicas locales con datos que no deben salir del equipo.
- Generacion y revision de codigo en local: LiveCodeBench v6 forma parte de la evaluacion del build; el modelo puede asistir en tareas de programacion dentro de un flujo de desarrollo en Linux sin depender de APIs externas.
- Prototipado de agentes y pipelines de IA en hardware Intel: al ejecutarse sobre OpenVINO 2026.4.1 con la herramienta `omko`, sirve para validar aplicaciones de IA generativa en equipos con grafica integrada antes de desplegar en servidores.
- Educacion e investigacion con presupuesto de hardware reducido: un MoE de 26B en 8,9 GB permite a estudiantes e investigadores experimentar con modelos de razonamiento de gran escala en un portatil, algo inviable con el modelo original de 20,2 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio publica una tabla de precision frente a tamano con seis builds alternativas, por lo que es un caso de estudio practico para medir el impacto de la cuantizacion de 2 bits en modelos MoE.
- Despliegue de chat de bajo consumo en entornos Ubuntu 24.04: el comando `omko chat` descarga el modelo y lo ejecuta con un tiempo de carga de unos 10 segundos tras la primera ejecucion (50 segundos la primera vez), adecuado para herramientas internas de consulta textual.

## Benchmarks y rendimiento

La model card publica una tabla comparativa de precision media (promedio de GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6) frente al tamano de distintas builds de baja precision:

| Build | Tamano (GB) | Precision media |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 % |
| omko-2bit (esta build) | 8,9 | 82,4 % |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 % |
| bartowski IQ2_XXS | 10,3 | 81,4 % |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 % |
| ISTA IQ3_XXS | 10,6 | 81,4 % |
| Modelo original | 20,2 | 86,9 % |

No se han publicado resultados desglosados por benchmark individual en la informacion disponible, ni comparaciones con modelos de otros fabricantes.

## Requisitos de hardware

- VRAM/memoria: pico de 17,2 GB de memoria; el modelo ocupa 8,9 GB en disco (repositorio de 9,0 GB).
- GPU objetivo: Intel Arc B390 integrada en procesadores Intel Core Ultra serie 3 (Panther Lake). No es compatible con GPUs NVIDIA, AMD ni Apple en esta build; para esas plataformas el autor ofrece la build GGUF en `omko-ai/Inkling-2-Mini-llama_cpp-GGUF` (Omko IQ2_XXS de 10,1 GB y Omko Q2_K de 9,1 GB) para llama.cpp.
- Cabe en GPU de consumo: si, especificamente en la grafica integrada Arc B390 de Panther Lake; no hay datos para otras GPU de consumo.
- Sistema operativo: Linux, Ubuntu 24.04 o posterior.
- Despliegue: herramienta `omko` 0.6.8 (paquete pip con extra `openvino`, instalable via pipx) sobre OpenVINO 2026.4.1. Instalacion del controlador Intel GPU 26.22.38646.4 incluida en el repositorio, sin necesidad de permisos de administrador. Comando de chat: `omko chat omko-ai/Inkling-2-Mini-PTL-OV`. Diagnostico con `omko doctor`.
- Tiempos de carga: aproximadamente 50 segundos la primera vez y aproximadamente 10 segundos en ejecuciones posteriores.
- Latencia y throughput de generacion: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

La comparativa disponible es entre builds cuantizadas del mismo modelo base (Inkling-2-Mini de 26B MoE):

| Build | Tamano (GB) | Precision media | Formato / destino | Licencia |
|---|---|---|---|---|
| omko-2bit (esta build) | 8,9 | 82,4 % | OpenVINO, Arc B390 (Panther Lake) | OOML v1.0 |
| Omko IQ2_XXS (GGUF) | 10,1 | no disponible | llama.cpp, GPU/CPU/Mac | OOML v1.0 |
| Omko Q2_K (GGUF) | 9,1 | no disponible | llama.cpp, GPU/CPU/Mac | OOML v1.0 |
| bartowski IQ2_XXS | 10,3 | 81,4 % | GGUF | no disponible |
| ISTA IQ3_XXS | 10,6 | 81,4 % | GGUF | no disponible |
| Modelo original | 20,2 | 86,9 % | texto e imagen | Apache 2.0 |

No se dispone de comparaciones con modelos de otros fabricantes de tamano o categoria similares en la informacion proporcionada.

## Limitaciones y advertencias

- Solo entrada de texto: el modelo original acepta imagenes, pero esta build OpenVINO no; cualquier caso de uso multimodal queda fuera.
- Solo ingles: el tag de idioma del repositorio es `en`; no hay soporte declarado de castellano ni de otros idiomas.
- Perdida de precision por cuantizacion: 82,4 % frente al 86,9 % del modelo original, una caida de 4,5 puntos en la media de seis benchmarks; en tareas de razonamiento dificil el impacto puede ser mayor.
- Restriccion de hardware muy estricta: requiere Intel Core Ultra serie 3 (Panther Lake) con GPU Arc B390 y Ubuntu 24.04 o posterior; no funciona en otras GPU sin usar la build GGUF alternativa.
- Licencia OOML v1.0: es una licencia "other" distinta de Apache 2.0 (la del modelo base); deben revisarse los terminos de LICENSE y NOTICE antes de cualquier uso comercial.
- Riesgo de alucinacion: no hay datos especificos publicados en la informacion disponible; como todo modelo generativo de texto, requiere verificacion en aplicaciones de produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Dependencia de la herramienta `omko` y de OpenVINO 2026.4.1: el despliegue esta ligado a versiones concretas del runtime y del controlador grafico incluidas en el repositorio.
- Pico de memoria de 17,2 GB: puede ser restrictivo en equipos Panther Lake con configuraciones de memoria reducidas, ya que la GPU comparte memoria con el sistema.
- El repositorio tiene un uso muy bajo (232 descargas, 5 likes en el momento de la consulta), por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Perfil del autor: https://huggingface.co/omko-ai
- Receta Omko Fit v1 (changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Intel compute runtime: https://github.com/intel/compute-runtime
