# Synapsr/komz-tts-max-v1

## Resumen

Komz-TTS Max v1 es un modelo de síntesis de voz (text-to-speech) especializado en bretón, desarrollado por Synapsr como parte de la suite de voz Komz. Se construye mediante ajuste fino supervisado completo (SFT) y un pulido final ("Diamond Studio Polish") sobre el backbone Qwen3-TTS-12Hz-1.7B-Base de Qwen, un transformer de 1.928 millones de parámetros con códec de audio a 24 kHz y 12 Hz. Resuelve un problema concreto y poco cubierto: la generación de voz natural y clonable en bretón, una lengua con escasos recursos TTS de calidad, incluyendo sus dialectos KLTG (Kerneveg, Leoneg, Tregerieg, Gwenedeg).

El modelo combina clonación de voz zero-shot con 3-8 segundos de audio de referencia, control de prosodia y emoción mediante instrucciones en bretón, francés e inglés, y un front-end específico que normaliza números en base 20, fechas, horas y unidades monetarias al bretón hablado. Su licencia Apache-2.0 y su tamaño contenido (4,5 GB de repositorio) lo hacen desplegable en infraestructura moderada.

Es relevante ahora porque demuestra que un modelo base multilingüe de 1,7B puede adaptarse a una lengua minoritaria con resultados medibles: su puntuación compuesta en el benchmark Gold bretón sube de 69,2 (baseline) a 87,2 con clonación ICL, reduciendo el WER de ida y vuelta del 30,34 % al 9,98 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS-12Hz-1.7B-Base (transformer TTS con códec de audio 24 kHz / 12 Hz) |
| Parametros totales | 1.928.677.440 (~1,93B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bretón (br), francés (fr); condicionamiento de estilo también en inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-TTS-12Hz-1.7B-Base, un sistema TTS neuronal con códec de audio a 24 kHz y 12 Hz que conserva el `speaker_encoder` original (`tts_model_type = "base"`). Sobre esta base se aplicó un ajuste fino supervisado completo (Stage 1 Full SFT) seguido de una fase de refinamiento denominada "Diamond Studio Polish" (Stage 2), orientada a mejorar inteligibilidad y naturalidad en bretón. El entrenamiento incluyó un pool de ensayo con 42 voces de estudio francesas de dominio público a 24 kHz, lo que habilita la clonación cruzada francés → bretón conservando el timbre original.

Una innovación destacable es la incorporación de tokens de idioma específicos para los dialectos KLTG directamente en `config.json`: `breton` (2080, estándar Peurunvan), `breton_kerneveg` (2081), `breton_leoneg` (2082), `breton_tregerieg` (2083), `breton_gwenedeg` (2084) y `french` (2061), además de `Auto`. El paquete incluye además `breton_tts_norm.py`, un front-end de normalización que convierte fechas, años, horas, temperaturas, velocidades, porcentajes e importes en euros a bretón hablado con numeración vigesimal (por ejemplo, `2026` → `daou vil c'hwec'h warn-ugent`). No se detalla en la información disponible el volumen de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Síntesis de voz en bretón estándar (Peurunvan) y en los cuatro dialectos KLTG.
- Clonación de voz zero-shot con 3-8 segundos de audio de referencia, en dos modos: x-vector e In-Context Learning (ICL).
- Clonación cruzada de voz francés → bretón manteniendo el timbre del hablante original.
- Control de prosodia y emoción mediante instrucciones (`instruct`) en bretón, francés e inglés: alegre, emocionado, triste, enfadado, suave, narración, sorpresa, ritmo de habla e entonación interrogativa.
- Síntesis a 24 kHz con calidad de estudio (DNSMOS P.835 OVRL 3,34 / BAK 4,13).
- Front-end de normalización de texto bretón: números en base 20, fechas, horas, temperaturas, velocidades, porcentajes e importes en euros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo TTS).
- Capacidades multilingües limitadas a bretón y francés (con condicionamiento de estilo en inglés).

## Casos de uso

- **Locución de noticias y boletines en bretón**: el modelo sintetiza texto periodístico con un WER de ida y vuelta del 9,2 % en la categoría "Standard News", adecuado para generar audio de actualidades con una voz de estudio clonada a partir de una muestra corta.
- **Doblaje de contenido audiovisual francés a bretón**: gracias a la clonación cruzada FR → BR, un presentador francés puede conservar su timbre mientras habla bretón idiomático, útil para canales regionales y productoras que reutilizan material existente.
- **Preservación y enseñanza de dialectos KLTG**: los tokens de dialecto permiten generar muestras en kerneveg, leoneg, tregerieg o gwenedeg, lo que sirve para materiales didácticos y archivos lingüísticos de variedades con pocos hablantes.
- **Audiolibros y narración expresiva**: el modo `instruct` con estilos como `storytelling` o `soft` y el control de ritmo permiten narrar ficción con variación emocional, manteniendo una inteligibilidad del 9,07 % de WER bajo emoción.
- **Asistentes de voz y atención al cliente en bretón**: integrable en pipelines de TTS para interfaces conversacionales, con clonación de una voz corporativa de 3-8 segundos y control de entonación interrogativa (contorno ascendente del 80 % en preguntas).
- **Accesibilidad y lectura de pantalla**: el front-end vigesimal convierte correctamente fechas, horas, temperaturas e importes a bretón hablado, lo que permite locutar información numérica en aplicaciones de accesibilidad sin preprocesado manual.
- **Generación de voces para videojuegos y medios interactivos**: el control de emoción (contraste de energía de +2,08 dB entre enfadado y suave) y la clonación zero-shot permiten crear varios personajes con pocas muestras de referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el Komz Voice Breton Gold Suite v1 (60 frases, voz de estudio no vista), evaluados en bucle cerrado con ASR `Synapsr/komz-pro-v3`, similitud de hablante WeSpeaker ResNet34-LM y DNSMOS P.835:

| Configuracion | Puntuacion compuesta | WER | CER | SECS | DNSMOS OVRL / BAK |
|---|---|---|---|---|---|
| Baseline preentrenado (Qwen3-TTS-12Hz-1.7B-Base, `Auto`) | 69,2 / 100 | 30,34 % | 12,23 % | 0,822 | 3,32 / 4,14 |
| Stage 1 Full SFT (checkpoint `best`) | 84,5 / 100 | 12,56 % | 5,46 % | 0,829 | 3,36 / 4,14 |
| Stage 2 Diamond Polish (x-vector, `t=0.45`) | 82,0 / 100 | 13,28 % | 5,17 % | 0,823 | 3,27 / 4,04 |
| Stage 2 Diamond Polish + ICL (`t=0.45`, recomendado) | 87,2 / 100 | 9,98 % | 3,86 % | 0,838 | 3,34 / 4,13 |

Desglose por categoría lingüística (10 frases por categoría):

| Categoria | WER baseline | Stage 2 x-vec | Stage 2 ICL | CER (ICL) | DNSMOS OVRL |
|---|---|---|---|---|---|
| Noticias estándar | 24,8 % | 13,5 % | 9,2 % | 2,6 % | 3,35 |
| Dialectos KLTG | 27,3 % | 7,4 % | 5,6 % | 2,0 % | 3,34 |
| Prosodia y diálogo | 31,1 % | 9,5 % | 11,6 % | 3,1 % | 3,35 |
| Mutaciones iniciales | 26,8 % | 13,7 % | 12,1 % | 4,3 % | 3,32 |
| Trampas fonéticas (`c'h`, nasales) | 41,4 % | 14,3 % | 11,5 % | 4,9 % | 3,29 |
| Números base 20 y unidades | 30,6 % | 21,3 % | 10,0 % | 6,3 % | 3,38 |

Benchmark de prosodia y emoción (30 frases expresivas en bretón):

| Metrica | Resultado | Objetivo |
|---|---|---|
| Puntuación de controlabilidad de prosodia | 47,1 / 100 | puntuación multi-eje objetiva |
| Contraste de energía (`angry` vs `soft`) | +2,08 dB | >= +2,0 dB |
| Control de ritmo (`slow` / `mod` / `fast`) | 12,2 / 12,7 / 13,2 cps (+8,6 %) | >= +12 % |
| Expresividad de tono (F0 IQR expr vs calm) | 8,00 vs 8,27 st (-0,27 st) | >= +0,8 st |
| Contorno ascendente en preguntas | 80,0 % | F0 final ascendente |
| Inteligibilidad expresiva (WER / CER / OVRL) | 9,07 % / 2,88 % / 3,27 | claridad de estudio bajo emoción |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,93B parámetros en safetensors, una estimación razonable en fp16 ronda los 4 GB de pesos, más overhead del códec de audio y del speaker encoder.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en fp16 (estimación no confirmada por el autor).
- Opciones de despliegue: librería `qwen-tts` (según la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Komz-TTS Max v1 | ~1,93B | no disponible | br, fr | Apache-2.0 | Clonación zero-shot, dialectos KLTG, prosodia controlable |
| Qwen3-TTS-12Hz-1.7B-Base | ~1,7B | no disponible | multilingüe | no disponible en la informacion | Backbone preentrenado; baseline del benchmark (compuesto 69,2) |
| Komz-Max v4 (STT, Synapsr) | no disponible | no disponible | br | no disponible en la informacion | Modelo de reconocimiento de voz del mismo autor, no comparable directamente como TTS |

No se dispone de datos de otros modelos TTS específicos para bretón en la información proporcionada para una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con un pool de 42 voces de estudio francesas, la variedad de timbres y acentos puede estar sesgada hacia ese conjunto.
- Riesgo de alucinación: en TTS se traduce en errores de pronunciación o prosodia; el WER de ida y vuelta del 9,98 % (ICL) indica que persisten fallos, especialmente en mutaciones iniciales (12,1 %) y trampas fonéticas (11,5 %).
- Limitaciones de idioma: solo bretón y francés; el condicionamiento de estilo admite inglés, pero la síntesis no cubre otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está documentada; la clonación requiere muestras de 3-8 segundos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-TTS y de las voces de referencia utilizadas para clonación.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados (`verified: false`); la puntuación de controlabilidad de prosodia (47,1/100) y el objetivo de ritmo no alcanzado (+8,6 % frente a >= +12 %) indican margen de mejora en el control expresivo.
- El repositorio tiene solo 44 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-tts-max-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- ASR de evaluación: https://huggingface.co/Synapsr/komz-pro-v3
- Familia STT Komz: https://huggingface.co/Synapsr/komz-max-v4, https://huggingface.co/Synapsr/komz-pro-v4, https://huggingface.co/Synapsr/komz-mini-v4
- Script de normalización: `breton_tts_norm.py` (incluido en el repositorio del modelo)
