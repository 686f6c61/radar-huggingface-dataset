# raymerjacque/Electra-Micro-Q4_K_M-GGUF

## Resumen

Electra-Micro es un modelo multimodal de vision y texto de 2.0B parametros desarrollado por MakuluLinux para su sistema operativo con IA (codenamed Rift) y para flujos de trabajo de escritorio Linux, analisis de capturas de pantalla, OCR, tool calling, ejecucion de comandos, DevOps y programacion. Esta ficha corresponde a la cuantizacion Q4_K_M en formato GGUF publicada por el usuario raymerjacque, que incluye el nucleo de lenguaje cuantizado junto con un proyector multimodal F16 separado para las capacidades de vision.

El modelo parte de la base ibm-granite/granite-4.0-h-tiny y ha sido sometido a un pipeline de post-entrenamiento en tres etapas (SFT, DPO contrastivo de verificacion y RLVR/GRPO en sandbox) orientado a tool calling, razonamiento, recuperacion de fallos del sistema operativo, diagnostico de logs ruidosos y seguimiento estricto de instrucciones. Su relevancia actual reside en que ofrece capacidades multimodales y de agente en un tamano que cabe en GPUs de 2 a 4 GB de VRAM, con un rendimiento declarado de unos 97,7 tokens por segundo en una GPU Vulkan de 4 GB.

La publicacion incluye dos artefactos: el modelo de lenguaje cuantizado a 4 bits (aproximadamente 1,02 GiB) y un proyector multimodal en F16 (aproximadamente 361 MiB). El modelo puede ejecutarse tambien en modo solo texto sin el proyector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + proyector + nucleo de lenguaje), base ibm-granite/granite-4.0-h-tiny |
| Parametros totales | 1.728.801.600 (aproximadamente 1,73B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion de ejemplo con `-c 16384`); entrenamiento con MAX_LEN = 4096 |
| Tipos de cuantizacion | Q4_K_M (nucleo de lenguaje); proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (Electra-Micro-Q4_K_M.gguf y mmproj-Electra-Micro-F16.gguf) |

## Arquitectura y entrenamiento

El modelo combina un nucleo de lenguaje transformer cuantizado a 4 bits con una torre de vision y un proyector multimodal en precision completa F16. La torre de vision y el proyector se mantienen congelados durante el post-entrenamiento, aplicando LoRA (r=32, lora_alpha=64) exclusivamente sobre las capas del modelo de lenguaje, lo que preserva el anclaje visual nativo, la lectura de capturas de interfaz y la precision de OCR.

El pipeline de post-entrenamiento consta de tres etapas. La primera es un SFT con un corpus equilibrado de mas de 941 trayectorias de alta senal, que incluye anclas de identidad y flujo de trabajo de la V1, 504 trayectorias verificadas de la V2 y 217 episodios densos de backend de sistema operativo de la V3 (con una media de 19,46 turnos, 100% de uso de herramientas, 82,5% de trazas con etiquetas think fundamentadas y 113 bucles reales de recuperacion ante errores de salida o ficheros ausentes). La segunda etapa es un DPO contrastivo de verificacion con 300 pares que penaliza el cese prematuro y las afirmaciones de finalizacion no verificadas, y refuerza los limites numericos exactos y el formato JSON sin vallas. La tercera etapa es un RLVR/GRPO en sandbox con 680 prompts deterministas que verifican suites de unittest en Python, enrutamiento exacto de esquemas JSON de 16 herramientas, comprobaciones estrictas de limites y formato, y aritmetica de recursos Linux y de cache KV GQA. El entrenamiento se realizo en BF16 nativo con MAX_LEN = 4096 y enmascaramiento de perdida solo sobre el asistente.

## Capacidades

- Generacion de texto y razonamiento tecnico en dominios de Linux, DevOps y programacion.
- Vision multimodal nativa: inspeccion de capturas de pantalla, OCR en escenarios limpios, densos, modo oscuro y rotados, lectura de recibos, tablas, trazas de terminal, errores de `systemctl`/`ss`/`apt`, capturas de bugs de codigo, graficos, toggles de interfaz y diffs visuales.
- Tool calling y function calling con extraccion de argumentos tipados, manejo de casos negativos sin herramienta y rechazo de comandos destructivos.
- Ejecucion de comandos Linux y pipelines bash en sandbox.
- Razonamiento multi-paso con etiquetas think fundamentadas para depuracion, matematicas, logica y comprobaciones de restricciones.
- Generacion de codigo ejecutable con verificacion mediante tests unitarios en Python.
- Cumplimiento estricto de restricciones de formato, incluido JSON sin vallas y limites numericos exactos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 16.384 tokens, suficiente para hilos de soporte con historial extenso y adjuntos de capturas de pantalla que el modelo puede analizar mediante el proyector multimodal.
- Diagnostico de sistemas Linux: con sus trazas de razonamiento y su entrenamiento especifico en recuperacion de fallos, el modelo interpreta errores de `systemctl`, `apt` y `ss` a partir de capturas o texto de log y propone comandos de recuperacion no destructivos.
- Generacion de codigo en produccion: soporta tool calling y generacion de codigo Python verificable con unittest, por lo que puede integrarse en pipelines de CI/CD para generar parches y validar su ejecucion en sandbox.
- Automatizacion de escritorio con IA: el modelo esta disenado para el sistema operativo Rift de MakuluLinux y puede analizar capturas de interfaz, leer graficos y toggles, y ejecutar acciones mediante herramientas en distribuciones Ubuntu, Debian, Arch, Fedora, openSUSE y NixOS.
- OCR y extraccion de datos de documentos: su rendimiento declarado del 95,8% en vision y OCR lo hace adecuado para digitalizar recibos, tablas y capturas de terminal con rotacion o modo oscuro.
- Agentes DevOps con ejecucion en sandbox: el entrenamiento RLVR/GRPO sobre pipelines bash y esquemas JSON de 16 herramientas permite construir agentes que ejecutan comandos, verifican resultados y se recuperan de errores de salida distinto de cero.
- Triaje de logs ruidosos: el modelo fue entrenado especificamente en busqueda de aguja en logs ruidosos con un menu de 16 herramientas, lo que lo hace util para localizar la causa raiz en salidas extensas de sistemas.

## Benchmarks y rendimiento

Los resultados declarados por el autor se obtuvieron localmente con `llama-server` sobre Vulkan, con `--jinja`, `-fa on`, `-ngl 99` y `-c 4096`, sobre 139 pruebas:

| Categoria | Pruebas | Puntuacion | Notas |
|---|---:|---:|---|
| Vision y OCR | 24 | 23/24 (95,8%) | OCR limpio, denso, modo oscuro y rotado; recibos, tablas, trazas, errores de sistema, graficos y diffs visuales (aproximadamente 2,4 s por imagen) |
| Tool calling | 25 | 24/25 (96,0%) | Menu de 10 herramientas Linux/OS, extraccion de argumentos tipados, rechazo de comandos destructivos |
| Codigo ejecutable | 20 | 15/20 (75,0%) | Ejecucion en vivo de tests unitarios Python (+25% respecto a la version solo texto anterior) |
| Chat general e informacion | 20 | 15/20 (75,0%) | Respuestas factuales y tecnicas concisas |
| Razonamiento y restricciones | 25 | 17/25 (68,0%) | Aritmetica, acertijos logicos, diagnostico Linux y restricciones estrictas de formato JSON |
| Comandos Linux y ejecucion en sandbox | 25 | 16/25 (64,0%) | Comandos CLI cotidianos y 4/5 pipelines bash ejecutados en sandbox |
| Rendimiento | — | 97,7 tok/s | Latencia media de texto de 1,04 s y arranque en frio de 1,5 s en RX 5500M (4 GB VRAM) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,02 GiB para el nucleo de lenguaje Q4_K_M y aproximadamente 361 MiB adicionales para el proyector multimodal F16; el autor indica que el modelo cabe en GPUs de 2 a 4 GB.
- GPU recomendadas: el autor ha verificado el funcionamiento en una AMD RX 5500M de 4 GB mediante Vulkan. No se han publicado datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPUs con 4 GB o mas de VRAM; tambien puede ejecutarse en portatiles antiguos segun el autor.
- Opciones de despliegue: `llama-server` con `--mmproj` para vision y texto, y `llama.cpp` en general; el modelo puede ejecutarse en modo solo texto sin el proyector. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 97,7 tokens por segundo, 1,04 s de latencia media de texto, 1,5 s de arranque en frio y aproximadamente 2,4 s por imagen en la RX 5500M con Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Electra-Micro Q4_K_M | aproximadamente 1,73B (2.0B declarados) | 16.384 tokens | Si (mmproj F16) | lfm1.0 | GGUF en Hugging Face |
| ibm-granite/granite-4.0-h-tiny | no disponible | no disponible | no disponible | no disponible | Modelo base en Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y se obtuvieron en un unico entorno local (Vulkan, RX 5500M); no hay evaluacion independiente.
- El rendimiento en razonamiento y restricciones (68,0%) y en comandos Linux y ejecucion en sandbox (64,0%) es el mas bajo de las categorias evaluadas, lo que limita su uso en tareas que exijan precision aritmetica o ejecucion de comandos sin supervision.
- Riesgo de alucinacion: no se han publicado datos especificos, pero el modelo es de tamano reducido y el autor menciona entrenamiento contra afirmaciones de finalizacion no verificadas, lo que sugiere que este comportamiento era un problema conocido.
- Idiomas soportados: no disponible; no se confirma soporte multilingue.
- Restricciones de licencia: la licencia es lfm1.0 (etiquetada como "other"), por lo que deben revisarse las condiciones de uso comercial antes de desplegarlo en produccion.
- El modelo esta orientado a Linux y a su sistema operativo propietario Rift; su comportamiento fuera de ese dominio no esta documentado.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo en BF16 original.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Micro-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
