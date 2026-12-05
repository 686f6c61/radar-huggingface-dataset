# ngiemboon/whisper-small-ngiemboon

## Resumen
Whisper Small (LoRA) — Ngiemboon es un ajuste fino mediante adaptadores LoRA del modelo `openai/whisper-small` de OpenAI, especializado en reconocimiento automático del habla (ASR) para el ngiemboon (código ISO `nnh`), una lengua bantú de las Grassfields de Camerún con tono fonémico. Lo desarrolla el proyecto MENKIN y se publica bajo licencia CC BY 4.0. El modelo parte de la arquitectura transformer encoder-decoder de Whisper Small (241,7 millones de parámetros totales) y añade adaptadores LoRA de rango 32 sobre las capas de atención y las redes feed-forward, con el cuerpo base congelado y unos 3,2 millones de parámetros entrenables.

El problema que resuelve es concreto: Whisper Small en modo zero-shot sobre ngiemboon produce alrededor del 100 % de WER por alucinación, es decir, es inutilizable tal cual. Este ajuste fino lo convierte en un transcriptor funcional con un WER del 32,2 % en el conjunto de test retenido, lo que lo sitúa en el rango de borrador útil para revisión humana. Es relevante ahora porque demuestra que con unas 40 horas de audio y un presupuesto de cómputo modesto se puede llevar un modelo multilingüe genérico a una lengua de bajos recursos con resultados operativos.

El modelo se presenta explícitamente como el ASR de referencia congelado (Ch1) del sistema de corrección MENKIN, y todas las métricas del artículo asociado se midieron con él. No está pensado para transcripción desatendida, sino como primer eslabón de un bucle de corrección en el que sus errores sistemáticos y visibles se explotan de forma deliberada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) + adaptadores LoRA (r=32, alpha=64; atencion + FFN) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE; ~3,2 M parametros entrenables en los adaptadores LoRA) |
| Longitud de contexto | no disponible (Whisper Small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ngiemboon (nnh) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (adaptadores LoRA; modelo base en safetensors) |

## Arquitectura y entrenamiento
La arquitectura es la de Whisper Small: un transformer encoder-decoder con atención estándar, sobre el que se aplican adaptadores LoRA de rango 32 y alpha 64 con dropout 0,05 en las capas de atención y en las redes feed-forward. El modelo base permanece congelado y solo se entrenan los adaptadores, lo que da unos 3,2 millones de parámetros entrenables frente a los 241,7 millones totales. La entrada es audio mono a 16 kHz y la salida es texto en ortografía canónica del ngiemboon con marcas de tono.

El entrenamiento se realizó sobre el corpus unificado MENKIN de ngiemboon, que combina AfriLang, Common Voice y una fuente sintética de TTS, con unas 40 horas de audio (19.832 clips de entrenamiento) y particiones train/dev/test disjuntas por frase y, en la fuente TTS, también por hablante. Se usó batch size 4 con acumulación 4, learning rate 1e-4, warmup lineal y precisión bf16. El mejor checkpoint se seleccionó por WER de desarrollo en la época 10 (dev WER 0,3185); en la época 11 el WER subió a 0,3313, señal de sobreajuste, por lo que se conservó la época 10. Las versiones de framework empleadas fueron torch 2.14.1+cu126, transformers 5.22.2, peft 0.21.2 y datasets 5.2.0.

## Capacidades
- Transcripción automática de voz en ngiemboon (nnh) con ortografía canónica y marcas de tono.
- Procesamiento de audio de entrada mono a 16 kHz.
- Generación de borradores de transcripción aptos para revisión y corrección humana.
- Ajuste ligero sobre un modelo base multilingüe mediante LoRA, lo que permite cargar los adaptadores sobre `openai/whisper-small` sin duplicar el modelo completo.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No soporta visión ni audio más allá de la transcripción de voz.
- Capacidad multilingüe limitada al ngiemboon; el conocimiento de otras lenguas del modelo base no se ha evaluado ni se declara.

## Casos de uso
- Borrador de transcripción para revisión humana: el modelo genera una primera transcripción de audio en ngiemboon que un revisor corrige después; su WER del 32,2 % y sus errores sistemáticos lo hacen adecuado como punto de partida dentro de un flujo de corrección.
- Componente del sistema MENKIN: se usa como ASR de referencia congelado (Ch1) dentro del bucle de corrección MENKIN, donde sus errores predecibles se explotan para mejorar la salida final.
- Digitalización de archivos orales en ngiemboon: transcripción asistida de grabaciones de campo, entrevistas o material etnográfico para su posterior revisión y anotación.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible para experimentos de ASR en ngiemboon, con métricas de desarrollo y test publicadas y particiones documentadas.
- Evaluación de técnicas de corrección ASR: al ser un modelo con errores conocidos y medidos, permite comparar sistemas de postprocesado o corrección sobre un conjunto de test fijo de 967 clips (2,02 h).
- Prototipado de aplicaciones de voz para comunidades ngiemboon: integración en herramientas de dictado o subtitulado con revisión humana obligatoria, dado que no es apto para uso desatendido.
- Generación de datos de entrenamiento: las transcripciones corregidas a partir de la salida del modelo pueden alimentar futuras iteraciones del corpus.

## Benchmarks y rendimiento

Conjunto de test retenido (967 clips, 2,02 h; métricas a nivel de corpus):

| Metrica | Global | AfriLang | Common Voice | Fuente TTS |
|---|---|---|---|---|
| WER | 0,322 | 0,302 | 0,382 | 0,443 |
| CER | 0,140 | no disponible | no disponible | no disponible |

Comparación con el modelo base sin ajustar:

| Modelo | WER en test (ngiemboon) |
|---|---|
| whisper-small zero-shot | ~100 % (alucinacion) |
| whisper-small-ngiemboon (LoRA) | 0,322 |

Evolución del WER de desarrollo por época (selección del checkpoint):

| Epoca | Train loss | Dev WER |
|---|---|---|
| 1 | 1,2541 | 0,4595 |
| 5 | 0,2775 | 0,3416 |
| 8 | 0,2395 | 0,3297 |
| 10 | 0,1674 | 0,3185 |
| 11 | 0,1421 | 0,3313 |

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base Whisper Small ocupa aproximadamente 1 GB en fp16; los adaptadores LoRA añaden unos pocos megabytes. En fp32 el conjunto ronda los 1 GB. Cifras exactas de VRAM para este ajuste no disponibles.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es lo bastante pequeño para no necesitar hardware de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1060 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con peft para cargar los adaptadores sobre el modelo base; también es posible fusionar los adaptadores y exportar a otros formatos, aunque no se documentan conversiones a GGUF ni a otros runtimes en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER ngiemboon | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-ngiemboon (este modelo) | 241,7 M (3,2 M entrenables) | ventana de audio de 30 s | 0,322 | CC BY 4.0 | Hugging Face |
| openai/whisper-small (zero-shot) | 241,7 M | ventana de audio de 30 s | ~100 % (alucinacion) | MIT (modelo base) | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | ventana de audio de 30 s | no disponible para ngiemboon | MIT (modelo base) | Hugging Face |

No se dispone de datos publicados de otros ajustes finos de ASR para ngiemboon con los que comparar directamente en la información proporcionada.

## Limitaciones y advertencias
- No es apto para transcripción desatendida: la model card lo restringe explícitamente a borradores para revisión humana dentro del bucle de corrección.
- WER del 32,2 % global, con peor rendimiento en la fuente TTS (44,3 %) y en Common Voice (38,2 %); la calidad varía según la procedencia del audio.
- Riesgo de alucinación: el modelo base zero-shot alucina en ngiemboon; aunque el ajuste lo corrige en gran medida, no se descarta que aparezcan errores sistemáticos en segmentos difíciles.
- Sesgos conocidos: no documentados en la información disponible; el corpus combina fuentes heterogéneas (AfriLang, Common Voice, TTS) cuya composición puede introducir sesgos de dominio o de hablante.
- Limitación de idioma: solo ngiemboon (nnh); no se ha evaluado su comportamiento en otras lenguas.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; debe conservarse la atribución al proyecto MENKIN y al modelo base.
- El artículo asociado está en preparación; las métricas proceden de la model card y no de una publicación revisada por pares.
- Solo se publican adaptadores LoRA, no un modelo fusionado; el despliegue requiere cargar el modelo base `openai/whisper-small` junto con los adaptadores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ngiemboon/whisper-small-ngiemboon
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
