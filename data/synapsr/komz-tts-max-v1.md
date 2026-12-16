# Synapsr/komz-tts-max-v1

## Resumen

Komz-TTS Max v1 es un modelo de síntesis de voz (text-to-speech) en bretón desarrollado por Synapsr, afinado a partir del backbone Qwen3-TTS-12Hz-1.7B-Base. Con 1.928.677.440 parámetros (1,92 B) y un códec de audio de 24 kHz a 12 Hz, está diseñado para generar voz de calidad de estudio y clonar voces en zero-shot con solo 3-8 segundos de audio de referencia. Su licencia es Apache-2.0 y soporta bretón (`br`) y francés (`fr`).

El modelo resuelve un problema concreto: la ausencia de TTS de calidad para bretón, una lengua minoritaria con variantes dialectales marcadas (KLTG: Kerneveg, Leoneg, Tregerieg, Gwenedeg) y una numeración vigesimal base-20 que complica la normalización textual. Komz-TTS Max v1 incorpora tokens de idioma dedicados para cada dialecto directamente en `config.json` y un front-end de normalización (`breton_tts_norm.py`) que convierte fechas, horas, temperaturas, velocidades y cantidades monetarias a bretón hablado auténtico.

Es relevante ahora porque demuestra que es posible adaptar un backbone TTS multilingüe de 1,7 B a una lengua minoritaria con dialectos y clonación de voz cross-lingual (FR → BR) manteniendo calidad de estudio (DNSMOS OVRL 3,30 / BAK 4,05) y una similitud de hablante de 0,812 SECS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS-12Hz-1.7B-Base (codec de audio 24 kHz a 12 Hz, full SFT + Diamond Studio Polish) |
| Parametros totales | 1.928.677.440 (1,92 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bretón (`br`), francés (`fr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-TTS-12Hz-1.7B-Base, un modelo TTS con códec de audio a 24 kHz y 12 Hz de tasa de frames. Sobre esa base se aplicó un ajuste fino completo (Full SFT) seguido de una fase de "Diamond Studio Polish" (Stage 2), que según la model card mejora la calidad de audio y la precisión fonética. El modelo conserva el `speaker_encoder` completo (`tts_model_type = "base"`), lo que habilita tanto la clonación por x-vector como por In-Context Learning (ICL) sobre hablantes no vistos.

Durante el entrenamiento se utilizó un pool de ensayo de estudio en francés a 24 kHz con 42 hablantes de dominio público, lo que permite la clonación de voz cross-lingual FR → BR: una voz francesa puede hablar bretón idiomático conservando su timbre. Se añadieron tokens de idioma dedicados en `config.json` para control dialectal nativo: `breton` (2080, estándar/Peurunvan), `breton_kerneveg` (2081), `breton_leoneg` (2082), `breton_tregerieg` (2083), `breton_gwenedeg` (2084), `french` (2061) y `Auto`. El front-end `breton_tts_norm.py` implementa numeración vigesimal base-20 y normalización de unidades.

## Capacidades

- Síntesis de voz en bretón a 24 kHz con calidad de estudio (DNSMOS P.835 OVRL 3,30 / BAK 4,05).
- Clonación de voz zero-shot con prompts de 3-8 segundos, en modo x-vector e ICL.
- Clonación cross-lingual FR → BR: preserva el timbre de una voz francesa al hablar bretón.
- Control dialectal nativo KLTG mediante tokens de idioma: Kerneveg, Leoneg, Tregerieg y Gwenedeg, además de bretón estándar.
- Normalización de texto bretón con numeración base-20 (por ejemplo, años como 2026), horas, temperaturas, velocidades, porcentajes e importes en euros.
- Soporte de francés (`french`, token 2061) y modo `Auto`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Locución de noticias y boletines en bretón: el modelo genera voz de calidad de estudio con el token `breton` (estándar/Peurunvan), adecuado para medios de comunicación en lengua bretona que necesitan locuciones diarias sin grabación humana.
- Doblaje y preservación dialectal: usando los tokens `breton_kerneveg`, `breton_leoneg`, `breton_tregerieg` o `breton_gwenedeg`, se pueden producir audios en cada variante dialectal para archivos sonoros, documentales o materiales educativos.
- Clonación de voz para audiolibros en bretón: con 3-8 segundos de audio de referencia, un narrador puede clonar su voz y generar capítulos completos en bretón manteniendo su timbre.
- Accesibilidad y lectura de textos para personas con discapacidad visual: integración en lectores de pantalla que necesiten TTS en bretón, con normalización automática de fechas, horas y cantidades.
- Sistemas de atención al público bilingües FR/BR: el modelo puede alternar entre francés y bretón y clonar la voz de un locutor francés para responder en bretón con el mismo timbre.
- Generación de avisos meteorológicos y anuncios institucionales: el front-end `breton_tts_norm.py` convierte temperaturas, velocidades del viento y porcentajes a bretón hablado, útil para emisoras y servicios públicos.
- Prototipado de asistentes de voz para lengua minoritaria: investigadores pueden evaluar la viabilidad de interfaces conversacionales en bretón con clonación de voz y control dialectal sin entrenar desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor en el Komz Voice Breton Gold Evaluation Suite v1 (60 frases, voz de estudio no vista), evaluados en bucle cerrado con el ASR `Synapsr/komz-pro-v3` (WER/CER round-trip), WeSpeaker ResNet34-LM 256-d (SECS) y DNSMOS P.835. Los valores marcados como `verified: false` no están verificados de forma independiente.

| Configuracion | Composite Score | WER | CER | SECS | DNSMOS OVRL / BAK |
|---|---|---|---|---|---|
| Baseline preentrenado (`Qwen3-TTS-12Hz-1.7B-Base`, `Auto`) | 69,2 / 100 | 30,34 % | 12,23 % | 0,822 | 3,32 / 4,14 |
| Stage 1 Full SFT (`best` checkpoint) | 84,5 / 100 | 12,56 % | 5,46 % | 0,829 | 3,36 / 4,14 |
| Stage 2 Diamond Polish (x-vector, `t=0.45`) | 85,2 / 100 | 9,66 % | 3,16 % | 0,807 | 3,27 / 4,04 |
| Stage 2 Diamond Polish + ICL (`t=0.45`, recomendado) | 85,2 / 100 | 9,90 % | 3,74 % | 0,812 | 3,30 / 4,05 |

Desglose por categoría lingüística (10 frases por categoría):

| Categoria | WER baseline | WER Stage 2 x-vec | WER Stage 2 ICL | CER (ICL) | DNSMOS OVRL |
|---|---|---|---|---|---|
| Noticias estándar | 24,8 % | 5,5 % | 11,9 % | 2,9 % | 3,29 |
| Dialectos KLTG | 27,3 % | 8,3 % | 4,1 % | 1,0 % | 3,33 |
| Prosodia y diálogo | 31,1 % | 10,3 % | 8,1 % | 2,3 % | 3,39 |
| Mutaciones iniciales | 26,8 % | 6,2 % | 6,2 % | 1,8 % | 3,20 |
| Trampas fonéticas (`c'h`, nasales) | 41,4 % | 16,3 % | 13,7 % | 5,4 % | 3,24 |
| Números base-20 y unidades | 30,6 % | 11,4 % | 15,3 % | 9,1 % | 3,36 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1,92 B de parámetros en safetensors (repo de 8,4 GB), la inferencia en precisión completa requiere del orden de 4-8 GB de VRAM, pero el autor no publica cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 4090 o RTX 3090, pero no hay datos oficiales de latencia ni throughput.
- Opciones de despliegue: la librería declarada es `qwen-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz-TTS Max v1 | 1,92 B | no disponible | Composite 85,2; WER 9,66 % (x-vec) en bretón | Apache-2.0 | Hugging Face (`Synapsr/komz-tts-max-v1`) |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7 B | no disponible | Composite 69,2; WER 30,34 % en bretón (baseline) | no disponible en la información | Hugging Face (`Qwen/Qwen3-TTS-12Hz-1.7B-Base`) |
| Otros TTS para lenguas minoritarias | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el backbone base Qwen3-TTS-12Hz-1.7B-Base, sobre el que Komz-TTS Max v1 mejora el composite de 69,2 a 85,2 y reduce el WER del 30,34 % al 9,66 % en bretón. No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor con `verified: false`; no hay verificación independiente.
- El modelo está especializado en bretón y francés; no se documenta soporte para otras lenguas.
- La clonación de voz plantea riesgos de suplantación y uso indebido; la model card indica que las demos públicas usan voces sintéticas anonimizadas, pero no se detallan salvaguardas técnicas en el modelo.
- El WER en trampas fonéticas (`c'h`, nasales) sigue siendo el más alto (13,7 % en ICL, 16,3 % en x-vector), lo que indica fragilidad en ciertos fenómenos del bretón.
- El WER en números base-20 y unidades es del 15,3 % en ICL, con CER del 9,1 %, lo que sugiere errores en la normalización de cantidades.
- No se documentan sesgos conocidos ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre clonación de voz.
- No hay datos de latencia, throughput ni requisitos de hardware oficiales, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-tts-max-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- ASR usado en evaluación: https://huggingface.co/Synapsr/komz-pro-v3
- Familia STT Komz: `Synapsr/komz-max-v4`, `Synapsr/komz-pro-v4`, `Synapsr/komz-mini-v4` (referenciados en la model card)
- Front-end de normalización: `breton_tts_norm.py` (incluido en el repositorio del modelo)
- Demos de audio: carpeta `demos/` del repositorio (archivos WAV de 24 kHz)
