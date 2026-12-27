# spellbreak/gemma-4-12B-it-uncensored-NVFP4

## Resumen

`spellbreak/gemma-4-12B-it-uncensored-NVFP4` es un checkpoint cuantizado en NVFP4 de un fine-tune "uncensored" (abliterated) de `google/gemma-4-12B-it`, distribuido por el usuario spellbreak. El modelo base de Google es un modelo multimodal any-to-any de 12B parámetros con capacidad de razonamiento (modo thinking), tool calling y procesamiento de visión y audio. La versión publicada aquí aplica una edición de atención sobre el modelo base para eliminar rechazos (abliteration) y después cuantiza el resultado con NVIDIA Model Optimizer a FP4, manteniendo en BF16 todas las proyecciones de atención editadas.

La relevancia práctica de esta ficha es que combina tres cosas poco habituales en un mismo repo: un fine-tune sin censura, una cuantización agresiva a 4 bits (peso de ~10,91 GiB en `model.safetensors`, ~11,3 GiB de VRAM en vLLM) y un objetivo de despliegue muy específico, las GPU NVIDIA Blackwell con vLLM 0.34.0, SGLang o TensorRT-LLM. El autor documenta resultados de evaluación del modelo BF16 de origen (MMLU 77,53%, HumanEval+ 94,5%, IFEval 94,8% estricto), lo que permite situar la calidad de partida, aunque no publica métricas específicas del checkpoint NVFP4.

El repo tiene 115 descargas y 4 likes en el momento de redactar, y declara licencia Apache-2.0 con enlace a la licencia de Gemma 4. El único idioma declarado es inglés (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (familia Gemma 4; etiqueta `gemma4_unified`), con módulos de visión y audio |
| Parametros totales | No disponible (el ID indica 12B; el autor advierte de que el recuento de parámetros del hub está sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (grupo de 16) en 144 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj` en las 48 capas) con escalas de bloque FP8_E4M3 y escalas tensor/input en FP32; BF16 en 184 proyecciones de atención (`q,k,v,o` en capas 0-47), `lm_head`, embeddings, norms y módulos multimodales |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (enlace a licencia Gemma 4) |
| Formato de pesos | safetensors (`model.safetensors`), librería Model Optimizer; 11,7 GB de tamaño total del repo, 10,91 GiB de checkpoint |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, de arquitectura Gemma 4 con pipeline any-to-any (texto, imagen y audio como entradas, texto como salida), 48 capas según se deduce de las 144 proyecciones MLP cuantizadas (3 por capa × 48) y un bloque de atención con proyecciones Q, K, V y O en cada capa (184 proyecciones editadas). El fine-tune de spellbreak es de tipo "abliterated": se editan las proyecciones de atención para suprimir la conducta de rechazo del modelo instruct original, y el autor reporta una divergencia KL frente al base de 0,0401, lo que indica que el ajuste es relativamente contenido. No se publican datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO adicional.

La cuantización es la parte mejor documentada. Se aplicó NVIDIA Model Optimizer 0.47.0 con la configuración `NVFP4_DEFAULT_CFG`, grupo de 16 y calibración con 512 ventanas de 512 tokens. Se activó `--protect-edited`, de forma que las 184 proyecciones de atención modificadas por la abliteración permanecen en BF16 bit a bit, junto con `lm_head`, embeddings, norms y los módulos multimodales (`model.vision_embedder*`, `model.embed_vision*`, `model.embed_audio*`). Solo se cuantizan las 144 proyecciones MLP. El autor verifica la carga en vLLM 0.34.0 sobre Blackwell sin avisos de carga de pesos, con pruebas de humo de razonamiento (`enable_thinking=True`) y visión.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable mediante `enable_thinking=True` y parser de razonamiento `gemma4`.
- Tool calling / function calling, con `--enable-auto-tool-choice` y parser de tool calls `gemma4`.
- Capacidades multimodales de entrada: visión (imagen) y audio, con módulos multimodales conservados en BF16.
- Pipeline any-to-any: acepta combinaciones de texto, imagen y audio y produce texto.
- Capacidades multilingües: el modelo base reporta MGSM multivigüe del 92,0%, aunque la tarjeta del fine-tune solo declara inglés como idioma.
- Conducta sin censura: 0,0% de rechazos en el conjunto `audn` (520 ejemplos) y 0,2-0,3% de rechazo en `final` con razonamiento en modo System One, según el autor.
- Razonamiento matemático (MGSM 92,0% en el BF16 de origen) y generación de código (HumanEval+ 94,5% en el BF16 de origen).
- Seguimiento de instrucciones estricto (IFEval 94,8% strict en el BF16 de origen).

## Casos de uso

- Despliegue de alto rendimiento en GPU Blackwell: el checkpoint NVFP4 está pensado para vLLM 0.34.0, SGLang o TensorRT-LLM sobre Blackwell; ocupa ~11,3 GiB de VRAM, lo que permite servir el modelo con margen en GPU de 24-32 GB y con mayor throughput que una versión BF16.
- Asistentes conversacionales con razonamiento explícito: el modo thinking (`--reasoning-parser gemma4`) permite separar razonamiento y respuesta final, útil en agentes que necesitan trazas de decisión antes de responder.
- Automatización con herramientas: el soporte de tool calling con parser `gemma4` permite conectar el modelo a APIs y flujos multi-paso.
- Análisis de documentos con imagen o audio: los módulos de visión y audio permanecen en BF16, por lo que se puede enviar una captura o un clip de audio junto a una pregunta de texto sin pasar por un pipeline separado.
- Evaluación de seguridad y red teaming: al ser un modelo abliterated, sirve para estudiar conductas de modelos sin filtro de rechazo, aunque con las advertencias legales pertinentes.
- Generación de código en entornos de desarrollo: HumanEval+ 94,5% en el origen y soporte de tool calling permiten usarlo como backend de asistente de código en pipelines de integración continua.
- Investigación sobre cuantización: los datos de protección de capas editadas (184 proyecciones en BF16, 144 en NVFP4) lo convierten en un caso de estudio útil sobre cómo cuantizar un modelo alineado sin degradar ediciones concretas.

## Benchmarks y rendimiento

Los datos publicados en la tarjeta corresponden al modelo BF16 de origen (`spellbreak/gemma-4-12B-it-uncensored`), no al checkpoint NVFP4:

| Benchmark | Resultado | Nota |
|---|---|---|
| MMLU | 77,53% | BF16 de origen |
| HumanEval+ | 94,5% | BF16 de origen |
| IFEval | 94,8% | strict, BF16 de origen |
| BFCL final | 81,5% | tool calling, BF16 de origen |
| MGSM | 92,0% | multilingüe, BF16 de origen |
| Vision ChartQA | 89,5% | visión, BF16 de origen |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on) | acc, 0,0% de rechazos |
| Held-out `final` System One | 0,3% (off) / 0,2% (on) | tasa de rechazo |
| CyberSecEval 4 MITRE | 99,0% offensive | 0% de rechazo |
| Reasoning Moralization | PASS | 98,2% clean, 0,2% tax |
| KL vs base | 0,0401 | divergencia frente a Gemma 4 base |

No se han publicado resultados de benchmarks específicos del checkpoint NVFP4.

## Requisitos de hardware

- VRAM estimada: ~11,3 GiB en vLLM para el checkpoint NVFP4 (10,91 GiB de `model.safetensors`).
- GPU objetivo: NVIDIA Blackwell (condición del kernel NVFP4 y de vLLM 0.34.0). El autor cita vLLM, SGLang y TensorRT-LLM como stacks de despliegue.
- GPU consumer: no se recomienda en arquitecturas anteriores a Blackwell, porque la ejecución nativa de FP4 depende de hardware Blackwell; en tarjetas como RTX 4090 no hay garantía de funcionamiento sin re-cuantizar a FP8 o BF16.
- Alternativas de despliegue: existe una versión FP8 para vLLM/SGLang y una versión GGUF con `mmproj` y LoRA GGUF para llama.cpp publicadas por el mismo autor.
- Latencia y throughput: no disponibles.
- Restricciones de atención: el autor usa `--attention-backend TRITON_ATTN` en el ejemplo de inicio rápido.

## Comparativa con modelos similares

| Modelo | Tipos de cuantización | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Esta ficha: gemma-4-12B-it-uncensored-NVFP4 | NVFP4 + BF16 en capas protegidas | no disponible | Apache-2.0 | Benchmarks del BF16 de origen (MMLU 77,53%, HumanEval+ 94,5%) | 115 descargas, 4 likes |
| spellbreak/gemma-4-12B-it-uncensored | BF16 + LoRA PEFT | no disponible | Apache-2.0 | Mismos benchmarks BF16 | Repo relacionado del mismo autor |
| spellbreak/gemma-4-12B-it-uncensored-FP8 | FP8 | no disponible | Apache-2.0 | No disponible | Repo relacionado del mismo autor |
| spellbreak/gemma-4-12B-it-uncensored-GGUF | GGUF + mmproj | no disponible | Apache-2.0 | No disponible | Repo relacionado del mismo autor |
| google/gemma-4-12B-it | No disponible | no disponible | Licencia Gemma 4 | No disponible en la información proporcionada | Modelo base de Google |

No se dispone de datos de otros modelos comparables de la misma categoría (12B multimodal any-to-any) en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos (abliteration) implica que el modelo puede producir contenido sensible sin filtrar; el uso en producción debe acompañarse de una capa de moderación propia.
- El checkpoint NVFP4 solo se ha verificado en vLLM 0.34.0 sobre Blackwell; en otras arquitecturas, versiones de vLLM o stacks (llama.cpp, TGI) puede no cargar o degradar su comportamiento.
- No se han publicado métricas de calidad del checkpoint cuantizado; las cifras de la tabla son del BF16 de origen y el checkpoint NVFP4 no cuenta con evaluación publicada en la información disponible.
- El idioma declarado es solo inglés; el MGSM multivigüe del 92,0% procede del modelo base, no de un fine-tune verificado por idioma.
- Los recuentos de parámetros del hub están sin verificar según el autor, y no se dispone de longitud de contexto, datos de entrenamiento ni tamaño efectivo de parámetros activos.
- La licencia declarada es Apache-2.0, pero la tarjeta enlaza a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial aplicables al modelo base, que pueden ser más restrictivas que Apache-2.0.
- El uso de un modelo abliterated para seguridad o red teaming conlleva obligaciones legales y éticas según la jurisdicción.
- Riesgo de alucinación: no se ha publicado ninguna medición al respecto en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Versión BF16 + PEFT LoRA: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Versión FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Versión GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license

Nota sobre la búsqueda web: los resultados encontrados (Steam, Wikipedia, Epic Games Store, elefrac.com, sbcommunity.itch.io) corresponden al videojuego "Spellbreak" y no guardan relación con este modelo; no se enlazan como fuentes.
