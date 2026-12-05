# touati-kamel/Hadra-TTS-kokoro

## Resumen

Hadra-TTS Kokoro 82M es un modelo de síntesis de voz (text-to-speech) en código abierto adaptado específicamente al dariya argelino (الدارجة الجزائرية), la variedad dialectal árabe hablada en Argelia. Lo desarrolla el usuario touati-kamel y se construye como un fine-tuning del modelo base hexgrad/Kokoro-82M, una arquitectura StyleTTS2 con vocoder iSTFTNet de 82 millones de parámetros. El modelo resuelve el problema de la escasez de sistemas TTS de calidad para dialectos árabes magrebíes, que habitualmente quedan fuera de los modelos multilingües convencionales centrados en árabe estándar.

El modelo incorpora tres personas vocales diferenciadas (kahwa, rawi y loubna) condicionadas sobre corpus de audio argelino auténtico, y presta especial atención a la fonología regional: consonantes faríngeas (ع, ح), oclusiva uvular /q/, oclusiva velar sonora /ɡ/ y el fenómeno de code-switching con francés, muy habitual en el habla argelina cotidiana. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y el repositorio ocupa 0,7 GB.

Con 145 descargas y creado en noviembre de 2026, se trata de un modelo reciente y de nicho, orientado a investigadores y desarrolladores que necesiten síntesis de voz dialectal argelina con calidad de broadcast a 24 kHz. Su tamaño reducido (82M) lo hace viable en hardware modesto, incluyendo GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con vocoder iSTFTNet (Kokoro-82M) |
| Parámetros totales | 82 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible (pesos PyTorch, sin variantes GGUF/ONNX documentadas) |
| Idiomas soportados | arq (dariya argelino), ar (árabe); code-switching con francés |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth para checkpoint acústico; .pt para las voces) |

## Arquitectura y entrenamiento

Hadra-TTS se basa en Kokoro-82M, un modelo TTS que emplea la arquitectura StyleTTS2 con un vocoder iSTFTNet para la generación de forma de onda a 24 kHz. El modelo es multi-hablante y condiciona la voz mediante embeddings de estilo (las tres personas kahwa, rawi y loubna se cargan como ficheros .pt independientes). El fine-tuning se realizó sobre tres corpus de audio argelino publicados en Hugging Face: oddadmix/arabic-audio-collection-algerian-kahwa-postcast, oddadmix/arabic-audio-collection-algerian-rawi y oddadmix/arabic-audio-collection-algerian-loubna-stories.

La innovación técnica principal es la extensión del vocabulario fonético IPA del modelo para incluir fonemas propios del dariya argelino: la fricativa faríngea sonora /ʕ/ (ع), la fricativa faríngea sorda /ħ/ (ح), la oclusiva velar sonora /ɡ/ (گ), la oclusiva uvular /q/ (ق), la fricativa labiodental sonora /v/ (ڤ) y la oclusiva bilabial sorda /p/ (پ). El autor documenta un pipeline de normalización de texto que traduce préstamos franceses antes de la síntesis. No se especifican en la información disponible el número de tokens de audio de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables habitualmente en TTS).

## Capacidades

- Síntesis de voz multi-hablante con tres personas vocales: kahwa (cadencia 1,08x, presentadora urbana juvenil), rawi (0,88x, narrador tradicional de la Casbah) y loubna (1,00x, narradora femenina).
- Generación de audio a 24 kHz con calidad descrita como de broadcast.
- Soporte de fonología dialectal argelina: consonantes faríngeas, uvular /q/, velar /ɡ/ y labiodental /v/.
- Manejo de code-switching árabe-francés (términos transliterados como "c'est bon" o "en retard").
- Normalización de números, fechas y moneda argelina (céntimos, dinar, expresiones como ملاين, دورو, ميات ألف).
- Procesamiento de slang urbano y juvenil (حطة, تحلاب, تمنشير).
- Capacidad de narración de historias largas y trabalenguas complejos.
- No se documentan capacidades de tool calling, agentes ni visión (no aplican a un modelo TTS).

## Casos de uso

- Audiolibros y narración en dariya argelino: la persona rawi, con cadencia pausada (0,88x) y perfil de narrador tradicional, es adecuada para lecturas dramatizadas de relatos y cuentos de la Casbah.
- Podcasts y contenido urbano juvenil: la persona kahwa (1,08x, energética) permite generar locuciones dinámicas para formatos de podcast y redes sociales dirigidos a audiencia argelina joven.
- Atención al cliente automatizada en dialecto local: el modelo puede sintetizar respuestas de voz en dariya para sistemas IVR, mejorando la accesibilidad frente a TTS de árabe estándar.
- Doblaje y localización de contenido: al soportar code-switching con francés, resulta útil para adaptar vídeos o anuncios con mezcla lingüística árabe-francesa habitual en Argelia.
- Accesibilidad y lectores de pantalla: la persona loubna, con alta inteligibilidad y fraseo articulado, sirve para convertir texto dariya en voz para usuarios con discapacidad visual.
- Sistemas de anuncios y avisos con números y moneda: la capacidad de normalizar cifras, fechas y expresiones monetarias argelinas lo hace apto para locuciones de precios, horarios y teléfonos.
- Investigación en fonética dialectal: el checkpoint kokoro_arabic.pth permite fine-tuning posterior y estudios de fonología magrebí.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 75 clips (25 prompts x 3 personas) evaluado mediante métricas acústicas de energía de formantes y suelo de ruido, no benchmarks estándar de TTS como MOS.

| Nivel de prueba | Enfoque | Prompts | Personas | Estado | Formante medio (<2 kHz) |
|---|---|---|---|---|---|
| Tier 1 | Saludos pan-argelinos y code-switching francés | 5 | 3 | 100% PASS | 94,2% |
| Tier 2 | Slang urbano y juvenil | 5 | 3 | 100% PASS | 94,8% |
| Tier 3 | Fonología regional y sonoridad | 5 | 3 | 100% PASS | 93,7% |
| Tier 4 | Números, fechas y moneda | 5 | 3 | 100% PASS | 93,9% |
| Tier 5 | Estrés lingüístico extremo | 5 | 3 | 100% PASS | 94,1% |
| Global | Suite completa | 25 | 3 (75 clips) | 100% PASS | 93,5% (media) |

Métricas globales reportadas: energía de formantes del 93,5% por debajo de 2 kHz y suelo de ruido del 3,9% por encima de 4 kHz. No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 82M de parámetros el modelo ocupa del orden de 0,3 GB en fp32 y menos en fp16, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: funciona en CPU y en GPU modestas; una RTX 3060 o superior ofrece margen sobrado. Para producción de alto throughput, A100 o H100 no son necesarias pero permiten mayor paralelismo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (e incluso en CPU para uso no interactivo).
- Opciones de despliegue: el pipeline oficial usa la librería `kokoro` con PyTorch; también puede servirse mediante scripts propios. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| Hadra-TTS Kokoro 82M | 82M | arq, ar (+ francés) | Apache 2.0 | TTS dialectal argelino |
| hexgrad/Kokoro-82M (base) | 82M | multilingüe (árabe estándar entre otros) | Apache 2.0 | TTS generalista |
| XTTS-v2 (Coqui) | ~467M | multilingüe (incluye árabe) | Coqui Public Model License (no comercial) | Clonación de voz multilingüe |
| no disponible | — | — | — | No se dispone de otros TTS específicos de dariya argelina en la información |

Hadra-TTS se diferencia del Kokoro base por su especialización dialectal (fonemas faríngeos, uvular /q/, code-switching francés) y por las tres personas vocales argelinas. Frente a XTTS-v2, ofrece licencia Apache 2.0 plenamente comercial y un tamaño mucho menor, aunque XTTS-v2 soporta clonación de voz zero-shot que Hadra-TTS no documenta.

## Limitaciones y advertencias

- Modelo de nicho con solo 145 descargas y sin likes; la validación externa es escasa.
- El benchmark es propio del autor y emplea métricas acústicas (energía de formantes, suelo de ruido), no evaluaciones perceptuales estandarizadas como MOS, por lo que la calidad subjetiva no está contrastada de forma independiente.
- Riesgo de alucinación o artefactos en texto fuera de dominio: el pipeline depende de normalización de texto y transliteración de préstamos franceses; entradas no cubiertas pueden producir pronunciaciones incorrectas.
- Cobertura limitada a dariya argelino y árabe; no está pensado para otros dialectos árabes ni para árabe estándar formal.
- No se documentan sesgos de género o regionales más allá de las tres personas disponibles (dos masculinas, una femenina); la representación de acentos regionales argelinos puede ser desigual.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las licencias de los corpus de audio de entrenamiento (oddadmix) antes de un despliegue comercial.
- No hay variantes cuantizadas ni formatos ONNX/GGUF documentados, lo que limita el despliegue en entornos sin PyTorch.
- El repositorio se actualizó por última vez en noviembre de 2026; no hay garantía de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/touati-kamel/Hadra-TTS-kokoro
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dashboard de benchmark en vivo: https://hadra-kokoro-benchmark.netlify.app/
- Dataset kahwa: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset rawi: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
- Dataset loubna: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
