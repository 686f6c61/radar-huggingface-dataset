# Soulfate24/LFM3-Omni-2B-DSpark-Paretrix-GGUF

## Resumen

LFM3-Omni-2B-DSpark-Paretrix-GGUF es una cuantización GGUF del modelo LiquidAI/LFM3-Omni-2B, un modelo any-to-any (texto, audio, visión y voz) desarrollado originalmente por Liquid AI. Esta versión la publica Soulfate24 bajo el paraguas de su suite de cuantización Paretrix, que aplica una planificación empírica por tensor en lugar de una cuantización uniforme por familia de bitwidth. El resultado son varias "escalas" (rungs) de cuantización que buscan un compromiso óptimo entre tamaño, perplejidad y divergencia KL.

El modelo base es un transformer híbrido de aproximadamente 1.730 millones de parámetros (1,728.801.600 según los safetensors), orientado a despliegue en el edge y a conversación multimodal, incluyendo speech-to-speech. Esta versión añade además un draft model (Lite DSpark) para decodificación especulativa, entrenado sobre las propias respuestas del modelo a prompts de texto, lo que permite acelerar la inferencia en llama.cpp sin cambiar el modelo objetivo.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones GGUF disponibles de un modelo omni de Liquid AI; por otro, introduce una metodología de cuantización (Paretrix) con métricas publicadas de PPL, KLD y RMS Δp por escala, algo poco habitual en el ecosistema GGUF. Todo el material se distribuye bajo la licencia LFM1.0 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (modelo base LFM3-Omni-2B de Liquid AI); no disponible el detalle exacto de capas |
| Parámetros totales | 1.728.801.600 (aprox. 1,73 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el draft se entrena sobre una ventana de 32.768 tokens) |
| Tipos de cuantización | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y escalas Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | LFM1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (con soporte en transformers/llama.cpp; custom_code) |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B es un modelo any-to-any de Liquid AI con capacidades de audio, visión y speech-to-speech, empaquetado en un tamaño de aproximadamente 1,73 B de parámetros y pensado para edge. La información disponible no detalla la composición exacta del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la model card del modelo base, no incluida aquí.

La innovación principal de esta versión es la cuantización Paretrix: en lugar de aplicar un único bitwidth a toda la red, se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), se mueve cada clase de tensor de forma aislada a cada tipo y se mide contra los logits BF16; después, un knapsack exacto planifica cada escala a partir de esas celdas y un duelo al régimen de veredicto (ctx 4096×8) decide si el plan sustituye al campeón. Adicionalmente, se incluye un draft Lite DSpark entrenado por el script `16_dspark-generator.py` a partir del draft Lite de LFM3-1.7B, sobre las respuestas del propio modelo a prompts de texto, con un readout sobre los 32.768 tokens que más escribe (d2t). Este draft se usa con decodificación especulativa en llama.cpp (`--spec-type draft-dspark`, `--spec-draft-n-max 5`).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de audio y voz, incluyendo speech-to-speech (pipeline any-to-any).
- Procesamiento de visión (el modelo base se etiqueta como omni con visión).
- Capacidades multilingües en 23 idiomas, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso, polaco, danés, griego, finés, hebreo, neerlandés, sueco y turco.
- Decodificación especulativa mediante draft Lite DSpark (aceleración medida de ×1,65 con KV q8_0 y ×1,81 con KV q5_1 sobre Compact-33pc).
- Compatibilidad con llama.cpp y con la librería transformers (custom_code).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Asistentes de voz en el edge: el modelo puede gestionar conversaciones speech-to-speech en dispositivos con recursos limitados; las escalas Compact-33pc (1.114 MiB) o Mini-30pc (1.021 MiB) reducen el peso lo suficiente para GPUs de consumo.
- Atención al cliente multimodal: al aceptar audio y texto, puede atender consultas por voz o por escrito en un mismo pipeline, con la ventaja de sus 23 idiomas para bases de clientes internacionales.
- Transcripción y respuesta hablada en tiempo real: combinado con el draft DSpark en llama.cpp, la decodificación especulativa aporta hasta ×1,81 de speedup con KV q5_1, útil en aplicaciones de baja latencia.
- Procesamiento de documentos con imagen y audio: al ser any-to-any, puede recibir capturas o clips junto a texto; las escalas Fidelity-48pc o Precision-42pc preservan la fidelidad de logits (KLD 0,0016 y 0,0030 respectivamente) para tareas sensibles.
- Despliegue en estaciones de trabajo con GPU de 8 GB: la escala Compact-33pc y el draft caben en una RTX 4060 8 GB según las mediciones del autor, lo que habilita prototipos locales de asistentes omni.
- Investigación en cuantización: las métricas publicadas por escala (PPL, ΔPPL, KLD, RMS Δp, top-p) permiten reproducir y comparar la metodología Paretrix frente a cuantizaciones uniformes.
- Traducción y localización multilingüe asistida por voz: con cobertura de 23 idiomas, puede emplearse en flujos de interpretación o doblaje con entrada y salida de audio.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuación:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 12,8832 | +0,0242 | 0,0011 | 0,85 % | 98,2 % |
| Fidelity-48pc | 1594 | 12,8958 | +0,0368 | 0,0016 | 1,02 % | 98,0 % |
| Precision-42pc | 1397 | 12,8698 | +0,0108 | 0,0030 | 1,45 % | 97,1 % |
| Q6_K-imx (stock) | 1362 | 12,8545 | −0,0045 | 0,0035 | 1,55 % | 96,9 % |
| Quality-36pc | 1210 | 12,8885 | +0,0295 | 0,0073 | 2,23 % | 95,7 % |
| Q5_K_M-imx (stock) | 1200 | 12,8725 | +0,0135 | 0,0086 | 2,40 % | 95,1 % |
| Compact-33pc | 1114 | 12,9163 | +0,0573 | 0,0136 | 3,09 % | 93,8 % |
| Mini-30pc | 1021 | 13,1005 | +0,2416 | 0,0222 | 3,99 % | 92,0 % |
| IQ4_XS-imx (stock) | 957 | 13,1991 | +0,3402 | 0,0413 | 5,46 % | 90,1 % |
| Nano-27pc | 927 | 13,2491 | +0,3902 | 0,0390 | 5,33 % | 89,4 % |
| Pico-24pc | 833 | 13,3307 | +0,4717 | 0,0704 | 7,10 % | 86,7 % |
| IQ3_M-imx (stock) | 829 | 13,2256 | +0,3667 | 0,1004 | 8,40 % | 84,5 % |
| Femto-21pc | 738 | 13,5855 | +0,7265 | 0,1442 | 10,03 % | 81,3 % |

Rendimiento del draft Lite DSpark sobre Compact-33pc (RTX 4060 8 GB, build b13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`):

| Objetivo | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-Omni-2B Compact-33pc | draft-lite32K | 142 MiB | 239,1 t/s · ×1,65 | 218,1 t/s · ×1,81 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada según escala: desde 738 MiB (Femto-21pc) hasta 1.761 MiB (Q8_0 stock) para los pesos; el repo completo ocupa 20,1 GB por incluir todas las escalas y el draft.
- GPU recomendadas: el autor mide sobre RTX 4060 8 GB, por lo que cabe holgadamente en GPUs de consumo de 8 GB o más; para las escalas mayores (Q8_0, Fidelity-48pc) conviene 8-12 GB de VRAM considerando KV cache y contexto.
- Cabe en GPU de consumo: sí, al menos desde Compact-33pc hacia abajo en una RTX 4060 8 GB; las escalas Fidelity-48pc y Q8_0 requieren algo más de margen.
- Opciones de despliegue: llama.cpp (llama-server con `--spec-type draft-dspark`) y transformers con custom_code; no se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: con Compact-33pc y draft Lite DSpark se miden 239,1 t/s (KV q8_0) y 218,1 t/s (KV q5_1) en RTX 4060 8 GB con prefijo de 16.000 tokens; el resto de escalas no tiene mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-DSpark-Paretrix (esta ficha) | 1,73 B | no disponible | GGUF | LFM1.0 | Hugging Face (Soulfate24) |
| LiquidAI/LFM3-Omni-2B (base) | 1,73 B | no disponible | safetensors/transformers | LFM1.0 | Hugging Face (LiquidAI) |
| Qwen2-Audio-7B (referencia de audio) | 7 B aprox. | no disponible | safetensors | no disponible | Hugging Face |
| Whisper large-v3 (referencia ASR) | 1,55 B | no disponible | safetensors | MIT | Hugging Face/OpenAI |

La comparación con alternativas de la misma categoría (modelos omni de ~2 B) no está disponible en la información proporcionada; los modelos citados son referencias de audio/ASR y no cubren las capacidades any-to-any completas.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, alucinación ni robustez para esta cuantización; los riesgos del modelo base aplican sin cambios.
- Las escalas por debajo de Compact-33pc muestran degradación medible: Mini-30pc ya sube ΔPPL a +0,2416 y Femto-21pc a +0,7265, con KLD de 0,1442; no se recomiendan para tareas sensibles a la fidelidad.
- El draft Lite DSpark se entrena solo sobre prompts de texto; su aceleración no está validada para entradas de audio o visión.
- La licencia LFM1.0 es "other": es necesario revisar los términos del archivo LICENSE del modelo base antes de uso comercial; no se garantiza permiso comercial por defecto.
- El contexto máximo del modelo base no se documenta en esta ficha; el draft usa una ventana de 32.768 tokens, pero eso no implica que el modelo objetivo tenga ese contexto.
- El repo pesa 20,1 GB por incluir todas las escalas y el draft; conviene descargar solo el archivo GGUF necesario.
- El soporte de tool calling y function calling no está documentado; no debe asumirse en producción.
- Las métricas de rendimiento se midieron en una única configuración (RTX 4060 8 GB, build b13024); el throughput en otro hardware puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/LFM3-Omni-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script del generador DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (referencia `16_dspark-generator.py`)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de llama.cpp #31372 (mencionado en la model card): no disponible como enlace directo en la información proporcionada
