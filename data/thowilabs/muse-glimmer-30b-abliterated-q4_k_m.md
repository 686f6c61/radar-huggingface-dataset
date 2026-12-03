# ThowiLabs/Muse-Glimmer-30B-Abliterated-Q4_K_M

## Resumen

Muse-Glimmer-30B-Abliterated-Q4_K_M es una cuantización GGUF del modelo multimodal Muse-Glimmer-30B de Meta, publicada por ThowiLabs. El modelo original es un transformer denso de 30B clases (27.854.794.240 parámetros reales según safetensors) con 52 capas, dimensión oculta de 6656, atención GQA con 32 cabezas de consulta y 2 de clave/valor, atención de ventana deslizante y una torre de visión. Esta variante concreta aplica una transformación de "abliteration": una modificación in-place de los pesos de escritura residual (attn `o_proj` y `mlp.down_proj`) que elimina la dirección de rechazo del modelo, dejando intactos visión, compuertas y normas.

El paquete está pensado para servir con `llama.cpp` sin compilación: incluye el GGUF cuantizado Q4_K_M (15.77 GiB), un proyector de visión Q8_0 (1.91 GiB), un drafter DFlash F16 para decodificación especulativa (4.77 GiB) y un runtime CUDA 12.8 precompilado, más un script `serve.sh` que calcula el contexto máximo según la VRAM disponible. El contexto nativo es de 131.072 tokens y el modelo se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque empaqueta en un solo repositorio todo lo necesario para levantar un servidor OpenAI-compatible con capacidades multimodales, decodificación especulativa y contexto largo en hardware de una sola GPU, sin pasos de build. No obstante, la propia model card reconoce que no se ha completado ninguna prueba de chat ni medición de tokens por segundo para esta configuración exacta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `muse_glimmer`: transformer denso, 52 capas, hidden 6656, GQA (32 q / 2 kv), atención de ventana deslizante, torre de visión |
| Parámetros totales | 27.854.794.240 (≈27,85B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantización | Q4_K_M (modelo), Q8_0 (proyector de visión), F16 (drafter DFlash); KV cache configurable en f16, q8_0 (por defecto) o q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura `muse_glimmer` es un transformer denso de 52 capas con dimensión oculta de 6656, atención con cabezas agrupadas (32 cabezas de consulta frente a 2 de clave/valor) y atención de ventana deslizante. Incorpora además una torre de visión, lo que habilita entrada multimodal. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La transformación aplicada respecto al modelo base es exclusivamente abliteration: un cambio in-place de los pesos de escritura residual en `attn.o_proj` y `mlp.down_proj`, tal como describe el repositorio de cuantización upstream (`cvgro/Muse-Glimmer-30B-Abliterated-GGUF`). La visión, las compuertas y las normas no se tocan. El paquete añade decodificación especulativa mediante DFlash: `serve.sh` carga el drafter con `--spec-type draft-dflash --spec-draft-n-max 15 -ngld 99`; el upstream reporta aproximadamente 1,6x más velocidad de generación con salida idéntica, aunque el propio repositorio aclara que no ha medido la velocidad para esta configuración concreta. DFlash solo funciona bajo `llama-server`, ya que comparte el contexto del modelo objetivo y no opera en `llama-cli`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento agéntico: el modelo base se describe como "agentic".
- Entrada multimodal: la torre de visión con su proyector Q8_0 permite procesar imágenes.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa con DFlash para acelerar la generación en `llama-server`.
- Servicio mediante API compatible con OpenAI en `/v1` e interfaz web en `/`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio: no disponible en la información proporcionada.

## Casos de uso

- Servicio conversacional autoalojado: `serve.sh` levanta `llama-server` con API OpenAI-compatible en `/v1`, lo que permite integrar el modelo en aplicaciones existentes sin cambiar de cliente, con contexto largo para conversaciones multi-turno.
- Análisis de documentos extensos: con 131.072 tokens de contexto nativo, el modelo puede procesar informes, expedientes o bases de código completos en una sola pasada, siempre que la VRAM permita el contexto configurado.
- Procesamiento de imágenes con texto: el proyector de visión Q8_0 incluido permite tareas de descripción de imágenes, extracción de información de capturas o preguntas sobre documentos escaneados.
- Agentes multi-paso: la orientación agéntica del modelo base y el contexto largo facilitan bucles de razonamiento con historial extenso, aunque el soporte de tool calling no está documentado.
- Prototipado e investigación sobre alineación: la variante abliterated permite estudiar el comportamiento del modelo sin la dirección de rechazo, útil en investigación de seguridad y evaluación de sesgos, con las cautelas éticas correspondientes.
- Despliegue en hardware de una sola GPU: el paquete incluye runtime CUDA 12.8 y cálculo automático de contexto según VRAM, lo que simplifica montar un entorno de inferencia en un servidor con una GPU de 48 GB (configuración verificada para 131.072 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha completado ninguna medición de tokens por segundo para esta configuración y que no debe citarse una velocidad de generación para este repositorio hasta que se registre en `tests/`. El único dato de rendimiento es la afirmación del upstream de aproximadamente 1,6x de aceleración con DFlash y salida idéntica, no medida en este repositorio.

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 15,77 GiB, el proyector de visión 1,91 GiB y el drafter DFlash 4,77 GiB; a ello se suma la caché KV, que según el tipo elegido consume 86.528 bytes/token (f16), 45.968 (q8_0) o 24.336 (q4_0).
- La configuración con contexto completo de 131.072 tokens fue verificada para arrancar en una sola GPU de 48 GB.
- El script calcula el contexto como `(VRAM total − modelo − drafter − mmproj − reserva) × 1 MiB / KV`, con reserva de 2.048 MiB con drafter y 1.024 MiB sin él, acotado entre 8.192 y 131.072 tokens.
- GPU recomendadas: no disponible de forma explícita; se requiere al menos una GPU NVIDIA con `libcuda.so.1` y el runtime está compilado para CUDA 12.8.
- ¿Cabe en GPU de consumo? No disponible en la información; el tamaño del modelo más drafter y proyector supera los 22 GiB antes de la caché KV, por lo que una GPU de 24 GB dejaría un contexto muy reducido.
- Opciones de despliegue: `llama-server` (incluido en el runtime del repositorio), API OpenAI-compatible en `/v1`, interfaz web en `/`. vLLM, TGI u Ollama no se mencionan.
- Requisitos de sistema: Linux x86_64, glibc 2.38 o superior (por ejemplo Ubuntu 24.04), `tar`, `curl` y `python3`.
- Latencia y throughput: no disponibles; no medidos para esta configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-Q4_K_M (este) | 27,85B | 131.072 | Apache 2.0 | GGUF Q4_K_M | Multimodal, DFlash, abliterated |
| meta-models/Muse-Glimmer-30B (base) | 27,85B | 131.072 (según variante) | Apache 2.0 | safetensors (base) | Sin abliteration; pesos originales |
| cvgro/Muse-Glimmer-30B-Abliterated-GGUF | 27,85B | no disponible | no disponible | GGUF | Origen de los ficheros cuantizados de este repo |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo del modelo; esto puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado, y reduce las salvaguardas de alineación originales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad para esta variante.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- No se ha completado ninguna prueba de chat ni medición de throughput para esta configuración exacta; la model card advierte de que no debe citarse velocidad de generación.
- Una sonda pública posterior a la URL de servicio expiró (timeout), según la propia model card.
- DFlash solo funciona en `llama-server`; no está disponible en `llama-cli`.
- El runtime precompilado exige Linux x86_64, CUDA 12.8 y glibc 2.38 o superior; no es portable a otros sistemas sin recompilar.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated conlleva riesgos reputacionales y de cumplimiento que conviene evaluar antes de producción.
- El contexto efectivo depende de la VRAM disponible; en GPUs pequeñas el script puede reducirlo hasta el mínimo de 8.192 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/ThowiLabs/Muse-Glimmer-30B-Abliterated-Q4_K_M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de cuantización upstream: https://huggingface.co/cvgro/Muse-Glimmer-30B-Abliterated-GGUF
