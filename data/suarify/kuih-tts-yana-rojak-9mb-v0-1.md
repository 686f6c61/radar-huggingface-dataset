# Suarify/kuih-tts-yana-rojak-9mb-v0.1

## Resumen

Kuih TTS Yana Rojak 9MB v0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX cuantizado a int8, publicado por Suarify bajo licencia Apache-2.0. Se trata de una voz concreta, Yana (voz femenina), derivada de la arquitectura Kuih TTS y afinada desde la voz Crystal v0.2 mediante una ruta de entrenamiento "skip-teacher" en dos etapas (etapa de texto y etapa de sonido con GAN). El checkpoint ocupa 9,27 MB en disco, lo que lo hace apto para inferencia en CPU y dispositivos con muy pocos recursos.

Su particularidad principal es el soporte de habla code-switching o "rojak" entre ingles, bahasa melayu y chino (incluidas mezclas de dos y tres idiomas en una misma frase), orientado a contextos de Malasia y Singapur. El modelo acepta controles explicitos de velocidad, tono (pitch en semitonos) y rango de variacion de tono, y produce audio mono a 24 kHz. Es relevante para desarrolladores que necesiten TTS multilingue local con un peso minimo y licencia permisiva, si bien el propio autor advierte de que la calidad aun no ha sido validada auditivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de dos etapas segun la model card; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | ingles, bahasa melayu y chino (incluye mezclas EN/BM/ZH) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`yana_v1_int8.onnx`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema TTS con dos etapas: una etapa de texto y una etapa de sonido basada en GAN. Se entreno con una "skip-teacher route" a partir de Crystal v0.2, con ajuste fino directo sobre aproximadamente 2.000 clips de clonacion de Yana generados con VoxCPM2 (cuenta de Kaggle `seanlon`). La etapa de sonido estuvo limitada a 110 minutos de entrenamiento (2.651 pasos), durante los cuales la `held_spec_loss` bajo de 4,36 a 2,27.

La inferencia toma `input_ids` (int64, forma [1,T]) con identificadores del vocabulario de Kokoro v1.1 tras la capa local, y tres controles escalares float32: `speed` (1 = normal, >1 mas rapido), `pitch` (semitonos arriba/abajo, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas animado). La salida es audio mono a 24 kHz. El realce de ecualizacion (`--eq match|bright|off`) es un post-filtro implementado en `synth.py`, no forma parte del grafo ONNX; `match` aplica una curva por voz ajustada sobre 120 clips retenidos con desviaciones de hasta ~1 dB, y `bright` anade ~3 dB alrededor de 3,2 kHz.

## Capacidades

- Sintesis de voz (TTS) femenina en una unica voz, Yana, con salida a 24 kHz mono.
- Generacion de habla en ingles, bahasa melayu y chino, incluido code-switching y mezclas de hasta tres idiomas en una frase.
- Control de velocidad de habla mediante el parametro `speed`.
- Control prosodico mediante `pitch` (en semitonos) y `range` (amplitud del movimiento tonal).
- Post-procesado de ecualizacion por voz (`match`, `bright`, `off`) en el script de inferencia.
- Ejecucion local con ONNX Runtime, sin requerir GPU ni acceso autenticado a Hugging Face.
- No dispone de clonacion de voz en inferencia, tool calling, agentes, vision ni razonamiento multimodal.

## Casos de uso

- Asistentes de voz locales para el mercado malasio y singapurense: el modelo cubre frases mezcladas EN/BM/ZH de forma nativa, lo que permite atender usuarios que alternan idiomas dentro de la misma interlocucion sin cambiar de motor TTS.
- Atencion al cliente telefonica en negocios de Malasia: la frase de bienvenida del benchmark ("Terima kasih kerana menghubungi kami...") y las mezclas ZH/EN y ZH/BM son patrones reales de call center en la region; el modelo cabe en un contenedor ligero y puede desplegarse en el borde.
- Anuncios y avisos en comercios locales: la voz puede emitir notificaciones en malayo, ingles y chino con el mismo timbre, evitando la inconsistencia de encadenar tres motores distintos.
- Audiolibros y contenido educativo multilingue: los controles `pitch` y `range` permiten ajustar la prosodia por tipo de contenido (narracion plana frente a locucion mas animada) y `speed` adapta el ritmo a distintos publicos.
- Integracion en aplicaciones moviles o de escritorio sin GPU: con 9,27 MB en int8 y ONNX Runtime, la inferencia es viable en CPU de portatil o telefono, lo que reduce costes de despliegue frente a soluciones TTS basadas en la nube.
- Prototipado de IVR y sistemas de mensajes: los scripts de ejemplo y el formato ONNX permiten incorporar el modelo a un pipeline de telefonia (Asterisk, FreeSWITCH) mediante un wrapper en Python que invoque `synth.py`.
- Evaluacion de code-switching en investigacion: el benchmark incluido de CER por tipo de frase (BM, EN_LOCAL, ZH_MY, MIX_EN_BM, MIX_ZH_EN, MIX_ZH_BM, MIX_TRI, BUS) sirve como linea base reproducible con STT Tiny-Malaysian de Scicom.

## Benchmarks y rendimiento

El autor publica una evaluacion de inteligibilidad usando CER (character error rate) con el modelo Scicom Tiny-Malaysian-STT, sin post-filtro de ecualizacion (`eq off`), sobre 10 frases solo de texto:

| Categoria | CER |
|---|---|
| BM | 0,0 |
| EN_LOCAL | 0,088 |
| ZH_MY | 0,0 |
| MIX_EN_BM | 0,0 |
| MIX_ZH_EN | 0,0 |
| MIX_ZH_BM | 0,0 |
| MIX_TRI | 0,056 |
| BUS | 0,0 |
| EN_LOCAL (segunda frase) | 0,0 |
| ZH_MY (segunda frase) | 0,0 |

La mediana de CER es 0,00. No se han publicado resultados de otros benchmarks (MOS, WER con modelos adicionales, comparativas cuantitativas con otros TTS) en la informacion disponible. Tampoco se aportan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo pesa 9,27 MB en int8 y esta pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; al tratarse de un modelo ONNX de 9 MB, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso una CPU moderna es suficiente, pero no hay datos publicados de aceleracion.
- Cabe en cualquier GPU consumer y en CPU de portatil o movil; el cuello de botella sera la etapa de conversion de texto a identificadores (misaki, jieba, pypinyin) mas que el propio grafo ONNX.
- Opciones de despliegue: ONNX Runtime (via `synth.py`), y en teoria cualquier runtime compatible con ONNX como ONNX Runtime Web o Mobile, aunque no se documentan integraciones alternativas. No hay soporte documentado para vLLM, llama.cpp ni Ollama (no son aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles; la model card no incluye mediciones.

## Comparativa con modelos similares

No se dispone de datos publicados que permitan una comparativa cuantitativa con otros modelos TTS (Piper, Coqui XTTS, Kokoro TTS, VoxCPM2, etc.) en cuanto a CER/MOS, latencia o cobertura idiomatica. La model card unicamente indica que el modelo se afino desde Crystal v0.2 y que utilizo VoxCPM2 como fuente de clips de clonacion, pero no aporta metricas comparativas. Se indica "no disponible".

## Limitaciones y advertencias

- La model card advierte explicitamente: "Not yet ear-checked by the owner", es decir, el autor aun no ha validado la calidad auditivamente por escucha humana.
- El CER se midio con un unico sistema STT (Scicom Tiny-Malaysian-STT) y sin ecualizacion; los valores de 0,0 no equivalen a una percepcion perfecta por parte de un oyente humano y pueden no generalizar con otros evaluadores.
- La etapa de sonido se entreno con un tope de 110 minutos (2.651 pasos), lo que sugiere un ajuste limitado y riesgo de inestabilidad prosodica no medida.
- Solo hay una voz (Yana) y es femenina; no hay variedad de hablantes.
- El modelo esta orientado a ingles, bahasa melayu y chino; no se declaran capacidades para castellano ni para otras lenguas, y el "rojak" documentado se refiere a la variante malasia/singapurense, no a variedades estandar de otros paises.
- La licencia Apache-2.0 cubre los pesos y el codigo de runtime, pero la model card advierte de posibles licencias upstream (por ejemplo CC BY-SA 4.0 para lexicos de Wiktionary o Hokkien, y CC BY 4.0 para fuentes de cantones); es necesario revisar `LICENSE` y `NOTICE` del repositorio GitHub antes de uso comercial.
- El repositorio de Hugging Face tiene tamano 0,0 GB y el propio fichero `yana_v1_int8.onnx` no esta en git (patron `*.onnx` ignorado segun la model card); conviene verificar la disponibilidad real del peso antes de integrarlo en produccion.
- La model card menciona una ruta local `D:\VoiceAITRaining\Yana\yana_v1\` como ubicacion del checkpoint, lo que sugiere que la publicacion puede estar incompleta o en estado provisional.
- Riesgo de alucinacion o artefactos acusticos: no se documenta; no obstante, al no haber validacion auditiva, deben realizarse pruebas de escucha en produccion.
- El control de ecualizacion `--eq match` esta ajustado a 120 clips retenidos de la propia voz, por lo que puede degradar con textos o estilos fuera de esa distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio:
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/01_BM.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/02_EN_LOCAL.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/03_ZH_MY.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/04_MIX_EN_BM.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/05_MIX_ZH_EN.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/06_MIX_ZH_BM.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/07_MIX_TRI.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/08_BUS.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/09_EN_LOCAL.wav
  - https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1/resolve/main/samples/10_ZH_MY.wav
