# saostad/cohere-transcribe-2.0-nano-fa

## Resumen

`saostad/cohere-transcribe-2.0-nano-fa` es un ajuste fino (fine-tune) para reconocimiento automático del habla (ASR) en persa/farsi del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado por el usuario saostad. El modelo parte de una arquitectura FastConformer como codificador y un decodificador Transformer, ambos publicados bajo licencia Apache 2.0, y se ha especializado en transcripción de audio en farsi mediante 234,6 horas de datos de voz en persa procedentes de cinco corpus distintos.

La relevancia actual del modelo radica en que ofrece un ASR en persa con licencia permisiva (Apache 2.0) y con pesos disponibles en formatos estándar (safetensors y ONNX), lo que facilita su integración en pipelines de producción sin restricciones comerciales. Además, soporta dos modos de prompt (`language=None` y `language="fa"`) y mantiene el vocabulario original del modelo base con tokens `<|fa|>` preasignados, evitando redimensionar los embeddings.

La versión de diciembre de 2026 incorpora más datos de entrenamiento, reparación de palabras pegadas de Common Voice, aumento de datos (velocidad, volumen y ruido) y eliminación de todas las frases de validación y test del conjunto de entrenamiento. El repositorio ocupa 3,3 GB e incluye también un adaptador opcional para canto en persa sobre voces aisladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Transformer (decoder), modelo `cohere_asr_v2` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos safetensors y ONNX) |
| Idiomas soportados | persa/farsi (`fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `CohereLabs/cohere-transcribe-2.0-nano`: un codificador FastConformer seguido de un decodificador Transformer, etiquetado internamente como `cohere_asr_v2`. El ajuste fino se realizó sobre 234,6 horas de audio en persa repartidas en cinco conjuntos: `shekar-ai/Neyshekar` (86,1 h, CC0-1.0), `MahtaFetrat/Mana-TTS` (70,0 h, CC0-1.0, un solo hablante leyendo artículos de revista), `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean` (42,2 h, Mozilla Common Voice), `fsicoli/common_voice_22_0` (24,4 h de frases nuevas, CC0-1.0, de las cuales 10,9 h no estaban validadas por la comunidad y se filtraron comparando con la salida de la versión anterior) y `google/fleurs` `fa_ir` train (11,9 h, CC-BY-4.0, con normalización ortográfica del texto).

Entre las innovaciones técnicas destacables, el modelo conserva el vocabulario original del base con tokens `<|fa|>` y `<|unklang|>` preasignados y un fallback de bytes UTF-8, por lo que no requiere redimensionar los embeddings. Se entrenó con ambos modos de prompt (`language=None` y `language="fa"`), de modo que la inferencia estándar con `transformers` funciona directamente, incluido el troceado automático de audio largo cuando se usa `language=None`. La versión de diciembre de 2026 añadió variación de velocidad, volumen y ruido durante el entrenamiento, reparó palabras pegadas de Common Voice (por ejemplo, `نرمافزار` → `نرم‌افزار`) y eliminó todas las frases de validación y test del conjunto de entrenamiento. La versión anterior sigue disponible en la revisión `042872a`.

## Capacidades

- Reconocimiento automático del habla en persa/farsi, con salida de texto transcrito.
- Soporte de dos modos de prompt de idioma: `language=None` (token `<|unklang|>`) y `language="fa"` (token `<|fa|>`).
- Troceado automático de audio largo mediante `language=None` en la inferencia estándar de `transformers`.
- Compatibilidad con el vocabulario original del modelo base sin redimensionar embeddings.
- Adaptador opcional para canto en persa sobre voces aisladas (el modo por defecto es voz hablada).
- Exportación a ONNX además de safetensors.
- No se indica soporte de tool calling, agentes, visión ni audio generativo; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en persa: el modelo puede convertir audio de voz hablada en texto con un WER normalizado del 5,2 % en el test de Neyshekar, adecuado para actas y búsqueda posterior sobre el texto.
- Subtitulado y accesibilidad de vídeo en farsi: integrado en un pipeline que extrae audio y lo pasa por el modelo con `language="fa"`, genera subtítulos con CER normalizado del 1,5 % en Neyshekar.
- Atención al cliente en persa: transcripción de llamadas grabadas para análisis de calidad y extracción de motivos de contacto, aprovechando la licencia Apache 2.0 para uso comercial.
- Archivado y digitalización de audio histórico: el modelo admite audio largo mediante troceado automático con `language=None`, útil para digitalizar grabaciones de radio o conferencias.
- Investigación lingüística y creación de corpus: transcripción de grabaciones de campo en farsi para construir datasets anotados, con métricas de WER/CER reproducibles sobre FLEURS y Common Voice.
- Pipeline de búsqueda por voz en aplicaciones: transcripción en tiempo real o diferida de consultas habladas en persa antes de pasarlas a un motor de búsqueda o a un LLM.
- Evaluación comparativa de ASR en persa: el modelo sirve como referencia con licencia permisiva frente a otros sistemas propietarios, con resultados publicados en cuatro conjuntos de test.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Test set | Clips | WER (version anterior) | WER (esta version) | CER (esta version) | WER / CER estandar |
|---|---|---|---|---|---|
| Neyshekar test, frases nunca vistas en entrenamiento | 777 | 8,5 % | 5,2 % | 1,5 % | 5,49 % / 1,59 % |
| Common Voice 26 Persian Clean test | 341 | 12,5 % | 8,7 % | 1,9 % | 19,50 % / 3,51 % |
| Google FLEURS fa_ir test | 858 | 16,1 % | 8,4 % | 3,5 % | 10,93 % / 4,23 % |
| Common Voice 22 test, solo frases nuevas | 1.239 | 31,9 % | 20,6 % | 7,1 % | 29,82 % / 8,66 % |

Todas las transcripciones se realizaron con `language=None` y decodificación greedy. Se excluyeron clips de más de 30 s o que fallaban comprobaciones básicas de texto. La métrica WER/CER normalizada trata variantes ortográficas como equivalentes (`میزد` = `می زد`, `همه‌ی` = `همه`) y CER ignora espacios; la métrica estándar solo elimina puntuación y diacríticos y convierte medios espacios en espacios. Bajo la métrica estándar, el WER de Common Voice 26 subió de 15,75 % a 19,50 % porque esta versión escribe `می زد` donde la referencia tiene `میزد`, mientras que CER bajó de 4,23 % a 3,51 %. El autor advierte que los splits de Neyshekar comparten frases entre hablantes: 1.372 de los 2.149 clips de test (64 %) leen una frase que otro hablante también lee en el split de entrenamiento; esta versión se entrenó sin frases de validación ni test, pero continúa desde la versión anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 3,3 GB en disco (safetensors + ONNX), pero el tamaño de pesos no se declara.
- GPU recomendadas: no disponible; el autor ofrece una demo gratuita en Google Colab con GPU T4, lo que indica que cabe en una GPU consumer de gama media.
- Cabe en GPU consumer: sí, al menos en una T4 según la demo de Colab incluida (`colab_demo.ipynb`).
- Opciones de despliegue: `transformers` (librería declarada), ONNX Runtime (pesos ONNX incluidos), endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia explícito es el modelo base `CohereLabs/cohere-transcribe-2.0-nano`, del que este es un fine-tune para persa; no se publican métricas del base en farsi para comparar directamente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `saostad/cohere-transcribe-2.0-nano-fa` | no disponible | no disponible | Apache 2.0 | Hugging Face, safetensors y ONNX |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos ASR en persa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`).
- El WER en Common Voice 22 (solo frases nuevas) es del 20,6 % normalizado y 29,82 % estándar, notablemente peor que en Neyshekar o FLEURS; el rendimiento depende mucho del dominio y del hablante.
- Los splits de Neyshekar comparten frases entre hablantes: el 64 % de los clips de test leen frases presentes en entrenamiento, lo que puede inflar la métrica de ese conjunto.
- La métrica estándar de WER en Common Voice 26 empeoró respecto a la versión anterior (15,75 % → 19,50 %) por diferencias ortográficas en la escritura de medios espacios; hay que elegir la métrica de evaluación con cuidado.
- El modelo está especializado únicamente en persa/farsi; no se declara soporte multilingüe.
- El adaptador de canto es opcional y está pensado para voces aisladas; la voz hablada es el modo por defecto.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen `google/fleurs` bajo CC-BY-4.0, lo que puede requerir atribución si se redistribuye el modelo o sus derivados.
- No se dispone de información sobre sesgos, tasas de alucinación en ASR ni latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/saostad/cohere-transcribe-2.0-nano-fa
- Demo en Google Colab (T4, micrófono en vivo): https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa/blob/main/colab_demo.ipynb
- Revisión anterior del modelo: https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa/tree/042872a0f01b611de90593a021e0aa2e497249f3
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Mana-TTS: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
- Dataset Common Voice 26 Persian Clean: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
