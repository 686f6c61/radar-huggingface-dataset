# Synapsr/komz-tts-mini-v2

## Resumen

Komz-TTS Mini v2 es un modelo de síntesis de voz (text-to-speech) y clonación de voz zero-shot especializado en bretón (`br`), desarrollado por Synapsr. Se trata de un destilado de un modelo profesor de 24 capas y 316M de parámetros, reducido a una arquitectura de 6 capas FlowLM sobre el VAE Mimi de 24 kHz de Kyutai, con aproximadamente 100M de parámetros totales (109.502.146 según los pesos en safetensors) empaquetados en un único fichero de 418 MB. Su propuesta de valor es clara: inferencia en tiempo real sobre CPU pura y dispositivos edge, sin necesidad de GPU.

El modelo parte de `kyutai/pocket-tts` como base y añade un tokenizador Unigram nativo de bretón de 4.000 tokens con una cobertura de caracteres del 99,99%. Incorpora además una fase de destilación que integra el classifier-free guidance (CFG 2.0) del profesor en una única pasada de inferencia con `cfg=1.0`, lo que reduce el coste computacional a la mitad sin degradar la calidad según los datos declarados por el autor.

Es relevante porque cubre una lengua de bajos recursos como el bretón con un modelo desplegable en hardware modesto (4 hilos de CPU a 4,41× tiempo real), algo poco habitual en TTS neuronales de calidad studio. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: FlowLM de 6 capas + VAE Mimi de 24 kHz (encoder/decoder continuo de 32 dimensiones) |
| Parametros totales | 109.502.146 (~100M reportados por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tokenizador de 4.000 tokens; longitud de secuencia no especificada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp32/fp16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Bretón (`br`) exclusivamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (fichero único `model.safetensors`, 418 MB) + `tokenizer.json` + `config.yaml` |

## Arquitectura y entrenamiento

La arquitectura combina un FlowLM de 6 capas (modelo de flujo para generación de latentes de audio) con el VAE Mimi de Kyutai a 24 kHz, que incluye un encoder y un decoder continuo de 32 dimensiones. El modelo es un destilado del profesor bretón de 24 capas y 316M de parámetros del propio autor, con el CFG 2.0 del profesor plegado en una inferencia de una sola pasada con `cfg=1.0`. El resultado es un estudiante de ~100M parámetros que, según los datos declarados, iguala o supera ligeramente al profesor en la suite de evaluación.

El entrenamiento se realizó sobre el corpus Emilia-Breizh v2: 118,30 horas de bretón único a 24 kHz procedente de 372 voces verificadas con WeSpeaker, incluyendo 47,29 horas de habla studio-grade y cobertura de todos los dialectos KLTG. El pipeline incluyó alineamiento a nivel de palabra de 48.566 clips (99,91% de éxito) con `Synapsr/komz-pro-v3`, empaquetados en 28.699 pistas multi-frase del mismo hablante (117,0 h, 14,68 s de media). El tokenizador es un Unigram nativo de 4.000 tokens con 99,99% de cobertura de caracteres. No se documenta en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Síntesis de voz (TTS) en bretón a 24 kHz con salida limpia tipo studio (DNSMOS OVRL 3,26 / BAK 4,08).
- Clonación de voz zero-shot a partir de un prompt de 3-5 segundos de un hablante bretón (SECS 0,805 sobre voz studio no vista).
- Inferencia en tiempo real sobre CPU pura: 4,41× tiempo real con 4 hilos (RTF 0,227) y ~100× tiempo real en GPU de consumo.
- Estabilidad de ritmo y EOS: 100% de estabilidad de cadencia declarada por el autor.
- Cobertura dialectal KLTG (Kerne, Leon, Treger, Gwened) y de mutaciones iniciales del bretón.
- Normalización de texto específica para bretón incluida en el repo (`breton_tts_norm`).
- No soporta tool calling, function calling, agentes, visión ni audio de entrada más allá del prompt de voz.
- Capacidad multilingüe: no disponible; el modelo es monolingüe en bretón.

## Casos de uso

- Accesibilidad y lectura de contenidos en bretón: convertir artículos, noticias o documentación a audio en tiempo real sobre CPU, adecuado para servidores sin GPU y para integración en lectores de pantalla.
- Preservación lingüística y archivo sonoro: generar locuciones de material educativo y corpus en bretón con voces sintéticas anonimizadas, evitando depender de hablantes reales para cada grabación.
- Asistentes de voz embebidos en dispositivos edge: el modelo corre a 4,41× tiempo real con 4 hilos de CPU y 418 MB de pesos, lo que permite desplegarlo en mini-PC, Raspberry Pi de gama alta o móvil sin acelerador.
- Doblaje y localización de contenido audiovisual al bretón: clonación zero-shot de una voz de referencia de 3-5 s para mantener consistencia de timbre en series de clips, con SECS de 0,805.
- Señalización y anuncios públicos en Bretaña: generación de avisos de transporte o megafonía con pronunciación correcta de topónimos y números en base 20, aunque conviene revisar los casos de números y trampas fonéticas (`c'h`, nasales) por su mayor WER.
- Investigación en TTS de bajos recursos: servir como modelo base destilado y reproducible para experimentos de destilación, cuantización o adaptación a otras lenguas minorizadas, con licencia CC-BY-4.0.
- Pruebas de integración en pipelines CI/CD de audio: por su tamaño reducido y velocidad en CPU, permite ejecutar tests de regresión de TTS en runners estándar sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Komz Voice Breton Gold Suite v1, 60 frases con voz studio no vista:

| Metrica | Komz-TTS Mini v2 (6L, cfg=1.0) | Profesor 24L (cfg=2.0) |
|---|---|---|
| Parametros / tamano | 100M / 418 MB | 316M / 1,3 GB |
| Velocidad | 4,41× RT en 4 hilos CPU (RTF 0,227); ~100× en GPU | ~17-35× RT en GPU |
| Composite Score | 84,2 / 100 | 83,5 / 100 |
| WER (round-trip) | 9,94% | 10,04% |
| CER (round-trip) | 4,08% | 3,92% |
| SECS (similitud de hablante) | 0,805 | 0,798 |
| DNSMOS OVRL | 3,262 | 3,24 |
| DNSMOS BAK | 4,078 | 4,05 |

Desglose por categoría lingüística (WER del Mini / CER / DNSMOS OVRL):

| Categoria (10 frases) | WER | CER | DNSMOS OVRL |
|---|---|---|---|
| Noticias estándar | 6,1% | 2,5% | 3,19 |
| Dialectos KLTG | 6,8% | 2,6% | 3,27 |
| Prosodia y diálogo | 7,1% | 3,3% | 3,34 |
| Mutaciones iniciales | 8,9% | 2,3% | 3,29 |
| Trampas fonéticas (`c'h`, nasales) | 16,4% | 5,8% | 3,19 |
| Números base 20 y unidades | 14,4% | 8,0% | 3,29 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en GPU el modelo ocupa menos de 1 GB en fp32 (418 MB de pesos más activaciones).
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) para alcanzar ~100× tiempo real; no es necesario A100/H100.
- CPU: funciona a 4,41× tiempo real con 4 hilos; se recomienda al menos 4 núcleos modernos y 2 GB de RAM libre.
- Cabe en GPU de consumo y en dispositivos edge (móvil, Raspberry Pi de gama alta) por su tamaño de 418 MB.
- Opciones de despliegue: librería `pocket-tts` (referencia oficial en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF 0,227 en CPU de 4 hilos; ~100× tiempo real en GPU de consumo según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Komz-TTS Mini v2 | ~100M | prompt de voz de 3-5 s | Bretón | CC-BY-4.0 | CPU/edge, `pocket-tts` |
| Profesor bretón 24L (Synapsr) | 316M | prompt de voz de 3-5 s | Bretón | no disponible | GPU preferente |
| `kyutai/pocket-tts` (base) | no disponible | no disponible | no disponible | no disponible | CPU/edge |

No se dispone en la información proporcionada de comparativas con otros sistemas TTS multilingües (XTTS, Bark, Piper) ni de sus métricas en bretón, por lo que la comparación cuantitativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Modelo monolingüe en bretón: no genera otros idiomas ni acepta texto en castellano, francés o inglés de forma fiable.
- WER elevado en trampas fonéticas (`c'h`, nasales, 16,4%) y en números en base 20 (14,4%): requiere revisión humana en contextos con cifras o fonética compleja.
- La clonación de voz zero-shot plantea riesgos de suplantación de identidad y uso fraudulento; el autor anonimiza las demos, pero no se documentan mecanismos de marca de agua ni filtros de consentimiento en el modelo.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse como indicativos hasta replicación independiente.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero obliga a mantener la cadena de atribución hacia `kyutai/pocket-tts` y Synapsr; conviene revisar las condiciones del modelo base.
- Riesgo de alucinación acústica y de artefactos en textos largos o fuera de dominio; el autor declara 100% de estabilidad EOS, pero no hay validación externa.
- No se documentan variantes cuantizadas ni soporte en frameworks de despliegue estándar (vLLM, TGI), lo que limita la integración en infraestructuras existentes.
- Sesgos potenciales derivados del corpus Emilia-Breizh v2 (372 voces, 47,29 h studio): la representación dialectal y de género puede no ser equilibrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-tts-mini-v2
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio del pipeline de alineamiento: https://huggingface.co/Synapsr/komz-pro-v3
- Librería `pocket-tts`: no disponible como enlace directo en la información proporcionada
- Demos de audio: rutas relativas dentro del repo (`demos/01_mini_standard_news.wav` a `demos/06_mini_prosody_dialogue.wav`)
