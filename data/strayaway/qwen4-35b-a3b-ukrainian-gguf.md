# strayaway/Qwen4-35B-A3B-Ukrainian-GGUF

## Resumen

Qwen4-35B-A3B-Ukrainian-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Qwen, adaptada al ucraniano mediante la fusión de un LoRA específico (Ukrainian LoRA v1.0) sobre los pesos base. Lo publica el usuario strayaway en Hugging Face y está pensado para su uso con llama.cpp y servidores compatibles con el formato GGUF, manteniendo las capacidades de inglés y programación del modelo original.

El modelo parte de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35B de parámetros activos sobre un total de 56,4 mil millones de parámetros según los metadatos del Hub. La versión publicada utiliza la cuantización UD-Q4_K_XL de Unsloth (37,4 GB) con el LoRA ya integrado, e incluye la cabeza MTP (multi-token prediction) para decodificación especulativa. El objetivo es ofrecer ucraniano natural sin surzhyk, calcos ni caracteres chinos residuales, sin necesidad de cargar el adaptador LoRA en tiempo de ejecución.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste lingüístico sobre modelos MoE grandes mediante LoRA y exportación a GGUF con llama-export-lora, preservando todas las tensiones del modelo base y permitiendo despliegue en hardware de consumo con cuantizaciones de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con cabeza MTP para decodificación especulativa |
| Parámetros totales | 56.376.690.560 (56,4B) |
| Parámetros activos | 35B (según el nombre del modelo, A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantización | UD-Q4_K_XL (GGUF, 37,4 GB); el repositorio base ofrece UD-IQ3_S (27,7 GB) y otras variantes |
| Idiomas soportados | Ucraniano (uk), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos (MoE) con 56,4B de parámetros totales y 35B activos, según los metadatos del Hub y el nombre del modelo. La versión publicada aquí no es un entrenamiento desde cero, sino la fusión de un LoRA de ajuste al ucraniano (Ukrainian LoRA v1.0) sobre los pesos base cuantizados a UD-Q4_K_XL de Unsloth.

La fusión se realizó con `llama-export-lora` directamente sobre el GGUF de Unsloth: se conservan las 912 tensiones del modelo base, incluida la cabeza MTP (`blk.40.nextn.*`), y las 100 tensiones afectadas por el LoRA se almacenan en F16. La decodificación especulativa con MTP funciona igual que en el modelo base; la aceptación del borrador MTP en 3 prompts ucranianos (A100, temperatura 0) fue de 0,61 en el base, 0,55 en base + LoRA y 0,57 en el archivo fusionado. No se dispone de detalles sobre el dataset de entrenamiento del LoRA, el número de tokens utilizados ni si hubo RLHF o DPO; esa información se remite al repositorio del adaptador.

## Capacidades

- Generación de texto en ucraniano e inglés con calidad mejorada en ucraniano natural (sin surzhyk ni calcos).
- Razonamiento y matemáticas: GSM8K con 98,0% en modo sin thinking y 96,0% con thinking (medido sobre el adaptador).
- Generación de código: HumanEval pass@1 de 93,3% con thinking y 84,8% sin thinking (medido sobre el adaptador).
- Modo thinking (etiquetas think) para tareas de programación y razonamiento.
- Decodificación especulativa mediante cabeza MTP integrada en el GGUF.
- Capacidades de visión heredadas del modelo base, siempre que se cargue el `mmproj-BF16.gguf` de Unsloth con `--mmproj`; el LoRA no modifica la torre de visión.
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documenta soporte explícito de tool calling ni de agentes en la información proporcionada.

## Casos de uso

- Generación de texto en ucraniano para medios y contenidos editoriales: el modelo produce ucraniano natural sin surzhyk ni calcos, lo que lo hace adecuado para redacción y corrección de textos en ese idioma con despliegue local mediante llama.cpp.
- Asistente de programación en inglés con modo thinking: con HumanEval pass@1 de 93,3% en modo thinking, puede integrarse en flujos de autocompletado y revisión de código, activando el modo thinking para tareas complejas.
- Razonamiento matemático y resolución de problemas: GSM8K de 98,0% en modo sin thinking permite usarlo en aplicaciones educativas o de cálculo con baja latencia.
- Atención al cliente en ucraniano: el modelo gestiona conversaciones multi-turno (etiqueta conversational) y puede desplegarse con llama-server usando una ventana de 32.768 tokens según el ejemplo de la model card.
- Procesamiento de documentos con imágenes: combinando el GGUF con `mmproj-BF16.gguf` mediante `--mmproj`, puede extraer información de imágenes y documentos escaneados en ucraniano o inglés.
- Despliegue en hardware de consumo: la cuantización UD-Q4_K_XL (37,4 GB) o la alternativa UD-IQ3_S (27,7 GB) con el LoRA permiten ejecutar un MoE de 56,4B en equipos con GPU de gama alta o en configuraciones con memoria unificada.
- Traducción y adaptación de contenidos entre inglés y ucraniano: el modelo mantiene inglés y programación mientras mejora el ucraniano, útil en pipelines de localización.

## Benchmarks y rendimiento

Resultados medidos con el modelo base UD-IQ3_S + LoRA en llama.cpp, temperatura 0, con prompts personalizados (no lm-evaluation-harness). El archivo fusionado UD-Q4_K_XL se espera que se comporte igual o ligeramente mejor, pero solo se verificó por muestreo.

| Benchmark | Base | v1.0 (LoRA) |
|---|---:|---:|
| Blind A/B, overall (56 prompts ucranianos, juez LLM) | 17 | 38 (1 empate) |
| Blind A/B, ucraniano natural | 6 | 43 (7 empates) |
| Blind A/B, calidad de contenido | 23 | 23 (10 empates) |
| Global-MMLU Ukrainian (200 muestreados) | 62,5% | 67,0% |
| GSM8K (150), sin thinking / con thinking | 98,0% / 98,0% | 98,0% / 96,0% |
| HumanEval pass@1, con thinking | 95,1% | 93,3% |
| HumanEval pass@1, sin thinking | 92,7% | 84,8% |

Aceptación del borrador MTP (3 prompts ucranianos, A100, temperatura 0): base 0,61; base + LoRA 0,55; archivo fusionado 0,57.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo UD-Q4_K_XL ocupa 37,4 GB, por lo que requiere al menos ~40 GB de VRAM o memoria unificada; la alternativa UD-IQ3_S (27,7 GB) con el LoRA reduce el requisito a ~30 GB.
- GPU recomendadas: A100 (usada en las mediciones de MTP), H100; en consumer, configuraciones con 48 GB o más (RTX A6000, RTX 6000 Ada) o GPUs con memoria unificada de 64 GB o más.
- No cabe en GPUs consumer de 24 GB (RTX 4090) en la cuantización Q4 publicada; con UD-IQ3_S (27,7 GB) tampoco cabe en 24 GB sin offload a RAM.
- Opciones de despliegue: llama.cpp / llama-server (ejemplo en la model card con `--spec-type draft-mtp --spec-draft-n-max 2 -c 32768 --jinja`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que el archivo fusionado decodifica ligeramente más rápido que base + LoRA por no tener la sobrecarga del adaptador en tiempo de ejecución.
- Para visión, se necesita además `mmproj-BF16.gguf` de `unsloth/Qwen4-35B-A3B-GGUF` con `--mmproj`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B totales / 35B activos | No disponible | Apache 2.0 | safetensors / GGUF | Sin ajuste al ucraniano; Global-MMLU Ukrainian 62,5% |
| Qwen4-35B-A3B-Ukrainian-LoRA (adaptador) | 56,4B totales / 35B activos | No disponible | Apache 2.0 | LoRA GGUF | Requiere cargar el adaptador en tiempo de ejecución; mismos resultados que la versión fusionada |
| Qwen4-35B-A3B-Ukrainian-GGUF (este) | 56,4B totales / 35B activos | No disponible | Apache 2.0 | GGUF UD-Q4_K_XL | LoRA fusionado, MTP incluido, ucraniano natural |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Para programación, es necesario activar el modo thinking o usar el modelo base: sin thinking, HumanEval cae 8 puntos porcentuales (de 92,7% a 84,8%).
- Genera menos tablas y encabezados por defecto; los produce cuando se le pide explícitamente.
- Puede inventar hechos (por ejemplo, normas legales): verificar nombres, leyes y números.
- El LoRA no modifica la torre de visión; para tareas de imagen hay que cargar el `mmproj-BF16.gguf` de Unsloth.
- Los benchmarks se midieron con prompts personalizados, no con lm-evaluation-harness; comparar las columnas entre sí, no con leaderboards.
- El archivo fusionado UD-Q4_K_XL solo se verificó por muestreo, no se re-evaluó con los benchmarks completos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- El repositorio tiene muy pocas descargas (2) y likes (0), lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-GGUF
- Repositorio del adaptador LoRA: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (incluye mmproj): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
