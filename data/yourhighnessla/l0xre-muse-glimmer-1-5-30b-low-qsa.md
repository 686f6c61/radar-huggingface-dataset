# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Low-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-Low-QSA es una cuantizacion GGUF de la familia L0xRE-NEXT (version v0.2.0 RC1) del modelo Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA en Hugging Face. Se trata de un artefacto de 12 GB orientado a inferencia en GPU de consumo: el cuerpo y la cabeza del modelo ocupan unos 8,83 GiB en GPU segun la model card y la matriz de embeddings (`token_embd.weight`) se mantiene en CPU con 1,03 GiB.

La publicacion combina tres piezas tecnicas: el GGUF principal cuantizado con el esquema QSA (etiqueta `qsa`), un cabezal de borrador especulativo DFlash2 en INT4-Q4_K (`n_max=7`, arboles de borrador de cuatro ramas) y un proyector de vision INT4 que se carga bajo demanda. El contexto declarado alcanza los 512.000 tokens (etiqueta `512k-context`), lo que explica el enfasis de la model card en pruebas de prompt de 83.000 y 253.000 tokens.

Su relevancia actual es practica: demuestra que un modelo etiquetado como 30B puede ejecutarse en GPUs de 12 GB (RTX 3060) midiendo memoria pico real, velocidad de decodificacion y calidad frente a Q8_0 (KLD de wiki 0,0911, Top-1 89,05%; 217/225 en una suite de 3x75 tareas). No es un modelo nuevo entrenado desde cero, sino un paquete de cuantizacion y decodificacion especulativa con requisitos de runtime propios (L0xRE-NEXT v0.2.0 RC1 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa DFlash2 y proyector de vision (segun etiquetas `dflash2`, `qsa`); detalles internos no disponibles |
| Parametros totales | 7.041.373.709 segun metadatos del Hub; la nomenclatura del repo indica 30B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 512.000 tokens (etiqueta `512k-context`; probado con prompts de hasta 253.000 tokens) |
| Tipos de cuantizacion | QSA (GGUF principal); INT4-Q4_K en el borrador DFlash2; INT4 en el proyector de vision; Q8_0 en `conv_proj` del borrador v2; `token_embd.weight` en CPU |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la informacion disponible) |
| Formato de pesos | GGUF (safetensors no disponible) |
| Tamano del repo | 16,0 GB |
| Artefacto principal | `L0xRE-Muse-Glimmer-1.5-30B-Low-QSA.gguf` (10.581.017.056 bytes) |
| Borrador DFlash2 (v0.2.2) | `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K-v2.gguf` (1.780.146.592 bytes) |
| Borrador DFlash2 (v0.2.0/v0.2.1) | `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` (1.883.980.192 bytes) |
| Cabezal auxiliar | `draft-head-Muse-Glimmer-1.5-30B.gguf` (65.005.792 bytes) |
| Proyector de vision | `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` (1.664.293.760 bytes) |
| Runtime requerido | L0xRE-NEXT v0.2.0 RC1 o superior (recomendado v0.2.2) |
| Descargas / likes | 1.337 / 2 |

## Arquitectura y entrenamiento

La informacion disponible no describe el entrenamiento del modelo base Muse Glimmer 1.5 30B: no hay datos sobre numero de tokens, composicion del dataset ni uso de RLHF, DPO o refuerzo por retroalimentacion. Tampoco se detalla la arquitectura interna (atencion, capas, dimensiones) mas alla de las etiquetas del repo.

Lo que si se documenta es la capa de inferencia añadida: una decodificacion especulativa DFlash2 con un borrador cuantizado en INT4-Q4_K que genera arboles de cuatro ramas con `n_max=7`, auxiliado por un cabezal `draft-head` que es una copia reducida de la capa de salida y se usa para localizar candidatos. El binario v0.2.2 mejora `conv_proj` a Q8_0 respecto al borrador anterior de v0.2.0/v0.2.1. La cuantizacion QSA mantiene la matriz de embeddings en CPU y envia cuerpo y cabeza a GPU, un reparto pensado para reducir la huella de VRAM.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repo.
- Capacidad de vision: se distribuye un proyector multimodal (`mmproj-...-INT4.gguf`) que la model card describe como "on-demand", es decir, cargado solo cuando se necesita.
- Contexto largo: ventana declarada de 512.000 tokens, con medidas publicadas de prompt de 83.000 y 253.000 tokens.
- Aceleracion por borrador especulativo: DFlash2 con arboles de cuatro ramas y `n_max=7`.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- Razonamiento multi-paso, tool calling o function calling: no disponible en la informacion proporcionada.
- Idiomas: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Revision de codebases completos: con una ventana de 512.000 tokens, el modelo puede cargar repositorios enteros o volcados de ficheros de configuracion para tareas de resumen, deteccion de cambios y verificacion cruzada de dependencias, sin trocear el contenido en chunks.
- Analisis de documentacion tecnica y contractual extensa: la model card acredita prompts de 253.000 tokens con memoria pico de 11.225 MiB en RTX 3060, lo que permite auditar pliegos, manuales o informes de cientos de miles de tokens en un equipo domestico.
- Asistente de escritorio o workstation con GPU de 12 GB: el historial de la decodificacion especulativa (62/90 t/s en generacion de ensayo y codigo en RTX 3060, 200/301 t/s en RTX 5090) permite conversacion interactiva local sin depender de la nube.
- Concurrencia basada en imagenes: el proyector `mmproj` INT4 se carga bajo demanda para describir capturas, diagramas o interfaces cuando la solicitud incluye imagen, evitando ocupar VRAM cuando solo se necesita texto.
- Procesamiento offline de idioma dentro de un mismo sistema: compatible con endpoints y runtime OPENAI, encaja como backend local en herramientas internas de extraccion de informacion de PDFs y registros tecnicos.
- Banco de pruebas de cuantizacion y decodificacion especulativa: la publicacion incluye `build_receipt_low_qsa.json`, `SHA256SUMS` y comparativas KLD/Top-1 contra Q8_0, por lo que sirve como referencia para validar mejoras de runtime en hardware de consumo.
- Pipeline de desarrollo con CPU como apoyo: al mantener `token_embd.weight` en CPU, permite reservar VRAM para el proyector o procesamiento adicional en la misma GPU.

## Benchmarks y rendimiento

Calidad frente a Q8_0 (medida por el autor en la model card):

| Metrica | Valor |
|---|---|
| Wiki KLD | 0,0911 |
| Wiki Top-1 | 89,05% |
| Held KLD | 0,0840 |
| Held Top-1 | 86,71% |
| Suite de tareas 3x75 | 217/225 (96,4%) |

Velocidad con L0xRE-NEXT v0.2.2 (modo `glimmer-low`):

| GPU | Decode ensayo/codigo (t/s) | v0.2.1 (t/s) | Prompt 83K (t/s) | v0.2.1 (t/s) | Pico MiB |
|---|---:|---:|---:|---:|---:|
| RTX 5090 | 200 / 301 | 170 / 271 | 4.441 | 3.324 | 12.644 |
| RTX 4090 | 156 / 228 | 130 / 212 | 4.008 | 2.443 | 12.412 |
| RTX 3060 | 62 / 90 | 48 / 72 | 1.063 | 933 | 11.421 |
| RTX 3060 (`--low-vram on`) | — | — | 938 | 933 | 11.175 |

Velocidad de prompt con v0.2.0 en RTX 3060 12 GB a 212 W: 803 t/s con 10K y 920 t/s con 90K. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~8,83 GiB para cuerpo y cabeza en GPU; 1,03 GiB en CPU para `token_embd.weight`; pico medido de 11.175 MiB en RTX 3060 con `--low-vram on` tras 253.000 tokens.
- GPU recomendadas segun datos del autor: RTX 3060 12 GB, RTX 4090 y RTX 5090. No hay datos para A100, H100 ni otras GPUs de centro de datos.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB (pico 11.175 MiB) con `--low-vram on`; en tarjetas con 24 GB o mas el margen es amplio.
- Opciones de despliegue: exclusivamente L0xRE-NEXT v0.2.0 RC1 o superior (recomendado v0.2.2), con lanzador propio segun la model card. No se lista vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF puede no cargarse con pesos-enviados-en-safetensors equivalentes; cualquier otro backend no esta documentado.
- Ajuste de memoria: el lanzador activa `--low-vram on` cuando una tarjeta de 12 GB tiene menos de 11.450 MiB libres; las rondas geneneradas con borrador cuestan ~2% mas de tiempo tras prompts largos.
- Latencia y throughput: decodificacion de 48-62 t/s (ensayo) y 72-90 t/s (codigo) en RTX 3060; 130-156 / 212-228 t/s en RTX 4090; 170-200 / 271-301 t/s en RTX 5090 (valores v0.2.2 y v0.2.1 respectivamente). Prompt de 83K tokens a 933-4.441 t/s segun GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| L0xRE-Muse-Glimmer-1.5-30B-Low-QSA | 7,04B declarados en el Hub (nombre indica 30B) | 512.000 | other | GGUF en Hugging Face | Requiere runtime L0xRE-NEXT |
| Muse Glimmer 1.5 30B (base, sin cuantizar QSA) | no disponible | no disponible | no disponible | no disponible | Modelo de partida; no se aportan datos |
| Otras cuantizaciones GGUF de Muse Glimmer 30B | no disponible | no disponible | no disponible | no disponible | No hay informacion en la busqueda |
| Alternativas de 30B en 12 GB de VRAM | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables |

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub declaran 7.041.373.709 parametros mientras el nombre del repo indica 30B. Conviene verificar el conteo real antes de dimensionar despliegues.
- Dependencia de un runtime propietario del autor: requiere L0xRE-NEXT v0.2.0 RC1 o superior; no hay constancia de compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Licencia "other" sin texto de terminos en la informacion disponible: no se puede confirmar si el uso comercial esta permitido ni que obligaciones adicionales implica.
- Idiomas no declarados: no hay garantia de rendimiento en castellano ni en otros idiomas, mas alla de la etiqueta `conversational`.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion de fidelidad publicada. Los datos de calidad (KLD 0,0911, Top-1 89,05%-86,71% frente a Q8_0) miden fidelidad a la cuantizacion de referencia, no correccion factual.
- Cuantizacion agresiva: el modelo se distribuye en QSA/INT4-Q4_K, por lo que habra degradacion respecto a precisiones superiores; la suite 217/225 (96,4%) tiene un universo de 225 tareas, insuficiente para extrapolar a produccion.
- Memoria justa en 12 GB: el pico de 11.175 MiB deja ~1,1 GB libres en RTX 3060; cualquier proceso adicional o un proyector de vision cargado puede provocar fallos de memoria.
- Penalizacion de rendimiento en modo de bajo consumo: las rondas con borrador son ~2% mas lentas tras prompts largos.
- Fecha y contexto de la publicacion: creado el 23 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, con solo 2 likes y 1.337 descargas; es un fork comunitario sin revision independiente.
- No hay datos sobre sesgos, filtrado de seguridad, ni comportamiento en prompts adversarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Low-QSA
- Release y notas de L0xRE-NEXT v0.2.2: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.2
- Repositorio L0xRE-Runtime (enlazado desde la model card): https://github.com/seanyourhighness/L0xRE-Runtime
