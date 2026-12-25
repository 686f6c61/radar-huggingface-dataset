# yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF

## Resumen

`yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF` es un empaquetado GGUF cuantizado a 3,25 bits del modelo Qwen4-35B-A3B en su variante MoE (35B de parámetros totales, 3B activos), con "abliteración" para reducir rechazos y pensado para ejecutarse en Apple Silicon. Lo publica el usuario `yangyang686` el 25 de diciembre de 2026 como un paquete todo-en-uno: modelo, proyector multimodal y un motor de inferencia (Splash 1.8.2 con parches) con decodificación especulativa mediante la capa MTP del propio modelo.

El objetivo es práctico: permitir que un Mac con 24 GB o más de memoria unificada ejecute un MoE de 35B a velocidades de entre 97 y 226 tokens por segundo según el tipo de tarea, sin compilar nada. El autor deja claro que no es un modelo nuevo ni ha habido entrenamiento o ajuste: es un reempaquetado de pesos de terceros (ISTA-DASLab y SC117) con una sustitución selectiva de 78 tensores por versiones abliteradas.

Su relevancia ahora es doble: por un lado, muestra el estado del arte en cuantización mixta (GSQ/RCO, IQ3_XXS con cabeza Q5_K) y decodificación especulativa sobre hardware de consumo; por otro, sirve de caso de estudio sobre los riesgos de los derivados "uncensored" cuando nadie ha medido tasas de rechazo ni benchmarks sobre el archivo exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP para decodificacion especulativa; pipeline image-text-to-text |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial: 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura del modelo) |
| Longitud de contexto | Hasta 128K configurable con `--max-context 128K` en el script de arranque |
| Tipos de cuantizacion | IQ3_XXS (3,25 bits) con cabeza de salida en Q5_K; tabla n-gram de 4 bits; proyector multimodal BF16 |
| Idiomas soportados | en, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dividido en dos ficheros numerados de 15,47 GB y 11,52 GB) |

Datos adicionales del repositorio: tamano total de 29,2 GB, biblioteca `gguf`, etiquetas `moe`, `gsq`, `rco`, `mixed-precision`, `abliterated`, `uncensored`, `apple-silicon`, `splash`, `speculative-decoding`, `imatrix`, `conversational`.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con capa MTP (multi-token prediction) utilizada como borrador para decodificacion especulativa. Los ficheros GGUF incorporan, ademas, una tabla n-gram (fichero `00002`, de 11,52 GB, que permanece en SSD) de 4 bits, y un proyector multimodal BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,90 GB) para entrada de imagen. El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: esos datos corresponden al modelo original de Qwen y no se reproducen en la model card.

No se realizó entrenamiento ni ajuste alguno. El proceso de construcción es una cuantización y reempaquetado en cinco pasos: (1) base IQ3_XXS de ISTA-DASLab; (2) sustitución de 78 tensores (`attn_output`, `ffn_down_exps`, `ffn_down_shexp`, `ssm_out` en capas 8 a 33) por versiones abliteradas de SC117; (3) `output.weight` tomado del build IQ2_S de SC117 en Q5_K en lugar de Q6_K; (4) capa MTP (`blk.40`) en la versión actualizada por Qwen el 7 de diciembre de 2026; (5) tabla n-gram de 4 bits, cuando los autores originales recomiendan BF16 (41 GB) o Q8_0 (21,8 GB) para máxima precisión. Cada tensor se verificó por SHA-256 contra su fichero de origen.

La innovación técnica del paquete está en el motor: Splash 1.8.2 parcheado, que decodifica con la capa MTP del propio Qwen4 y verifica cada palabra con el modelo completo, puntúa primero una lista corta de palabras probables en lugar de todo el vocabulario, penaliza el cambio de alfabeto tras texto latino (para evitar caracteres sueltos en vietnamita, desactivable con `SPLASH_LETTERS=0`) y corta el razonamiento cuando detecta bucles (`SPLASH_THINKING_LOOPS=0`). El binario no está firmado con certificado de desarrollador de Apple; el parche está en `source/splash-1.8.2-turbo.patch` sobre el commit `dc47951c` de Splash.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) cuyo corte temprano gestiona el motor.
- Codigo y HTML: es el tipo de tarea donde el motor alcanza mayor velocidad (226 tokens/s en frio, 196-247 en el rango medido).
- Matematicas y razonamiento cuantitativo: 176 tokens/s en frio (142-210).
- Entrada de imagen: pipeline image-text-to-text mediante el proyector BF16; se puede desactivar con `IMAGES=0` para ahorrar memoria.
- Conversacion multi-turno con contexto configurable hasta 128K.
- Multilingue limitado a ingles, vietnamita y chino; el parche del motor tiene salvaguardas específicas para vietnamita.
- Compatibilidad con API OpenAI: el servidor expone `http://127.0.0.1:8000/v1` para cualquier aplicacion cliente compatible.
- Cache de prompts en disco (hasta 16 GB) para acelerar arranques y conversaciones largas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de audio.

## Casos de uso

- Asistente local de programacion en Mac: con 226 tokens/s generando codigo y HTML sobre un M4 Pro, el modelo permite autocompletado y generacion de componentes en un bucle editor-modelo sin salir del portatil ni enviar codigo a la nube.
- Analisis de capturas e imagenes tecnicas: la entrada multimodal (proyector BF16) admite razonar sobre diagramas, capturas de error o interfaces, util para depuracion visual en escritorio.
- Prototipado rapido de agentes conversacionales en vietnamita e ingles: el motor incluye salvaguardas de alfabeto que reducen la aparicion de caracteres chinos o tailandeses sueltos en texto vietnamita, un problema habitual en cuantizaciones agresivas.
- Razonamiento matematico asistido con contexto largo: la ventana de hasta 128K permite cargar enunciados, enunciados de examen o documentacion extensa junto a la pregunta, con un rendimiento medido de 176 tokens/s en problemas cortos y 132 tokens/s de media en 50 problemas largos encadenados.
- Resumen y extraccion sobre documentacion en chino: el modelo cubre zh como idioma nativo, adecuado para procesar corpus tecnicos o contractuales que no se quieren subir a servicios externos.
- Inferencia aislada en entornos sin conectividad: el servidor escucha solo en `127.0.0.1`, lo que sirve para despliegues en portatiles con datos sensibles donde no se permite salida a internet.
- Evaluacion comparativa de cuantizaciones: el mismo fichero funciona en llama.cpp a la velocidad de llama.cpp, lo que permite comparar Splash frente a llama-server con los mismos pesos y medir el beneficio real de la decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) sobre este archivo exacto en la informacion disponible. El autor lo indica de forma explicita: ISTA-DASLab reporta que el IQ3_XXS original no abliterado conserva el 100,2% de la media del modelo base en cinco benchmarks, pero esa cifra no cubre la abliteracion ni las modificaciones de este reempaquetado, y no se midio tasa de rechazo.

Unicos datos de rendimiento disponibles (M4 Pro, 16 nucleos GPU, 24 GB, una peticion a la vez, tokens por segundo, respuestas de hasta 1500 tokens a prompts cortos, limite de memoria GPU subido a 20 GB):

| Tarea | Mac frio | Mac caliente tras ejecuciones largas |
|---|---|---|
| Codigo, HTML | 226 | 139-192 |
| Matematicas y razonamiento | 176 | 139-200 |
| Prosa en vietnamita o ingles | 97 | 63-104 |

Con el limite de memoria por defecto de un Mac de 24 GB (simulado con `--max-memory 17.5G`): 169 tokens/s en codigo y 150 en razonamiento sobre una prueba corta. Cincuenta problemas de razonamiento largo seguidos promediaron 132 tokens/s en Mac caliente. Con parte del modelo en SSD (`--expert-memory auto`, 15,5 GiB): 121 en codigo y 91 en razonamiento.

## Requisitos de hardware

- Memoria unificada: minimo 24 GB en Apple Silicon; macOS 26.4 o superior; unos 35 GB de disco libre mas hasta 16 GB de cache (`~/Library/Caches/Splash-qwen4-turbo`).
- Memoria de GPU estimada: 16,4 GiB. Un M4 Pro de 24 GB concede unos 17,8 GiB por defecto, de modo que entra, pero el autor recomienda cerrar aplicaciones pesadas como Blender o simuladores.
- GPU recomendadas: M4 Pro con 16 nucleos GPU (unico hardware medido). M3, M5 y otros tamanos de memoria no se han probado.
- Cabe en GPU de consumo: si, en Mac Apple Silicon de 24 GB o mas; no hay datos de GPU NVIDIA o AMD de consumo para este paquete.
- Opciones de despliegue: Splash 1.8.2 parcheado (incluido en `splash-turbo-macos-arm64.tar.gz`, 1,35 GB) mediante `start.sh`; alternativa con `llama-server` de llama.cpp a la velocidad propia de llama.cpp. No se mencionan Ollama, vLLM ni TGI.
- Con el modelo completo en RAM son 19,97 GiB de pesos (15,47 + 11,52 GB menos la tabla n-gram, que permanece en SSD); el pico declarado es 16,4 GiB en GPU.
- Throughput estimado: 97-226 tokens/s en M4 Pro 24 GB segun tarea y estado termico; penalizacion de aproximadamente un 20-35% al paginar parte del modelo a SSD.
- Latencia no reportada; el tiempo de primer token no se mide en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (`yangyang686`, IQ3_XXS abliterado) | 56.376.690.560 (35B-A3B nominal) | Hasta 128K configurables | 97-226 tok/s en M4 Pro; sin benchmarks publicados | apache-2.0 | Hugging Face, uso con Splash o llama.cpp |
| `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF` | Mismo modelo base, cuantizaciones GSQ/RCO con `output.weight` Q5_K y MTP actualizada | No disponible | No disponible | No disponible | Hugging Face (modelo base declarado) |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` | Mismo modelo base, sin abliterar | No disponible | IQ3_XXS conserva el 100,2% de la media del base en cinco benchmarks segun el autor | No disponible | Hugging Face (proyector `mmproj` reutilizado aqui) |
| `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` | Mismo modelo base, variante uncensored | No disponible | No disponible | No disponible | Hugging Face (tabla n-gram byte-identica a la de este paquete) |

La comparativa relevante es la del mismo modelo en distintas cuantizaciones: frente a las tablas n-gram BF16 (41 GB) o Q8_0 (21,8 GB) que recomiendan SC117 e ISTA-DASLab, este paquete usa la de 4 bits, lo que reduce el tamano a 11,52 GB a costa de precision en la tabla de borrador. No se dispone de modelos comparables de otro fabricante con datos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo y puede degradar la calidad en tareas sensibles; el autor advierte que no se ha medido tasa de rechazo ni benchmark alguno sobre este archivo exacto. La cifra de 100,2% de ISTA-DASLab corresponde al modelo sin abliterar y no es extrapolable.
- Uso de tabla n-gram de 4 bits en lugar de BF16 o Q8_0, cuando los propios autores originales recomiendan las de mayor precision.
- El motor Splash incluido no esta firmado con certificado de desarrollador de Apple; ejecutarlo requiere confiar en el tarball o compilarlo uno mismo a partir del parche.
- No se han probado M3, M5 ni otros tamanos de memoria; el soporte fuera del M4 Pro de 24 GB es una incognita.
- No activar `repetition_penalty` en 1.3: el autor reporta que reaparecen caracteres chinos o tailandeses sueltos en vietnamita.
- Cobertura linguistica limitada a en, vi y zh; el castellano no figura entre los idiomas declarados.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes con herramientas.
- Contexto de hasta 128K solo si se configura explicitamente; con 16,4 GiB de pico y 24 GB de memoria, el contexto largo compite con el presupuesto de memoria GPU.
- Riesgo de alucinacion propio de una cuantizacion de 3,25 bits con cabeza de salida reducida a Q5_K; sin benchmarks no es posible acotar el impacto.
- Sin datos de latencia, throughput en hardware no Apple, ni comportamiento bajo concurrencia (las mediciones son de una peticion a la vez).
- El repositorio registra 0 descargas en el momento de la consulta y cuenta con 2 likes: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF
- Modelo base declarado: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- ISTA-DASLab (origen del IQ3_XXS y del proyector multimodal): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- AtomicChat (origen de la tabla n-gram): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Motor Splash: https://github.com/incoai/splash (commit de referencia `dc47951c`)
- Script de arranque: https://huggingface.co/yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF/resolve/main/start.sh
