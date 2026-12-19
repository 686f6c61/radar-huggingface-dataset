# Phon-t/bloom-52m-bd3-dloop

## Resumen

Bloom-52M (BD3-LM + dLoop) es un prototipo de investigacion de un modelo de lenguaje conversacional de 52,41 millones de parametros entrenado al 100 % desde cero por el autor Phon-t sobre GPUs de consumo (2× Tesla T4 en Kaggle). Combina una formulacion de difusion por bloques (Block Diffusion, BD3-LM, con block_size = 8) con un nucleo transformer recurrente Prelude-Loop-Coda (dLoop) que alcanza 28 capas efectivas usando solo 10 conjuntos de bloques unicos mediante weight tying recurrente.

El modelo se publica como prototipo abierto de investigacion (v0.1) para documentar la arquitectura y los modos de fallo reales de los modelos de difusion discreta de tamano minimo bajo presupuestos de GPU ajustados. No es un chatbot de produccion: carece de alineacion de seguridad, grounding factico, capacidad de codigo y memoria multiturno fiable. Su relevancia radica en ser un caso reproducible de entrenamiento from-scratch con tecnicas de difusion por bloques y recurrencia, con scripts y checkpoints publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente Prelude-Loop-Coda (dLoop) con difusion por bloques (BD3-LM, block_size = 8) |
| Parametros totales | 52,41 M (56.604.416 segun metadatos del Hub; embeddings de entrada/salida atados) |
| Parametros activos | No es MoE; 28 capas efectivas con 10 bloques unicos (2 Prelude + 6 Core compartidos × 4 loops + 2 Coda) |
| Longitud de contexto | No disponible de forma explicita; entrenamiento con seq_len = 512 (sesion 1) y seq_len = 256 (sesion 2) |
| Tipos de cuantizacion | No disponible (pesos en FP16 durante entrenamiento; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y safetensors; tokenizer.json (ByteLevel BPE de 8.192 tokens) |

## Arquitectura y entrenamiento

El modelo usa difusion por bloques BD3-LM con block_size = 8: generacion autoregresiva entre bloques con KV cache y difusion enmascarada bidireccional dentro de cada bloque. El nucleo dLoop aplica 2 bloques Prelude, 6 bloques Core compartidos repetidos 4 veces (24 capas efectivas) y 2 bloques Coda, sumando 28 capas efectivas. Dimension oculta de 512, 8 cabezas (head_dim = 64), RoPE, QK-Norm, RMSNorm, SwiGLU con mlp_hidden = 1408 y condicionamiento AdaLN-Zero con noise_emb y loop_emb. El tokenizador es un ByteLevel BPE propio de 8.192 tokens con tokens especiales pad, bos, eos, mask, user y bot.

El entrenamiento se realizo integramente en 2× Tesla T4 (FP16 DDP) en Kaggle. La Stage 1 (checkpoint recomendado ckpt_8000.pt) cubre 8.000 pasos (~16 h), con unos 98.000 dialogos no de codigo procedentes de EmpatheticDialogues, Persona-Chat, SmolTalk y UltraChat; sesion 1 con seq_len = 512 (3.000 pasos) y sesion 2 con seq_len = 256, batch = 128 y lr = 4e-4 con decaimiento coseno hasta 8.000 pasos (~4,39 s/paso), obteniendo train_loss = 3,0043 y val_loss = 3,1518. La Stage 1.5 opcional (stage15_ckpt_3600.pt) uso 3.600 pasos (~4,24 h) sobre 150 M de tokens empaquetados sin padding: 90 M de FineWeb-Edu (sample-10BT), 0,41 M de SmolTalk y 59,6 M de UltraChat, con val_loss de 4,30 a 4,04. La Stage 2 de SFT de persona no se recomienda: los barridos con chats sinteticos de Qwen3.5-9B colapsaron y el SFT limpio no instalo generalizacion de identidad ni memoria multiturno.

Hallazgo tecnico destacado: existia un desajuste entre la mascara de atencion de entrenamiento (block-causal, blk_q >= blk_k) y la de inferencia previa (causal estricta con torch.tril). Alinear el prefill a block-causal y pasar a decodificacion de 1 token por paso (steps_per_block = 8, remask_prob = 0.0, temperature = 0.5, top_p = 0.8, repetition_penalty = 1.15) se eliminaron empalmes de subpalabras BPE y duplicados de palabras adyacentes. El autor documenta que el looped block diffusion es entre 8 y 12 veces mas caro por token aprendido que un transformer autoregresivo empaquetado en T4, debido a la concatenacion de secuencias 2L ([x0, xt]), la varianza de la perdida sobre subconjuntos enmascarados y los 4 loops recurrentes del nucleo.

## Capacidades

- Generacion de texto en ingles con plantillas de dialogo conversacional.
- Difusion por bloques con desenmascaramiento consciente de confianza (steps_per_block = 8).
- Conversacion de un solo turno con arranque y parada EOS razonables cuando se usa el decodificador parcheado.
- Ingles superficial limpio y gramatica basica tras la Stage 1.5.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (solo ingles).
- No dispone de modo thinking, vision ni audio.
- No dispone de capacidad de codigo ni de matematicas fiables.

## Casos de uso

- Investigacion academica sobre difusion discreta de lenguaje: sirve como referencia reproducible de BD3-LM con block_size = 8 y nucleo recurrente dLoop, con scripts de entrenamiento y checkpoints publicos para estudiar eficiencia de muestreo y modos de fallo.
- Experimentos de eficiencia de muestreo en GPU de consumo: el modelo cabe en 2× Tesla T4 y permite medir el coste por token de la difusion por bloques frente a transformers autoregresivos empaquetados (8-12× segun el autor).
- Estudio de desajustes de mascara de atencion en difusion por bloques: documenta un caso real de train/eval mismatch (block-causal frente a causal estricta) y su correccion mediante prefill block-causal y decodificacion de 1 token por paso.
- Generacion de respuestas conversacionales de un turno en entornos de laboratorio: con ckpt_8000.pt y los parametros recomendados (temperature = 0.5, top_p = 0.8, repetition_penalty = 1.15) produce respuestas de plantilla en ingles para prompts cortos como "hey whats up".
- Base para ablaciones de SFT en modelos diminutos: el historial de Stage 2 documenta barridos fallidos (colapso con chats sinteticos de Qwen3.5-9B y falta de generalizacion de identidad con SFT limpio), util como linea base negativa en estudios de alineacion a baja escala.
- Prototipado de decodificadores para difusion discreta: la implementacion de KV-cached block-causal prefill y desenmascaramiento consciente de confianza puede reutilizarse para evaluar samplers alternativos en modelos de difusion de lenguaje de menos de 100 M de parametros.
- Docencia sobre arquitecturas recurrentes con weight tying: el esquema Prelude-Loop-Coda (10 bloques unicos para 28 capas efectivas) sirve para ilustrar tecnicas de comparticion de pesos y su impacto en el coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de perdida de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| train_loss (Stage 1, ckpt_8000.pt) | 3,0043 |
| val_loss (Stage 1, ckpt_8000.pt) | 3,1518 |
| val_loss (Stage 1.5, stage15_ckpt_3600.pt) | 4,04 (desde 4,30) |
| Tokens vistos totales (estimado) | ~180 M – 300 M |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 52,41 M de parametros en FP16 los pesos ocupan aproximadamente 0,1 GB, por lo que cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090) e incluso en CPU.
- Entrenamiento documentado: 2× Tesla T4 en FP16 DDP (Kaggle, ~30 h de cuota semanal) y un barrido corto de SFT en Colab Pro.
- GPU recomendadas: Tesla T4 para reproducir el entrenamiento; cualquier GPU consumer para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual.
- Opciones de despliegue: scripts propios de PyTorch (bloom_52m.py con subcomandos chat y --prompt); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor reporta ~4,39 s/paso durante el entrenamiento en 2× T4 con batch = 128 y seq_len = 256, pero no cifras de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, los modelos conversacionales diminutos de menos de 100 M de parametros (por ejemplo, variantes de SmolLM o TinyLlama en rangos superiores) no se comparan en la model card, y el autor no aporta datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un chatbot de produccion: sin alineacion de seguridad, sin grounding factico, sin capacidad de codigo y sin memoria multiturno fiable.
- Techo de comprension por subentrenamiento: con ~180 M – 300 M de tokens vistos aprende ingles superficial y plantillas de dialogo, pero falla en recuerdo dentro de la conversacion (por ejemplo, recordar un detalle mencionado dos turnos antes) e invierte ocasionalmente el sentimiento.
- Amplificacion bidireccional de puntuacion: la autoatencion bidireccional dentro de bloques de 8 tokens puede amplificar los logits de "!" en bucles de exclamaciones descontrolados ("good!!!!!!!!!!!!") cuando el SFT incluye chats con rafagas de "!!".
- Desajuste train/eval de mascara de atencion: si se usa un decodificador causal estricto en lugar del block-causal parcheado aparecen empalmes de subpalabras BPE y duplicados de palabras adyacentes.
- Eficiencia de muestreo pobre: el looped block diffusion es entre 8 y 12 veces mas caro por token aprendido que un transformer autoregresivo empaquetado en T4.
- Solo ingles; no hay soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta alineado ni es apto para aplicaciones de produccion.
- Los checkpoints de SFT de persona (Stage 2) no se recomiendan: los barridos con chats sinteticos colapsaron y el SFT limpio no instalo generalizacion de identidad ni memoria multiturno.
- El checkpoint recomendado es ckpt_8000.pt junto con tokenizer.json; usar otros checkpoints puede degradar la coherencia.

## Enlaces

- Hugging Face: https://huggingface.co/Phon-t/bloom-52m-bd3-dloop
- Repositorio de codigo y scripts de entrenamiento: https://github.com/phon-t/bloom-52m
- Paper BD3-LMs (Block Diffusion, ICLR 2025): https://arxiv.org/abs/2503.09573
- Referencias adicionales citadas en la model card: arXiv:2611.26275, arXiv:2503.00307, arXiv:2402.14905 (enlaces completos no disponibles en la informacion proporcionada)
- Datasets citados: Estwld/empathetic_dialogues_llm, AlekseyKorshuk/persona-chat, HuggingFaceTB/smoltalk, HuggingFaceH4/ultrachat_200k, HuggingFaceFW/fineweb-edu (en el Hub de Hugging Face; URLs completas no disponibles en la informacion proporcionada)
