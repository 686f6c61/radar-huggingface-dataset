# Wildminder/stable-audio-3-medium-gguf

## Resumen

Stable Audio 3 Medium en formato GGUF es una conversión no oficial, realizada por el usuario Wildminder, del modelo de generación de audio de Stability AI para el runtime audio.cpp. El paquete incluye dos variantes autocontenidas: una conversión sin pérdida del checkpoint oficial y una fusión de pesos 1:2 entre el checkpoint base y el post-entrenado. Cada archivo GGUF empaqueta la pipeline completa (transformer DiT, autoencoder semántico-acústico, conditioner, codificador de texto T5Gemma-b-b-ul2, tokenizador y configuración), de modo que no se necesita un codificador de texto externo.

El modelo resuelve la generación de audio a partir de texto (efectos de sonido, música y paisajes sonoros) mediante difusión sobre un transformer DiT, con 2.897 mil millones de parámetros totales y un tamaño de archivo de 10,45 GB. Es relevante porque permite ejecutar Stable Audio 3 Medium en el ecosistema audio.cpp con pesos en precisión original (F32 para DiT y VAE, BF16 para el codificador de texto), sin cuantización ni redondeo, y porque la variante fusionada explora un ajuste de guidance scale que mejora la adherencia al prompt según la nota del autor.

La ficha se basa exclusivamente en la información publicada en la model card del repositorio; los datos no disponibles se indican como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer DiT (diffusion transformer) con autoencoder semántico-acústico (VAE) y codificador de texto T5Gemma-b-b-ul2 |
| Parámetros totales | 2.897 B (DiT 1.443 B + conv/embedders 10,0 M + VAE 852,1 M + conditioner 0,2 M + T5Gemma 591,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; la duración se controla con `--duration-seconds`) |
| Tipos de cuantización | F32 (DiT, VAE, conditioner) + BF16 (T5Gemma); sin cuantización en el archivo original; el runtime admite `stable_audio.weight_type=f16` |
| Idiomas soportados | Inglés (en) |
| Licencia | Stable Audio Community License (`license: other`) |
| Formato de pesos | GGUF v3 (`general.architecture = audiocpp`, `audiocpp.model_spec.family = stable_audio`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusión basada en un transformer DiT de 1.443 B de parámetros, acompañado de un autoencoder semántico-acústico (VAE) de 852,1 M de parámetros que comprime y reconstruye el audio, y un conditioner de 0,2 M. La codificación del texto corre a cargo de T5Gemma-b-b-ul2 (591,5 M de parámetros en BF16), incluido dentro del propio GGUF junto con su tokenizador y configuración. El total es de 1.336 tensores y 2.897 B de parámetros en 10.445.357.376 bytes.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí documenta el origen de las dos variantes: la conversión sin pérdida replica byte a byte los safetensors oficiales (996 tensores F32 de DiT, VAE y conditioner, más 340 tensores BF16 del codificador de texto), mientras que la variante fusionada aplica `W_merged = (1 × W_base + 2 × W_post-trained) / 3` en float32 a todos los tensores de ambos checkpoints, manteniendo el codificador T5Gemma sin cambios. La motivación de la fusión es que el checkpoint base se muestrea con classifier-free guidance (ejemplo oficial: CFG 7, 50 pasos) y el post-entrenado está ajustado a CFG 1 con 8 pasos; la mezcla 1:2 permite subir el CFG sin que el modelo se degrade, según la nota del autor.

## Capacidades

- Generación de audio a partir de texto (text-to-audio) en inglés.
- Generación de música (text-to-music) y de efectos de sonido (sound-effects).
- Control de duración mediante el parámetro `--duration-seconds`.
- Control de la adherencia al prompt mediante `--guidance-scale` y del número de pasos de difusión.
- Reproducibilidad mediante `--seed`.
- Muestreo con sampler `pingpong` (por defecto) o `euler`.
- Ejecución autocontenida: el GGUF incluye tokenizador, codificador de texto y configuración, sin dependencias externas de encoder.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Generación de efectos de sonido para videojuegos: el modelo produce efectos a partir de prompts descriptivos en inglés, con duración controlada y semilla fija para reproducibilidad en pipelines de assets.
- Creación de bucles musicales para producción: prompts como "warm lo-fi piano loop, soft vinyl crackle, 80 bpm" generan bucles de 8 segundos con 8 pasos de inferencia en la variante original.
- Prototipado rápido de bandas sonoras: la variante fusionada permite subir el guidance scale (3–7 experimental) para mejorar la adherencia al prompt en escenas con requisitos específicos.
- Integración en herramientas de edición de audio: al ejecutarse mediante audio.cpp con backend CUDA, puede invocarse desde scripts CLI en pipelines automatizados de generación de sonido.
- Investigación sobre difusión de audio: la conversión sin pérdida sirve como referencia exacta de los pesos oficiales y como fuente para cuantizaciones propias.
- Evaluación comparativa de merges de modelos: la variante fusionada 1:2 permite hacer A/B testing frente al original con los mismos prompts y semillas.
- Despliegue en equipos con GPU de 16 GB: con `stable_audio.mem_saver=true` o `weight_type=f16` (unos 6,3 GB) el modelo cabe en tarjetas consumer de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una comparación de fidelidad de la conversión sin pérdida frente al GGUF F16 oficial de audio.cpp con el mismo prompt y semilla: Pearson r = 0,99948 y SNR de 29,8 dB.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,2 GB para la variante original a 8 pasos; unos 6,3 GB si se usa `stable_audio.weight_type=f16` en tiempo de ejecución.
- En tarjetas de 16 GB, el autor recomienda `stable_audio.mem_saver=true`.
- GPU recomendadas: no se especifican modelos concretos; el backend documentado es `cuda`.
- Compatibilidad con GPU consumer: cabe en tarjetas de 16 GB con las opciones de ahorro de memoria indicadas; no se detalla comportamiento en tarjetas de 8 GB.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli` con `--family stable_audio`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Stable Audio 3 Medium (GGUF original, este repo) | 2.897 B | GGUF F32/BF16, 10,45 GB | Stable Audio Community | Conversión sin pérdida, CFG 1,0, 8 pasos |
| Stable Audio 3 Medium (GGUF fusionado 1:2, este repo) | 2.897 B | GGUF F32/BF16, 10,45 GB | Stable Audio Community | Merge base + post-entrenado, CFG 3–7 experimental |
| GGUF F16 oficial de audio.cpp | No disponible | GGUF F16, 5,83 GB | Stable Audio Community | Referencia frente a la que se mide la conversión (r = 0,99948) |
| `worstplayer/Stable_Audio_3_medium_base_merge-GGUF` (`merge-base33`) | No disponible | GGUF | No disponible | Merge con la misma ponderación 1/3 base citado como convención |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Stability AI; los pesos derivan de los checkpoints oficiales y siguen bajo la Stable AI Community License.
- Solo inglés: los prompts deben redactarse en inglés.
- La licencia Stable Audio Community puede imponer restricciones al uso comercial; debe revisarse `LICENSE.md` antes de producción.
- Riesgo de alucinación y de artefactos de audio: la model card menciona el fenómeno conocido como "SA3 crunch" en el checkpoint post-entrenado a CFG alto, que la fusión busca mitigar.
- La calidad de la variante fusionada es subjetiva según el propio autor; recomienda compararla A/B frente a la conversión sin pérdida.
- Los ajustes sugeridos para la variante fusionada (CFG 3–5 a 8 pasos, CFG 3 a 16 pasos) son puntos de partida experimentales, no valores validados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Wildminder/stable-audio-3-medium-gguf
- Modelo base oficial: https://huggingface.co/stabilityai/stable-audio-3-medium
- Checkpoint base: https://huggingface.co/stabilityai/stable-audio-3-medium-base
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Merge comunitario de referencia: https://huggingface.co/worstplayer/Stable_Audio_3_medium_base_merge-GGUF
- Licencia Stability AI Community: https://stability.ai/license
- Paper referenciado (arXiv:2605.17991): https://arxiv.org/abs/2605.17991
