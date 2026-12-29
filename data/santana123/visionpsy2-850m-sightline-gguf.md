# Santana123/VisionPsy2-850M-SightLine-GGUF

## Resumen
VisionPsy2-850M-SightLine-GGUF es un ajuste fino (LoRA fusionado, cuantizado a Q8_0) del modelo multimodal `qvac/VisionPsy2-850M`, un vision-language model de 850 millones de parámetros basado en la arquitectura `Qwen3_5ForConditionalGeneration`. Lo publica el usuario Santana123 como participante en la pista Track 2 (computer-use) del VisionPsy Hackathon, con el objetivo de construir "SightLine Arena", un benchmark de interacción con interfaces gráficas basado únicamente en visión, sin árboles de accesibilidad ni coordenadas predefinidas.

El modelo está especializado en grounding de interfaz: interpretar capturas de pantalla con marcado set-of-mark, localizar botones, transcribir recibos escaneados y comprobar si un importe está por debajo de un límite de política expuesto en una pantalla. El ajuste se realizó sobre 240 capturas sintéticas de interfaz de seis portales ficticios, con el codificador visual congelado, y se publica como GGUF para su uso con `llama.cpp` junto con el proyector visual `mmproj` del modelo base.

Es relevante para desarrolladores que evalúan modelos pequeños de visión-lenguaje para agentes de escritorio: demuestra que un LoRA de bajo rango sobre un modelo de 850M puede corregir fallos específicos de grounding (trampas de botones inexistentes, errores aritméticos al leer recibos, colapso de etiquetas) sin necesidad de reentrenar el codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (`Qwen3_5ForConditionalGeneration`), con codificador visual congelado y decodificador de texto ajustado mediante LoRA |
| Parametros totales | No disponible (el nombre del repositorio indica 850M, dato no verificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de `llama-server` usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q8_0 (fichero `VisionPsy2-850M-sightline-q8_0.gguf`, 811,8 MB) y adaptador PEFT LoRA en safetensors (FP16/BF16, 43,3 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (merged Q8_0) y PEFT safetensors (LoRA `r=16`, `alpha=32`) |

## Arquitectura y entrenamiento
El modelo base `qvac/VisionPsy2-850M` sigue la arquitectura `Qwen3_5ForConditionalGeneration`, es decir, un codificador visual acoplado a un decodificador de texto tipo Qwen 3.5. En este ajuste el codificador visual (`model.visual`) permaneció congelado y únicamente se entrenó un adaptador LoRA sobre el decodificador de texto, con rango `r=16` y `lora_alpha=32`, usando `peft 0.22.0`. El adaptador se fusionó en un GGUF cuantizado a Q8_0 para redistribución lista para `llama.cpp`.

El conjunto de entrenamiento son 240 capturas sintéticas de interfaz y de recibos térmicos procedentes de seis portales ficticios, divididas de forma disjunta del split de validación sintética de 40 ejemplos. El entrenamiento duró 3 épocas. No se menciona en el README el número de tokens de entrenamiento, la mezcla del dataset ni el uso de RLHF o DPO. Se observó una mejora del 57,5 % (23/40) al 100 % (40/40) en validación sintética y un resultado de 5/5 en zero-shot sobre el benchmark no visto "Northstar Expense Desk", ejecutando con todas las salvaguardas desactivadas (`--gate raw --no-receipt-math-fix`) y con 0 overrides de gate, 0 correcciones de matemática de recibos y 0 reintentos OCR.

Un detalle operativo crítico: el modelo requiere el proyector visual `mmproj-VisionPsy2-850M-q8.gguf` del repositorio `qvac/VisionPsy2-850M-GGUF`, ya que el GGUF publicado solo contiene el decodificador de texto fusionado.

## Capacidades
- Generación de texto condicionada a imagen (image-text-to-text) orientada a capturas de pantalla de interfaz y recibos.
- Grounding visual sobre interfaces con marcado set-of-mark (localización de botones y elementos etiquetados).
- Computer-use puro por visión: identificar el elemento correcto a pulsar en pantallas complejas y evitar botones inexistentes o duplicados.
- Transcripción y comprobación aritmética simple sobre recibos escaneados frente a un límite de política visible en pantalla.
- Formato de salida estricto guiado por plantilla (por ejemplo, tres líneas `RECEIPT_TOTAL`, `POLICY_CAP`, `UNDER_CAP`).
- Modo sin razonamiento explícito (`enable_thinking: false`), recomendado para grounding determinista con temperatura 0.
- Soporte de conversación (`conversational`) con pipeline `image-text-to-text` en `llama.cpp` y con `transformers` + `peft`.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni visión general fuera de interfaz/recibo.

## Casos de uso
- Automatización de flujos de gastos: el modelo lee un recibo escaneado y un límite de política mostrado en pantalla y emite `RECEIPT_TOTAL`, `POLICY_CAP` y `UNDER_CAP` en formato fijo, apto para validación automática posterior.
- Agentes de escritorio basados únicamente en visión: al estar entrenado con set-of-mark, permite pulsar sobre el elemento correcto en interfaces donde no hay DOM ni árbol de accesibilidad expuesto.
- Navegación de asistentes paso a paso: gracias al ajuste que evita trampas de botón inexistente o duplicado, se puede integrar en bucles de control de un agente RPA ligero.
- Benchmark de computer-use puro para evaluación de agentes: el repo incluye el ejecutable `sightline eval` que permite reproducir el benchmark con `--gate raw` y `--no-receipt-math-fix`.
- Despliegue en local para prototipos de uso de ordenador por voz o GUI: cabe en máquinas modestas al ser Q8_0 de 811,8 MB y cuadra con el ejemplo `sightline-arena --with-voice --with-lora`.
- Investigación sobre LoRA de bajo rango para modelos VLM: el repo ofrece el adaptador PEFT separado (43,3 MB) y la notebook Colab `train_visionpsy2_lora.ipynb` para reproducir el ajuste.
- Evaluación comparativa de codificadores visuales congelados: base útil para medir hasta qué punto un LoRA de texto puede compensar errores de grounding visual en modelos de escala 850M.
- Prototipos de OCR con verificación de decisiones de negocio: por ejemplo, comprobar automáticamente si el importe de un recibo queda por debajo de un tope de política sin intervención humana.

## Benchmarks y rendimiento

| Benchmark | Base `qvac/VisionPsy2-850M` | VisionPsy2-850M-SightLine-GGUF |
|---|---:|---:|
| Validación sintética SightLine (40 capturas held-out) | 23 / 40 (57,5 %) | 40 / 40 (100,0 %) |
| Northstar Expense Desk zero-shot (`--gate raw --no-receipt-math-fix`) | No disponible | 5 / 5, con 0 overrides de gate, 0 fixes matemáticos y 0 reintentos OCR |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, MMMU, DocVQA) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no se proporciona un dato medido; orientativamente, el GGUF Q8_0 ocupa 811,8 MB de pesos y, sumado al proyector `mmproj-...-q8.gguf` y a la caché KV de contexto 4096, cabe en GPUs con más de 4 GB de VRAM.
- GPU recomendadas: no se enumeran en el repositorio; su tamaño permite inferencia en GPU consumer entry-level (RTX 3060 o superiores) y también en modelos de datacenter como A100/H100 sin utilización significativa de memoria.
- Cabe en GPU consumer: sí, por el tamaño del GGUF Q8_0 (811,8 MB) y el del proyector visual, ambos muy por debajo de las VRAM típicas actuales.
- Opciones de despliegue: `llama.cpp` con `llama-server` (verificado en build `b13710`, requiere soporte de Qwen3.5 y `--reasoning-budget 0`); en PyTorch, `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) con `peft` para cargar el adaptador desde `lora-adapter/`.
- Latencia y throughput: no disponibles; el ejemplo de servidor usa `-c 4096`, `-np 1`, `--threads 4` y `timeout=180.0` en la llamada HTTP, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| VisionPsy2-850M-SightLine-GGUF | ~850M (según nombre del repo; no verificado) | 4096 en el ejemplo de servidor | VLM para grounding de UI y recibos con set-of-mark | Apache 2.0 |
| `qvac/VisionPsy2-850M` (base) | ~850M (según nombre del repo) | No disponible | VLM multimodal generalista | No disponible en la información proporcionada |
| Alternativas de VLM ligeros tipo Qwen2.5-VL-3B, SmolVLM-256M o 500M, PaliGemma-3B | No disponible en la información | No disponible | VLM generalistas | Fuera del alcance de búsqueda |

No hay comparativas publicadas en la información disponible frente a otros modelos de la misma categoría; la comparación más directa posible es con el modelo base `qvac/VisionPsy2-850M`, del que solo se documenta el resultado de 23/40 en la validación sintética de SightLine Arena.

## Limitaciones y advertencias
- El ajuste se realizó sobre 240 capturas de seis portales ficticios: el rendimiento en interfaces reales de producción no está verificado y puede degradarse respecto al 100 % sintético.
- El conjunto de entrenamiento es sintético, por lo que el modelo puede sobreajustar a estilos de UI, tipografía y esquemas concretos de los seis portales.
- Solo se ha probado con prompts muy estructurados (salida de tres líneas en formato fijo). Otras temáticas o formatos de salida no están cubiertos por la evaluación publicada.
- El idioma declarado es únicamente inglés; no hay garantías para prompts en castellano ni para texto en otros idiomas en las capturas.
- El GGUF no contiene el proyector visual: es obligatorio descargar `mmproj-VisionPsy2-850M-q8.gguf` del repo `qvac/VisionPsy2-850M-GGUF`. Si falta, la inferencia falla o produce resultados inválidos.
- El servidor requiere un build de `llama.cpp` con soporte de Qwen3.5 y `--reasoning-budget 0`; versiones anteriores pueden no cargar el modelo correctamente.
- El ejemplo recomienda `temperature: 0.0`, `seed: 42` y `enable_thinking: false`; desviarse de estos parámetros puede afectar a la fiabilidad de las respuestas.
- Riesgo de alucinación: el modelo base fallaba en ocasiones en la detección de botones y en cálculo aritmético simple sobre recibos; no hay garantías de que estos fallos no reaparezcan fuera de los dominios evaluados.
- La etiqueta `endpoints_compatible` indica compatibilidad con endpoints estándar, pero no se documentan pruebas de banco ni de rendimiento bajo carga.
- No se han publicado sesgos, evaluaciones de seguridad ni auditorías; el uso en producción debería ir acompañado de validación con salvaguardas (gates, comprobación aritmética) pese a que el README evaluó con ellas desactivadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `qvac/VisionPsy2-850M` para cumplir la cadena de licencias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Santana123/VisionPsy2-850M-SightLine-GGUF
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Proyector visual `mmproj` requerido: https://huggingface.co/qvac/VisionPsy2-850M-GGUF
- Descarga directa del proyector: https://huggingface.co/qvac/VisionPsy2-850M-GGUF/resolve/main/mmproj-VisionPsy2-850M-q8.gguf
- Repositorio de código: https://github.com/amt-divine-duah/sightline-arena
- Notebook de entrenamiento (Colab): https://colab.research.google.com/github/amt-divine-duah/sightline-arena/blob/main/notebooks/train_visionpsy2_lora.ipynb
- Dataset sintético v0.1: https://github.com/amt-divine-duah/sightline-arena/releases/tag/v0.1-dataset
- Adaptador LoRA (README): https://huggingface.co/Santana123/VisionPsy2-850M-SightLine-GGUF/blob/main/lora-adapter/README.md
- llama.cpp: https://github.com/ggerganov/llama.cpp
