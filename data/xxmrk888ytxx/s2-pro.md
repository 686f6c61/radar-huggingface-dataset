# xXMRK888YTXx/s2-pro

## Resumen

Fish Audio S2 Pro es un modelo de texto a voz (text-to-speech, TTS) desarrollado por Fish Audio, publicado en el repositorio de Hugging Face bajo el identificador `xXMRK888YTXx/s2-pro`. Resuelve el problema de la síntesis de voz expresiva y controlable: además de generar audio inteligible, permite controlar de forma local y granular la prosodia, la emoción y el estilo mediante instrucciones en lenguaje natural incrustadas en el propio texto con sintaxis `[tag]`. Se entrenó con más de 10 millones de horas de audio en más de 80 idiomas.

Su relevancia actual radica en que combina una arquitectura Dual-Autoregressive (Dual-AR) con un códec de audio basado en RVQ (10 codebooks, ~21 Hz), lo que le permite heredar las optimizaciones de servicio nativas de LLM (batching continuo, KV cache paginada, RadixAttention) y ofrecer streaming de baja latencia (RTF 0,195 y ~100 ms hasta el primer audio en una H200). El sistema incluye pesos, código de fine-tuning y un motor de inferencia en streaming basado en SGLang. La licencia es de investigación y uso no comercial gratuito, con licencia comercial separada bajo petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con códec de audio RVQ (10 codebooks, ~21 Hz) y arquitectura Dual-Autoregressive (Dual-AR) |
| Parametros totales | 4.561.852.416 (~4,56 mil millones, según metadatos del Hub) |
| Parametros activos | Slow AR: 4B; Fast AR: 400M (arquitectura Dual-AR asimétrica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 80+ idiomas (Tier 1: ja, en, zh; Tier 2: ko, es, pt, ar, ru, fr, de; y decenas más: sv, it, tr, no, nl, cy, eu, ca, da, gl, ta, hu, fi, pl, et, hi, la, ur, th, vi, jw, bn, yo, sl, cs, sw, nn, he, ms, uk, id, kk, bg, lv, my, tl, sk, ne, fa, af, el, bo, hr, ro, sn, mi, yi, am, be, km, is, az, sd, br, sq, ps, mn, ht, ml, sr, sa, te, ka, bs, pa, lt, kn, si, hy, mr, as, gu, fo) |
| Licencia | fish-audio-research-license (uso de investigación y no comercial gratuito; uso comercial requiere licencia separada de Fish Audio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

S2 Pro se construye sobre un transformer decoder-only acoplado a un códec de audio basado en RVQ con 10 codebooks y una tasa de trama de aproximadamente 21 Hz. La pieza diferencial es la arquitectura Dual-Autoregressive: un componente Slow AR de 4B parámetros opera sobre el eje temporal y predice el codebook semántico principal, mientras que un componente Fast AR de 400M parámetros genera en cada paso temporal los 9 codebooks residuales restantes para reconstruir el detalle acústico fino. Este diseño asimétrico mantiene la inferencia eficiente sin sacrificar fidelidad de audio. Al ser estructuralmente isomorfo a un LLM autorregresivo estándar, hereda optimizaciones de servicio de SGLang: batching continuo, KV cache paginada, replay de CUDA graphs y prefix caching basado en RadixAttention.

El entrenamiento se realizó sobre más de 10 millones de horas de audio en más de 80 idiomas, combinando alineación mediante reinforcement learning con la arquitectura Dual-AR. El control inline se implementa mediante etiquetas `[tag]` de forma libre incrustadas en el texto, sin depender de un conjunto fijo de etiquetas predefinidas; el modelo soporta más de 15.000 etiquetas únicas. No se dispone en la información proporcionada de detalles sobre la composición exacta del dataset, el número de tokens de entrenamiento ni el uso de técnicas concretas de RLHF o DPO más allá de la mención a reinforcement learning alignment.

## Capacidades

- Generación de voz a partir de texto con control fino de prosodia y emoción mediante etiquetas inline de forma libre (`[whisper in small voice]`, `[professional broadcast tone]`, `[pitch up]`, etc.), con más de 15.000 etiquetas únicas soportadas.
- Etiquetas comunes de control: `[pause]`, `[emphasis]`, `[laughing]`, `[inhale]`, `[chuckle]`, `[tsk]`, `[singing]`, `[excited]`, `[interrupting]`, `[volume up]`, `[echo]`, `[angry]`, `[sigh]`, `[whisper]`, `[screaming]`, `[shouting]`, `[surprised]`, `[audience laughter]`, `[clearing throat]`, `[sad]`, entre otras.
- Generación multi-hablante y multi-turno (según la descripción del modelo).
- Streaming de baja latencia: RTF 0,195 y ~100 ms hasta el primer audio en una H200.
- Capacidad multilingüe amplia: 80+ idiomas, con niveles de calidad diferenciados (Tier 1: ja, en, zh; Tier 2: ko, es, pt, ar, ru, fr, de).
- Soporte de instruction-following en la generación de voz.
- No se menciona soporte de tool calling, function calling ni capacidades de visión o audio de entrada en la información disponible.

## Casos de uso

- Audiolibros y narración expresiva: el modelo permite insertar etiquetas de control a nivel de palabra para modular emoción, pausas y énfasis, lo que resulta adecuado para narraciones largas con cambios de tono y ritmo controlados sin regenerar el audio completo.
- Atención al cliente con voz sintética: la generación multi-turno y multi-hablante, junto con el streaming de ~100 ms hasta el primer audio, permite construir agentes de voz conversacionales con respuesta percibida casi instantánea.
- Doblaje y localización de contenidos: con 80+ idiomas y control de acento (`[with strong accent]`) y estilo, el modelo puede emplearse para adaptar guiones a múltiples mercados manteniendo marcas prosódicas específicas.
- Generación de voces para videojuegos y medios: las etiquetas de emoción y efectos (`[laughing]`, `[screaming]`, `[whisper]`, `[audience laughter]`) permiten producir variaciones de interpretación de un mismo personaje sin reentrenamiento.
- Accesibilidad y lectura de contenidos: convertir texto en audio con control de velocidad, volumen y pausas para usuarios con discapacidad visual o para consumo en movilidad.
- Prototipado de asistentes de voz en investigación: el motor de inferencia SGLang y el código de fine-tuning incluidos facilitan experimentos de ajuste fino y evaluación de prosodia en entornos de investigación no comerciales.
- Producción de podcasts y publicidad: el control de tono (`[professional broadcast tone]`) y de dinámica (`[volume up]`, `[low voice]`) permite generar locuciones con estilo profesional de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de rendimiento en producción sobre una única GPU NVIDIA H200:

| Metrica | Valor |
|---|---|
| Real-Time Factor (RTF) | 0,195 |
| Time-to-first-audio | ~100 ms |
| Throughput | 3.000+ tokens acústicos/s con RTF < 0,5 |
| Hardware de referencia | 1x NVIDIA H200 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,56 mil millones de parámetros totales y pesos en safetensors (tamaño del repo 11,0 GB), una estimación razonable en precisión completa ronda los 9-11 GB, y en cuantización de 8 bits o 4 bits podría reducirse sustancialmente, pero no se confirma en la información proporcionada.
- GPU recomendadas: la model card reporta métricas sobre NVIDIA H200; no se especifican otras GPU recomendadas.
- Cabe en consumer GPU: no se indica explícitamente; por el tamaño de parámetros podría ser viable en GPU de gama alta con suficiente VRAM, pero no está confirmado.
- Opciones de despliegue: motor de inferencia en streaming basado en SGLang (incluido en el release); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,195, ~100 ms hasta el primer audio y 3.000+ tokens acústicos/s en una H200 manteniendo RTF < 0,5.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (TTS con control inline y arquitectura Dual-AR) para establecer una comparativa cuantitativa. No disponible.

## Limitaciones y advertencias

- Licencia restrictiva: fish-audio-research-license permite uso de investigación y no comercial gratuito; el uso comercial requiere licencia separada de Fish Audio (contacto: business@fish.audio).
- El acceso al modelo está condicionado (gated): se exige aceptar no generar contenidos que violen DMCA o leyes locales, indicar país y fecha, y confirmar el uso exclusivamente no comercial.
- Riesgo de uso indebido en síntesis de voz: como todo modelo TTS, puede emplearse para suplantación de identidad o deepfakes; la licencia y el gate buscan mitigarlo, pero no lo eliminan técnicamente.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de LLM de texto; en TTS el riesgo equivalente es la generación de prosodia o contenido no solicitado, no documentado.
- Cobertura de idiomas desigual: la propia model card diferencia Tier 1, Tier 2 y "otros", lo que implica calidad variable según el idioma.
- Longitud de contexto no disponible: no se especifica la ventana máxima de entrada, lo que limita planificar usos con textos muy largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un despliegue muy reciente o poco adoptado; conviene verificar la reproducibilidad antes de usarlo en producción.
- No se detallan tipos de cuantización soportados ni opciones de despliegue alternativas a SGLang.

## Enlaces

- Hugging Face: https://huggingface.co/xXMRK888YTXx/s2-pro
- Technical Report (arXiv): https://arxiv.org/abs/2603.08823
- Technical Report (HF Papers): https://huggingface.co/papers/2603.08823
- GitHub (Fish Speech): https://github.com/fishaudio/fish-speech
- Playground: https://fish.audio
- Blog: https://fish.audio/blog/fish-audio-open-sources-s2/
- Licencia (LICENSE.md en el repo): https://huggingface.co/xXMRK888YTXx/s2-pro/blob/main/LICENSE.md
