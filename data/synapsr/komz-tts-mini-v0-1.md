# Synapsr/komz-tts-mini-v0.1

## Resumen

Komz-TTS Mini v0.1 es un modelo de síntesis de voz (text-to-speech) y clonación de voz zero-shot para bretón (`br`), desarrollado por Synapsr. Se trata de un destilado (student) de un modelo profesor de 24 capas del mismo autor, construido sobre la arquitectura Kyutai Pocket TTS: un FlowLM de 6 capas combinado con un VAE Mimi de 24 kHz. Con aproximadamente 100 millones de parámetros y un único fichero safetensors de 418 MB, el modelo está diseñado para inferencia en tiempo real sobre CPU y dispositivos edge, sin necesidad de GPU.

El modelo resuelve un problema concreto: la práctica inexistencia de sistemas TTS neuronales de calidad para una lengua de bajos recursos como el bretón, con una fonética particular (mutaciones iniciales, dígrafos como `c'h`, sistema numérico en base 20). Komz-TTS Mini incorpora un tokenizador Unigram nativo de 4.000 tokens con una cobertura de caracteres del 99,991%, y clona la voz a partir de una muestra de 3 a 5 segundos.

Su relevancia actual radica en la combinación de tamaño reducido, velocidad (RTF 0,465 sobre 4 hilos de CPU, es decir, 2,15 veces tiempo real sin GPU) y calidad de audio a 24 kHz, lo que lo hace desplegable en móvil o entornos sin acelerador hardware. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: FlowLM de 6 capas + VAE Mimi de 24 kHz (encoder y decoder continuos de 32 dimensiones) |
| Parametros totales | 109.502.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original; sin variantes GGUF publicadas) |
| Idiomas soportados | bretón (`br`) |
| Licencia | CC-BY-4.0 (derivada de kyutai/pocket-tts) |
| Formato de pesos | safetensors (fichero único `model.safetensors`, 418 MB) + `tokenizer.json` (Unigram, 4.000 tokens) + `config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai: un FlowLM de 6 capas que genera representaciones latentes continuas, acoplado a un VAE Mimi de 24 kHz que actúa como encoder y decoder de audio. La salida es audio a 24 kHz. El modelo es un destilado de un profesor de 24 capas (316 M de parámetros, 1,3 GB) del propio autor; la destilación incorpora el classifier-free guidance (CFG 2.0) del profesor en una única pasada de inferencia con `cfg=1.0`, lo que elimina la duplicación de cómputo típica de CFG y permite la velocidad de decodificación en CPU.

El corpus de entrenamiento es un conjunto multi-dialecto de estudio y voz en bretón de 63,0 horas, compuesto por 16.008 pistas multi-frase alineadas a nivel de palabra (14,2 s de media) y agrupadas en 222 clústeres de hablante. El pipeline partió de 32.689 clips alineados con `Synapsr/komz-pro-v3` y un tokenizador Unigram nativo de 4.000 tokens con 99,991% de cobertura de caracteres. No se detalla en la información disponible si hubo RLHF, DPO ni la composición exacta del dataset más allá de las cifras citadas.

## Capacidades

- Síntesis de voz en bretón a 24 kHz con calidad de estudio (DNSMOS P.835 OVRL 3,271 / BAK 4,079).
- Clonación de voz zero-shot a partir de un prompt de 3 a 5 segundos de un hablante (SECS 0,802 sobre voz de estudio no vista).
- Inferencia en tiempo real sobre CPU pura: RTF 0,465 con 4 hilos (2,15 veces tiempo real), y 96 veces tiempo real sobre RTX 5080.
- Manejo de fonética bretona específica: mutaciones iniciales, dígrafos `c'h`, nasales y sistema numérico en base 20.
- Estabilidad de ritmo y detección de fin de secuencia (EOS) declarada como 100% limpia.
- Normalización de texto específica para bretón incluida en el repositorio (`breton_tts_norm`).
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- **Locución de noticias y boletines en bretón**: el modelo obtiene su mejor WER en la categoría de noticias estándar (7,2%), por lo que es adecuado para generar lecturas de actualidades con una voz clonada de referencia.
- **Accesibilidad y lectura de pantalla en dispositivos móviles**: al ejecutarse a más de 2 veces tiempo real sobre 4 hilos de CPU y ocupar 418 MB, puede integrarse en aplicaciones Android/iOS para leer contenido en bretón sin conexión ni GPU.
- **Preservación y docencia del idioma**: la clonación zero-shot con 3-5 s de audio permite generar materiales didácticos con voces de referencia de distintos dialectos (KLTG incluido) para aprendizaje de pronunciación.
- **Sistemas de megafonía y anuncios en transporte público**: la baja latencia y el tamaño reducido permiten desplegar el modelo en hardware embebido para anuncios dinámicos en bretón con voces consistentes.
- **Doblaje y audiolibros de bajo coste**: la calidad DNSMOS OVRL 3,27 y la similitud de hablante 0,802 son suficientes para producción de audiolibros o doblaje de contenido divulgativo donde no se exige calidad de estudio broadcast.
- **Integración en asistentes de voz locales**: combinado con un ASR y un LLM en el mismo dispositivo edge, el modelo cierra el bucle de conversación en bretón sin salir del terminal.
- **Generación de voces sintéticas anonimizadas**: el propio autor usa prompts de voz sintética anonimizada en sus demos, lo que ilustra el caso de generar voces no identificables para pruebas o prototipado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Komz Voice Breton Gold Evaluation Suite v1, 60 frases con voz de estudio no vista:

| Metrica | Komz-TTS Mini v0.1 (6L, cfg=1.0) | Profesor 24L (cfg=2.0) |
|---|---|---|
| Composite Score | 81,8 / 100 | 81,5 / 100 |
| Round-Trip WER | 12,16% | 11,80% |
| Round-Trip CER | 5,49% | 5,15% |
| SECS (similitud de hablante) | 0,802 | 0,797 |
| DNSMOS P.835 OVRL | 3,271 | 3,24 |
| DNSMOS P.835 BAK | 4,079 | 4,05 |
| Parametros / tamano | 100 M / 418 MB | 316 M / 1,3 GB |
| Velocidad | 2,15x RT en 4 hilos CPU (RTF 0,465); 96x en RTX 5080 | 35x RT en GPU |

Desglose por categoría lingüística (WER del Mini / WER del profesor):

| Categoria | WER Mini | CER | DNSMOS OVRL |
|---|---|---|---|
| Noticias estándar | 7,2% | 2,4% | 3,23 |
| Dialectos KLTG | 9,0% | 4,0% | 3,28 |
| Prosodia y diálogo | 12,7% | 5,9% | 3,32 |
| Mutaciones iniciales | 11,6% | 4,0% | 3,29 |
| Trampas fonéticas (`c'h`, nasales) | 14,7% | 4,5% | 3,25 |
| Números base 20 y unidades | 17,8% | 12,2% | 3,26 |

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; en CPU el modelo ocupa aproximadamente 418 MB de pesos más el estado de inferencia. En GPU, la huella es inferior a 1 GB.
- **GPU recomendadas**: cualquier GPU con al menos 1 GB de memoria; el autor reporta 96 veces tiempo real sobre una RTX 5080. Una RTX 4090, A100 o H100 ofrecerían margen sobrado, aunque el modelo está pensado para CPU.
- **Consumer GPU**: cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU.
- **CPU**: funciona a 2,15 veces tiempo real con 4 hilos; es el escenario de despliegue principal junto con móvil y edge.
- **Opciones de despliegue**: librería `pocket-tts` (con `soundfile` y `huggingface_hub`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: RTF 0,465 en CPU de 4 hilos; 96 veces tiempo real en RTX 5080 según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Clonacion zero-shot | Licencia | Despliegue CPU |
|---|---|---|---|---|---|
| Komz-TTS Mini v0.1 | 109,5 M | bretón | Sí (3-5 s, SECS 0,802) | CC-BY-4.0 | Sí, 2,15x RT en 4 hilos |
| Profesor 24L de Synapsr | 316 M | bretón | Sí (SECS 0,797) | no disponible | No documentado |
| kyutai/pocket-tts (base) | no disponible | multilingüe (no detallado) | Sí | no disponible | Sí (arquitectura CPU-first) |

No se dispone de datos de benchmarks de `kyutai/pocket-tts` en la información proporcionada, por lo que la comparación cuantitativa con la base no es posible. Tampoco se han identificado en la información disponible otros modelos TTS específicos para bretón con los que comparar.

## Limitaciones y advertencias

- **Idioma único**: solo bretón (`br`); no se ha entrenado ni evaluado para castellano ni otras lenguas.
- **Números en base 20**: es la categoría con peor rendimiento (WER 17,8%, CER 12,2%), por lo que la lectura de cifras y fechas es el punto débil conocido.
- **Prosodia y diálogo**: WER del 12,7% en frases con prosodia compleja; puede producir errores en entonaciones de diálogo.
- **Riesgo de alucinación auditiva**: como todo TTS generativo, puede omitir, repetir o distorsionar palabras; el WER de ida y vuelta del 12,16% cuantifica ese riesgo.
- **Clonación de voz**: la similitud SECS de 0,802 es buena pero no perfecta; además, la clonación de voces reales plantea riesgos éticos y legales que el usuario debe gestionar (el autor usa voces sintéticas anonimizadas en sus demos).
- **Licencia CC-BY-4.0**: permite uso comercial con atribución, pero obliga a citar al autor y conservar el aviso de licencia; verificar la licencia de `kyutai/pocket-tts` como modelo base antes de un despliegue comercial.
- **Benchmarks no verificados**: todos los resultados del model-index están marcados como `verified: false`; proceden del propio autor y no de una evaluación independiente.
- **Ecosistema limitado**: depende de la librería `pocket-tts` y no cuenta con soporte en los runners de inferencia habituales (vLLM, TGI, llama.cpp), lo que complica el despliegue en infraestructura estándar.
- **Madurez**: versión v0.1.0 con 0 descargas y 0 likes en el momento de la consulta; sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-tts-mini-v0.1
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio de alineación citado: `Synapsr/komz-pro-v3` (referenciado en la model card; no se proporciona URL directa)
- Demos de audio: rutas relativas dentro del repositorio (`demos/01_mini_standard_news.wav`, `demos/02_mini_base20_meteo.wav`, `demos/03_mini_mutations.wav`, `demos/04_mini_phonetics_ch.wav`, `demos/05_mini_dialect_kltg.wav`, `demos/06_mini_prosody_dialogue.wav`)
- No se han encontrado en la información disponible papers, blogs ni repositorios adicionales.
