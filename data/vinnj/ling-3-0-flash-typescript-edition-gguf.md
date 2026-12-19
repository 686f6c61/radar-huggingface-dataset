# vinnj/Ling-3.0-flash-TypeScript-Edition-GGUF

## Resumen

Ling-3.0-flash-TypeScript-Edition-GGUF es una cuantizacion GGUF en formato Q4_K_M de un corte especializado del modelo MoE inclusionAI/Ling-3.0-flash, publicado por el usuario vinnj. El modelo base ha sido podado de 512 a 128 expertos por capa MoE en 40 capas, manteniendo 8 expertos activos por token, y se ha orientado explicitamente a generacion de codigo TypeScript. El resultado es un unico archivo de 20,4 GB con contexto de 262K y licencia MIT.

El modelo resuelve el problema de ejecutar un MoE grande de codigo en hardware de consumo: segun el autor, alcanza 47/48 en seis tareas de TypeScript en un Mac mini M4 de 16 GB, frente a 46/48 de gpt-5-mini en las mismas pruebas, con una velocidad de escritura de unos 20 tokens/s y lectura de 37 a 45 tokens/s. Es relevante porque demuestra que un MoE podado y cuantizado puede competir en tareas de codigo especializadas con modelos propietarios cerrados, ejecutandose localmente.

La ficha se centra en la variante publicada en este repositorio; los datos del modelo base no incluidos en la informacion disponible se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `bailingmoe3` (transformer con mezcla de expertos); 40 capas MoE con 128 expertos por capa y 8 activos por token |
| Parametros totales | 33.777.908.192 (metadatos del Hub) |
| Parametros activos | no disponible (8 expertos activos por token en 40 capas MoE, sin cifra total de parametros activos) |
| Longitud de contexto | 262K |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (un archivo de 20.395.487.680 bytes, SHA-256 `e9ae4335a36ed49e8262add1099459a807692edb18c6252ba855f0923c52f602`) |

## Arquitectura y entrenamiento

El modelo es un corte del MoE inclusionAI/Ling-3.0-flash: se han reducido los expertos de 512 a 128 por capa en las 40 capas MoE, con 8 expertos activos por token, y se ha cuantizado a Q4_K_M en formato GGUF compatible con `bailingmoe3`. El repositorio incluye un archivo de pines (`Ling-3.0-flash-TS128-Q4_K_M.kraits-pins.txt`) para el plugin Kraits 0.6.17, que permite ejecutar el modelo en Macs Apple silicon con 16 GB o mas bajo macOS 15 o superior.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El autor indica que el prompt de la tarea Jest fue reescrito por el tester de la release y no fue visto durante el ajuste del modelo, lo que sugiere que hubo algun tipo de ajuste orientado a TypeScript, aunque no se detalla su naturaleza.

## Capacidades

- Generacion de codigo TypeScript, incluidos tipos y genericos, rutas Express, manejo de errores asincronos, conversion de JavaScript a TypeScript estricto y componentes React.
- Generacion de suites de tests con Jest.
- Razonamiento y generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad multilingue limitada al ingles segun los metadatos del Hub (idiomas: en).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Migracion de JavaScript a TypeScript estricto: el modelo obtuvo 8/8 en la tarea de conversion JS a TypeScript estricto en la evaluacion del autor, por lo que es adecuado para refactorizar modulos legacy en pipelines de CI o tareas puntuales de desarrollador.
- Generacion de componentes React: obtuvo 8/8 en la tarea de componente React, lo que permite usarlo como asistente local para scaffolding de componentes con tipado.
- Escritura de tests con Jest: obtuvo 8/8 en la tarea de suite Jest, util para generar tests unitarios a partir de funciones o modulos existentes.
- Implementacion de rutas Express: obtuvo 7/8 en la tarea de ruta Express, adecuado para generar endpoints con manejo de errores y tipado, revisando manualmente los casos limite.
- Asistencia local en portatiles Apple silicon: con 20,4 GB de pesos y unos 20 tokens/s de escritura en un Mac mini M4 de 16 GB via Kraits, permite autocompletado y generacion de codigo sin salida a la nube.
- Despliegue en servidores con llama.cpp, LM Studio u Ollama: el GGUF es estandar y funciona en llama.cpp con 32 GB o mas de RAM/VRAM, o con offloading `--n-cpu-moe`, lo que facilita servir el modelo en entornos de desarrollo internos.
- Procesamiento de repositorios grandes: el contexto de 262K tokens permite pasar archivos o conjuntos de archivos extensos para tareas de analisis y generacion de codigo en una sola pasada.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Mac mini M4 de 16 GB el 6 de noviembre de 2026, temperatura 0, con el lanzador tal como se distribuye. Las mismas prompts se usaron para ambos modelos.

| Tarea | Ling TS128 + Kraits 0.6.17 | gpt-5-mini |
|---|---:|---:|
| Ruta Express | 7 | 8 |
| Tipos y genericos | 8 | 8 |
| Manejo de errores asincronos | 8 | 8 |
| Suite de tests Jest | 8 | 6 (media de 3 ejecuciones: 8, 8, 2) |
| JS a TypeScript estricto | 8 | 8 |
| Componente React | 8 | 8 |
| **Total** | **47/48** | **46/48** |

Velocidad medida: escritura de 19,6 a 20,7 tokens/s (media 20,4) y lectura de 37 a 45 tokens/s. Las respuestas de Ling fueron identicas en todas las ejecuciones a temperatura 0; las de gpt-5-mini variaron entre ejecuciones, por lo que su puntuacion en Jest es la media de 3 ejecuciones y el resto son ejecuciones unicas del 2 de noviembre. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 20,4 GB para el archivo Q4_K_M; el autor indica 32 GB o mas de RAM/VRAM para ejecucion nativa en llama.cpp, o menos con offloading `--n-cpu-moe`.
- Apple silicon: Mac con 16 GB o mas y macOS 15 o superior mediante Kraits 0.6.17; medido a unos 20 tokens/s de escritura en un Mac mini M4 de 16 GB.
- GPU NVIDIA de consumo: el autor promociona Taipan VMM v1.1.0 para ejecutar el modelo en GPUs NVIDIA de 8 GB o Macs de 16 GB (CUDA 12/13, Vulkan 1.3 y Metal).
- Opciones de despliegue: llama.cpp (`llama-cli -hf vinnj/Ling-3.0-flash-TypeScript-Edition-GGUF:Q4_K_M`), LM Studio, Ollama (`ollama run hf.co/vinnj/Ling-3.0-flash-TypeScript-Edition-GGUF`) y el servidor Kraits (`kraits-server.sh`).
- Latencia y throughput: 19,6-20,7 tokens/s de escritura y 37-45 tokens/s de lectura en Mac mini M4 de 16 GB; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-TS128 Q4_K_M (este) | 33,8B totales, MoE podado (128 expertos/capa, 8 activos) | 262K | 47/48 | MIT | GGUF en Hugging Face |
| gpt-5-mini | no disponible | no disponible | 46/48 | propietaria | API |
| inclusionAI/Ling-3.0-flash (base) | no disponible (512 expertos/capa en el original) | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita a los datos disponibles. No hay informacion sobre el rendimiento de la variante Qwen4-35B-A3B-Cyber-128E-GGUF del mismo autor en estas mismas tareas.

## Limitaciones y advertencias

- La evaluacion es de 48 puntos en seis tareas de TypeScript, realizada por el propio autor de la release; no es un benchmark estandar ni ha sido replicada por terceros.
- El modelo esta orientado a TypeScript y su rendimiento en otros lenguajes o tareas generales no esta documentado.
- Los metadatos del Hub indican solo ingles como idioma soportado.
- El archivo de pines incluido directamente en el repo corresponde a Kraits 0.6.16; para Kraits 0.6.17 hay que copiar el archivo del tarball de la release, segun advierte el autor.
- El podado de 512 a 128 expertos puede degradar capacidades del modelo base fuera del dominio de codigo TypeScript; no hay evaluaciones publicadas al respecto.
- No hay datos sobre sesgos, alucinaciones, tool calling ni uso en produccion.
- La licencia MIT del repo cubre esta cuantizacion, pero conviene verificar la licencia del modelo base inclusionAI/Ling-3.0-flash antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vinnj/Ling-3.0-flash-TypeScript-Edition-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Kraits 0.6.17 (repositorio): https://github.com/1picassoai/kraits
- Kraits 0.6.17 (release): https://github.com/1picassoai/kraits/releases/download/v0.6.17/kraits-v0.6.17-macos-arm64.tar.gz
- Taipan VMM (repositorio): https://github.com/1picassoai/taipan-vmm
- Taipan VMM (release): https://github.com/1picassoai/taipan-vmm/releases/latest
- Demo Taipan VMM: https://taipan-vmm.juvina.ai/?utm_source=hf
- Space de demo: https://huggingface.co/spaces/vinnj/taipan-vmm-qwen4-live
- Otro modelo del autor: https://huggingface.co/vinnj/Qwen4-35B-A3B-Cyber-128E-GGUF
