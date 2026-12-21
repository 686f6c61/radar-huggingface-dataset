# OthmaneW/tachelhit-asr

## Resumen

Tachelhit ASR (v0.2.0) es un conjunto de modelos de reconocimiento automático del habla y traducción de voz para el tachelhit (amazigh del Sus, código ISO `shi`), una lengua de bajos recursos hablada en Marruecos. Lo desarrolla OthmaneW y se distribuye en un repositorio de Hugging Face que agrupa varios componentes: un modelo principal basado en `openai/whisper-small` para transcripción directa de voz a árabe, un modelo `facebook/mms-1b-all` ajustado para transcripción a tachelhit en alfabeto latino IRCAM y tifinagh, un modelo de lenguaje KenLM de 3-gramas entrenado con 475 000 frases en tachelhit, y un modelo NLLB-200-600M adaptado para traducción en cascada de tifinagh a árabe, francés e inglés.

El objetivo es cubrir un hueco real: el tachelhit apenas tiene modelos de ASR utilizables, y los modelos multilingües genéricos como Whisper o MMS obtienen errores muy altos en esta lengua. La propuesta combina ajuste fino sobre datos específicos con un LM de KenLM que reduce el WER de forma notable (de 48,3 a 34,6 en el conjunto `tosd`), y una arquitectura en cascada (ASR + LM + traducción) que supera a la transcripción-traducción directa de Whisper-small en los conjuntos evaluados.

El repositorio tiene un tamaño de 3,5 GB, licencia MIT en la raíz (aunque los submodelos `mms-shi-latin` y `nllb-shi2ar` son CC-BY-NC 4.0) y se entrenó en una única GPU de consumo AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.1 bajo WSL2. El modelo base de la raíz es Whisper-small, lo que implica una arquitectura transformer encoder-decoder estándar de ~244 M de parámetros para ese componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small en la raíz; MMS-1B y NLLB-200-600M en los submodelos de la cascada) |
| Parametros totales | No disponible en la informacion proporcionada para el conjunto; el modelo base Whisper-small tiene ~244 M y MMS-1B ~1 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de entrada; Whisper-small usa ventanas de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `shi` (tachelhit), `ar` (arabe), `fr` (frances); la model card menciona tambien ingles en la cascada NLLB |
| Licencia | MIT en la raiz; CC-BY-NC 4.0 en `mms-shi-latin` y `nllb-shi2ar`; CC-BY-SA 4.0 en el LM KenLM |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El componente raiz es un ajuste fino de `openai/whisper-small` para transcripcion directa de voz a texto en arabe (fase A, baseline directo). La cascada completa v0.2.0 combina tres piezas: `mms-shi-latin`, un ajuste fino de `facebook/mms-1b-all` (version v2-final semi-supervisada) para transcribir voz a tachelhit en alfabeto latino IRCAM y tifinagh; un modelo de lenguaje KenLM de 3-gramas entrenado con 475 000 frases puras en tachelhit (Kneser-Ney ARPA, construido con `shiwiki`, Tatoeba, MT560 y diccionarios); y `nllb-shi2ar`, un ajuste fino de `NLLB-200-600M-Tamazight` para traducir tifinagh a arabe, frances e ingles. El pipeline se distribuye como paquete Python (`tachelhit-asr`) con una clase `TachelhitPipeline` que orquesta la cascada.

Los datos de entrenamiento provienen de varios conjuntos publicos en Hugging Face: `SoufianeDahimi/Tamazight-ASR-Dataset-v2`, `Ma-OpenHub/Tutlait-v1`, `aitdihimnassim/Tamazight-Arabic-Translation`, `Tamazight-NLP/TOSD`, `NoureddineMOR/tachelhiyt-darija` y `Tamazight-NLP/TAWNZA_TIFINAGH_ARABIC_DATASET`. No se especifica el numero total de tokens ni si hubo RLHF o DPO. Todo el entrenamiento se realizo en una sola GPU de consumo AMD Radeon RX 9060 XT (16 GB) con ROCm 7.2.1 bajo WSL2, lo que indica que el proyecto esta disenado para ser reproducible en hardware asequible. La innovacion tecnica principal es el uso del LM KenLM como rescoring sobre la salida del ASR, que reduce el WER en el conjunto `tosd` de 48,3 a 34,6 y mejora el BLEU de 29,2 a 48,3.

## Capacidades

- Reconocimiento automatico del habla en tachelhit con salida en alfabeto latino IRCAM y en tifinagh.
- Transcripcion directa de voz a arabe mediante el modelo raiz Whisper-small ajustado.
- Traduccion en cascada de voz en tachelhit a arabe, frances e ingles (via `nllb-shi2ar`).
- Rescoring con modelo de lenguaje KenLM de 3-gramas para reducir errores de transcripcion.
- Soporte de pipeline de `transformers` (`automatic-speech-recognition`) y de un paquete Python propio (`tachelhit-asr`) con CLI y API de pipeline.
- Capacidades multilingues limitadas a `shi`, `ar` y `fr` (mas ingles en la cascada NLLB).
- No se menciona soporte de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de audio en tachelhit para archivo y documentacion linguistica: el modelo convierte grabaciones orales en texto en alfabeto latino IRCAM o tifinagh, util para preservar y digitalizar material en una lengua de bajos recursos.
- Subtitulado y traduccion de contenido audiovisual: la cascada ASR + LM + NLLB permite generar subtitulos en arabe, frances o ingles a partir de audio en tachelhit, con un WER de 98,4 en el conjunto `dahimi` (test_unseen) frente a 118,3 del Whisper directo.
- Atencion al ciudadano en servicios publicos marroquies: transcripcion de llamadas o mensajes de voz en tachelhit y traduccion al arabe o frances para su procesamiento posterior por sistemas de gestion.
- Investigacion en lenguas de bajos recursos: el repositorio incluye scripts de entrenamiento, configuraciones y conjuntos de evaluacion que sirven como base reproducible para experimentos de ASR y traduccion en amazigh.
- Integracion en aplicaciones moviles o web de bajo coste: al estar entrenado en una GPU de consumo de 16 GB y distribuirse como paquete Python, puede desplegarse en infraestructura modesta.
- Evaluacion comparativa de ASR multilingue: los conjuntos `tosd`, `aitdihim_latin`, `dahimi` y `tutlait_souss` permiten medir el rendimiento de Whisper, MMS y modelos propios en tachelhit.
- Generacion de corpus paralelos: la cascada de traduccion puede producir pares tachelhit-arabe/frances que alimenten futuros entrenamientos.

## Benchmarks y rendimiento

Transcripcion: voz a tachelhit (IRCAM Latin)

| Modelo | Conjunto | n | WER ↓ | CER ↓ | BLEU ↑ |
|---|---|---:|---:|---:|---:|
| MMS-1B stock (`shi`) | `tosd` | 185 | 67,9 | 17,1 | 11,4 |
| MMS-1B v2-final (greedy) | `tosd` | 185 | 48,3 | 10,8 | 29,2 |
| MMS-1B v2-final + KenLM 3-gram | `tosd` | 185 | 34,6 | 8,1 | 48,3 |
| MMS-1B stock (`shi`) | `aitdihim_latin` | 154 | 98,7 | 39,3 | 0,9 |
| MMS-1B v2-final (greedy) | `aitdihim_latin` | 154 | 86,6 | 32,3 | 2,2 |
| MMS-1B v2-final + KenLM 3-gram | `aitdihim_latin` | 154 | 85,2 | 36,9 | 2,7 |

Traduccion: voz a arabe (Whisper directo frente a cascada v0.2.0)

| Modelo | Conjunto | n | WER ↓ | CER ↓ | chrF ↑ | BLEU ↑ |
|---|---|---:|---:|---:|---:|---:|
| Whisper-small (directo, fine-tuned) | `dahimi` (`test_unseen`) | 1738 | 118,3 | 88,4 | 16,9 | 1,1 |
| Cascada v0.2 (`mms-shi-latin` + `lm` → `nllb-shi2ar`) | `dahimi` (`test_unseen`) | 1738 | 98,4 | 72,9 | 19,3 | 2,3 |
| Whisper-small (directo, fine-tuned) | `tutlait_souss` (`test`) | 150 | 118,8 | 86,1 | 16,2 | 0,8 |
| Cascada v0.2 (`mms-shi-latin` + `lm` → `nllb-shi2ar`) | `tutlait_souss` (`test`) | 150 | 94,3 | 69,5 | 19,9 | 1,8 |
| Cascada v0.2 (`mms-shi-latin` + `lm` → `nllb-shi2ar`) | `aitdihim_arabic` (`test`) | 154 | 96,2 | 72,0 | 21,0 | 2,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, Whisper-small ocupa del orden de 1-2 GB en fp16 y MMS-1B del orden de 2-4 GB en fp16, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no se especifican. El autor indica que el entrenamiento se realizo en una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2.1 bajo WSL2.
- Cabe en GPU de consumo: si, segun el hardware de entrenamiento indicado (16 GB), aunque no se detalla el consumo de inferencia.
- Opciones de despliegue: pipeline de `transformers` (`automatic-speech-recognition`), paquete Python `tachelhit-asr` con CLI, y despliegue via `endpoints_compatible` en Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son modelos de audio, no de texto puro).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento en tachelhit | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tachelhit ASR v0.2.0 (cascada) | Whisper-small (~244 M) + MMS-1B (~1 B) + NLLB-600M | Ventanas de audio (Whisper 30 s) | WER 34,6 en `tosd`; 98,4 en `dahimi` | MIT / CC-BY-NC 4.0 / CC-BY-SA 4.0 | Hugging Face y GitHub |
| MMS-1B stock (`facebook/mms-1b-all`) | ~1 B | Audio | WER 67,9 en `tosd`; 98,7 en `aitdihim_latin` | CC-BY-NC 4.0 | Hugging Face |
| Whisper-small directo (fine-tuned) | ~244 M | 30 s | WER 118,3 en `dahimi` (voz a arabe) | MIT | Hugging Face |
| NLLB-200-600M-Tamazight | ~600 M | Texto | Traduccion tifinagh a arabe/frances/ingles | CC-BY-NC 4.0 | Hugging Face |

## Limitaciones y advertencias

- Los errores siguen siendo altos en tachelhit: WER de 34,6 en el mejor conjunto (`tosd`) y de 85,2 en `aitdihim_latin`, lo que limita su uso en produccion sin revision humana.
- El BLEU de traduccion es muy bajo (2,3 en `dahimi`), por lo que la salida en arabe, frances o ingles no es fiable para publicacion directa.
- La licencia no es uniforme: la raiz es MIT, pero `mms-shi-latin` y `nllb-shi2ar` son CC-BY-NC 4.0, lo que restringe el uso comercial de la cascada completa. El LM KenLM es CC-BY-SA 4.0.
- El modelo esta especializado en tachelhit del Sus; no se ha evaluado en otras variedades del amazigh ni en dominios muy alejados de los datos de entrenamiento.
- No hay informacion sobre sesgos, alucinaciones ni comportamiento fuera de dominio.
- El repositorio tiene pocas descargas (13) y ningun like en el momento de la consulta, lo que indica un proyecto joven y poco validado por la comunidad.
- El alcance del recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- No se especifican requisitos de hardware para inferencia ni latencias medidas.

## Enlaces

- Hugging Face: https://huggingface.co/OthmaneW/tachelhit-asr
- GitHub (codigo, configuraciones, scripts de entrenamiento y demo web): https://github.com/OthmaneW37/tachelhit-asr
- Modelo base: https://huggingface.co/openai/whisper-small
- Conjuntos de datos citados:
  - https://huggingface.co/datasets/SoufianeDahimi/Tamazight-ASR-Dataset-v2
  - https://huggingface.co/datasets/Ma-OpenHub/Tutlait-v1
  - https://huggingface.co/datasets/aitdihimnassim/Tamazight-Arabic-Translation
  - https://huggingface.co/datasets/Tamazight-NLP/TOSD
  - https://huggingface.co/datasets/NoureddineMOR/tachelhiyt-darija
  - https://huggingface.co/datasets/Tamazight-NLP/TAWNZA_TIFINAGH_ARABIC_DATASET
