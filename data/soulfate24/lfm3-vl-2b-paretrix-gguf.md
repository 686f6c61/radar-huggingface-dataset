# Soulfate24/LFM3-VL-2B-Paretrix-GGUF

## Resumen
LFM3-VL-2B-Paretrix-GGUF es una recopilación de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario Soulfate24 bajo el marco Paretrix Quantization Suite. Parte de un modelo base de arquitectura híbrida (familia Liquid Foundation Model 3, etiquetada como "liquid" en el Hub) con 1.728.801.600 parámetros de pesos completos, orientado a inferencia en el borde ("edge") y con pipeline image-text-to-text: acepta texto e imágenes y genera texto conversacional.

El valor diferencial de este repositorio no es el modelo base, sino el método de cuantización: en lugar de aplicar una única familia de bits a toda la red, Paretrix mide la respuesta de cada clase de tensor frente a los logits de BF16 y planifica cada "peldaño" de tamaño con un problema de mochila exacto. El resultado son variantes alternativas a las cuantizaciones estándar (Q8_0, Q6_K, Q5_K_M, IQ4_XS, IQ3_M) que, según la model card, dominan en Pareto en 33 casos estrictos.

El repositorio incluye además borradores de decodificación especulativa (DSpark): el borrador oficial de LiquidAI y un borrador Lite propio de 142 MiB entrenado sobre las respuestas del modelo. Los tamaños van de 738 MiB (Femto-21pc) a 1761 MiB (Q8_0), lo que hace viable la ejecución en GPU de consumo de 8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de la familia LFM3 (etiqueta "liquid" en el Hub; detalles internos no disponibles) |
| Parámetros totales | 1.728.801.600 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (los borradores se entrenaron/evaluaron con ventanas de 16.384 y 32.768 tokens) |
| Tipos de cuantización | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (estándar) y Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (licencia "other") |
| Formato de pesos | GGUF (también safetensors en el modelo base de LiquidAI) |

## Arquitectura y entrenamiento
El modelo base LiquidAI/LFM3-VL-2B pertenece a la familia Liquid Foundation Model 3, marcada en el Hub con la etiqueta "liquid" y "custom_code", lo que indica una arquitectura híbrida no estándar que requiere código personalizado en transformers. El modelo del Hub declara 1.728.801.600 parámetros y capacidades de visión (image-text-to-text) junto con conversación. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO.

El entrenamiento relevante para este repositorio es el de los borradores especulativos. El borrador `dspark-lite32K-Paretrix-Balanced.gguf` (142 MiB) se genera con el script `16_dspark-generator.py` del Paretrix Quantization Suite, partiendo del borrador Lite de LFM3-1.7B y entrenando sobre las propias respuestas del modelo a indicaciones de texto, con una readout sobre los 32.768 tokens que escribe con más frecuencia (`d2t`). Su fuente es `dspark-lite32K-BF16.gguf`. El borrador oficial de LiquidAI ocupa 223 MiB y se distribuye cuantizado en Paretrix-Balanced.

El método de cuantización Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure); para cada clase de tensor mueve su cuantización a todos los tipos disponibles y mide la divergencia frente a los logits BF16; a continuación resuelve una mochila exacta para planificar cada peldaño y decide mediante un duelo en el régimen de veredicto (contexto 4096×3) si el plan sustituye al campeón. La model card indica 33 dominaciones estrictas de Pareto.

## Capacidades
- Generación de texto conversacional multi-turno en 16 idiomas, incluido español.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Capacidades vision-language: el modelo base está etiquetado como VL y el repositorio incluye la etiqueta vision.
- Decodificación especulativa mediante borradores DSpark, con soporte nativo en `llama-server` (`--spec-type draft-dspark`).
- Compatibilidad con `llama.cpp` y con el ecosistema GGUF (cuantizaciones imatrix y Paretrix).
- Soporte de plantilla de chat (la evaluación de los borradores se hizo con la plantilla de chat activada en todas las pruebas).
- No se documentan en la información proporcionada capacidades de tool calling, function calling, agentes, modo thinking, audio ni matemáticas avanzadas.

## Casos de uso
- Asistente de conversación en el borde con entrada de imagen: el modelo puede recibir una captura o foto y responder en español gracias a su pipeline image-text-to-text y a sus 16 idiomas; la variante Compact-33pc (1116 MiB) cabe en GPUs integradas o en CPU y es adecuada para dispositivos con memoria limitada.
- Clasificación y descripción de imágenes en producción: usando Quality-36pc (1210 MiB) con `llama-server`, se puede desplegar un servicio HTTP de descripción automática de imágenes o extracción de texto de capturas, con una divergencia KL de 0,0174 frente a BF16.
- Interfaz de voz o chat en local en GPU de consumo: con Nano-27pc (927 MiB) o Pico-24pc (832 MiB) y el borrador `dspark-lite32K` se obtienen 210,3 t/s con KV q8_0 (×1,50) y 191,7 t/s con KV q5_1 (×1,79) sobre una RTX 4060 de 8 GB, lo que permite respuestas interactivas en tiempo real en un equipo doméstico.
- Punto de control de calidad de cuantizaciones: el repositorio sirve como referencia para evaluar el impacto de Paretrix frente a cuantizaciones estándar, comparando PPL, KLD, RMS Δp y top-p entre las distintas variantes.
- Despliegue con decodificación especulativa en servidores modestos: la pareja Compact-33pc + borrador Lite reduce el tiempo por token aproximadamente a la mitad (×1,50) sin cambiar el modelo objetivo, útil para servidores con una única GPU de 8 o 16 GB.
- Investigación sobre cuantización por clases de tensor: los datos de la tabla (medidas por clase de tensor, mochila exacta y duelo) permiten reproducir el método en otras familias de modelos, ya que "lo que un modelo mide, el siguiente modelo de su familia lo hereda".
- Generación de descripciones accesibles en 16 idiomas: combinando la entrada de imagen con el soporte multilingüe (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl) se pueden cubrir flujos de accesibilidad o atención al cliente multilingüe con un único modelo de menos de 2 GB.

## Benchmarks y rendimiento
La model card publica métricas de fidelidad de cuantización (miB, PPL, ΔPPL, KLD, RMS Δp y top-p) de cada variante, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 72,5538 | −0,2753 | 0,0023 | 1,01 % | 97,6 % |
| Fidelity-48pc | 1586 | 72,3604 | −0,4688 | 0,0037 | 1,24 % | 96,8 % |
| Precision-42pc | 1397 | 72,7719 | −0,0572 | 0,0067 | 1,70 % | 95,6 % |
| Q6_K-imx (stock) | 1362 | 71,6176 | −1,2116 | 0,0105 | 2,06 % | 94,9 % |
| Quality-36pc | 1210 | 72,6525 | −0,1766 | 0,0174 | 2,70 % | 93,2 % |
| Q5_K_M-imx (stock) | 1200 | 74,2463 | +1,4172 | 0,0292 | 3,58 % | 91,7 % |
| Compact-33pc ⭐ | 1116 | 70,1715 | −2,6577 | 0,0304 | 3,67 % | 91,4 % |
| Mini-30pc | 1021 | 71,9673 | −0,8619 | 0,0559 | 4,86 % | 88,4 % |
| IQ4_XS-imx (stock) | 957 | 81,4097 | +8,5806 | 0,1524 | 7,95 % | 82,0 % |
| Nano-27pc | 927 | 68,1664 | −4,6627 | 0,0879 | 6,24 % | 85,4 % |
| Pico-24pc | 832 | 69,7715 | −3,0576 | 0,1687 | 8,71 % | 80,3 % |
| IQ3_M-imx (stock) | 829 | 77,6518 | +4,8226 | 0,2685 | 10,71 % | 75,6 % |
| Femto-21pc | 738 | 68,7865 | −4,0426 | 0,2755 | 10,74 % | 74,3 % |

Rendimiento de decodificación especulativa medido contra Quality-36pc (⭐ en la versión 3.3 de la suite; el peldaño recomendado pasó después a Compact-33pc, pero el borrador sirve a todos los peldaños), draft KV q8_0, build 13415, prefijo de 16.000 tokens (`-c 16384`), plantilla de chat activada, `--spec-draft-n-max 5`, GPU RTX 4060 de 8 GB:

| Objetivo | Borrador | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Quality-36pc | draft oficial | 223 MiB | 167,9 t/s · ×1,20 | 158,0 t/s · ×1,58 |
| Quality-36pc | dspark-lite32K | 142 MiB | 210,3 t/s · ×1,50 | 191,7 t/s · ×1,79 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para los pesos: de 738 MiB (Femto-21pc) a 1761 MiB (Q8_0) en memoria para los pesos; con KV caché q8_0 o q5_1 y contexto de 16.384 tokens, la huella total en una RTX 4060 de 8 GB queda holgada.
- GPU de consumo: cabe en cualquier GPU con 4 GB o más de VRAM, incluida la RTX 4060 de 8 GB usada en las pruebas; las variantes de 738–1116 MiB pueden ejecutarse incluso en CPU con memoria RAM convencional.
- GPU de servidor: A100, H100 o L40S son sobredimensionadas para este modelo; son más razonables para ejecutar muchas instancias en paralelo o contextos muy largos.
- Opciones de despliegue: `llama.cpp` / `llama-server` (build 13415 probado, con soporte de `--spec-type draft-dspark`), Hugging Face transformers (el modelo base y las etiquetas incluyen `transformers` y `custom_code`).
- Latencia y throughput: 210,3 t/s con KV q8_0 y 191,7 t/s con KV q5_1 en el objetivo Quality-36pc con borrador Lite sobre RTX 4060 (×1,50 y ×1,79 frente al modelo objetivo solo). No se ha publicado latencia por token ni throughput para el resto de variantes.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-Paretrix-GGUF (este) | 738–1761 MiB (1,73 B parámetros) | No disponible | lfm1.0 | 6423 descargas, GGUF en el Hub |
| LiquidAI/LFM3-VL-2B (base) | 1,73 B (safetensors BF16) | No disponible | lfm1.0 | Modelo base en el Hub |
| LiquidAI/LFM3-VL-2B-DSpark (borrador oficial) | 223 MiB | No disponible | lfm1.0 | Borrador especulativo en el Hub |
| Cuantización estándar Q8_0 / Q6_K / IQ4_XS del mismo modelo | 1761 / 1362 / 957 MiB | No disponible | lfm1.0 | Incluida en este repositorio |

No se dispone de información sobre modelos comparables de otros fabricantes (por ejemplo, familias VL de 2 B parámetros) en la información proporcionada, por lo que la comparativa se limita al ecosistema LFM3 y a las cuantizaciones estándar del propio modelo.

## Limitaciones y advertencias
- La información proporcionada no incluye detalles sobre sesgos del modelo base; al ser un modelo multilingüe entrenado con datos no especificados, puede presentar sesgos culturales y lingüísticos no documentados.
- Riesgo de alucinación: no cuantificado en la model card; las cuantizaciones con KLD superior a 0,1 (IQ4_XS-imx, Pico-24pc, IQ3_M-imx y Femto-21pc) degradan apreciablemente la distribución de salida, lo que aumenta el riesgo de respuestas erróneas.
- Limitación de idioma: aunque se listan 16 idiomas, la model card no documenta el rendimiento por idioma; el español está soportado, pero su calidad relativa no está medida.
- Restricción de licencia: la licencia lfm1.0 es "other"; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que no se detallan las condiciones en la información disponible.
- La plantilla de chat debe aplicarse correctamente; las mediciones de throughput se realizaron con la plantilla activada en todas las pruebas.
- Los borradores DSpark solo funcionan con builds de llama.cpp que soporten `--spec-type draft-dspark` (se probó con el build 13415, que fusiona los PR #31802 y #34380); con builds anteriores el borrador no se carga.
- El repositorio pesa 19,8 GB por la suma de todas las variantes y borradores; conviene descargar solo la cuantización y el borrador necesarios.
- El borrador Lite se entrenó sobre respuestas del propio modelo a indicaciones de texto; su rendimiento en tareas con imágenes no está medido en la información disponible.
- La cuantización de los borradores usa Paretrix-Balanced; no se publican alternativas de cuantización estándar para los borradores.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-VL-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Borrador oficial DSpark: https://huggingface.co/LiquidAI/LFM3-VL-2B-DSpark
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script de generación del borrador Lite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (archivo `16_dspark-generator.py`)
- llama.cpp: https://github.com/ggml-org/llama.cpp
