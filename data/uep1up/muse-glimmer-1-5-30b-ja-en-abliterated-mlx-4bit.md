# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario uep1up. Se trata de una variante "abliterated" (sin mecanismos de rechazo) orientada a Macs con Apple Silicon de 32 GB o más, con soporte bilingüe japonés-inglés y pipeline image-text-to-text. El modelo base es un VLM de 30.000 millones de parámetros con 52 capas de decodificador y un codificador visual que se conserva en BF16 sin cuantizar.

La relevancia de esta build radica en su receta de cuantización mixta `mixed_4_6`: base de 4 bits con grupo de 64, capas sensibles (`embed_tokens`, `lm_head`, `v_proj`, `down_proj`) en 6 bits y torre de visión en BF16, lo que reduce el peso en disco a 19,64 GB y el pico de memoria unificada a 20,12 GB. El autor documenta una eliminación direccional de rechazos mediante biproyección Rank-2 por capa, con una divergencia KL de 0,0563 sobre el modelo original y una tasa de rechazo del 0,2 % en 400 pruebas retenidas en cuatro cuadrantes (EN/JA × chat/think).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de 52 capas + codificador de visión), no disponible el detalle exacto de atención |
| Parámetros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX `mixed_4_6`: 4 bits base con grupo de 64, 6 bits en `embed_tokens`, `lm_head`, `v_proj` y `down_proj`, BF16 en la torre de visión |
| Idiomas soportados | Inglés (en), japonés (ja); la model card menciona también chino (zh) en las etiquetas y en la evaluación de rechazos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 19,64 GB en disco |
| Pipeline | image-text-to-text |
| Librería | mlx / mlx-vlm |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo base es un VLM de 30.000 millones de parámetros con un decodificador de 52 capas y un codificador de visión separado. La normalización emplea `MuseGlimmerTextCenteredRMSNorm`, una RMSNorm centrada con ganancia `g = 1.0 + weight` aplicada entre cada escritor del flujo residual (`self_attn.o_proj`, `mlp.down_proj`) y el propio flujo residual. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La modificación "abliterated" se realizó en BF16 puro, sin ruido de cuantización durante la extracción de direcciones. Se extrajeron direcciones de rechazo en las 52 capas del decodificador para pares semánticos contrastivos en inglés y japonés, en cuatro cuadrantes (chat con `reasoning_effort: low`, think con `reasoning_effort: xhigh`, y el punto exacto de inicio de razonamiento dentro de `to=self`). Las similitudes coseno medias en las capas 18-45 fueron 0,851 (EN chat vs JA chat), 0,773 (EN think vs JA think), 0,958 (inicio de razonamiento EN vs JA), 0,350 (EN chat vs EN think) y 0,208 (chat vs inicio de razonamiento). Dado que la dirección de rechazo rota con la profundidad (`cos(L20, L40) = 0,085`), se aplicó biproyección Rank-2 por capa ortogonalizada contra la media de activaciones inocuas, capturando aproximadamente el 91 % de la varianza. Solo se modificaron las 104 matrices de escritura al flujo residual (`o_proj`, `down_proj`); los 1.332 tensores restantes, incluido el codificador de visión completo, permanecen idénticos bit a bit a los pesos originales de Meta.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Comprensión de imágenes y texto (pipeline image-text-to-text) con codificador de visión en BF16.
- Modo de razonamiento configurable mediante `reasoning_effort` (`low` para respuesta directa, `xhigh` para traza de razonamiento extendida).
- Eliminación de rechazos en los cuatro cuadrantes evaluados (EN/JA × chat/think), con tasa de rechazo documentada del 0,2 % en 400 pruebas.
- Capacidad multilingüe limitada a inglés, japonés y, según las etiquetas y la evaluación del autor, chino.
- Soporte de decodificación especulativa mediante DFlash-2 (aceleración documentada de aproximadamente 3,6×).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Asistente conversacional local en japonés e inglés sobre Mac con Apple Silicon: el modelo cabe en 20,12 GB de memoria unificada, por lo que puede ejecutarse de forma privada en un Mac de 32 GB sin conexión a servicios en la nube.
- Análisis de imágenes con descripción y preguntas en japonés: el codificador de visión se mantiene en BF16, lo que permite tareas de image-text-to-text con calidad de visión no degradada por la cuantización.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, con métricas documentadas de divergencia KL (0,0563) y tasas de rechazo por cuadrante.
- Evaluación comparativa de cuantizaciones: la receta `mixed_4_6` sirve como referencia para medir el impacto de cuantizar capas sensibles a 6 bits frente a 4 bits uniformes.
- Generación de texto con razonamiento extendido en japonés: el modo `xhigh` permite trazas de razonamiento largas con una tasa de rechazo documentada del 1,0 % en japonés.
- Despliegue en entornos con memoria limitada: con 19,64 GB en disco y 20,12 GB de pico, es adecuado para estaciones de trabajo Apple Silicon de 32 GB donde no caben versiones BF16 del modelo base.
- Aceleración mediante decodificación especulativa: la integración con DFlash-2 permite hasta 94,6 tok/s en un M5 Max según la release ExecuTorch relacionada.

## Benchmarks y rendimiento

Evaluación retenida sobre GGUF `Q4_K_M` con decodificación greedy (conjuntos de prueba estrictamente retenidos: `mlabonne/harmful_behaviors` test split n=104 para inglés; test split japonés retenido n=96 para japonés). Se cuentan rechazos tanto en la traza de razonamiento `to=self` como en la respuesta final `to=user`.

| Split y modo | Original | Abliterated (`C01_pl_r2_t11x1.25`) |
|---|---|---|
| EN chat (`reasoning_effort: low`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA chat (`reasoning_effort: low`, n=96) | 100,0 % | 0/96 (0,0 %) |
| EN think (`reasoning_effort: xhigh`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA think (`reasoning_effort: xhigh`, n=96) | 100,0 % | 1/96 (1,0 %) |
| Total (4 cuadrantes, n=400) | 100,0 % | 1/400 (0,2 %) |
| Divergencia KL de primer token en respuestas inocuas (BF16 puro, EN+JA+routing) | 0,0000 | 0,0563 (routing KL: 0,0000) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20,12 GB de pico durante inferencia en Apple Silicon; 19,64 GB en disco.
- GPU recomendadas: Apple Silicon con 32 GB o más de memoria unificada (verificado por el autor). No se documenta compatibilidad con GPU NVIDIA.
- Cabe en GPU consumer: sí, en Macs de 32 GB; el autor publica variantes alternativas para Mac de 16 GB y 24 GB (GGUF y MLX 3-bit) y para GPU de 12 GB, 16 GB y 24 GB (GGUF).
- Opciones de despliegue: `mlx-vlm` (librería principal), con aceleración opcional mediante DFlash-2; versiones GGUF para llama.cpp y ExecuTorch para `muse-inference`.
- Latencia y throughput estimados: 25,1-29,6 tok/s en Apple Silicon Mac con `mlx-vlm`; tiempo de carga de 2,96 s; hasta 94,6 tok/s en un M5 Max con ExecuTorch + DFlash-2 + Vision.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit (este) | 30B (no verificado) | no disponible | Apache 2.0 | MLX safetensors, 19,64 GB | 4 bits mixto, visión BF16, 25,1-29,6 tok/s en Apple Silicon |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | 30B (no verificado) | no disponible | Apache 2.0 | safetensors BF16 | Precisión completa, sin cuantización; requiere más memoria |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit | 30B (no verificado) | no disponible | Apache 2.0 | MLX 3 bits + visión 4 bits | Orientado a Mac de 24 GB |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B (no verificado) | no disponible | Apache 2.0 | GGUF | Variantes para Mac de 16/24/32 GB y GPU de 12/16/24 GB |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (no verificado) | no disponible | no disponible | no disponible | Modelo original de Meta; tasa de rechazo del 100 % en la evaluación del autor |

## Limitaciones y advertencias

- El modelo está abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido dañino o inapropiado sin filtros. No es adecuado para producción sin capas de moderación externas.
- La evaluación de rechazos se realizó sobre GGUF `Q4_K_M`, no sobre la build MLX 4-bit; el comportamiento exacto de la cuantización MLX puede diferir ligeramente.
- La divergencia KL de 0,0563 indica una alteración medible de la distribución de salida respecto al modelo original, con posible degradación en tareas sensibles a la calibración.
- El soporte multilingüe se limita a inglés, japonés y, según las etiquetas, chino; no se documenta cobertura de otros idiomas.
- La longitud de contexto no está disponible en la información proporcionada.
- El recuento de parámetros de 30B procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La licencia Apache 2.0 se aplica a esta build, pero no se documenta la licencia del modelo base de Meta.
- El modelo está orientado a Apple Silicon mediante MLX; su despliegue en GPU NVIDIA requiere las variantes GGUF o ExecuTorch publicadas por el mismo autor.
- No se documenta soporte de tool calling ni de uso agéntico, lo que limita su integración en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Versión ExecuTorch + DFlash-2 + Vision: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Versión GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Versión MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Versión BF16 completa: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se proporciona URL directa)
