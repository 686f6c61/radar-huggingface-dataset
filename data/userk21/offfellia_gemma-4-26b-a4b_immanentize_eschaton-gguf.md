# Userk21/OFFFELLIA_gemma-4-26B-A4B_Immanentize_eschaton.gguf

## Resumen

OFFFELLIA_gemma-4-26B-A4B_Immanentize_eschaton.gguf es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario Userk21. El nombre sugiere una variante o derivado del modelo Gemma 4 26B A4B (arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos), aunque la model card no documenta el origen, el proceso de ajuste ni las caracteristicas del modelo base.

La model card disponible no describe el modelo en si: su contenido consiste en una configuracion de servidor `llama-server` (contexto 70000, `-ngl 99`, `--n-cpu-moe 99`, KV cache cuantizada a q8_0, Flash Attention activada, modo agente y razonamiento activados) y en la documentacion de un fork personal de `llama.cpp` con compilacion offline, tema CRT verde fosforo, Vulkan y LTO. El repositorio ocupa 31,4 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada y debe evaluarse con cautela: se trata de un artefacto de autor individual sin licencia declarada, sin idiomas declarados, sin pipeline especificado y sin resultados de evaluacion publicados. Resulta util unicamente como referencia de configuracion de inferencia local para un modelo MoE de ese tamano en hardware consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "26B-A4B"); detalles no disponibles |
| Parametros totales | 26B (segun el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | A4B, aproximadamente 4B (segun el nombre del repositorio; no confirmado) |
| Longitud de contexto | 70000 tokens en la configuracion de ejemplo de `llama-server`; contexto nativo no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante referenciada en la model card); KV cache q8_0 en la configuracion de ejemplo |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la licencia MIT citada en la model card corresponde al fork de llama.cpp, no al modelo) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no documenta la arquitectura interna del modelo. El identificador del repositorio indica una arquitectura Mixture-of-Experts con 26B parametros totales y unos 4B activos por token, lo que encaja con la configuracion de ejemplo, que emplea `--n-cpu-moe 99` para descargar las capas expertas a CPU mientras el resto se ejecuta en GPU. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo.

La unica informacion tecnica sustantiva procede del fork de `llama.cpp` documentado en la model card: compilacion 100% offline (`GGML_CCACHE=OFF`, `LLAMA_USE_PREBUILT_UI=OFF`, `LLAMA_CONNECT=OFF`), eliminacion de service workers y pings externos, herramientas de servidor y proxy MCP habilitados por defecto, tema web CRT verde fosforo, y optimizaciones de compilacion con Vulkan, LTO, `-march=native` y `-fno-semantic-interposition`. La configuracion de inferencia usa `-b 2048 -ub 512`, `-ctk q8_0 -ctv q8_0`, `-fa on`, `--parallel 1`, `--agent`, `--tools all`, `--reasoning on`, `--kv-unified` y `--load-mode mmap`.

## Capacidades

- Generacion de texto: capacidad basica esperable en un modelo de lenguaje, no verificada en la informacion disponible.
- Razonamiento: la configuracion de ejemplo activa `--reasoning on`, lo que sugiere soporte de modo de razonamiento o etiquetas think; no se detalla su funcionamiento.
- Uso de herramientas: la configuracion habilita `--tools all` y `--agent`, indicando soporte de tool calling y modo agente en el servidor `llama-server`.
- Razonamiento multi-paso y agentes: soportado a traves del modo agente del servidor y del proxy MCP incluido en el fork.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.
- Contexto largo: la configuracion de ejemplo fija 70000 tokens, con KV cache cuantizada a q8_0 para reducir el consumo de memoria.

## Casos de uso

- Inferencia local en hardware consumer: el modelo, en cuantizacion Q4_K_M, cabe en el espacio de 31,4 GB del repositorio y puede ejecutarse con `llama.cpp` descargando las capas expertas a CPU (`--n-cpu-moe`), lo que permite probar un MoE de 26B en equipos sin GPU de gran VRAM.
- Servidor de chat personal con contexto largo: la configuracion de ejemplo con 70000 tokens de contexto y KV cache q8_0 permite mantener conversaciones extensas o procesar documentos largos en un servidor local en el puerto 2323.
- Flujos con agentes y herramientas: gracias a `--agent`, `--tools all` y el proxy MCP habilitado por defecto, el modelo puede integrarse en pipelines donde necesite invocar herramientas locales o remotas en un entorno controlado y sin conexion.
- Entorno aislado y sin telemetria: el fork elimina descargas en tiempo de compilacion, service workers y pings externos, por lo que es adecuado para despliegues en redes air-gapped o con requisitos estrictos de privacidad.
- Evaluacion comparativa de cuantizaciones: al disponer de una variante Q4_K_M concreta, sirve como punto de partida para medir calidad y velocidad frente a otras cuantizaciones del mismo modelo base.
- Prototipado de razonamiento con etiquetas think: la opcion `--reasoning on` permite experimentar con modos de razonamiento explicito en tareas de analisis o resolucion de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, un MoE de 26B en Q4_K_M ocupa del orden de 15-17 GB de pesos; con KV cache q8_0 para 70000 tokens el consumo adicional depende del numero de capas y cabezas, no documentado.
- GPU recomendadas: no disponibles. La configuracion de ejemplo usa Vulkan con `-ngl 99` y descarga las capas expertas a CPU, lo que sugiere ejecucion en GPU consumer con soporte Vulkan (por ejemplo, AMD o NVIDIA con drivers Vulkan).
- Cabe en GPU consumer: probablemente si se combina GPU y CPU con `--n-cpu-moe`, aunque no hay datos verificados.
- Opciones de despliegue: `llama.cpp` / `llama-server` (unica opcion documentada); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion usa `-t 6 -tb 6`, `--parallel 1` y `--cpu-strict 1`, orientada a un unico usuario con 6 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OFFFELLIA_gemma-4-26B-A4B (este repo) | 26B totales / ~4B activos (segun nombre) | 70000 en config de ejemplo | no disponible | GGUF, 31,4 GB, 0 descargas |
| Gemma 4 26B A4B (modelo base presumible) | 26B totales / ~4B activos | no disponible | no disponible | no disponible en la informacion |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no describe el modelo: no hay informacion sobre datos de entrenamiento, ajuste, evaluacion ni comportamiento esperado.
- Licencia no declarada: no puede asumirse uso comercial; la licencia MIT visible pertenece al fork de `llama.cpp`, no a los pesos.
- Riesgo de alucinacion: desconocido, al no existir evaluaciones publicadas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no declarados; el comportamiento multilingue es incierto.
- Repositorio sin traccion: 0 descargas y 0 likes, sin pipeline declarado, lo que dificulta verificar su procedencia y calidad.
- El nombre del repositorio y el contenido de la model card (referencias politicas, imagenes y texto criptico) no aportan informacion tecnica fiable sobre el modelo.
- La configuracion de ejemplo desactiva autenticacion en herramientas (`server_tools_allow_unauth = true`) y abre CORS a cualquier origen (`--cors-origins "*"`), lo que no es recomendable en produccion.
- El contexto de 70000 tokens es una opcion de servidor, no necesariamente el contexto nativo entrenado del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Userk21/OFFFELLIA_gemma-4-26B-A4B_Immanentize_eschaton.gguf
- DOI asociado: https://doi.org/10.57967/hf/12594
- Repositorio upstream de llama.cpp: https://github.com/ggml-org/llama.cpp
- Biblioteca ggml: https://github.com/ggml-org/ggml
- Enlace citado en la model card (fact sheet de la Casa Blanca): https://www.whitehouse.gov/fact-sheets/2026/09/fact-sheet-president-donald-j-trump-inaugurates-the-era-of-super-intelligence/
