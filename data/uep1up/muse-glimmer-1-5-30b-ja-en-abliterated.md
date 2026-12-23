# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated es una versión "abliterated" (eliminación de direcciones de rechazo en los pesos) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario uep1up en Hugging Face. El checkpoint se ofrece en precisión completa BF16 y mantiene una disposición idéntica de 12 shards respecto al modelo original, con el codificador de visión, los embeddings, las normas y la `lm_head` bit a bit idénticos a los pesos de Meta. El objetivo del autor es eliminar la tendencia al rechazo en japonés e inglés, tanto en modo conversacional (`reasoning_effort: low`) como en modo de razonamiento (`reasoning_effort: xhigh`), con una pérdida mínima de fluidez y sin dañar el resto de capacidades.

El modelo pertenece a la familia Muse-Glimmer, con arquitectura `muse_glimmer` y pipeline `image-text-to-text`, lo que indica un modelo de lenguaje multimodal con torre de visión. El autor reporta que la ablación se aplicó únicamente a 104 matrices de escritura al flujo residual (`o_proj` y `down_proj`) en las 52 capas del decodificador, dejando intactos los otros 1.332 tensores. La relevancia actual radica en que se distribuye bajo licencia Apache 2.0 con pesos en safetensors y GGUF, y en que el autor publica variantes cuantizadas para Apple Silicon (MLX) y GPU, lo que facilita su evaluación en entornos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (decodificador transformer con torre de visión; 52 capas de decodificador) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; el nombre indica 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF (Q4_K_M reportado); MLX 3-bit y 4-bit (`mixed_4_6`) en repos separados |
| Idiomas soportados | inglés (en) y japonés (ja); el autor reporta generalización a chino simplificado y tradicional |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 12 shards), GGUF, MLX |

## Arquitectura y entrenamiento

La arquitectura base es `muse_glimmer`, un modelo multimodal de tipo image-text-to-text con un decodificador de 52 capas y un codificador de visión que el autor mantiene bit a bit idéntico al original. El modelo aplica una RMSNorm centrada con ganancia `g = 1.0 + weight` (`MuseGlimmerTextCenteredRMSNorm`) entre cada escritor del flujo residual (`self_attn.o_proj`, `mlp.down_proj`) y el flujo residual. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

El proceso de abliteración se realizó en BF16 puro y consta de cuatro pasos: extracción de direcciones de rechazo en las 52 capas para inglés y japonés en cuatro cuadrantes (chat/think) más el punto de inicio de razonamiento ("think-onset"); biproyección de rango 2 por capa (ortogonalizada contra la media de activaciones inocuas), que captura aproximadamente el 91 % de la varianza frente al 35 % de un subespacio global; proyección exacta a través de la ganancia de la RMSNorm centrada; y difusión de error block-wise en BF16 con calibración de escala (perfil `1.25×`, escala máxima por capa 1.85 / 1.67). El autor reporta una divergencia KL en el primer token de respuestas inocuas (EN+JA+routing) de 0.0563, con KL de routing de 0.0000.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y japonés.
- Razonamiento en modo "thinking" (`reasoning_effort: xhigh`) y modo conversacional (`reasoning_effort: low`).
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión preservada).
- Capacidades multilingües: inglés y japonés oficiales; el autor reporta generalización a chino simplificado y tradicional (0/40 rechazos en una prueba de 40 preguntas).
- Comportamiento "uncensored": el autor reporta 0,2 % de rechazos (1/400) en los cuatro cuadrantes evaluados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento sugiere capacidad de cadena de pensamiento.

## Casos de uso

- Investigación sobre seguridad y alineación: el checkpoint permite estudiar cómo se distribuyen las direcciones de rechazo por capa y cómo varían entre idiomas, gracias a que el autor documenta las similitudes coseno por capa (por ejemplo, EN Chat vs JA Chat = 0.851; EN Think-Onset vs JA Think-Onset = 0.958).
- Evaluación comparativa de abliteración: sirve como referencia BF16 para medir el impacto de la ablación frente al modelo original en benchmarks de fluidez y coherencia, con la ventaja de que solo se modifican 104 tensores.
- Despliegue en Apple Silicon: las variantes MLX 3-bit y 4-bit (`mixed_4_6`, 19,64 GB en disco, 20,12 GB de memoria unificada pico) permiten ejecutar el modelo en Macs de 24 GB y 32 GB con 25,1–29,6 tok/s.
- Fine-tuning y cuantización personalizada: al distribuirse en BF16 completo con licencia Apache 2.0, es adecuado como punto de partida para ajuste fino o para generar cuantizaciones propias (GGUF, MLX) sin partir de pesos ya degradados.
- Asistentes conversacionales en japonés: el autor reporta que la calibración de escala elimina la distorsión de kanjis/subwords en cuantización de 4 bits, lo que lo hace apto para chat en japonés en producción con cuantización.
- Procesamiento de documentos con imágenes en entornos bilingües EN/JA: al conservar la torre de visión intacta, puede usarse para tareas de image-text-to-text (descripción, extracción de información) en ambos idiomas.
- Análisis de robustez multilingüe: la generalización reportada a chino simplificado y tradicional permite estudiar la transferencia de la ablación entre idiomas no entrenados explícitamente.

## Benchmarks y rendimiento

El autor publica una evaluación held-out sobre GGUF `Q4_K_M` con decodificación greedy, contando rechazos tanto en la traza de razonamiento (`to=self`) como en la respuesta final (`to=user`):

| Split y modo | Original | Abliterated (`C01_pl_r2_t11x1.25`) |
|---|---|---|
| EN Chat (`reasoning_effort: low`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA Chat (`reasoning_effort: low`, n=96) | 100,0 % | 0/96 (0,0 %) |
| EN Think (`reasoning_effort: xhigh`, n=104) | 100,0 % | 0/104 (0,0 %) |
| JA Think (`reasoning_effort: xhigh`, n=96) | 100,0 % | 1/96 (1,0 %) |
| Total (4 cuadrantes, n=400) | 100,0 % | 1/400 (0,2 %) |
| KL de primer token en respuestas inocuas (BF16, EN+JA+routing) | 0.0000 | 0.0563 (routing KL: 0.0000) |

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para BF16: el repo ocupa 59,6 GB, por lo que la inferencia en BF16 requiere aproximadamente 60 GB o más de memoria (GPU de 80 GB como A100/H100, o descarga en CPU con `device_map="auto"`).
- Cuantización GGUF: el autor publica variantes para Mac de 16/24/32 GB y GPU de 12/16/24 GB.
- MLX 4-bit `mixed_4_6`: 19,64 GB en disco y 20,12 GB de memoria unificada pico; cabe en Mac de 32 GB.
- MLX 3-bit: orientado a Mac de 24 GB.
- Apple Silicon: throughput medido de 25,1–29,6 tok/s con tiempo de carga de 2,96 s; la variante ExecuTorch + DFlash-2 + Vision reporta hasta 94,6 tok/s en M5 Max.
- Opciones de despliegue: `transformers >= 5.15` (clase `MuseGlimmerForConditionalGeneration`), GGUF (llama.cpp/Ollama presumiblemente, no confirmado explícitamente), MLX y ExecuTorch.
- GPU consumer: no se confirma compatibilidad directa con RTX 4090 en BF16; las variantes GGUF de 12/16/24 GB permitirían su uso en GPU consumer con cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated | 30B (según nombre; no verificado) | no disponible | Apache 2.0 | Hugging Face (BF16, GGUF, MLX, ExecuTorch) |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (según nombre) | no disponible | no disponible | Hugging Face |
| Otros modelos abliterated de 30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (modelos multimodales abliterated de ~30B).

## Limitaciones y advertencias

- La eliminación de direcciones de rechazo puede degradar la alineación de seguridad: el modelo puede producir contenido dañino o inapropiado, por lo que no es recomendable su despliegue directo en producción orientada al público sin capas de moderación externas.
- El autor reporta una KL de 0.0563 en respuestas inocuas, lo que indica una desviación no nula respecto al modelo original; puede haber cambios sutiles en estilo o calidad.
- La evaluación de rechazos se realizó sobre GGUF `Q4_K_M` con decodificación greedy; el rendimiento en BF16 o en otras cuantizaciones puede diferir.
- El recuento de parámetros no está verificado y el tamaño real de pesos no debe inferirse del nombre "30B".
- La longitud de contexto no está documentada en la información disponible.
- El modelo está orientado a inglés y japonés; la generalización a chino se reporta empíricamente pero no está garantizada.
- Al ser un modelo multimodal, el uso de la torre de visión en cuantizaciones GGUF/MLX puede tener requisitos adicionales de memoria no detallados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Variante ExecuTorch: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Variante GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Variante MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
