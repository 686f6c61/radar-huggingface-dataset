# redstone-ui/Qwen4-35B-A3B-Last8-Calibrated-k14-GGUF

## Resumen

Qwen4-35B-A3B-Last8-Calibrated-k14-GGUF es una cuantización GGUF de la comunidad, publicada por redstone-ui, del modelo base Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) orientada a generación de texto en chino e inglés. La publicación fusiona tres pesos cuantizados de Unsloth (UD-IQ3_XXS, UD-IQ4_XS y UD-Q5_K_M) y aplica una calibración con matriz de importancia (imatrix), manteniendo las últimas 8 capas con pesos de experto de mayor precisión.

El paquete está pensado para inferencia en CPU con llama.cpp y expone un parámetro específico (`qwen4exp.expert_used_count`) que permite elegir cuántos de los 256 expertos se activan por token: 14 para priorizar perplejidad o 13 para priorizar velocidad. El repositorio ocupa 32,7 GB y consta de dos ficheros GGUF que deben descargarse juntos, ya que el segundo contiene tablas necesarias para la ejecución.

Su relevancia radica en ofrecer una vía de despliegue local de un modelo MoE de 55.518.065.792 parámetros totales con contexto declarado de 65.536 tokens en equipos de 32 GB de RAM, algo poco habitual en publicaciones comunitarias de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | 14 expertos de 256 por token (configuración recomendada); 13 expertos en modo velocidad. Número de parámetros activos no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en la configuración de ejemplo con `--ctx-size 65536`) |
| Tipos de cuantizacion | GGUF híbrido: 785 tensores UD-IQ3_XXS, 72 tensores UD-IQ4_XS, 24 tensores UD-Q5_K_M; cabeza de salida en Q6_K; multiplicador de bloque β = 0,912 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT-NC (no comercial) para scripts y documentación originales; el modelo base y los GGUF de entrada se rigen por sus licencias upstream |
| Formato de pesos | GGUF en dos ficheros (00001-of-00002 y 00002-of-00002), 30,496 GiB en total |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE con 256 expertos por capa, de los cuales se enrutan 14 por token en la configuración recomendada de esta publicación. La cuantización resultante combina tres niveles de precisión de Unsloth: la mayor parte de los tensores en UD-IQ3_XXS, un subconjunto en UD-IQ4_XS y las proyecciones gate, up y down de los expertos de las capas 32 a 39 (las últimas 8) en UD-Q5_K_M, lo que preserva mayor precisión en las capas finales.

El proceso de construcción eliminó los 30 tensores MTP (multi-token prediction) de `blk.40`, de modo que el modelo funciona con decodificación autorregresiva estándar. El repositorio incluye un script `recipe/rebuild.py` y un `recipe/inputs.json` para reconstruir los pesos desde los cuatro ficheros de entrada de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en chino e inglés (etiqueta `conversational`).
- Razonamiento con niveles de esfuerzo configurables mediante el CLI: `--effort off|low|high`; la publicación no expone `auto` como nivel público.
- Razonamiento matemático: 1.275 de 1.319 aciertos en GSM8K test con nivel high y 8 expertos (96,66 %).
- Razonamiento científico de nivel avanzado: 45/198 en GPQA Diamond con respuesta directa estricta y 85/198 con selección A/B/C/D restringida por logits.
- Control fino de la relación calidad/velocidad mediante el número de expertos activados por token (8, 13 o 14).
- Ejecución en CPU con llama.cpp mediante la opción `--ple` para el segundo fichero GGUF.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Inferencia local en CPU para desarrollo y pruebas: el modelo se ejecuta con llama.cpp y `llama-server` en un equipo de 32 GB de RAM con 8 hilos de generación, lo que permite validar prompts y flujos conversacionales sin GPU.
- Servicio de chat en red local: el servidor de llama.cpp expone una interfaz web en `http://127.0.0.1:8080`, adecuada para prototipos internos en chino e inglés con contexto de hasta 65.536 tokens.
- Evaluación de cuantizaciones y calibración: al incluir `evaluation.json`, `SHA256SUMS` y el script de reconstrucción, sirve como referencia reproducible para comparar perplejidad entre configuraciones de 8, 13 y 14 expertos.
- Procesamiento de documentos largos en chino: la ventana de 65.536 tokens permite resumir o analizar textos extensos en un único paso, siempre que la memoria disponible lo permita.
- Generación de respuestas matemáticas de nivel escolar y preuniversitario: el 96,66 % en GSM8K lo hace viable para asistentes de ejercicios con verificación posterior.
- Ajuste de compromiso calidad/latencia en entornos con recursos limitados: alternar entre 13 y 14 expertos permite ganar aproximadamente un 4 % de velocidad (13,39 frente a 12,85 tokens/s) con una pérdida mínima de perplejidad (8,7397 frente a 8,7362).
- Base para investigación sobre enrutamiento de expertos: el parámetro `qwen4exp.expert_used_count` permite estudiar el efecto del número de expertos activos sobre perplejidad y memoria.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Resultado |
|---|---|---|
| GPQA Diamond | 198 preguntas, respuesta directa estricta | 45/198 (22,7 %) |
| GPQA Diamond | Selección A/B/C/D restringida por logits (protocolo auxiliar) | 85/198 (42,9 %) |
| GPQA (subconjunto común) | 156 preguntas, respuesta directa estricta | 38/156 (24,4 %) local; 60/156 (38,5 %) referencia DeepSeek |
| GSM8K test | 1.319 preguntas, nivel high, 8 expertos | 1.275/1.319 (96,66 %) |
| Daily holdout 02 | Nivel high, 8 expertos, 32 turnos | 31/32 completados; mediana 14,93 s; P95 37,24 s |

| Configuración | Peso (GiB) | PPL bilingüe validación | PPL chino holdout | PPL inglés holdout | PPL bilingüe holdout | tokens/s | Memoria pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Last8 local, 8 expertos, sin calibrar | 31,049 | 9,6743 | 15,6429 | 5,8007 | 9,5257 | 15,01 | 13,59 |
| Esta publicación, 8 expertos | 30,496 | 9,3263 | 14,9845 | 5,6273 | 9,1827 | 14,97 | 13,59 |
| Esta publicación, 13 expertos | 30,496 | 8,7517 | 13,8959 | 5,4968 | 8,7397 | 13,39 | 15,64 |
| Esta publicación, 14 expertos | 30,496 | 8,7430 | 13,8532 | 5,5093 | 8,7362 | 12,85 | 15,73 |

Mediciones realizadas en AMD Ryzen 7 H 260 con 32 GB de RAM, 8 hilos de generación y una sola ranura de inferencia. La perplejidad se calcula con CMRC2018 para chino y WikiText-2 raw para inglés, con ventanas de 512 tokens y 255 tokens objetivo por ventana.

## Requisitos de hardware

- Espacio en disco: aproximadamente 30,496 GiB para los dos ficheros GGUF (32,7 GB de repositorio).
- RAM: el proceso alcanza 15,73 GiB de pico con 14 expertos y 15,64 GiB con 13 expertos en la máquina de pruebas; se recomienda un equipo de 32 GB y cerrar otras aplicaciones grandes.
- VRAM: no se documenta uso de GPU; la configuración de referencia usa `--gpu-layers 0 --no-op-offload`, es decir, ejecución íntegra en CPU.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no documentada; el autor solo publica y valida la ruta CPU.
- Despliegue: llama.cpp con `llama-server` (build 12986 probado en Windows x86-64, commit fijado 78ab1ed222410777bc1431254de47f2fae04428f), con soporte obligatorio de `--ple`. No se mencionan vLLM, Ollama ni TGI.
- Rendimiento: 12,85 tokens/s con 14 expertos y 13,39 tokens/s con 13 expertos en CPU; el modo de 8 expertos alcanza 14,97 tokens/s.
- Latencia de conversación: mediana de 14,93 s y P95 de 37,24 s en 32 turnos con nivel high y 8 expertos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta publicación (Qwen4-35B-A3B Last8 Calibrated k14) | 55.518.065.792 totales, 14 expertos activos de 256 | 65.536 tokens | GSM8K 96,66 %; GPQA 22,7 % directo; PPL bilingüe 8,7362 | MIT-NC (scripts) y licencias upstream | GGUF en Hugging Face, 1.709 descargas |
| Qwen/Qwen4-35B-A3B (base) | No disponible en la información | No disponible | No disponible | Licencia upstream de Qwen | Hugging Face |
| Unsloth Qwen4-35B-A3B-GGUF | No disponible | No disponible | No disponible | Licencia upstream de Unsloth | Hugging Face |
| DeepSeek (referencia citada en GPQA) | No disponible | No disponible | GPQA subconjunto común 60/156 (38,5 %) | No disponible | No disponible |

No se dispone de datos suficientes para comparar parámetros activos, contexto ni licencia de las alternativas más allá de lo indicado.

## Limitaciones y advertencias

- Licencia MIT-NC: los scripts y la documentación originales permiten uso no comercial, modificación y redistribución; el uso comercial requiere permiso escrito del titular. El modelo base y los GGUF de Unsloth mantienen sus licencias propias, que deben revisarse antes de cualquier despliegue.
- Solo se declaran chino e inglés; el rendimiento en castellano no está evaluado y no debe asumirse.
- La perplejidad en chino (13,85) es notablemente peor que en inglés (5,51), lo que indica un desequilibrio de calidad entre idiomas.
- GPQA Diamond con respuesta directa estricta se queda en 22,7 %, por debajo del 42,9 % obtenido con selección restringida por logits; el modelo no es fiable para razonamiento científico de alta dificultad sin formato guiado.
- Los resultados de PPL y velocidad corresponden a una única máquina (Ryzen 7 H 260, 32 GB) y a conjuntos de evaluación propios; no son garantía en otro hardware.
- Es obligatorio descargar ambos ficheros GGUF y pasar el segundo con `--ple`; omitirlo impide la ejecución.
- Se requiere una versión de llama.cpp con soporte de `--ple`; versiones anteriores no funcionan.
- El modelo no incluye tensores MTP, por lo que no hay decodificación especulativa nativa.
- Riesgo de alucinación no cuantificado en la información disponible; no se publican tasas de error en tareas abiertas.
- Los benchmarks del autor no representan posiciones en rankings externos y usan protocolos propios.
- El número de descargas (1.709) y la ausencia de likes indican una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/redstone-ui/Qwen4-35B-A3B-Last8-Calibrated-k14-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de entrada de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Commit de llama.cpp usado en las pruebas: https://github.com/ggml-org/llama.cpp/commit/78ab1ed222410777bc1431254de47f2fae04428f
- Ficheros del repositorio citados en la model card: `evaluation.json`, `SHA256SUMS`, `LICENSE`, `VERSION.md`, `KNOWN-ISSUES.md`, `REGRESSION.md`, `RELEASE-CHECK.md`, `run-qwen4.ps1`, `recipe/inputs.json`, `recipe/rebuild.py`
