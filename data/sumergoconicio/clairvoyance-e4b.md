# sumergoconicio/Clairvoyance-e4b

## Resumen

Clairvoyance-e4b es un fork verbo a verbo de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (commit `45cdd367`), publicado por el usuario `sumergoconicio` bajo el paraguas del proyecto Clairvoyance. El modelo parte de la arquitectura Gemma 4 E4B y se presenta como un modelo omnimodal de entrada (texto, visión y audio nativos) al que se le acoplan adaptadores LoRA ligeros y desmontables, de modo que un único checkpoint cargado actúe como proveedor de inferencia para múltiples tareas: asistencia conversacional, uso de herramientas, OCR con bounding boxes y decisiones multimodales calibradas.

La propuesta técnica clave es la del "zero-drift": todos los pesos base permanecen congelados y bit-idénticos al upstream, y al retirar un adaptador se recupera exactamente el comportamiento original. Los LoRA se distribuyen en cuatro formatos de ejecución (PEFT/PyTorch, GGUF, ONNX Runtime y MLX), lo que permite desplegar el mismo modelo en GPU NVIDIA, CPU, Apple Silicon o entornos ONNX. El repositorio ocupa 100 GB e incluye además un drafter de decodificación especulativa DFlash de 360 M de parámetros.

Es relevante ahora porque combina tres tendencias activas: modelos multimodales pequeños con ventana de vocabulario muy grande (262.144 tokens), adaptadores desmontables en lugar de fine-tunes completos, y decodificación especulativa empaquetada junto al modelo base para reducir latencia en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E4B) con adaptadores LoRA desmontables; codificadores de visión y audio |
| Parámetros totales | No disponible (el recuento de parámetros del repo está sin verificar; el drafter DFlash asociado tiene 360 M) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el vocabulario del tokenizer es de 262.144 tokens; no es la ventana de contexto) |
| Tipos de cuantización | BF16/F16, Q8_0, UD-Q4_K_XL (GGUF); FP16, Q8, Q8F16, Q8F16+Q8LoRA (ONNX); F16 y 8-bit 8,98 bpw (MLX) |
| Idiomas soportados | 33 idiomas: en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | OpenMDW 1.1 (etiquetada como `other` en HF con `license_name: openmdw-1.1`) |
| Formato de pesos | Safetensors (BF16), GGUF, ONNX Runtime, MLX, PEFT LoRA |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Gemma 4 E4B, con codificadores separados de visión y audio que alimentan a un decoder de lenguaje. Sobre esa base, el proyecto Clairvoyance añade adaptadores LoRA que se aplican de forma opcional y reversible: los pesos base se mantienen congelados y bit-idénticos al checkpoint de NVIDIA, y los LoRA se inyectan mediante hooks con rango 0 anulable, lo que garantiza deriva nula al desactivarlos.

El entrenamiento del modelo base proviene de NVIDIA, con datasets listados como `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Como innovación técnica destacable, el repositorio incluye un drafter de decodificación especulativa DFlash (`gguf/dflash-Clairvoyance-e4b-Q8_0.gguf`, 381 MB, 360 M de parámetros) derivado de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash` y repaquetado desde la cuantización Q8_0 de Unsloth. La paridad numérica declarada es alta: coseno de vocabulario completo de 0,9991 a 0,99997 frente a PyTorch BF16 en ONNX, y coincidencia de logits dentro de 0,18 entre MLX f16 y 8-bit con LoRA v3.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen (image-text-to-text) con OCR y grounding por bounding boxes normalizados 0..1000.
- Comprensión de audio nativa.
- Decisiones multimodales calibradas mediante el LoRA `typed-decisions`: elección (`choice`), abstención (`noul`), puntuación (`score`), triaje de mensajes y estimación de dificultad/confianza.
- OCR de layout con salida en Markdown, tablas, HTML y texto plano (LoRA `ocr-bbox`, requiere 1120 tokens de visión en modo dinámico/máximo).
- Soporte multilingüe en 33 idiomas.
- Decodificación especulativa mediante el drafter DFlash incluido.
- Capacidad de alternar adaptadores LoRA en caliente sin recargar el modelo base.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con entrada de texto, imagen y audio, y puede activar el LoRA `typed-decisions` para decidir cuándo responder, cuándo abstenerse (`noul`) o cuándo escalar a un humano según la confianza estimada.
- Digitalización de documentos: el LoRA `ocr-bbox` produce Markdown con bounding boxes normalizados y tablas, adecuado para pipelines de extracción de facturas, formularios y contratos con trazabilidad de posición.
- Triaje multimodal en soporte técnico: ante un ticket con captura de pantalla y descripción de audio, el modelo clasifica el mensaje, estima su dificultad y decide la ruta de escalado.
- Asistente de accesibilidad: al aceptar audio e imagen además de texto, puede describir contenido visual y transcribir o resumir audio en una sola pasada.
- Despliegue en Apple Silicon: la variante MLX 8-bit (8,4 GB, 8,98 bpw) permite ejecutar el modelo en Mac con Metal, con paridad de logits frente a f16 dentro de 0,18.
- Inferencia de baja latencia en producción: combinando GGUF Q8_0 (7,5 GB) con el drafter DFlash Q8_0 (381 MB) se obtiene decodificación especulativa en llama.cpp sin salir del ecosistema GGUF.
- Servicio multi-tarea con un solo checkpoint: al ser los LoRA desmontables y de deriva nula, un mismo proceso puede atender consultas generales y, bajo demanda, activar OCR o decisiones calibradas sin duplicar memoria de pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de paridad numérica entre formatos (coseno de 0,9991 a 0,99997 en ONNX frente a PyTorch BF16; diferencia de logits de 0,18 entre MLX f16 y 8-bit), no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia según formato: BF16 Safetensors 16,0 GB; GGUF F16 15,0 GB; GGUF Q8_0 7,5 GB; GGUF UD-Q4_K_XL 4,8 GB; MLX F16 15,0 GB; MLX 8-bit 8,4 GB; drafter DFlash Q8_0 381 MB adicionales si se usa decodificación especulativa.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, los formatos Q8_0 y 8-bit caben en GPUs de 12-16 GB y el UD-Q4_K_XL en GPUs de 8 GB, pero el autor no publica recomendaciones explícitas.
- Cabe en GPU de consumo: sí, en los formatos cuantizados (Q8_0, UD-Q4_K_XL, MLX 8-bit); el BF16/F16 completo requiere al menos 16 GB de VRAM más overhead.
- Opciones de despliegue: llama.cpp y alpaca.cpp (GGUF con proyectores multimodales y DFlash), ONNX Runtime (con hooks LoRA de rango 0), MLX en Apple Silicon, y Transformers/PEFT para los adaptadores canónicos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Clairvoyance-e4b | Gemma 4 E4B / Nemotron 3.5 Bolt E4B | No disponible | OpenMDW 1.1 | Safetensors, GGUF, ONNX, MLX, PEFT | Fork con LoRA desmontables y drafter DFlash incluido |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | Gemma 4 E4B | No disponible | OpenMDW 1.1 | Safetensors BF16 | Upstream exacto del que deriva Clairvoyance-e4b |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash | Gemma 4 E4B | No disponible | OpenMDW 1.1 | No disponible | Origen del drafter DFlash de 360 M |
| unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF | Gemma 4 E4B | No disponible | No disponible | GGUF | Origen de la cuantización Q8_0 repaquetada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio está sin verificar; no debe inferirse el tamaño real de pesos ni la VRAM a partir de él.
- No hay benchmarks publicados de tareas estándar, por lo que el rendimiento real en razonamiento, código o matemáticas no está validado por el autor.
- La longitud de contexto no se declara; el dato de 262.144 tokens corresponde al vocabulario del tokenizer, no a la ventana de contexto.
- El LoRA `ocr-bbox` requiere configuración específica de tokens de visión (1120 en modo dinámico/máximo); usarlo con menos degrada la calidad del OCR.
- La licencia OpenMDW 1.1 es una licencia de pesos abiertos con condiciones; conviene revisar sus términos antes de uso comercial en producción.
- Al ser un fork de terceros sobre un modelo de NVIDIA, la procedencia de los datos de entrenamiento y las garantías de calidad recaen en el upstream, no en el autor del fork.
- El proyecto declara deriva nula al desactivar LoRA, pero esa garantía depende de usar los hooks de rango 0 nativos y no una implementación PEFT estándar.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-e4b
- Modelo base upstream: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Drafter DFlash upstream: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Paper DFlash (arXiv:2602.06036): https://huggingface.co/papers/2602.06036
- Paper adicional (arXiv:2509.04292): no disponible como enlace directo en la información proporcionada
- Página de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Blog de NVIDIA Nemotron 3.5 Bolt E4B: https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- Informe técnico PDF: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
