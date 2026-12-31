# zenlm/zen6-nano-4b

## Resumen

Zen 6 Nano 4B es un modelo multimodal de tipo image-text-to-text distribuido en formato GGUF por zenlm (Zen LM), con pesos derivados de `Qwen/Qwen3.5-4B` y de `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit`. Se presenta en una cuantizacion ternaria PTQ1_0 de 1,75 bits por peso para el modelo de lenguaje, acompanada de dos proyectores de vision alternativos (BF16 y Q8_0) y un borrador especulativo DFlash2 en BF16. El repositorio ocupa 9,2 GB, aunque los cuatro ficheros de inferencia publicados suman 3.567.292.704 bytes.

El modelo apunta a despliegues de agentes y tool calling con huella de memoria reducida: el fichero principal del modelo de lenguaje pesa apenas 949.550.144 bytes (unos 950 MB), lo que permite ejecutarlo en GPUs de consumo y en entornos de borde. La etiqueta `mcp` y las etiquetas `agentic` y `tool-calling` indican soporte declarado para integracion con Model Context Protocol y flujos de agentes.

Es relevante ahora porque combina tres piezas poco habituales en un paquete de menos de 1 GB: cuantizacion ternaria PTQ1_0 con mezcla de tensores en FP32, vision mediante proyecto separado y decodificacion especulativa con un drafter dedicado. El autor advierte explicitamente de que la certificacion de formatos emparejados permanece sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cuantizacion ternaria PTQ1_0; arquitectura base no detallada en la model card |
| Parametros totales | 782.004.736 (metadatos del Hub para el modelo de pesos); el identificador del repositorio indica 4B, discrepancia no aclarada por el autor |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (ternaria, 1,75 bpw) para el modelo de lenguaje; BF16 para el drafter DFlash2 y el proyector de vision; Q8_0 para el proyector de vision alternativo |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje, drafter especulativo y proyectores de vision) |

Detalle de los ficheros publicados:

| Fichero | Rol | Bytes |
|---|---|---|
| `zen6-nano-4b-PTQ1_0.gguf` | Modelo de lenguaje | 949.550.144 |
| `zen6-nano-4b-DFlash2-BF16.gguf` | Borrador especulativo | 1.575.278.432 |
| `zen6-nano-4b-mmproj-BF16.gguf` | Proyector de vision | 675.569.344 |
| `zen6-nano-4b-mmproj-Q8_0.gguf` | Proyector de vision | 366.894.784 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Lo que si se detalla es la construccion de los pesos: el modelo de lenguaje tiene 426 tensores, de los cuales 201 se almacenan en formato ternario PTQ1_0 y los 225 restantes en FP32. Esa mezcla explica que el fichero pese menos de 1 GB pese a declarar 782 millones de parametros en los metadatos del Hub.

El paquete incorpora dos innovaciones tecnicas destacables. La primera es la decodificacion especulativa mediante el fichero `DFlash2-BF16`, un drafter separado de 1.575.278.432 bytes que se carga junto al modelo principal. La segunda es la separacion del codificador visual en ficheros `mmproj` independientes, con dos precisiones alternativas (BF16 y Q8_0) para ajustar el equilibrio entre calidad y memoria. El autor deriva los pesos de `Qwen/Qwen3.5-4B` y de `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit`, y publica un paquete MLX equivalente en 4 bits bajo `zenlm/zen6-nano-4b-mlx`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), mediante los proyectores `mmproj`.
- Tool calling y function calling, segun las etiquetas `tool-calling` y `agentic`.
- Integracion con Model Context Protocol (etiqueta `mcp`), orientada a agentes que consumen herramientas externas.
- Razonamiento multi-paso en flujos de agente, con decodificacion especulativa opcional para reducir latencia.
- Cuantizacion ternaria PTQ1_0, que reduce el peso del modelo de lenguaje a unos 950 MB.
- No se declaran capacidades de audio, thinking mode explicito ni soporte de contexto largo.

## Casos de uso

- Agentes locales con MCP: el modelo puede ejecutarse en una maquina de desarrollo y conectarse a servidores MCP para invocar herramientas, gracias a las etiquetas `mcp` y `tool-calling` y a un peso de modelo de lenguaje inferior a 1 GB.
- Asistentes de vision en movilidad: con el proyector Q8_0 (366.894.784 bytes) el paquete completo cabe en GPUs de consumo y permite describir imagenes o extraer texto de capturas en aplicaciones de escritorio.
- Clasificacion y enrutado de tickets en ingles y chino: la ventana de contexto no esta publicada, por lo que se limita a conversaciones cortas o de un solo turno con historial truncado.
- Prototipado de pipelines agenticos en CI: el fichero PTQ1_0 de 950 MB y el drafter DFlash2 se pueden versionar y verificar con el `SHA256SUMS` incluido, lo que facilita reproducir un snapshot concreto con `hf download --revision`.
- Inferencia en el borde o en portatiles sin GPU dedicada: al ser GGUF, el modelo es candidato a ejecutarse con llama.cpp en CPU, siempre que el runtime soporte el formato PTQ1_0.
- Evaluacion comparativa de cuantizacion ternaria: el repositorio incluye un `eval_report.json` y un paquete MLX en 4 bits, lo que permite contrastar PTQ1_0 frente a 4-bit MLX en la misma tarea.
- Generacion de codigo asistida en editor: el soporte de function calling permite integrarlo en un bucle de edicion con herramientas, aunque no se publican resultados de HumanEval que respalden su calidad en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un fichero `eval_report.json`, pero su contenido no se detalla en la model card, por lo que no se pueden citar cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM para el modelo de lenguaje solo: aproximadamente 0,95 GB en disco para el fichero PTQ1_0; en memoria se anaden los 225 tensores en FP32, aunque la model card no desglosa su peso.
- Paquete multimodal completo con proyector Q8_0: 949.550.144 + 366.894.784 bytes, unos 1,3 GB de pesos, mas overhead de runtime.
- Paquete completo con proyector BF16 y drafter especulativo: 3.567.292.704 bytes, unos 3,6 GB de pesos.
- Cabe en GPUs de consumo; no se especifican modelos concretos (RTX 4090, A100, H100) en la informacion disponible.
- Opciones de despliegue: llama.cpp u otro runtime GGUF que soporte PTQ1_0 para el modelo de lenguaje y `mmproj` para vision. No se confirma compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. El drafter DFlash2 sugiere uso de decodificacion especulativa para reducir latencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zen6-nano-4b | 782.004.736 (metadatos Hub) | no disponible | GGUF (PTQ1_0, BF16, Q8_0) | Apache-2.0 | Multimodal, tool calling, MCP, drafter especulativo |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base declarado; el autor deriva pesos de el |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit | no disponible | no disponible | MLX 2-bit | no disponible en la informacion | Modelo base declarado; cuantizacion ternaria en MLX |
| zenlm/zen6-nano-4b-mlx | no disponible | no disponible | MLX 4-bit | Apache-2.0 | Variante del mismo modelo en 4 bits MLX |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa frente a Qwen3.5-4B, Ternary-Bonsai-2-4B o la variante MLX.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse o derivarse de modelos base no descritos, no hay analisis de sesgo publicado.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones de fidelidad en la informacion disponible.
- Idiomas: solo se declaran en y zh; no hay soporte declarado de castellano.
- Contexto: la longitud de contexto no esta publicada, lo que impide planificar cargas de trabajo con ventanas largas.
- Compatibilidad de runtime: el modelo de lenguaje usa PTQ1_0 y el autor exige explicitamente un runtime que soporte ese formato; 201 de los 426 tensores estan en PTQ1_0 y 225 en FP32.
- Certificacion: el autor advierte de que "paired-format certification remains unverified", es decir, la verificacion de formatos emparejados no esta confirmada.
- Discrepancia de tamano: el identificador y el titulo hablan de 4B, pero los metadatos del Hub declaran 782.004.736 parametros; conviene validar el comportamiento real antes de produccion.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones del fichero `NOTICE` y las condiciones de los modelos base declarados.
- Repositorio: 1 like y 5.687 descargas en el momento de la consulta, con ultima actualizacion el 2026-12-28; el ecosistema de terceros es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6-nano-4b
- Variante MLX: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Checksums SHA256: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/NOTICE
- Sitio del autor: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
