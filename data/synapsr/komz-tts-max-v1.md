# Synapsr/komz-tts-max-v1

## Resumen

Komz-TTS Max v1 es un modelo de síntesis de voz (text-to-speech) especializado en bretón, desarrollado por Synapsr como parte de la suite Komz de herramientas de voz para esta lengua celta. Se trata de un ajuste fino (fine-tune) completo del modelo base Qwen3-TTS-12Hz-1.7B-Base de Alibaba, con 1.928 millones de parámetros y un códec de audio de 24 kHz a 12 Hz. El modelo resuelve el problema de la síntesis de voz de alta calidad en bretón, una lengua con escasos recursos digitales, incorporando además clonación de voz zero-shot con prompts de 3 a 8 segundos.

La relevancia del modelo radica en su enfoque específico: no es un TTS multilingüe genérico, sino un sistema entrenado con 66 horas de audio en bretón y francés que incluye control nativo de los cinco dialectos tradicionales del bretón (KLTG: Kerneveg, Leoneg, Tregerieg, Gwenedeg y estándar Peurunvan) mediante tokens de idioma dedicados en la configuración del modelo. Incorpora además un front-end de normalización de texto que convierte fechas, horas, temperaturas y cantidades monetarias al bretón hablado, incluyendo el sistema vigesimal de base 20 propio de la lengua.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está diseñado tanto para la síntesis directa como para la clonación de voz a partir de muestras cortas, incluyendo la clonación cross-lingüe francés-bretón. Su arquitectura se apoya en el backbone Qwen3-TTS, que combina un modelo de lenguaje con un codec de audio discreto para generar tokens de audio a partir de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS-12Hz-1.7B-Base (transformer con codec de audio discreto a 12 Hz) |
| Parámetros totales | 1.928.677.440 (1,93 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; se desconoce si el autor publica variantes GGUF) |
| Idiomas soportados | Bretón (br), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de audio | 24 kHz |
| Codec de audio | 12 Hz |
| Tamaño del repositorio | 4,5 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Librería | qwen-tts |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-TTS-12Hz-1.7B-Base, un sistema de síntesis de voz que emplea un codec de audio discreto que opera a 12 Hz (es decir, 12 tokens de audio por segundo) y una frecuencia de muestreo de salida de 24 kHz. El ajuste fino se realizó en dos etapas: una primera fase de SFT completo (Stage 1 Full SFT) con 66 horas de audio en bretón y francés, entrenada hasta el paso 4000, y una segunda fase de refinamiento denominada "Diamond Studio Polish" (Stage 2) que optimiza la calidad acústica y la naturalidad. El modelo conserva el codificador de hablante (speaker_encoder) completo, con `tts_model_type = "base"`, lo que permite tanto la clonación mediante x-vector como mediante aprendizaje en contexto (ICL).

Una innovación destacable es la incorporación de tokens de idioma dedicados en el `config.json` para cada dialecto del bretón: `breton` (2080, estándar/Peurunvan), `breton_kerneveg` (2081), `breton_leoneg` (2082), `breton_tregerieg` (2083) y `breton_gwenedeg` (2084), además de `french` (2061) y `Auto`. Estos tokens fueron inicializados en caliente (warm-initialized), lo que permite al modelo cambiar de dialecto sin necesidad de prompts adicionales. El entrenamiento cross-lingüe incluyó un pool de 42 hablantes de estudio franceses de dominio público, lo que habilita que un prompt de voz en francés genere bretón idiomático manteniendo el timbre original. El modelo incluye además un front-end de normalización de texto (`breton_tts_norm.py`) que convierte expresiones numéricas, fechas, horas, temperaturas, velocidades, porcentajes e importes en euros al bretón hablado, respetando el sistema vigesimal de base 20.

## Capacidades

- Síntesis de voz de alta fidelidad a 24 kHz con calidad de estudio (DNSMOS P.835 OVRL de 3,351 y BAK de 4,139 en la evaluación declarada).
- Clonación de voz zero-shot con prompts de 3 a 8 segundos, tanto mediante x-vector como mediante ICL (aprendizaje en contexto).
- Clonación cross-lingüe francés → bretón: un prompt de voz en francés puede generar habla en bretón conservando el timbre del hablante original.
- Control nativo de dialectos del bretón: estándar (Peurunvan), Kerneveg, Leoneg, Tregerieg y Gwenedeg, seleccionables mediante tokens de idioma.
- Normalización de texto en bretón para fechas, años, horas, temperaturas, velocidades, porcentajes e importes en euros, con sistema vigesimal de base 20.
- Soporte de etiquetas de control de prosodia y diálogo (según la model card, con categorías específicas de prosodia y diálogo evaluadas).
- Generación de audio en formato WAV a 24 kHz.
- Capacidad de síntesis multi-frase con coherencia prosódica (evaluada en categorías como "Prosodie & Dialogue").
- No se menciona soporte de tool calling, agentes ni otras modalidades (visión, audio de entrada) en la información disponible.

## Casos de uso

- Síntesis de noticias y boletines en bretón: el modelo puede generar locuciones de actualidades con una tasa de error de palabra (WER) del 5,9% en la categoría de noticias estándar, adecuado para medios de comunicación en lengua bretona que necesiten producir audio de forma automatizada.
- Audiolibros y narración de contenido largo: con capacidad de clonación de voz y control de prosodia, permite narrar textos extensos manteniendo un timbre consistente y una entonación natural, evaluada en la categoría de prosodia y diálogo con WER del 10-14%.
- Locución meteorológica y de datos numéricos: el front-end de normalización convierte temperaturas, velocidades del viento y fechas al bretón hablado (incluyendo base 20), con WER del 6,5% en la demo de meteoro y números.
- Preservación dialectal y documentación lingüística: los tokens de dialecto permiten generar muestras en Kerneveg, Leoneg, Tregerieg y Gwenedeg, útil para proyectos de revitalización lingüística y archivos sonoros dialectales.
- Atención al cliente y sistemas de respuesta por voz en bretón: la clonación zero-shot con prompts cortos permite desplegar voces corporativas personalizadas sin necesidad de largas sesiones de grabación.
- Doblaje y localización de contenido audiovisual: la clonación cross-lingüe francés-bretón permite reutilizar voces existentes en francés para generar versiones en bretón manteniendo el timbre, útil para doblaje de documentales o material educativo.
- Generación de material educativo para aprendizaje del bretón: la síntesis con control dialectal y normalización numérica facilita crear ejercicios de escucha con pronunciación auténtica y variada.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados de forma independiente, `verified: false`) en la suite Komz Voice Breton Gold v1 (60 frases, voz de estudio no vista) son los siguientes:

| Configuración | Composite Score | WER | CER | SECS | DNSMOS OVRL / BAK |
|---|---|---|---|---|---|
| Baseline preentrenado (Qwen3-TTS-12Hz-1.7B-Base, Auto) | 69,2 / 100 | 30,34% | 12,23% | 0,822 | 3,32 / 4,14 |
| Stage 1 Full SFT (66 h bretón + FR, step 4000) | 83,1 / 100 | 12,06% | 4,44% | 0,821 | 3,27 / 4,03 |
| Stage 2 Diamond Polish (x-vector, t=0,7) | 84,6 / 100 | 10,29% | 3,85% | 0,817 | 3,27 / 4,06 |
| Stage 2 Diamond Polish + ICL (t=0,45, recomendado) | 86,3 / 100 | 11,39% | 3,99% | 0,826 | 3,35 / 4,14 |

Desglose por categoría lingüística (10 frases por categoría):

| Categoría | WER baseline | WER Stage 2 x-vec | WER Stage 2 ICL | CER (ICL) | DNSMOS OVRL |
|---|---|---|---|---|---|
| Noticias estándar | 24,8% | 5,9% | 7,0% | 1,5% | 3,37 |
| Dialectos KLTG | 27,3% | 6,3% | 7,0% | 4,4% | 3,39 |
| Prosodia y diálogo | 31,1% | 14,0% | 10,0% | 2,4% | 3,38 |
| Mutaciones iniciales | 26,8% | 10,1% | 13,1% | 3,3% | 3,33 |
| Trampas fonéticas (`c'h`, nasales) | 41,4% | 10,5% | 13,2% | 3,7% | 3,26 |
| Números base 20 y unidades | 30,6% | 14,9% | 17,9% | 8,6% | 3,39 |

Demos de audio declaradas (voz sintética anonimizada):

| Demo | Etiqueta de dialecto | WER / CER | OVRL |
|---|---|---|---|
| Actualidades estándar (voz A) | `breton` | 13,0% / 8,7% | 3,37 |
| Meteoro y números base 20 (voz A) | `breton` | 6,5% / 3,7% | 3,27 |
| Dialecto Kerneveg (voz B) | `breton_kerneveg` | 7,4% / 5,2% | 3,44 |
| Dialecto Leoneg (voz C) | `breton_leoneg` | 4,2% / 2,8% | 3,17 |
| Dialecto Tregerieg (voz A) | `breton_tregerieg` | 7,7% / 2,5% | 3,25 |
| Dialecto Gwenedeg (voz A) | `breton_gwenedeg` | 65,0% / 64,8% | 3,04 |
| Prosodia y cuento expresivo (voz C) | `breton` | 6,5% / 1,6% | 3,29 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,93 mil millones de parámetros en safetensors (probablemente fp32 o bf16, dado el tamaño del repo de 4,5 GB), se estima un consumo de VRAM de aproximadamente 4-5 GB en precisión completa (fp32/bf16). No se dispone de datos oficiales de cuantización del autor.
- GPU recomendadas: una GPU consumer como RTX 3090, RTX 4090 o RTX 4080 (16 GB o más) es suficiente para inferencia en precisión completa. Para despliegues de producción con múltiples peticiones concurrentes se recomienda A100 o H100.
- ¿Cabe en GPU consumer? Sí, con 1,93B de parámetros el modelo cabe holgadamente en GPUs consumer de gama alta (RTX 3090/4090 con 24 GB) e incluso en GPUs de 8-12 GB si se aplican cuantizaciones (no publicadas por el autor).
- Opciones de despliegue: la librería indicada es `qwen-tts`, por lo que el despliegue natural es mediante el ecosistema Qwen TTS. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible. Para TTS, el despliegue típico sería mediante scripts de Python con la librería qwen-tts.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Komz-TTS Max v1 | 1,93B | No disponible | Bretón, francés | Apache 2.0 | TTS especializado en bretón con dialectos KLTG y clonación zero-shot |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B (aprox.) | No disponible | Multilingüe (según Qwen) | No disponible en la información | TTS base multilingüe de Alibaba |
| Komz-pro-v3 (Synapsr) | No disponible | No disponible | Bretón | No disponible | ASR (reconocimiento de voz) en bretón, usado para evaluación round-trip |

No se dispone de datos de benchmarks comparativos con otros modelos TTS especializados en lenguas celtas en la información proporcionada. La comparativa principal es con el modelo base Qwen3-TTS, donde Komz-TTS Max v1 mejora el composite score de 69,2 a 86,3 y reduce el WER del 30,34% al 11,39% en la suite de evaluación declarada.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados de forma independiente (`verified: false`); los resultados provienen del autor del modelo y deben interpretarse con cautela.
- El dialecto Gwenedeg (Vannetais) muestra un rendimiento significativamente inferior en la demo declarada (WER del 65,0%, CER del 64,8%, OVRL de 3,04), lo que sugiere que este dialecto está infradesarrollado en comparación con los demás.
- La categoría de números base 20 y unidades presenta el WER más alto entre las categorías evaluadas (14,9% en x-vector y 17,9% en ICL), lo que indica dificultades con la normalización numérica compleja.
- El modelo está especializado exclusivamente en bretón y francés; no se debe esperar un rendimiento adecuado en otras lenguas.
- Riesgo de alucinación en la pronunciación de palabras desconocidas o nombres propios no cubiertos por el front-end de normalización.
- La clonación de voz plantea riesgos éticos y de seguridad (suplantación de identidad, deepfakes); el autor indica que las demos usan voces sintéticas anonimizadas, pero el modelo en sí permite clonar cualquier voz con 3-8 segundos de audio.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base Qwen3-TTS puede tener sus propias restricciones que conviene verificar antes de un despliegue comercial.
- No se dispone de información sobre sesgos demográficos o acústicos específicos del modelo.
- El modelo está orientado a un nicho lingüístico muy concreto; su utilidad fuera de la producción de contenido en bretón es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-tts-max-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo ASR de evaluación (Komz-pro-v3): https://huggingface.co/Synapsr/komz-pro-v3
- Suite STT de Synapsr (komz-max-v4, komz-pro-v4, komz-mini-v4): referenciados en la model card, sin URLs directas disponibles en la información proporcionada.
- Front-end de normalización (`breton_tts_norm.py`): incluido en el repositorio del modelo.
- Demos de audio: incluidas en el repositorio del modelo (carpeta `demos/`).
