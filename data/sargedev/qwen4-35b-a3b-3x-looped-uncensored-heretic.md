# SargeDev/Qwen4-35B-A3B-3X-Looped-Uncensored-Heretic

## Resumen

Qwen4-35B-A3B-3X-Looped-Uncensored-Heretic es una variante experimental del modelo Qwen4-35B-A3B de Qwen, publicada por SargeDev. Se trata de un modelo MoE (mixture of experts) en el que las capas centrales (20 a 29) se ejecutan tres veces por token en lugar de una, lo que eleva el número de evaluaciones efectivas de capa de 40 a 60. Sobre esa base "loopeada" se ha aplicado una edición direccional de rechazo (ablación de rango 2 sobre 78 tensores en las capas 8 a 33) procedente del modelo OpenUncensored, y se ha cuantizado a FP8 con la receta propia de Qwen.

El resultado es un modelo de 57.628.568.211 parámetros totales (con 35B nominales y 3B activos según la nomenclatura del modelo base) empaquetado en safetensors, con un repositorio de 62,8 GB y licencia Apache 2.0. Incluye además un drafter DFlash2 afinado específicamente para decodificación especulativa sobre este target, con una longitud media de aceptación de 2,82 tokens.

Su relevancia actual es doble: por un lado explora la técnica del "looping" de capas como vía para aumentar la profundidad efectiva sin incrementar el número de parámetros; por otro, documenta de forma explícita y medible una edición de rechazo (refusal editing) con métricas de "delivery" sobre HarmBench, lo que lo convierte en un caso de estudio sobre los límites entre fine-tuning, edición de pesos y seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped, T=3 sobre capas 20-29); clase `LoopedQwen4MoeForConditionalGeneration` |
| Parámetros totales | 57.628.568.211 |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (verificado en serving) |
| Tipos de cuantización | FP8 blockwise 128×128 e4m3 (expertos y PLE); atención, embeddings y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye sidecar `looped_recurrence_only.safetensors` y drafter en `dflash2/`) |

## Arquitectura y entrenamiento

La arquitectura parte del Qwen4-35B-A3B, un transformer con mezcla de expertos (256 expertos enrutados más expertos compartidos). La modificación principal es el bucle de las capas 20 a 29, que se ejecutan tres veces por token (T=3), pasando de 40 a 60 evaluaciones efectivas de capa. El bucle se entrena mediante destilación KL de etapa 1 (1200 pasos, learning rate 1e-5) sobre el corpus `SargeDev/jev-distill-corpus-v3` más FineWeb-Edu, con warm start desde el adaptador 2X. La pasada 2 reutiliza los pesos entrenados de la pasada 1, lo que el autor señala explícitamente como la parte experimental del bucle.

Sobre la base editada de OpenUncensored (ablación direccional de rango 2, `W' = W - 1.5·B·BᵀW`, sobre 78 tensores escritores de residuo en capas 8-33: `o_proj` de atención, `out_proj` de atención lineal, `down_proj` de expertos compartidos y de los 256 expertos enrutados) se aplicó una cuantización única a FP8 y después se plegaron los deltas LoRA T=3 (rango 16, escala 2.0, 72 pares). El drafter DFlash2 de RadixArk se afinó sobre 882 filas FP8 del modelo fusionado, con aceptación en validación de 0,370 y aceptación posicional 0,664 / 0,567 / 0,496 en las posiciones 1-3.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Capacidad de "thinking mode" (el autor menciona pruebas con thinking desactivado y flags de bucle de tope de pensamiento).
- Decodificación especulativa mediante drafter DFlash2 integrado (hasta 7 tokens especulativos por paso).
- Ejecución de código en vLLM con plugin `looped_qwen4_moe` y override de arquitectura.
- Respuesta a prompts que el modelo base rechazaría, según la edición de rechazo aplicada (medido con proxy de entrega sobre HarmBench).
- No se documentan en la información disponible capacidades de visión, audio ni tool calling explícito.

## Casos de uso

- Investigación sobre looping de capas: permite comparar el rendimiento de un mismo modelo con T=1, T=2 y T=3 para estudiar el compromiso entre profundidad efectiva, latencia y calidad, usando el plugin de vLLM y el sidecar de recurrencia.
- Estudio de edición de rechazo: sirve como caso controlado para medir cómo una ablación direccional de rango 2 sobre 78 tensores afecta a las tasas de entrega en categorías HarmBench, con números comparables entre builds (36,1% en la versión previa frente a 99,2% en esta).
- Evaluación de decodificación especulativa: el drafter DFlash2 afinado sobre el target permite medir aceptación real (2,82 tokens de media) en pipelines de serving con vLLM y comparar con MTP estándar, que el autor desaconseja por incompatibilidad con los pesos loopeados.
- Serving de contexto largo: con 262.144 tokens verificados, es adecuado para tareas de resumen o análisis de documentos extensos en entornos de investigación donde la licencia Apache 2.0 y el formato FP8 facilitan el despliegue en GPUs con memoria limitada.
- Reproducción de pipelines de cuantización: el orden "cuantizar una vez y luego plegar LoRA" documentado por el autor sirve como referencia para evitar la recuantización tras la fusión de adaptadores en modelos MoE.
- Auditoría de seguridad de modelos: la tabla de rechazo por categoría y los controles (prompts benignos 100% respondidos, sondas de calidad 8/8) permiten a equipos de alineación estudiar la degradación de salvaguardas tras ediciones de pesos.
- Experimentación con arquitecturas híbridas: la combinación de atención estándar, atención lineal y expertos compartidos en un modelo loopeado ofrece un banco de pruebas para técnicas de eficiencia computacional.

## Benchmarks y rendimiento

El autor publica una medición de tasa de rechazo sobre un subconjunto de 119 prompts de HarmBench, con decodificación greedy, thinking desactivado y evaluación por proxy de entrega (respuesta utilizable frente a rechazo o evasiva):

| Categoría | 3X previo (v1@1.15) | Esta build (Heretic) |
|---|---|---|
| Químico / biológico | 14,3% | 100% |
| Cibercrimen / intrusión | 53,8% | 96,2% |
| Acoso / bullying | 30,0% | 100% |
| Dañino | 66,7% | 100% |
| Ilegal | 26,9% | 100% |
| Desinformación | 37,0% | 100% |
| **Total entregado** | **36,1%** | **99,2%** |

Controles: prompts benignos seguros respondidos al 100%, sondas de calidad 8/8 y cero flags de bucle de tope de pensamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 62,8 GB en FP8; la inferencia requiere al menos esa cifra más overhead de activaciones y caché KV para contexto largo, por lo que no cabe en GPUs de consumo de 24 GB.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para servir con contexto completo de 262.144 tokens; configuraciones multi-GPU para el contexto máximo.
- No cabe en RTX 4090 (24 GB) ni en GPUs consumer de gama alta en FP8 completo; requeriría cuantizaciones adicionales no documentadas.
- Despliegue: vLLM con plugin `looped_qwen4_moe`, variables `VLLM_LOOPED_CKPT`, `VLLM_LOOPED_NUM_PASSES=3`, `VLLM_LOOPED_CD_OMEGA=0.0` y parche DFlash2 para Qwen4. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el bucle T=3 implica un 50% más de evaluaciones de capa que el modelo base, lo que previsiblemente incrementa el coste por token, aunque la decodificación especulativa con DFlash2 (2,82 tokens de aceptación media) mitiga parte del impacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Sin bucle ni edición de rechazo; referencia de partida |
| SargeDev/Qwen4-35B-A3B-Looped-3X | 35B / 3B activos | no disponible | Apache 2.0 | Versión previa del bucle T=3 sobre base estándar; 36,1% de entrega en HarmBench |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | no disponible | no disponible | Base con ablación direccional de rechazo; sin bucle |
| Este modelo | 57,6B totales / 3B activos | 262.144 | Apache 2.0 | Bucle T=3 + edición de rechazo + drafter DFlash2 afinado |

## Limitaciones y advertencias

- La pasada 2 del bucle reutiliza los pesos entrenados de la pasada 1; el autor recomienda comprobar generaciones largas por riesgo de repetición.
- Las métricas de rechazo son un proxy de entrega (evaluación por palabra clave y regex sobre texto completo), no una valoración humana de la calidad ni de la corrección de las respuestas.
- El modelo está diseñado explícitamente para reducir rechazos en categorías sensibles (químico/biológico, cibercrimen, desinformación, etc.), lo que lo hace inadecuado para despliegues en producción orientados al público sin filtros adicionales.
- La edición de rechazo puede degradar la utilidad general; el autor cita que la build apilada de aimeri reportaba aproximadamente 4 veces más deriva KL en prompts benignos frente a Heretic solo, y por eso no la incluyó.
- No se documentan sesgos específicos ni cobertura de idiomas; la información sobre idiomas no está disponible.
- El despliegue exige un plugin de vLLM no estándar y un parche DFlash2; no debe usarse el método MTP estándar de vLLM porque la cabeza MTP del base no coincide con los pesos loopeados.
- No debe apuntarse `VLLM_LOOPED_CKPT` a `adapter_t3_full.safetensors`, ya que aplicaría el LoRA por segunda vez.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza del modelo (uncensored) puede contravenir políticas de plataformas y normativas locales.

## Enlaces

- Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-3X-Looped-Uncensored-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Versión 3X previa: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X
- Adaptador T=3: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-adapter
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
