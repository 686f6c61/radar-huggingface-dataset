# ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF

## Resumen

Liax-Epea-1.0-35B-A3B-GGUF es la distribucion en formato GGUF de un modelo de rol conversacional en primera persona, derivado por ajuste fino (LoRA SFT mas destilacion de contexto, fusionado en BF16) del modelo base Qwen4-35B-A3B de Qwen. El repositorio pertenece al usuario ReXyleria y ha sido reemplazado en la practica por su sucesor, Liax-Kryos-1.0-35B-A3B, cuyo contenido ocupa ahora el mismo espacio de archivos; el modelo original Liax-Epea-1.0 no esta publicado de forma independiente.

El modelo esta orientado a interpretacion de personajes (roleplay), escritura creativa y conversaciones largas, con preferencia por el chino aunque soporta tambien ingles. El repositorio incluye cuantizaciones de llama.cpp con distintos niveles de compresion (Q8_0, Q6_K, Q5_K_M, Q4_K_S-Mix y Q4_K_M) y un proyector de vision opcional en F16, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp.

Su relevancia actual radica en que demuestra el ecosistema de cuantizacion comunitaria sobre arquitecturas MoE de Qwen, incluyendo matrices de importancia (imatrix) y mediciones de divergencia KL frente al modelo en BF16. Conviene advertir que se trata de un modelo "abliterated", es decir, con las capas de rechazo parcialmente eliminadas, lo que reduce las negativas ante peticiones daninas y exige moderacion adicional en cualquier despliegue de cara al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta de arquitectura en llama.cpp: `qwen4exp`), 256 expertos con 8 activos por token |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | 8 de 256 expertos activos por token (aprox. 3B segun la nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de llama-server (`-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_S-Mix (con imatrix), Q4_K_M; proyector de vision en F16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 256 expertos de los que se activan 8 por token. La adaptacion consiste en un LoRA de ajuste supervisado (SFT) mas destilacion de contexto aplicado sobre una version previamente "abliterated" del modelo base, fusionado posteriormente en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

Las cuantizaciones se generaron con llama.cpp build b13101. Solo la variante Q4_K_S-Mix emplea una matriz de importancia (imatrix) calculada sobre el modelo Q8_0 con aproximadamente 230.000 tokens de texto mixto: conversaciones de personajes procedentes de los datos de ajuste fino, prosa en chino e ingles, codigo, texto multilingue y formatos de llamada a herramientas y de razonamiento. Las mediciones de divergencia KL (KLD) frente al BF16 se realizaron con `llama-perplexity --kl-divergence` sobre 16 fragmentos de 512 tokens de texto de tarjeta de personaje en chino; el propio autor indica que dos builds de llama.cpp con los mismos pesos BF16 difieren en torno a 0,012, por lo que diferencias menores son ruido.

## Capacidades

- Generacion de texto conversacional en primera persona, adoptando la identidad definida en la tarjeta de personaje del mensaje de sistema en lugar de responder como asistente.
- Interpretacion de personajes (roleplay) y conversaciones largas multi-turno, con ventana de contexto de 32.768 tokens.
- Escritura creativa y narrativa: el autor destaca la generacion de historias como capacidad principal.
- Entrada de imagenes opcional mediante el proyector de vision `mmproj-Liax-Kryos-1.0-35B-A3B-F16.gguf` y la opcion `--mmproj` de llama-server.
- Soporte de formatos de llamada a herramientas y de razonamiento: el ejemplo de ejecucion usa `--jinja` y `--reasoning-format deepseek`, y la imatrix incluye formatos de tool-call y de pensamiento (etiquetas think).
- Capacidades multilingues limitadas a chino e ingles, con el chino como idioma preferente.

## Casos de uso

- Personajes conversacionales para entretenimiento: el modelo esta disenado para responder como el personaje descrito en la tarjeta de sistema, por lo que puede alimentar bots de rol con personalidad fija y memoria de conversacion larga gracias a su contexto de 32.768 tokens.
- Escritura creativa asistida: generacion de relatos y dialogos en chino o ingles donde se requiere coherencia de voz narrativa y continuidad de personaje a lo largo de capitulos.
- Prototipado de asistentes con entrada de imagen: combinando el modelo con el proyector F16 se pueden construir demos que describan imagenes dentro de una conversacion de rol, usando llama-server con `--mmproj`.
- Investigacion sobre cuantizacion de MoE: el repositorio publica tablas de KLD y porcentaje de mismo top-p por cuantizacion, lo que lo convierte en un caso de estudio para evaluar el impacto de Q4_K_M frente a Q8_0 en arquitecturas MoE.
- Evaluacion de seguridad y moderacion: al ser un modelo abliterated, sirve como banco de pruebas para medir la eficacia de capas de moderacion de entrada y salida antes de exponer un modelo de este tipo a usuarios finales.
- Despliegue local en equipos con RAM y VRAM limitadas: con `-ngl 99 --n-cpu-moe N` se pueden descargar expertos a CPU manteniendo el resto en GPU, lo que permite ejecutar el modelo en estaciones de trabajo de gama alta sin GPU de centro de datos.
- Generacion de dialogos sinteticos para entrenamiento: la capacidad de mantener personajes consistentes en conversaciones largas permite producir corpus de dialogo etiquetado por personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica metricas de fidelidad de cuantizacion frente al modelo en BF16:

| Cuantizacion | Tamano | KLD media | Mismo top-p | Notas |
|---|---|---|---|---|
| Q8_0 | 59,99 GB | 0,0252 | 90,7 % | Sin imatrix |
| Q6_K | 51,31 GB | 0,0447 | 87,6 % | Sin imatrix |
| Q5_K_M | 41,02 GB | 0,0650 | 85,3 % | Sin imatrix |
| Q4_K_S-Mix | 42,50 GB | 0,1040 | 81,0 % | Con imatrix; salida en Q4_K, embeddings en Q8_0 |
| Q4_K_M | 36,08 GB | 0,1164 | 80,7 % | Sin imatrix |
| mmproj F16 | 0,90 GB | - | - | Proyector de vision opcional |

Las mediciones se hicieron sobre 16 x 512 tokens de texto de tarjeta de personaje en chino; el ruido entre builds de llama.cpp es de aproximadamente 0,012 de KLD.

## Requisitos de hardware

- VRAM/RAM: todos los pesos de expertos deben cargarse en memoria (8 de 256 expertos activos por token, pero el total de 256 expertos ocupa almacenamiento). Se necesita el tamano del archivo GGUF mas la cache KV, repartidos entre RAM y VRAM. Para Q4_K_M (36,08 GB) se parte de unos 37 GB mas cache KV; para Q8_0 (59,99 GB) se superan los 60 GB.
- GPU recomendadas: no hay datos especificos del autor. Por tamano, Q4_K_M exige al menos una GPU de 48 GB (A6000, L40S, A100 80 GB) o repartir expertos en CPU; Q8_0 requiere A100/H100 de 80 GB o configuracion multi-GPU.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en tarjetas de 16 GB. Es viable en configuraciones hibridas con `-ngl 99 --n-cpu-moe N`, descargando parte de los expertos a RAM del sistema.
- Opciones de despliegue: llama.cpp build b13101 o posterior (arquitectura `qwen4exp`), con `llama-server` como servidor compatible con la API de endpoints; el repositorio incluye la etiqueta `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de muestreo de referencia: temperatura 0,8, top-p 0,95, top-k 20, repeat penalty 1,10, penalizaciones de frecuencia y presencia a 0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liax-Epea-1.0-35B-A3B (este repo) | 56,38B totales, MoE 8/256 activos | 32.768 tokens | Sin benchmarks publicados; KLD de cuantizacion disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (modelo base) | 35B-A3B | No disponible en la informacion | Sin datos en la informacion | Apache-2.0 | Hugging Face (safetensors) |
| Liax-Kryos-1.0-35B-A3B (sucesor) | 35B-A3B | 32.768 tokens | Sin benchmarks publicados; mismas tablas KLD | Apache-2.0 | GGUF en el mismo repositorio |

La comparativa con otras alternativas de rol y escritura creativa de tamano similar no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el ajuste fino para rol en primera persona y la eliminacion parcial de rechazos (abliteration), no una mejora medida en tareas generales.

## Limitaciones y advertencias

- Modelo abliterated: rechaza menos peticiones que Qwen4-35B-A3B, incluidas peticiones daninas. No se aplico ajuste de seguridad para menores y no debe usarse con menores ni para generar contenido sexual que los implique.
- Con tarjetas de personaje humanas, el modelo afirma ser humano; cualquier despliegue de cara al usuario debe informar de que se habla con una IA.
- Los despliegues publicos requieren moderacion de entrada y salida, segun el propio autor.
- Idiomas limitados a chino e ingles; no hay datos sobre el rendimiento en castellano.
- Riesgo de alucinacion no cuantificado: no se publican benchmarks de fidelidad factual.
- La cuantizacion Q4_K_S-Mix tiene un KLD de 0,1040 y un 81,0 % de mismo top-p, lo que implica degradacion apreciable frente al BF16; Q4_K_M queda en 0,1164 y 80,7 %.
- El repositorio ocupa 506,5 GB y el modelo original Liax-Epea-1.0 ya no esta publicado: el contenido actual corresponde a Liax-Kryos-1.0, por lo que las rutas y nombres de archivo no coinciden con el identificador del repositorio.
- Requiere llama.cpp b13101 o posterior para la arquitectura `qwen4exp`; versiones anteriores no cargaran los pesos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el ajuste fino no incluyen garantias de idoneidad para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13101: https://github.com/ggml-org/llama.cpp/releases/tag/b13101
- Checksums SHA256: https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF/blob/main/SHA256SUMS
- Lista de tipos por tensor (Q4_K_S-Mix): https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF/blob/main/layouts/Liax-Kryos-1.0-35B-A3B-Q4_K_S-Mix.tensor-types.txt
- Directorio de layouts: https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF/tree/main/layouts
