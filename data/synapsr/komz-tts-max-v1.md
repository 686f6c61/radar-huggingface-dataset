# Synapsr/komz-tts-max-v1

## Resumen

Komz-TTS Max v1 es un modelo de síntesis de voz (text-to-speech) especializado en bretón, desarrollado por Synapsr como parte de la suite Komz de tecnologías del habla para esta lengua. Se construye mediante ajuste fino supervisado completo (SFT) y un posterior "Diamond Studio Polish" sobre el modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base, una arquitectura de 1.928 millones de parámetros con códec de audio a 24 kHz y 12 Hz de tasa de frames. El modelo resuelve un problema concreto y poco atendido: la síntesis de voz de calidad de estudio para una lengua minoritaria con escasa representación en los sistemas TTS comerciales.

La propuesta diferencial es doble. Por un lado, ofrece clonación de voz zero-shot con tan solo 3-8 segundos de audio de referencia, tanto mediante embeddings x-vector como mediante aprendizaje en contexto (ICL), y permite clonar una voz francesa para que hable bretón conservando su timbre. Por otro, incorpora control nativo de los cinco dialectos tradicionales del bretón (KLTG: Kerneveg, Leoneg, Tregerieg, Gwenedeg y estándar Peurunvan) mediante tokens de idioma dedicados. A ello se suma un front-end de normalización que convierte fechas, horas, temperaturas y cantidades monetarias al sistema vigesimal bretón.

El modelo es relevante ahora porque demuestra que un backbone TTS multilingüe de tamaño medio (1.7B) puede adaptarse a una lengua de bajos recursos hasta alcanzar una puntuación compuesta de 86,3 sobre 100 en el benchmark propio del autor, frente a los 69,2 del modelo base sin ajustar. Se publica bajo licencia Apache-2.0, lo que facilita su uso comercial y su integración en productos de accesibilidad, medios locales o preservación lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TTS basada en Qwen3-TTS-12Hz-1.7B-Base, con códec de audio a 24 kHz y 12 Hz de tasa de frames |
| Parametros totales | 1.928.677.440 (1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de clonación de 3-8 s de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bretón (br) y francés (fr); el bretón incluye variantes dialectales Kerneveg, Leoneg, Tregerieg y Gwenedeg |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-TTS-12Hz-1.7B-Base, un sistema TTS neuronal con códec de audio a 24 kHz y 12 Hz, y conserva íntegro el codificador de hablante (speaker_encoder) con `tts_model_type = "base"`, lo que habilita tanto la clonación por x-vector como por ICL. Sobre esta base se aplicó un ajuste fino supervisado completo (Stage 1) con 66 horas de audio en bretón y francés hasta el paso 4000, seguido de una fase de refinamiento denominada Diamond Studio Polish (Stage 2) orientada a la calidad de estudio. El entrenamiento incluyó además un pool de ensayo de 42 hablantes de estudio franceses a 24 kHz para habilitar la clonación cruzada FR→BR.

La innovación técnica más destacable es la incorporación de tokens de idioma dedicados dentro de `config.json` para cada dialecto bretón (`breton` 2080, `breton_kerneveg` 2081, `breton_leoneg` 2082, `breton_tregerieg` 2083, `breton_gwenedeg` 2084, además de `french` 2061 y `Auto`), inicializados de forma cálida. Se incluye asimismo un front-end de normalización (`breton_tts_norm.py`) que traduce expresiones numéricas, fechas, horas, temperaturas, velocidades, porcentajes e importes en euros al bretón hablado con base vigesimal (por ejemplo, 2026 → "daou vil c'hwec'h warn-ugent"). No se detalla en la información disponible la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz de calidad de estudio a 24 kHz para bretón y francés.
- Clonación de voz zero-shot con prompts de 3-8 segundos, en modo x-vector e ICL.
- Clonación cruzada de francés a bretón: una voz francesa puede hablar bretón idiomático conservando su timbre (SECS de 0,849).
- Control nativo de dialectos bretones (Peurunvan, Kerneveg, Leoneg, Tregerieg, Gwenedeg) mediante tokens de idioma.
- Normalización de números en base 20, fechas, horas, temperaturas, velocidades, porcentajes e importes en euros al bretón hablado.
- Manejo de mutaciones iniciales y trampas fonéticas del bretón (`c'h`, nasales), con WER reducido frente al baseline.
- Soporte de prosodia y diálogo (categoría evaluada en el benchmark del autor).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del prompt de clonación.

## Casos de uso

- Preservación y revitalización lingüística: generar audiolibros, materiales didácticos y contenido divulgativo en bretón con voces naturales, aprovechando el control dialectal para representar las distintas variantes regionales.
- Medios de comunicación locales: producción de boletines radiofónicos y podcasts en bretón con voces de estudio clonadas a partir de locutores existentes, manteniendo la identidad sonora de la emisora.
- Accesibilidad: lectura en voz alta de contenidos web, documentos y aplicaciones para hablantes de bretón con discapacidad visual, con la ventaja de una licencia Apache-2.0 que permite integrarlo en productos comerciales.
- Doblaje y localización: clonar la voz de un actor francés para que interprete diálogos en bretón conservando su timbre, útil en animación, videojuegos o documentales dirigidos al mercado bretón.
- Asistentes de voz y sistemas de atención telefónica: integrar el modelo en pipelines de IVR o asistentes domésticos que respondan en bretón, con la normalización vigesimal resolviendo la lectura de cifras, fechas y precios.
- Educación y aprendizaje de idiomas: generar ejercicios de pronunciación y dictados en las distintas variantes dialectales, permitiendo al alumnado comparar Peurunvan con Kerneveg, Leoneg, Tregerieg o Gwenedeg.
- Señalización y anuncios públicos: producir avisos de transporte, meteorología o emergencias en bretón con pronunciación correcta de números y unidades, gracias al front-end de normalización incluido.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el Komz Voice Breton Gold Suite v1 (60 frases, voz de estudio no vista), evaluados en bucle cerrado con ASR `Synapsr/komz-pro-v3`, similitud de hablante WeSpeaker ResNet34-LM y DNSMOS P.835. Ninguno de los valores está verificado de forma independiente.

| Configuracion | Puntuacion compuesta | WER | CER | SECS | DNSMOS OVRL / BAK |
|---|---|---|---|---|---|
| Baseline preentrenado (Qwen3-TTS-1.7B-Base, Auto) | 69,2 / 100 | 30,34% | 12,23% | 0,822 | 3,32 / 4,14 |
| Stage 1 Full SFT (66 h, paso 4000) | 83,1 / 100 | 12,06% | 4,44% | 0,821 | 3,27 / 4,03 |
| Stage 2 Diamond Polish (x-vector, t=0,7) | 84,6 / 100 | 10,29% | 3,85% | 0,817 | 3,27 / 4,06 |
| Stage 2 Diamond Polish + ICL (t=0,45, recomendado) | 86,3 / 100 | 11,39% | 3,99% | 0,826 | 3,35 / 4,14 |

Desglose por categoría lingüística (10 frases por categoría):

| Categoria | WER baseline | WER Stage 2 x-vec | WER Stage 2 ICL | CER (ICL) | DNSMOS OVRL |
|---|---|---|---|---|---|
| Noticias estándar | 24,8% | 5,9% | 7,0% | 1,5% | 3,37 |
| Dialectos KLTG | 27,3% | 6,3% | 7,0% | 4,4% | 3,39 |
| Prosodia y diálogo | 31,1% | 14,0% | 10,0% | 2,4% | 3,38 |
| Mutaciones iniciales | 26,8% | 10,1% | 13,1% | 3,3% | 3,33 |
| Trampas fonéticas (`c'h`, nasales) | 41,4% | 10,5% | 13,2% | 3,7% | 3,26 |
| Números base 20 y unidades | 30,6% | 14,9% | 17,9% | 8,6% | 3,39 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,5 GB en safetensors (1,92B parámetros). En precisión nativa (fp16/bf16) se estiman en torno a 4 GB de pesos, más overhead del códec y del codificador de hablante; las cifras exactas de VRAM en producción no están disponibles.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una GPU con 8-16 GB de VRAM debería ser suficiente para inferencia en fp16, pero el autor no publica requisitos oficiales.
- Cabe en GPU de consumo: probable por el tamaño de pesos (4,5 GB), aunque no confirmado por el autor.
- Opciones de despliegue: la librería indicada es `qwen-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son habituales para modelos TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos TTS de otras familias en la información disponible. La comparación interna aportada por el autor es frente al backbone base:

| Modelo | Parametros | Idiomas | Clonacion | Licencia | Puntuacion compuesta (benchmark del autor) |
|---|---|---|---|---|---|
| Komz-TTS Max v1 | 1,92B | br, fr | Zero-shot (x-vector e ICL) | Apache-2.0 | 86,3 / 100 |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | multilingüe (no detallado) | no disponible | no disponible | 69,2 / 100 |
| Alternativas TTS multilingües de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor y están marcados como no verificados; no hay evaluación independiente.
- El modelo está especializado en bretón y francés; su rendimiento en otras lenguas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación en la pronunciación de palabras poco frecuentes, topónimos o neologismos, especialmente en las variantes dialectales con menos datos (Gwenedeg muestra el WER más alto en las demos, 17,9%).
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; aunque la licencia es Apache-2.0, es responsabilidad del integrador aplicar controles de consentimiento y marcas de agua.
- La clonación cruzada FR→BR presenta un WER más elevado (23,1% en la demo), por lo que la inteligibilidad puede resentirse con voces de referencia muy alejadas del dominio de entrenamiento.
- La normalización vigesimal cubre números, fechas, horas y unidades, pero la categoría de números base 20 sigue siendo la de peor WER (17,9% en ICL), lo que indica margen de mejora.
- No se documentan sesgos demográficos ni de género en las voces de entrenamiento; el pool de estudio francés de 42 hablantes puede no ser representativo.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación por parte de la comunidad.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-tts-max-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- ASR usado en la evaluación: https://huggingface.co/Synapsr/komz-pro-v3
- Familia STT Komz: https://huggingface.co/Synapsr/komz-max-v4, https://huggingface.co/Synapsr/komz-pro-v4, https://huggingface.co/Synapsr/komz-mini-v4
- Front-end de normalización: `breton_tts_norm.py` (incluido en el repositorio)
- Demos de audio: `demos/01_standard_studio_opab.wav`, `demos/02_base20_numbers_meteo.wav`, `demos/03_kerneveg_bro_gerne.wav`, `demos/04_leoneg_bro_leon.wav`, `demos/05_tregerieg_kreiz_breizh.wav`, `demos/06_gwenedeg_bro_gwened.wav`, `demos/07_crosslingual_FR_to_BR_xvec.wav` (incluidos en el repositorio)
