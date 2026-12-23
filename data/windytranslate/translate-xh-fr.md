# WindyTranslate/translate-xh-fr

## Resumen

`WindyTranslate/translate-xh-fr` es un modelo de traducción automática neuronal para el par xhosa → francés, publicado por Windstorm Labs dentro de su catálogo abierto de modelos. Se trata de un modelo de la familia Marian (seq2seq transformer encoder-decoder) derivado de `Helsinki-NLP/opus-mt-xh-fr`, con licencia Apache 2.0, y pensado para generación de texto condicionada a una tarea de traducción (`text2text-generation`).

El modelo cuenta con unos 75,7 millones de parámetros y un tamaño de repositorio de 0,3 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o en GPUs de consumo. Su relevancia radica en cubrir un par lingüístico de bajos recursos (xhosa, una lengua bantú de Sudáfrica, hacia francés) donde los modelos multilingües grandes suelen rendir de forma desigual y con costes de despliegue elevados.

Es importante señalar que los pesos de este repositorio no son los originales de Helsinki-NLP: Windstorm Labs aplicó una transformación numérica deliberada y documentada (`epsilon-noise-fog`) sobre 72 de los 254 tensores, con una delta máxima absoluta de 5,243e-07. No se trata de un reentrenamiento, sino de una modificación de procedencia, tal y como declara la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 75.753.660 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (la model card menciona que existen builds CTranslate2 INT8 fuera de este repo) |
| Idiomas soportados | xhosa (xh) como origen, francés (fr) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredado directamente de `Helsinki-NLP/opus-mt-xh-fr`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO; la model card no detalla el proceso de entrenamiento original de Helsinki-NLP.

La única innovación o modificación documentada respecto al modelo base es la transformación `epsilon-noise-fog`, aplicada sobre 72 de los 254 tensores con una delta máxima absoluta de 5,243e-07. La model card indica explícitamente que no es un entrenamiento y que la verificación se realizó tensor a tensor contra el original el 26 de julio de 2026. No se documentan técnicas de decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Traducción automática de xhosa a francés en una única dirección (`xh` → `fr`).
- Generación de texto condicionada a traducción mediante `AutoModelForSeq2SeqLM` y `generate()`.
- Procesamiento por lotes con padding (`padding=True`) para traducir varias frases en una pasada.
- Integración directa con la librería `transformers` y el pipeline `translation`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción de documentación y materiales de ONG en Sudáfrica: el modelo permite traducir textos del xhosa al francés para informes, actas o comunicados destinados a socios francófonos, con un coste de inferencia mínimo al ser un modelo de 75,7 M de parámetros.
- Localización de contenido web y aplicaciones: integrado en un pipeline de `transformers`, puede traducir cadenas de interfaz o artículos del xhosa al francés en lotes, aprovechando su tamaño reducido para desplegarse en servidores modestos.
- Subtitulado y transcripción de medios: combinado con un sistema ASR que transcriba audio en xhosa, el modelo puede generar subtítulos en francés para vídeos educativos o divulgativos.
- Investigación lingüística comparada: al ser un par de bajos recursos, sirve como línea base reproducible para estudiar el rendimiento de modelos Marian en lenguas bantúes frente a modelos multilingües grandes.
- Atención al ciudadano en contextos bilingües: permite traducir consultas o formularios redactados en xhosa a francés para su revisión por personal francófono, aunque con la cautela de la calidad limitada del modelo.
- Evaluación de transformaciones de pesos: dado que documenta una modificación numérica verificada tensor a tensor, puede usarse como caso de estudio de procedencia y trazabilidad en repositorios de modelos derivados.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (xhosa → francés) | 33,53 | 10,65 | Usable |

La model card aclara que se trata de una puntuación de cribado medida el 4 de agosto de 2026, no de un resultado de publicación. Las bandas definidas por el autor son: Excelente ≥60, Buena 45–60, Usable 30–45, Limitada 15–30, No recomendada <15 (chrF++). El modelo se sitúa en la banda "Usable", en el extremo inferior.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 300 MB para los pesos (75,7 M de parámetros × 4 bytes), más overhead de activaciones; cabe holgadamente en cualquier GPU de consumo.
- En fp16/bf16 el peso ronda los 150 MB; con cuantización INT8 (builds CTranslate2 mencionados pero no incluidos) bajaría a unos 75 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; funciona igualmente en CPU.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForSeq2SeqLM`), pipeline `translation`, endpoints de Hugging Face; la model card menciona builds CTranslate2 INT8 fuera de este repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WindyTranslate/translate-xh-fr | 75,7 M | no disponible | apache-2.0 | Hugging Face | Derivado de opus-mt-xh-fr con pesos modificados; chrF++ 33,53 en FLORES-200 dev (48 frases) |
| Helsinki-NLP/opus-mt-xh-fr | no disponible en la información | no disponible | apache-2.0 | Hugging Face | Modelo base original; sin métricas publicadas en la información disponible |
| Modelos multilingües grandes (p. ej. familia NLLB) | no disponible en la información | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Una única dirección de traducción: xhosa → francés; no soporta el sentido inverso ni otros pares.
- La evaluación es una puntuación de cribado sobre 48 frases de FLORES-200 dev, no un resultado de publicación; la fiabilidad estadística es limitada.
- Los pesos están modificados respecto al original de Helsinki-NLP mediante `epsilon-noise-fog`; la model card indica que la verificación de diferencias es una afirmación sobre procedencia, no sobre calidad.
- La calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado, según advierte el autor.
- Riesgo de alucinación y errores de traducción propio de modelos Marian pequeños en pares de bajos recursos; se recomienda revisión humana en usos sensibles.
- No se documentan sesgos específicos ni cobertura de variantes dialectales del xhosa.
- Licencia Apache 2.0: permite uso comercial con atribución; la model card incluye el aviso de atribución requerido a Helsinki-NLP/opus-mt-xh-fr.
- No se incluyen builds CTranslate2 INT8 en el repositorio; quien los necesite debe generarlos o buscarlos fuera.
- No se documenta longitud máxima de contexto ni comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-xh-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-xh-fr
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-xh-fr
- Aplicación web del autor: https://windytraveler.com
