# Synapsr/komz-tts-mini-v1

## Resumen

Komz-TTS Mini v1 es un modelo de síntesis de voz (text-to-speech) y clonación de voz zero-shot especializado en bretón (`br`), desarrollado por Synapsr. Se trata de un destilado de un modelo profesor de 24 capas del mismo autor, reducido a una arquitectura de 6 capas FlowLM sobre el codificador/decodificador Mimi de 24 kHz de Kyutai, con un total de aproximadamente 109,5 millones de parámetros y un único fichero `safetensors` de 418 MB. Su propuesta de valor es clara: TTS neuronal de calidad de estudio que corre en tiempo real sobre CPU pura y dispositivos edge, sin GPU.

El modelo parte de `kyutai/pocket-tts` como base y se afina sobre un corpus específico de bretón (Emilia-Breizh v1, 63,03 horas) con un tokenizador Unigram nativo de 4.000 tokens y cobertura de caracteres del 99,991%. La innovación principal es la consolidación del classifier-free guidance (CFG 2.0) del profesor en una única pasada de inferencia (`cfg=1.0`), lo que elimina la duplicación de cómputo típica de la decodificación guiada y permite alcanzar un RTF de 0,465 (2,15× tiempo real) con solo 4 hilos de CPU.

Es relevante ahora porque cubre un nicho poco atendido: lenguas minoritarias con fonética compleja (mutaciones iniciales, dígrafos como `c'h`, sistema numeral en base 20) y despliegue en hardware modesto. Frente al profesor de 316M de parámetros, el estudiante de 100M iguala o supera la puntuación compuesta (81,8 frente a 81,5) con un tercio del tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: FlowLM de 6 capas + VAE Mimi de 24 kHz (encoder/decoder continuo de 32 dimensiones) |
| Parametros totales | 109.502.146 (~100M según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | Bretón (`br`) |
| Licencia | CC-BY-4.0 (derivada de `kyutai/pocket-tts`) |
| Formato de pesos | `safetensors` (fichero único `model.safetensors`, 418 MB) + `tokenizer.json` (Unigram, 4.000 tokens) |
| Frecuencia de muestreo | 24 kHz |
| Tamano del repo | 0,4 GB |
| Libreria | `pocket-tts` |
| Modelo base | `kyutai/pocket-tts` |

## Arquitectura y entrenamiento

La arquitectura combina un FlowLM de 6 capas (destilado del profesor de 24 capas) con el VAE Mimi de Kyutai a 24 kHz, que aporta un encoder y decoder continuo de 32 dimensiones. El pipeline de inferencia usa `sampler_decode_steps=1`, `temp=0.3`, `eos_threshold=-4.0` y `noise_clamp=None`, con el CFG de 2.0 del profesor "horneado" en una sola pasada (`cfg=1.0`). Esto es lo que permite el rendimiento en CPU: se evita duplicar el forward pass que exigiría el guidance clásico.

El entrenamiento se realizó sobre Emilia-Breizh v1: 32.689 clips de bretón alineados a nivel de palabra con `Synapsr/komz-pro-v3`, empaquetados en 16.008 pistas multi-frase del mismo hablante (63,03 horas, duración media 14,2 s) y verificadas con WeSpeaker en 222 voces. Se entrenó un tokenizador Unigram nativo de 4.000 tokens con 99,991% de cobertura de caracteres. La model card no detalla el uso de RLHF o DPO; el proceso descrito es destilación supervisada desde el profesor.

## Capacidades

- Síntesis de voz en bretón a 24 kHz con salida limpia de estudio (DNSMOS OVRL 3,271, BAK 4,079).
- Clonación de voz zero-shot a partir de un prompt de 3–5 segundos de hablante (SECS 0,802 sobre voz de estudio no vista).
- Inferencia en tiempo real sobre CPU: RTF 0,465 con 4 hilos (2,15× tiempo real); 96× tiempo real en RTX 5080.
- Manejo de fonética bretona compleja: mutaciones iniciales, dígrafo `c'h`, nasales, prosodia de diálogo y numerales en base 20.
- Normalización de texto específica para bretón incluida en el repo (`breton_tts_norm`).
- Estabilidad de ritmo y EOS declarada al 100% en la benchmark del autor.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente TTS.

## Casos de uso

- Lectura de noticias y boletines radiofónicos en bretón: el modelo obtiene su mejor WER en la categoría "Standard News" (7,2%), por lo que es adecuado para generar locuciones de actualidad con prosodia neutra a partir de texto plano.
- Accesibilidad para hablantes de bretón: conversión de documentos, webs o comunicaciones administrativas a audio en tiempo real sobre CPU, sin necesidad de infraestructura GPU, lo que abarata el despliegue en servidores modestos.
- Preservación y aprendizaje del idioma: clonación de voces de hablantes nativos (3–5 s de muestra) para materiales didácticos, con la advertencia de obtener consentimiento explícito del hablante.
- Asistentes de voz embebidos en dispositivos edge o móviles: el modelo cabe en 418 MB y corre a 2,15× tiempo real con 4 hilos de CPU, lo que permite integrarlo en hardware sin acelerador.
- Doblaje y audiolibros en bretón: generación de pistas de 24 kHz con calidad de estudio (DNSMOS OVRL 3,27) y control de hablante mediante prompt de voz, útil para producciones de audio de bajo presupuesto.
- Pruebas de pronunciación y evaluación lingüística: la suite de evaluación por categorías (mutaciones, numerales base 20, trampas fonéticas) sirve como banco de pruebas para comparar sistemas TTS en bretón.
- Señalización y anuncios automatizados en transporte o espacios públicos: latencia baja en CPU y salida limpia permiten generar avisos de forma dinámica sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Komz Voice Breton Gold Suite v1, 60 frases con voz de estudio no vista:

| Metrica | Komz-TTS Mini v1 (6L, cfg=1.0) | Profesor 24L (cfg=2.0) |
|---|---|---|
| Parametros / tamano | 100M / 418 MB | 316M / 1,3 GB |
| Velocidad | 2,15× tiempo real en 4 hilos CPU (RTF 0,465); 96× en GPU | 35× tiempo real en GPU |
| Puntuacion compuesta | 81,8 / 100 | 81,5 / 100 |
| WER round-trip | 12,16% | 11,80% |
| CER round-trip | 5,49% | 5,15% |
| SECS (similitud de hablante) | 0,802 | 0,797 |
| DNSMOS OVRL | 3,271 | 3,24 |
| DNSMOS BAK | 4,079 | 4,05 |

Desglose por categoria linguistica (WER del estudiante frente al profesor):

| Categoria (10 frases) | WER profesor | WER Mini | CER | DNSMOS OVRL |
|---|---|---|---|---|
| Standard News | 8,3% | 7,2% | 2,4% | 3,23 |
| Dialectes KLTG | 10,3% | 9,0% | 4,0% | 3,28 |
| Prosodia y dialogo | 12,2% | 12,7% | 5,9% | 3,32 |
| Mutaciones iniciales | 9,1% | 11,6% | 4,0% | 3,29 |
| Trampas foneticas (`c'h`, nasales) | 15,7% | 14,7% | 4,5% | 3,25 |
| Numeros base 20 y unidades | 15,2% | 17,8% | 12,2% | 3,26 |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el fichero de 418 MB más estados intermedios cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: RTX 5080 (96× tiempo real según el autor); cualquier GPU moderna de consumo (RTX 3060 en adelante) debería superar ampliamente el tiempo real, aunque no se publican cifras para esos modelos.
- CPU: funciona en tiempo real con 4 hilos (RTF 0,465); con menos hilos el RTF subiría y podría perder el tiempo real.
- Cabe en GPU de consumo y en dispositivos edge/móviles: el repo completo ocupa 0,4 GB.
- Opciones de despliegue: librería `pocket-tts` (con `soundfile` y `huggingface_hub` para descarga); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,15× tiempo real en CPU de 4 hilos; 96× tiempo real en RTX 5080. No se publican cifras de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion zero-shot | Despliegue CPU | Licencia |
|---|---|---|---|---|---|
| Komz-TTS Mini v1 | ~100M | Breton | Si (SECS 0,802) | Si, 2,15× tiempo real | CC-BY-4.0 |
| Komz-TTS Profesor 24L (Synapsr) | 316M | Breton | Si (SECS 0,797) | No documentado | No disponible |
| kyutai/pocket-tts (base) | No disponible | No disponible | Si (por diseno) | Si (orientado a edge) | No disponible |

No se dispone de datos publicados de otros sistemas TTS específicos de bretón en la informacion proporcionada, por lo que la comparativa se limita a los modelos de la propia familia y a la base Kyutai.

## Limitaciones y advertencias

- El modelo solo soporta bretón; no se ha entrenado ni evaluado para castellano ni otras lenguas.
- El WER round-trip global es del 12,16%, con un pico del 17,8% en números en base 20: los textos con cifras y unidades requieren revisión o normalización previa.
- Las mutaciones iniciales empeoran respecto al profesor (11,6% frente a 9,1% de WER), un punto debil conocido del destilado.
- Los benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); no hay evaluacion independiente.
- Riesgo de alucinacion acustica y de prosodia en textos fuera de dominio (dialectos no cubiertos, nombres propios, siglas).
- La clonacion de voz exige consentimiento explicito del hablante; el uso indebido puede vulnerar derechos de imagen y voz.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones heredadas de `kyutai/pocket-tts` antes de desplegar en produccion.
- No hay informacion sobre sesgos de hablante (el corpus cubre 222 voces verificadas, sin desglose demografico) ni sobre robustez ante ruido en el prompt de voz.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-tts-mini-v1
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Modelo profesor / alineador citado: https://huggingface.co/Synapsr/komz-pro-v3
- Demos de audio (rutas relativas al repo): `demos/01_mini_standard_news.wav`, `demos/02_mini_dialect_kltg.wav`, `demos/03_mini_mutations.wav`, `demos/04_mini_phonetics_ch.wav`, `demos/05_mini_prosody_dialogue.wav`, `demos/06_mini_base20_numbers.wav`
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
