# netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF

## Resumen

Qwen4-35B-A3B-opencode-adapted-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B (arquitectura MoE de 35B parametros totales y 3B activos) con el adaptador de Harness Hub para el agente de codigo OpenCode fusionado en los pesos. Lo publica NetProjects, un tercero no afiliado a Alibaba ni a Harness Hub, y esta pensado para ejecutarse en llama.cpp y aplicaciones derivadas sin necesidad de cargar un adaptador separado.

El valor principal de esta publicacion es que combina tres piezas: el modelo base de Qwen, un ajuste especifico para el harness de OpenCode que reduce el numero de tokens de salida y de llamadas a herramientas por intento resuelto, y un conjunto de cuantizaciones (de Q2_K a Q8_0) con matriz de importancia propia. El repositorio incluye ademas el proyector de vision en BF16, por lo que el pipeline es image-text-to-text y admite entrada de imagenes.

Es relevante ahora porque permite desplegar localmente un agente de programacion con razonamiento configurable (low, high, xhigh) en equipos de 24 a 64 GB de memoria unificada, sin depender de APIs externas y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con capa MTP y tabla de n-gram; proyector de vision para entrada de imagen |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | 3B (indicado en el nombre del modelo, A3B) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de ejecucion usa 32768 tokens y las mediciones de memoria se hicieron con 16K |
| Tipos de cuantizacion | Q2_K, Q2_K_XL, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (GGUF); proyector de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas archivo mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El adaptador de Harness Hub se fusiono en los pesos BF16 originales mediante la formula W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que entrena, de modo que el resultado es un unico modelo sin adaptador externo. La fusion se hizo sobre la revision e45bb952 de Qwen, que incluye los pesos MTP actualizados.

La conversion a GGUF se realizo con el convertidor de llama.cpp e incluye la capa MTP y la tabla de n-gram. Las cuantizaciones se generaron con una matriz de importancia propia de NetProjects (texto general de calibracion, 300 x 512 tokens); las variantes _XL siguen el esquema por tensor de Unsloth para Qwen4 aplicado con llama.cpp estandar. El proyector de vision proviene de los pesos originales de Qwen y no fue modificado por el adaptador. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable por peticion: low, high y xhigh.
- Generacion y edicion de codigo orientada a tareas de agente (SWE-bench Pro, Terminal-Bench 2.1 segun el autor del adaptador).
- Soporte de tool calling y function calling, verificado en llama-server con llamada a herramienta y devolucion del resultado.
- Capacidades de agente y razonamiento multi-paso dentro del harness OpenCode.
- Entrada de imagenes (image-text-to-text) mediante el archivo mmproj en BF16, con un coste adicional de aproximadamente 1 GB de memoria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think gestionado por la plantilla de chat de llama.cpp (--jinja).

## Casos de uso

- Agente de programacion local en OpenCode: el adaptador esta entrenado especificamente para este harness en los tres niveles de esfuerzo, por lo que se puede usar como modelo por defecto en un flujo de edicion de codigo con llamadas a herramientas sin depender de la nube.
- Automatizacion de tareas de terminal y CI/CD: con la variante Q4_K_XL y 32K de contexto se pueden encadenar comandos, leer su salida y corregir errores en un bucle de varios pasos, reduciendo el numero de llamadas a herramientas por intento resuelto segun las cifras del adaptador.
- Revision de codigo asistida por imagen: gracias al proyector de vision se pueden pasar capturas de pantalla de errores, diagramas o interfaces junto a una pregunta de texto, util para depurar problemas visuales.
- Asistente de desarrollo en portatiles Apple Silicon: las variantes Q2_K a Q4_K_M caben en equipos de 24 a 48 GB de memoria unificada con contexto de 16K, lo que permite trabajar sin conexion.
- Servidor de inferencia compartido con vLLM o llama-server: el formato GGUF y la licencia Apache 2.0 facilitan desplegar el modelo en un nodo con GPU para varios desarrolladores, ajustando el esfuerzo de razonamiento por peticion.
- Generacion de parches y pruebas unitarias: el modo de razonamiento alto y xhigh esta pensado para tareas de varios pasos donde se requiere planificar antes de escribir codigo, con un intercambio controlado de precision por tokens de salida.
- Prototipado de agentes multimodal: al incluir vision y tool calling en un mismo archivo GGUF, sirve para experimentar con agentes que combinan lectura de imagenes y ejecucion de herramientas.

## Benchmarks y rendimiento

Los unicos datos publicados son los del autor del adaptador, medidos sobre el modelo sin cuantizar bajo OpenCode. NetProjects indica explicitamente que no ha evaluado los archivos cuantizados.

| Metrica | low | high | xhigh |
|---|---|---|---|
| SWE-bench Pro, cambio de precision (puntos) | -2.6 | -2.6 | +1.3 |
| SWE-bench Pro, reduccion de tokens de salida por intento resuelto | 24-34% | 24-34% | 24-34% |
| Terminal-Bench 2.1, cambio de precision (puntos) | -3.0 | -1.4 | +2.4 |
| Terminal-Bench 2.1, reduccion de tokens de salida por intento resuelto | 30-45% | 30-45% | 30-45% |

El autor del adaptador tambien reporta menos llamadas a herramientas por intento resuelto, sin cifras concretas. No se han publicado resultados de benchmarks del modelo base ni de las cuantizaciones en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida por el autor con contexto de 16K: 15 GB (Q2_K), 17 GB (Q2_K_XL), 20 GB (Q3_K_XL), 23 GB (Q4_K_M), 25 GB (Q4_K_XL), 26 GB (Q5_K_M), 30 GB (Q6_K) y 38 GB (Q8_0).
- La tabla de n-gram permanece en SSD con --lazy-mode on, por lo que el consumo de memoria es inferior al tamano del archivo.
- Encaje indicado por el autor: 24 GB Mac para Q2_K; 32 GB Mac para Q2_K_XL y Q3_K_XL; 48 GB Mac para Q4_K_M, Q4_K_XL, Q5_K_M y Q6_K; 64 GB Mac para Q8_0.
- La variante recomendada por el autor es Q4_K_XL (38.8 GB en disco, 25 GB de memoria pico).
- El proyector de vision anade aproximadamente 1 GB de memoria.
- No se proporcionan datos de VRAM para GPU dedicadas ni GPU recomendadas (A100, H100, RTX 4090); no disponible.
- Despliegue: llama.cpp (el autor uso la build b12974) mediante llama-server; compatible con las aplicaciones construidas sobre llama.cpp. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | 35B totales / 3B activos (56.376.690.560 segun Hub) | No disponible (ejemplo con 32768) | GGUF con adaptador OpenCode fusionado y vision | Apache 2.0 | Hugging Face, 8 cuantizaciones + mmproj |
| netprojects/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | GGUF del modelo base sin adaptador | Apache 2.0 | Hugging Face |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales / 3B activos | No disponible | GGUF con adaptador Hermes | Apache 2.0 | Hugging Face |
| netprojects/Qwen4-35B-A3B-pi-adapted-GGUF | 35B totales / 3B activos | No disponible | GGUF con adaptador pi | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | GGUF del modelo base con esquema _XL por tensor | Apache 2.0 | Hugging Face |

La diferencia entre estas variantes es el adaptador fusionado y el harness objetivo, no la arquitectura. No hay datos de rendimiento comparativo entre ellas en la informacion disponible.

## Limitaciones y advertencias

- Las cifras de mejora de eficiencia y precision provienen del autor del adaptador y se midieron sobre el modelo sin cuantizar; no hay evaluacion independiente de los archivos GGUF.
- El adaptador se entrena para OpenCode; su comportamiento fuera de ese harness o con otras plantillas de herramientas no esta documentado.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q2_K_XL, Q3_K_XL) degradan la precision de forma no medida; para produccion se recomienda Q4_K_XL o superior.
- El uso de --lazy-mode on depende de mantener la tabla de n-gram en SSD, lo que puede afectar a la latencia en discos lentos.
- Riesgo de alucinacion en tareas de codigo y terminal no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto no esta afiliado a Alibaba, Qwen, Harness Hub, OpenCode ni Unsloth; las marcas y responsabilidades corresponden a sus titulares.
- El repositorio ocupa 311.8 GB y las descargas registradas son 0 en el momento de la consulta, lo que indica una publicacion muy reciente y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- GGUF del modelo base de NetProjects: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Variante Hermes: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Variante pi: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Web del cuantizador: https://netprojects.com
