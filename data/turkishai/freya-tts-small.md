# turkishai/freya-tts-small

## Resumen

FreyaTTS-small es un modelo de síntesis de voz (text-to-speech) en turco de 183,2 millones de parámetros, desarrollado por Freya (YC S25) y distribuido como espejo por la comunidad Turkish AI. Es el miembro abierto y autocontenible de la familia FreyaTTS, con licencia Apache 2.0 y pesos, código de inferencia y pipeline de entrenamiento publicados.

El modelo emplea una arquitectura de transformer de difusión con flow-matching condicional, no autorregresiva, que opera en el espacio latente congelado de AudioVAE2 (latentes de 64 dimensiones a 25 Hz) y decodifica a audio mono de 48 kHz. Es tokenizer-free a nivel de carácter: usa un vocabulario de 92 símbolos sin fonemizador ni G2P, lo que simplifica el pipeline de inferencia para turco.

Su relevancia radica en que ofrece una alternativa compacta y de código abierto para TTS en turco, un idioma con relativamente pocos modelos abiertos de calidad. Con 1,5 GB de VRAM en una RTX 4090 y un RTF de 0,10-0,11, es viable en hardware de consumo, y supera en precisión a modelos establecidos como XTTS-v2 y F5-TTS en el conjunto de evaluación Freya-TR-Eval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) condicional con flow-matching, no autorregresiva, ODE Euler de 32 pasos, sin CFG |
| Parametros totales | 183,2 millones (183.198.145) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FreyaTTS-small es un transformer de difusión con flow-matching condicional, no autorregresivo, que genera latentes de audio en el espacio de AudioVAE2 congelado (openbmb/VoxCPM2, Apache 2.0). El espacio latente tiene 64 dimensiones a 25 Hz, con codificación a 16 kHz y decodificación a 48 kHz. La generación se realiza mediante un ODE Euler de 32 pasos sin classifier-free guidance. La entrada es texto turco a nivel de carácter con un vocabulario de 92 símbolos, sin fonemizador ni G2P.

El entrenamiento se realizó desde cero sobre voz en turco, con una fase de preentrenamiento seguida de dos etapas de SFT (stage 1/2) orientadas a fijar la voz (voice lock) y cubrir enunciados cortos. El modelo produce una única voz objetivo y no soporta clonación de voz. El informe técnico se publica en arXiv:2607.09530.

## Capacidades

- Síntesis de voz en turco a partir de texto, con salida de audio mono a 48 kHz.
- Tokenización a nivel de carácter (92 símbolos), sin necesidad de fonemizador ni G2P.
- Generación no autorregresiva mediante flow-matching con 32 pasos de ODE Euler.
- Voz única fija (single target speaker); no soporta clonación de voz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe limitada al turco según los metadatos del modelo.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo sintetiza respuestas de voz para agentes conversacionales con una latencia baja (TTFT de ~0,5 s en RTX 4090), adecuado para interacciones en tiempo real.
- Sistemas de lectura de texto (screen readers) para aplicaciones en turco: su bajo consumo de VRAM (1,5 GB) permite integrarlo en equipos de escritorio o portátiles con GPU de consumo.
- Generación de audiolibros y contenido narrado en turco: la salida a 48 kHz ofrece calidad suficiente para producción de audio, y el RTF de 0,10-0,11 permite procesar texto largo en tiempos reducidos.
- Integración en asistentes de voz embebidos: el modelo puede ejecutarse en CPU de portátiles Apple M3 (RTF 0,70 en fp32, ~0,12 con Core ML), lo que lo hace viable en dispositivos sin GPU dedicada.
- Prototipado de productos de voz para el mercado turco: al ser Apache 2.0 y publicarse pesos, código y pipeline de entrenamiento, permite ajustes y despliegues autocontenidos sin dependencias comerciales.
- Evaluación comparativa de TTS en turco: sirve como línea base abierta para investigaciones sobre síntesis de voz en turco, con un conjunto de evaluación público (Freya-TR-Eval).

## Benchmarks y rendimiento

Evaluación en Freya-TR-Eval:

| Metrica | FreyaTTS-small | XTTS-v2 | F5-TTS |
|---|---|---|---|
| WER | 8,0 % | 11,1 % | 24,3 % |
| CER | 3,0 % | no disponible | no disponible |

FreyaTTS-small ocupa la tercera posición de 7 entre modelos TTS turcos abiertos de menos de 1B de parámetros en Freya-TR-Eval.

Rendimiento de inferencia:

| Plataforma | RTF | TTFT | VRAM | Notas |
|---|---|---|---|---|
| RTX 4090 | 0,10-0,11 | ~0,5 s | 1,5 GB | 9,4 audio-s/s con concurrencia 4 |
| Apple M3 (CPU) | 0,70 (fp32) | no disponible | no disponible | ~0,12 extremo a extremo con Core ML |

Según el autor, es aproximadamente 3,2 veces más rápido en RTF y usa 3,7 veces menos VRAM que VoxCPM2 (2B).

## Requisitos de hardware

- VRAM estimada para inferencia: 1,5 GB en RTX 4090 según el autor.
- GPU recomendadas: RTX 4090 (datos medidos); no se especifican otras GPU, aunque por el tamaño del modelo (183M) es probable que quepa en GPU de consumo de gama media.
- Cabe en GPU de consumo: sí, con 1,5 GB de VRAM en RTX 4090.
- Opciones de despliegue: librería `freyatts` (Python) con `FreyaTTS.from_pretrained`; exportación a Core ML en Apple silicon; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,10-0,11 y TTFT ~0,5 s en RTX 4090; 9,4 audio-s/s con concurrencia 4; RTF 0,70 en CPU Apple M3 (fp32) y ~0,12 extremo a extremo con Core ML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Freya-TR-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreyaTTS-small | 183,2M | no disponible | 8,0 % | Apache 2.0 | Pesos abiertos |
| XTTS-v2 | no disponible | no disponible | 11,1 % | no disponible en la informacion | no disponible en la informacion |
| F5-TTS | no disponible | no disponible | 24,3 % | no disponible en la informacion | no disponible en la informacion |
| VoxCPM2 | 2B | no disponible | no disponible | Apache 2.0 (AudioVAE2) | Pesos abiertos |

FreyaTTS-small es más pequeño y rápido que VoxCPM2 (3,2x en RTF y 3,7x menos VRAM) y obtiene mejor WER que XTTS-v2 y F5-TTS en el conjunto de evaluación turco del autor. No se dispone de datos de contexto ni de licencia de XTTS-v2 y F5-TTS en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; en TTS el riesgo se manifiesta como errores de pronunciación o artefactos de audio, reflejados en el WER/CER de 8,0 %/3,0 %.
- Limitaciones de contexto o idioma: solo turco; no soporta otros idiomas según los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe citar el repositorio original (freyavoice/freya-tts-small) y no el espejo.
- Caveats para producción: voz única sin clonación; el modelo grande de producción (FreyaTTS-large) no es de pesos abiertos y requiere contacto comercial; no se documentan opciones de cuantización ni soporte en frameworks de despliegue estándar (vLLM, llama.cpp, Ollama, TGI).
- El repositorio es un espejo de la comunidad Turkish AI; el mantenimiento y las actualizaciones dependen del repositorio original.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/turkishai/freya-tts-small
- Hugging Face (original): https://huggingface.co/freyavoice/freya-tts-small
- Repositorio GitHub: https://github.com/freyavoiceai/FreyaTTS
- Conjunto de evaluación: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- AudioVAE2 (VoxCPM2): https://huggingface.co/openbmb/VoxCPM2
- Informe técnico (arXiv): https://arxiv.org/abs/2607.09530
- Sitio del desarrollador: https://freyavoice.ai
