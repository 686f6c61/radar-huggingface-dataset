# Sherkhan243/Drama-3-22B-KZ

## Resumen

Drama-3-22B-KZ es una adaptación del modelo de síntesis de voz Fish Audio Drama-3, publicada por el usuario Sherkhan243 en Hugging Face. Se trata de un modelo text-to-speech (TTS) de arquitectura MoE (mixture of experts) con poda de expertos, derivado del modelo base fishaudio/drama-3 mediante cuantización a FP8 y ajuste específico para kazajo, ruso e inglés, incluyendo capacidad de code-switching entre estos tres idiomas. El nombre comercial indica "22B", pero el recuento real de parámetros en los pesos safetensors es de 19.783.029.888 (aproximadamente 19,8 mil millones).

El modelo aborda un problema concreto: la síntesis de voz multilingüe en contextos bilingües kazajo-ruso, donde los hablantes alternan idiomas dentro de una misma frase. La inclusión del tag `fish_omni` sugiere que hereda la arquitectura omni del modelo base, y el tag `vllm-omni` indica soporte de despliegue mediante vLLM con extensiones omni.

Es relevante por su especialización idiomática poco común (kazajo) y por combinar poda MoE con cuantización FP8 para reducir requisitos de cómputo, aunque su adopción es todavía nula (0 descargas, 1 like) y el acceso está restringido mediante gating. La licencia es la Fish Audio Community License v1.0, que impone condiciones específicas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con poda de expertos, derivada de fish_omni |
| Parametros totales | 19.783.029.888 (~19,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados en safetensors; se menciona cuantizacion del modelo base) |
| Idiomas soportados | kk (kazajo), ru (ruso), en (ingles) |
| Licencia | fish-audio-community-license-v1.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 25,4 GB |
| Pipeline | text-to-speech |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de fishaudio/drama-3, un TTS de arquitectura omni etiquetado como MoE. La variante KZ aplica poda de expertos (pruning) sobre el modelo base y cuantiza los pesos a FP8, lo que explica que el recuento real de parámetros (19,8B) difiera del "22B" del nombre. El tag `bsgemm-moe` apunta a kernels de multiplicación de matrices dispersas por bloques para cómputo eficiente de la capa MoE.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO. La especialización en kazajo, ruso e inglés y el soporte de code-switching sugieren un ajuste supervisado sobre datos de habla multilingüe, pero los detalles no están publicados en la información disponible. El tag `vllm-omni` indica compatibilidad con el stack de inferencia de vLLM para modelos omni.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en kazajo, ruso e inglés.
- Code-switching: generación de audio que alterna idiomas dentro de una misma emisión.
- Soporte de despliegue en vLLM mediante la extensión omni (`vllm-omni`).
- Cuantización FP8 para reducir huella de memoria en inferencia.
- Poda MoE para disminuir el coste computacional respecto al modelo base.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Locución para medios kazajos: generación de voces sintéticas para noticias y podcasts en kazajo, un idioma con escasa cobertura en TTS comerciales, usando el ajuste específico del modelo.
- Atención al cliente bilingüe kazajo-ruso: síntesis de respuestas habladas que alternan ambos idiomas según el interlocutor, aprovechando la capacidad de code-switching.
- Audiolibros y contenido educativo: conversión de textos largos en kazajo a audio narrado, con la ventaja de disponer de pesos FP8 que reducen los requisitos de VRAM frente al modelo base.
- Doblaje y localización: generación de pistas de voz en ruso e inglés para vídeo, integrable en pipelines de postproducción mediante la API de vLLM.
- Sistemas de accesibilidad: lectura en voz alta de interfaces y documentos para usuarios kazajoparlantes, donde la oferta de TTS es limitada.
- Prototipado de asistentes de voz: despliegue en vLLM-omni para experimentar con diálogo hablado multilingüe en entornos de investigación, dado el acceso restringido y la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 de ~19,8B parámetros, el peso ronda los 20 GB; se recomienda al menos 24 GB de VRAM para inferencia en FP8 con overhead, y 40-48 GB para mayor margen de activaciones y caché.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) podría ser ajustada para FP8 con lote pequeño, y RTX 5090 si se dispone de ella.
- Cabe en consumer GPU de gama alta (24 GB) con cuantización FP8 y lotes reducidos, aunque con riesgo de OOM según la longitud del texto.
- Opciones de despliegue: vLLM con extensión omni (tag `vllm-omni`); no se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Drama-3-22B-KZ | ~19,8B | no disponible | kk, ru, en | Fish Audio Community v1.0 | gated |
| fishaudio/drama-3 (base) | no disponible | no disponible | no disponible | Fish Audio Community v1.0 | no disponible |
| Otros TTS multilingues (p. ej. XTTS, Bark) | <1B a ~1B | no disponible | decenas de idiomas (sin kazajo específico) | varía (CPML, MIT) | abierto |

La comparación con alternativas de la misma categoría es limitada porque no se dispone de datos de benchmarks ni de especificaciones del modelo base en la información proporcionada. La principal ventaja diferencial es la cobertura específica del kazajo con code-switching ruso, ausente en la mayoría de TTS abiertos.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones en Hugging Face antes de descargar.
- Licencia Fish Audio Community v1.0: impone restricciones de uso comercial que deben revisarse antes de producción; no es una licencia de código abierto permisiva.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de síntesis (MOS, WER) frente al modelo base ni a alternativas.
- Adopción nula (0 descargas): modelo sin validación comunitaria; riesgo de artefactos o inestabilidad no documentados.
- Sesgos: al estar ajustado sobre datos de habla kazajo-rusa, puede presentar sesgos de acento, género o registro no evaluados.
- Riesgo de alucinación acústica: como todo TTS, puede generar prosodia incorrecta o pronunciaciones erróneas en palabras poco frecuentes.
- Limitación idiomática: fuera de kk, ru y en el rendimiento no está garantizado.
- Sin información sobre longitud máxima de texto de entrada ni sobre el contexto del modelo.
- La poda MoE puede degradar la calidad respecto al modelo base; no se documenta la magnitud de esa pérdida.

## Enlaces

- Hugging Face: https://huggingface.co/Sherkhan243/Drama-3-22B-KZ
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Licencia Fish Audio: https://fish.audio/legal/community-license (referencia de la licencia citada; verificar disponibilidad)
