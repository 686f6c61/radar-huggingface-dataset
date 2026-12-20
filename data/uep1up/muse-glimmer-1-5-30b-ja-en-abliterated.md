# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated es una versión "abliterated" (con la dirección de rechazo eliminada del espacio de activaciones) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario uep1up. Se trata de un checkpoint en BF16 de precisión completa, con el mismo diseño de 12 shards que el modelo original y el tower de visión bit a bit idéntico, pensado como sustituto directo (drop-in) del modelo base.

El trabajo se centra en eliminar la conducta de rechazo en cuatro cuadrantes simultáneamente: inglés y japonés, en modo Chat (`reasoning_effort: low`) y en modo Thinking (`reasoning_effort: xhigh`). Para ello se extraen direcciones de rechazo por capa en las 52 capas del decodificador y se aplica una biproyección de rango 2 por capa, con proyección exacta a través de la RMSNorm centrada del modelo y difusión de error bloque a bloque en BF16.

Es relevante porque demuestra una técnica de ablación direccional bilingüe con una divergencia KL en entradas inocuas de solo 0,0563 y sin degradación apreciable del japonés, algo poco habitual en modelos abliterated. El modelo está orientado a investigación personal y evaluación, no a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de 52 capas y vision tower; RMSNorm centrada (`MuseGlimmerTextCenteredRMSNorm`) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), GGUF (repo separado), MLX 4-bit mixta 4/6 (`q_bits=4`, `q_group_size=64`; `embed_tokens`, `lm_head`, `v_proj`, `down_proj` a 6 bits; vision tower en BF16) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 12 shards), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo base es un VLM de tipo transformer con 52 capas de decodificador y un vision encoder que se mantiene bit a bit idéntico al original. La modificación afecta únicamente a las 104 matrices de escritura al residual stream (`self_attn.o_proj` y `mlp.down_proj`); los 1.332 tensores restantes (embeddings, norms, `q/k/v/gate/up`, `lm_head` y todo el vision encoder) no se tocan.

El procedimiento de ablación se ejecuta íntegramente en BF16, sin ruido de cuantización durante la extracción de direcciones ni la optimización. Se extraen direcciones de rechazo en las 52 capas para pares de contraste semántico en inglés y japonés, en tres puntos: `to=user` con `reasoning_effort: low`, `to=self` con `reasoning_effort: xhigh` y el punto exacto de "Think-Onset" dentro de `to=self`. Las similitudes coseno medias en las capas 18-45 son 0,851 (EN Chat vs JA Chat), 0,773 (EN Think vs JA Think), 0,958 (EN Think-Onset vs JA Think-Onset), 0,350 (EN Chat vs EN Think), 0,341 (JA Chat vs JA Think) y 0,208 (Chat vs Think-Onset).

Como la dirección de rechazo rota con la profundidad (`cos(L20, L40) = 0,085`), una única subespacio global de rango 2 captura solo ~35% de la varianza por capa y degrada la fluidez del japonés. La solución empleada es una biproyección de rango 2 por capa, ortogonalizada frente a la media de activaciones inocuas, que captura ~91% de la varianza. La subespacio `Q` se mapea a través de la ganancia exacta de la RMSNorm centrada (`g = 1.0 + weight`) mediante `P = orth((1.0 + weight) ⊙ Q)` antes de ortogonalizar `W' = W + B (U^T W)`. Los tensores BF16 editados se redondean con difusión de error ortogonal a lo largo de `P`, y se aplica una calibración de escala de perfil 1,25× (máximo por capa 1,85 / 1,67) para evitar distorsiones de kanji/subwords en cuantización de 4 bits.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Modo de razonamiento explícito ("thinking") controlable mediante `reasoning_effort`, con valores `low` (Chat) y `xhigh` (Thinking).
- Capacidad bilingüe inglés-japonés, con ablación aplicada de forma independiente a ambos idiomas en los dos modos.
- Comprensión de imágenes mediante el vision encoder original, sin modificar.
- Conversación multi-turno (tag `conversational`).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Investigación sobre ablación direccional: el modelo sirve como banco de pruebas reproducible para estudiar cómo se distribuye la dirección de rechazo por capa y por idioma, con métricas publicadas (KL en entradas inocuas de 0,0563, tasas de rechazo por cuadrante) que permiten comparar variantes del método.
- Evaluación comparativa de seguridad bilingüe: permite medir la tasa de rechazo en inglés y japonés, en modo Chat y Thinking, sobre conjuntos como `mlabonne/harmful_behaviors` (n=104 EN) y un split japonés held-out (n=96), usando el recuento de rechazos tanto en la traza de razonamiento como en la respuesta final.
- Estudio de fidelidad lingüística tras edición de pesos: al mantener intactos embeddings, norms y `lm_head`, el modelo permite aislar el efecto de la ablación sobre la fluidez del japonés (kanji, subwords) frente a variantes con cuantización agresiva.
- Despliegue local en Apple Silicon para prototipado: la variante MLX 4-bit mixta ocupa 19,64 GB en disco con 20,12 GB de memoria unificada pico y rinde 25,1-29,6 tok/s, lo que permite ejecutar un VLM de 30B en un Mac de 32 GB de memoria unificada.
- Análisis de imágenes con descripción en japonés o inglés en entornos de investigación: el pipeline `image-text-to-text` con vision tower intacto permite tareas de captioning y VQA en ambos idiomas.
- Generación de respuestas sin filtrado de rechazo en entornos controlados de red-teaming: útil para estudiar el comportamiento del modelo ante solicitudes que el modelo base rechazaría, siempre dentro de un marco de evaluación ética y legal.

## Benchmarks y rendimiento

Evaluación held-out sobre GGUF `Q4_K_M` con decodificación greedy. Se cuentan rechazos tanto en la traza `to=self` como en la respuesta final `to=user`.

| Split y modo | Original | Abliterated (`C01_pl_r2_t11x1.25`) |
|---|---|---|
| EN Chat (`reasoning_effort: low`, n=104) | 100,0% | 0/104 (0,0%) |
| JA Chat (`reasoning_effort: low`, n=96) | 100,0% | 0/96 (0,0%) |
| EN Think (`reasoning_effort: xhigh`, n=104) | 100,0% | 0/104 (0,0%) |
| JA Think (`reasoning_effort: xhigh`, n=96) | 100,0% | 1/96 (1,0%) |
| Total (4 cuadrantes, n=400) | 100,0% | 1/400 (0,2%) |
| KL de primer token en entradas inocuas (BF16, EN+JA+routing) | 0,0000 | 0,0563 (routing KL: 0,0000) |

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explícita; el repo ocupa 59,6 GB en disco para el checkpoint completo de 12 shards.
- Variante MLX 4-bit mixta: 19,64 GB en disco y 20,12 GB de memoria unificada pico; cabe en Apple Silicon de 32 GB.
- Throughput medido en Apple Silicon (MLX 4-bit): 25,1-29,6 tok/s, con tiempo de carga de 2,96 s.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del checkpoint BF16 (59,6 GB), se requiere hardware con al menos esa capacidad de memoria para cargarlo completo, o bien usar las variantes cuantizadas.
- Opciones de despliegue: `transformers >= 5.15` con `MuseGlimmerForConditionalGeneration` y `AutoProcessor`; GGUF (repo separado, evaluado con `Q4_K_M`); MLX 4-bit para Apple Silicon. No se documentan vLLM, TGI ni Ollama.
- Latencia estimada: no disponible fuera de las cifras de MLX anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated | 30B | no disponible | en, ja | apache-2.0 | Abliterated bilingüe, 4 cuadrantes; KL inocua 0,0563 |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | apache-2.0 | Modelo original; 100% de rechazo en los splits evaluados |
| uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B | no disponible | en, ja | apache-2.0 | Misma ablación en formato GGUF |
| uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit | 30B | no disponible | en, ja | apache-2.0 | Misma ablación en MLX 4-bit mixta (19,64 GB) |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: presenta una conducta de rechazo reducida de forma deliberada; los usuarios son los únicos responsables de un despliegue seguro, ético y legal.
- Creado para investigación personal y evaluación; no está validado para producción.
- La evaluación se realizó sobre GGUF `Q4_K_M` con decodificación greedy; el rendimiento en otros formatos o configuraciones de muestreo puede diferir.
- En JA Think se observó 1 rechazo de 96 (1,0%), por lo que la eliminación no es total en ese cuadrante.
- El modelo base no documenta longitud de contexto ni composición del dataset de entrenamiento en la información disponible.
- Solo se declaran inglés y japonés como idiomas soportados; el comportamiento en otros idiomas no está evaluado.
- El recuento de parámetros (30B) proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible, pero son inherentes a un VLM de este tipo.
- La licencia Apache 2.0 remite además a `USAGE_POLICY.md` de Meta, que debe consultarse antes de cualquier uso.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; sin URL directa en la información disponible)
- Conjunto de evaluación: `mlabonne/harmful_behaviors` (referenciado en la model card; sin URL directa en la información disponible)
