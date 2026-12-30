# VixoStudio/WinVLM-Lumen-1.1-GGUF

## Resumen

WinVLM Lumen 1.1 es un adaptador de visión y texto (VLM) publicado por VixoStudio en formato GGUF para su uso con llama.cpp. Se construye como un ajuste fino por QLoRA de 4 bits sobre el modelo base HuggingFaceTB/SmolVLM2-2.2B-Instruct (familia SmolVLM2/Idefics3, Apache-2.0), con el objetivo de mejorar el reconocimiento de texto (OCR), la descripción de imágenes y la autoidentificación como «WinVLM Lumen de VixoStudio».

La ficha se enmarca en la línea WinVLM de VixoStudio como nivel intermedio orientado a dispositivos móviles con 6 GB de RAM, entre WinVLM Glint 1.0 (SmolVLM-500M) y WinVLM Vela 1.0 (Gemma 3 4B). El modelo se distribuye en dos ficheros: pesos del decodificador en Q4_K_M (1,04 GiB) y el proyector de visión mmproj en Q8_0 (565 MiB), que se mantiene sin cambios respecto al modelo base. Soporta ruso e inglés y contexto de 2048 tokens (máximo 4096).

El interés actual reside en que ofrece una alternativa de visión ligera y de código abierto (Apache 2.0) con un equilibrado de tamaño y requisitos de hardware adecuado para entornos de recursos limitados. Cabe destacar que se trata de un ajuste fino sintético de tan solo 68 imágenes y 237 ejemplos, por lo que el rendimiento en tareas abiertas es limitado y debe evaluarse con cautela en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (SmolVLM2 / Idefics3), decodificador de texto + torre de visión + conector mmproj |
| Parámetros totales | 2,3B (2.264.872.816) según el autor; alcance del recuento de parámetros sin verificar |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (máximo 4096) |
| Tipos de cuantización | Q4_K_M (decodificador); Q8_0 (mmproj) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más mmproj GGUF para la torre de visión |

## Arquitectura y entrenamiento

WinVLM Lumen 1.1 hereda la arquitectura multimodal SmolVLM2-2.2B-Instruct (familia Idefics3), que combina una torre de visión, un conector de tipo `clip.projector_type=idefics3` y un decodificador de texto de 2,3B parámetros. El autor ha realizado un ajuste fino QLoRA de 4 bits (NF4) sobre el decodificador de texto, manteniendo congelados la torre de visión, el conector, los embeddings y el `lm_head`; por ello el fichero mmproj Q8_0 es compatible sin cambios con el del modelo base `ggml-org/SmolVLM2-2.2B-Instruct-GGUF`.

El conjunto de entrenamiento es completamente sintético: 237 ejemplos sobre 68 imágenes (letreros, recibos, anuncios, menús, billetes, credenciales y paisajes). El procedimiento usó LoRA con r=16, alpha=32, dropout 0.05, tasa de aprendizaje 1,5e-4 con programación coseno y calentamiento, batch efectivo 2 y 240 pasos (480 micro-lotes) hasta aproximadamente 905 segundos y un pico de VRAM de 3,60 GB; se entrenaron 18,09M parámetros en LoRA. Los pesos se fusionaron con el modelo base en bf16 y se convirtieron a GGUF F16 antes de cuantizar a Q4_K_M.

El ajuste es conductual y no abliteration: se enseñaron respuestas directas sin rechazos plantilla ni sermones, pero, como advierte el autor, base y adaptación pueden seguir produciendo negativas genéricas o moralizantes en algunos casos.

## Capacidades

- Descripción de imágenes y respuesta a preguntas visuales (fotografías, capturas de pantalla, recibos, letreros, menús, anuncios).
- Reconocimiento óptico de caracteres (OCR) limitado a texto visible, con estructura de documentos básica. El autor reporta mejoras sobre la versión 1.0 en la lectura de totales (por ejemplo, 839.50 y 139.92 en un recibo).
- Capacidad multilingüe básica en ruso e inglés.
- Autoidentificación como «WinVLM Lumen de VixoStudio» y rol de capa de visión dentro del ecosistema WinVLM.
- Integración con `llama.cpp`/`mtmd` mediante prompt en formato `smolvlm`; la salida se orienta a ser consumida por la capa de texto WinLLM.
- No consta soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No consta modo «thinking» ni capacidades de audio en la información disponible.

## Casos de uso

- Digitalización de recibos y tickets: el modelo puede extraer importes y totales de imágenes en dispositivos móviles con 6 GB de RAM; el autor documenta lectura de cantidades clave aunque persisten errores en nombres de productos.
- Lectura de letreros y cartelería en ruso: clasificación y transcripción de texto en imágenes publicitarias o comerciales, útil como paso previo a un modelo de texto de mayor capacidad.
- Asistencia en atención al cliente con entrada visual: canalizar capturas de pantalla o fotos del usuario a una descripción estructurada antes de pasar el contexto a WinLLM.
- Verificación básica de contenido en aplicaciones de inventario: lectura de etiquetas y precios en fotos de lineales o menús.
- Prototipado en móviles de bajo coste: embeddings visuales y descripciones breves en autenticación, catalogación o archivo de fotos.
- Pruebas de integración `llama.cpp` + `mtmd`: entorno de validación de tuberías VLM locales en CPU o GPU de gama baja con formato GGUF.
- Filtro previo en pipelines documentales: detección de tipo de documento (ticket, letrero, menú) antes de enviar a un OCR más pesado o a un VLM de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K o equivalentes) en la información disponible. El autor incluye resultados cualitativos en CPU con `llama-mtmd-cli 1.2.0-dev` y contexto `-c 2048`, temperatura 0, que muestran mejoras en OCR de recibos pero también errores persistentes en nombres propios y descripciones libres de paisajes con bucles de repetición en decodificación voraz (corregibles parcialmente con `repeat_penalty` 1,15–1,2 o temperatura 0,3).

## Requisitos de hardware

- VRAM/RAM estimada: el autor recomienda 6 GB de RAM en dispositivos móviles, con umbral mínimo de aproximadamente 4,5 GB. El tamaño total del conjunto es ~1,59 GiB (1.705.126.816 bytes) repartidos en 1,04 GiB del decodificador Q4_K_M y 565 MiB del mmproj Q8_0.
- GPU: no se especifican modelos concretos de GPU recomendados en la información disponible.
- Consumo en GPU de consumo: el entrenamiento QLoRA se realizó con pico de VRAM de 3,60 GB, por lo que el ajuste fino cabe en GPUs de gama media; para inferencia cuantizada los requisitos son menorees.
- Despliegue: llama.cpp con `llama-mtmd-cli` (verificado) y, dado el formato GGUF, llama.cpp, Ollama y otros runners GGUF. vLLM y TGI no están documentados para estos ficheros.
- Latencia y throughput: no disponibles. Solo consta el tiempo de entrenamiento (~905 s) y la evaluación en CPU con temperatura 0, sin métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinVLM Lumen 1.1 | 2,3B (contado por el autor, sin verificar) | 2048 (máx. 4096) | VLM, QLoRA sobre SmolVLM2 | Apache-2.0 | GGUF en Hugging Face |
| SmolVLM2-2.2B-Instruct (base) | 2,3B aprox. | 2048 (máx. 4096) | VLM original, sin ajuste WinVLM | Apache-2.0 | GGUF y safetensors |
| WinVLM Glint 1.0 | ~500M (SmolVLM-500M) | no disponible | VLM ligero para móviles con ~2 GB RAM | no detallada | GGUF (según autor) |
| WinVLM Vela 1.0 | 4B (Gemma 3 4B abliterated) | no disponible | VLM de gama alta de la línea, 8 GB RAM recomendados | no detallada | GGUF (según autor) |

No se dispone de comparativas cuantitativas de benchmarks frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ajuste fino sobre un conjunto muy pequeño (68 imágenes, 237 ejemplos), lo que limita la generalización a dominios no vistos.
- El autor reconoce errores de OCR persistentes en nombres propios y productos («МААЗН», «Хлеб бородинки», «Кофе зерношок») y descripciones libres incoherentes o con bucles de repetición en decodificación voraz.
- El ajuste no es una abliteration de pesos: pueden aparecer rechazos plantilla o moralizantes en un subconjunto de solicitudes.
- Contexto limitado a 2048 tokens (máximo 4096), insuficiente para documentos visualmente densos o conversaciones largas.
- Idiomas limitados a ruso e inglés; el castellano no figura entre los idiomas declarados.
- Requiere dos ficheros (decodificador y mmproj) compatibles; no sustituir el mmproj Q8_0 por otro sin verificar `clip.projector_type=idefics3`.
- No hay documentación sobre tool calling, agentes ni razonamiento multi-paso; no asumir su fiabilidad en esos escenarios.
- La licencia Apache-2.0 permite uso comercial y redistribución siempre que se cumplan las condiciones de atribución y aviso.
- El modelo base no es abliterated y la cadena de datos de ajuste es completamente sintética; conviene auditar resultados antes de usarlo en producción documental crítica.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinVLM-Lumen-1.1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- GGUF base con mmproj de origen: https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
