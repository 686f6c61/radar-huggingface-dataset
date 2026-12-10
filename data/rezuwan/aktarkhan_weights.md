# Rezuwan/AktarKhan_Weights

## Resumen

AktarKhan_Weights es un conjunto de pesos ajustados (fine-tuning) del modelo de síntesis de voz F5-TTS, desarrollado por el usuario Rezuwan sobre el checkpoint base `F5TTS_Base` de SWivid. Se trata de un proyecto personal, no oficial y de carácter educativo, cuyo objetivo declarado es aprender cómo funciona el ajuste fino de modelos TTS y la evaluación de los mismos. El modelo adapta F5-TTS a la voz de un hablante concreto y se distribuye únicamente con fines de experimentación y entretenimiento, sin ánimo comercial.

Arquitectónicamente es un modelo de difusión basado en transformer (DiT) con dimensión 1024, 22 capas, 16 cabezas de atención y 4 capas convolucionales, que genera mel-espectrogramas de 100 bandas a 24 kHz y los convierte en audio mediante el vocoder Vocos. El repositorio ocupa 1,3 GB e incluye dos checkpoints interpolados entre los pesos preentrenados y los ajustados, con un factor alfa de 1.0 (recomendado) y 1.2 (mayor retención de pronunciación idiosincrásica).

Su relevancia es limitada y muy específica: sirve como ejemplo documentado de flujo de trabajo de fine-tuning TTS, interpolación de pesos y evaluación con métricas de WER y similitud de hablante. No es un modelo de propósito general ni apto para producción, y su licencia CC BY-NC 4.0 junto con las restricciones explícitas de uso lo sitúan fuera de cualquier escenario comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), dim 1024, depth 22, 16 heads, ff_mult 2, text_dim 512, 4 capas conv |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base F5-TTS soporta fp32/fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-NC 4.0 (no comercial); el codigo F5-TTS es MIT |
| Formato de pesos | safetensors (checkpoints `f5tts_finetuned_alpha1.0.safetensors` y `f5tts_finetuned_alpha1.2.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura F5-TTS, un modelo de difusión sobre transformer (DiT) que predice mel-espectrogramas de 100 bandas a 24 kHz, posteriormente convertidos a audio mediante el vocoder Vocos. La configuración concreta es dim 1024, 22 capas, 16 cabezas, ff_mult 2, text_dim 512 y 4 capas convolucionales, con un tokenizador propio (`vocab.txt`) distribuido junto con la demo. El ajuste se realizó sobre el checkpoint `F5TTS_Base` (`model_1200000.pt`).

El entrenamiento consistió en un fine-tuning sobre clips cortos de voz del hablante extraídos de vídeos publicados en redes sociales; el audio crudo de entrenamiento no se distribuye. Los pesos publicados son únicamente EMA, interpolados linealmente como `theta(alpha) = (1 - alpha) * pretrained + alpha * finetuned`. El checkpoint con alfa 1.0 iguala el WER del propio hablante real y alcanza el techo de similitud de hablante (SIM-o) para la misma persona; el de alfa 1.2 retiene más pronunciación idiosincrásica (+8,9 puntos porcentuales en una métrica validada a nivel de fonema) a costa de un aumento real de WER confirmado por intervalos de confianza. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Clonación de voz de un único hablante concreto, condicionada por un clip de referencia.
- Generación de mel-espectrogramas a 24 kHz convertidos a audio mediante Vocos.
- Control de la decodificación mediante parámetros ajustables: `nfe_step=32`, `cfg_strength=2.0`, `sway_sampling_coef=-1.0` y `speed≈1.1`.
- Dos variantes de pesos con distinto equilibrio entre fidelidad de pronunciación y naturalidad.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni capacidades de agente.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Aprendizaje del proceso de fine-tuning TTS: el repositorio documenta el flujo completo de ajuste sobre F5-TTS, interpolación de pesos y evaluación con WER y similitud de hablante, lo que lo convierte en material didáctico para quien quiera replicar el procedimiento.
- Experimentación con interpolación de pesos: los dos checkpoints con alfa 1.0 y 1.2 permiten estudiar empíricamente el compromiso entre retención de pronunciación idiosincrásica y tasa de error de palabra.
- Evaluación de métricas de TTS: sirve para practicar la medición de SIM-o y WER con intervalos de confianza sobre un hablante concreto.
- Demostraciones educativas etiquetadas: la Space asociada genera MP3 con metadatos que indican que el audio es generado por IA, útil para ilustrar buenas prácticas de etiquetado.
- Pruebas de robustez del vocoder Vocos y del decodificador de difusión con distintos valores de `nfe_step`, `cfg_strength` y `speed`.
- Investigación sobre límites de la clonación de voz con datos públicos: el modelo ejemplifica qué calidad se obtiene ajustando sobre clips cortos de redes sociales y sin datos privados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona de forma cualitativa que el checkpoint alfa 1.0 iguala el WER del hablante real y alcanza el techo de SIM-o para el mismo hablante, y que alfa 1.2 mejora +8,9 puntos porcentuales en una métrica a nivel de fonema a costa de mayor WER, pero no se aportan cifras absolutas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 1,3 GB, por lo que los pesos en fp32 caben holgadamente en GPUs de consumo, aunque el consumo real depende del vocoder y del tamaño de lote.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del modelo, una GPU de consumo reciente (RTX 3060 o superior) debería ser suficiente para inferencia en fp32 o fp16.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se confirma en la documentación.
- Opciones de despliegue: librería `f5-tts` (según `library_name`), con la demo alojada en la Space `Rezuwan/Aktar_Khan_TTS`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Rezuwan/AktarKhan_Weights | no disponible (repo 1,3 GB) | no disponible | en | CC BY-NC 4.0 | Fine-tuning de un solo hablante, uso educativo |
| SWivid/F5-TTS (base) | no disponible | no disponible | en (principalmente) | MIT (codigo); pesos con licencia propia | Modelo base del que deriva; mayor generalidad de hablantes |
| Alternativas TTS zero-shot (p. ej. XTTS, Bark) | no disponible | no disponible | multiidioma en algunos casos | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto no oficial, sin afiliación ni respaldo del hablante cuya voz imita; todo el audio generado es sintético y no representa declaraciones reales de esa persona.
- Licencia CC BY-NC 4.0: prohibido cualquier uso comercial, incluido el de los audios generados.
- Uso prohibido para suplantación de identidad, fraude, desinformación, difamación, acoso, chantaje, contenido sexual, de odio o político atribuido al hablante.
- Riesgo de alucinación acústica: el modelo puede generar frases que el hablante real nunca pronunció.
- Puede producir errores de pronunciación, artefactos y prosodia antinatural, especialmente con textos largos o poco habituales.
- La calidad depende en gran medida del clip de referencia y de los parámetros de decodificación.
- Solo soporta inglés; no hay soporte multilingüe documentado.
- El audio de entrenamiento no se distribuye y procede de vídeos públicos de redes sociales, lo que plantea dudas sobre consentimiento y derechos.
- Cualquier audio compartido debe etiquetarse explícitamente como generado por IA; el usuario es el único responsable de su uso.
- El autor ofrece retirada del modelo y de la demo a petición del propietario de la voz a través de la pestaña Community.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rezuwan/AktarKhan_Weights
- Demo (Space): https://huggingface.co/spaces/Rezuwan/Aktar_Khan_TTS
- Discusiones / solicitud de retirada: https://huggingface.co/Rezuwan/AktarKhan_Weights/discussions
- Repositorio F5-TTS: https://github.com/SWivid/F5-TTS
- Modelo base: https://huggingface.co/SWivid/F5-TTS
