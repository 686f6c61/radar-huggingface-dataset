# Nimruz/Persian-Ezafe-ParsBERT

## Resumen

Nimruz/Persian-Ezafe-ParsBERT es un modelo de clasificación de tokens (token classification) en persa desarrollado por Nimruz, especializado en resolver la ezafe no escrita (los sufijos -e y -ye) en texto persa. Se trata de un fine-tuning de HooshvareLab/bert-fa-zwnj-base, un BERT persa de 12 capas nativo de ZWNJ (Zero Width Non-Joiner) con 117,7 millones de parámetros. El problema que resuelve es uno de los modos de fallo sintáctico más difíciles en la conversión de grafemas a fonemas (G2P) persa: determinar cuándo una palabra lleva ezafe y cuándo no, algo que el texto persa no marca de forma explícita.

El modelo está diseñado como una capa modular y quirúrgica de desambiguación de ezafe y reparación de tallos (stem-repair), pensada para integrarse en pipelines de síntesis de voz (TTS) de persa iraní en producción. Su relevancia reside en que combina una latencia muy baja en CPU (15,7 ms de mediana en caliente) con un rendimiento de referencia en tareas de ezafe, y cuenta con una licencia Apache-2.0 limpia desde el punto de vista comercial.

Según la model card, el modelo alcanza el primer puesto en ezafe tanto en el benchmark académico externo MahtaFetrat/SentenceBench (84,39% F1 / 95,18% Acc, con 0/400 solapamiento con los datos de entrenamiento) como en pruebas contrastivas de pares mínimos con la misma palabra siguiente (96,7% Acc / 96,8% F1 / 28/30 pares exactos / 0,38% PER), cuando se combina con Reza2kn/negara-g2p-clean-v7.1 (42,5 ms en CPU, 7,2 veces más rápido que LLMs de 0,6B en GPU de Apple M4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) de 12 capas, nativo de ZWNJ; tarea de token classification |
| Parametros totales | 117.708.290 (117,7M) segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | fa (persa / farsi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en HooshvareLab/bert-fa-zwnj-base, un BERT persa de 12 capas y 117,7 millones de parámetros entrenado con manejo nativo de ZWNJ (Zero Width Non-Joiner), el carácter invisible que se usa en persa para controlar la unión de letras. Sobre esta base se ha realizado un fine-tuning para token classification, cuya tarea es etiquetar las palabras de una oración para determinar la presencia de ezafe. El modelo incorpora además módulos auxiliares publicados junto con los pesos: un léxico quirúrgico de reparación de tallos (stem lexicon) de 444 entradas a nivel de palabra, artefactos de benchmark y código de inferencia independiente bajo Apache-2.0.

La model card indica que no se publican las oraciones de entrenamiento (nota de privacidad y datos). El modelo está diseñado de forma modular: conserva las elecciones de homógrafos del modelo base mediante un guard (HOMOGRAPH_SURFACES) y puede emparejarse con cualquier backbone G2P persa, como negara-g2p-clean-v7.1. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre si se aplicó RLHF o DPO (tampoco aplica de forma habitual a un modelo BERT de clasificación de tokens).

## Capacidades

- Clasificación de tokens para la desambiguación de la ezafe no escrita (-e / -ye) en texto persa.
- Conversión de grafemas a fonemas (G2P) persa dentro de un pipeline modular junto a un backbone G2P.
- Reparación de tallos (stem-repair) mediante un léxico quirúrgico de 444 entradas a nivel de palabra.
- Integración con síntesis de voz (TTS) de persa iraní para producir una pronunciación sintácticamente correcta.
- Procesamiento de persa con manejo nativo de ZWNJ, gracias al modelo base bert-fa-zwnj-base.
- Capacidades contrastivas sobre pares mínimos: distingue marcos sintácticos donde la misma palabra siguiente lleva ezafe (atributivo) o no la lleva (predicativo).
- Tag "endpoints_compatible" en el Hub, que indica compatibilidad con la inferencia de endpoints.

## Casos de uso

- Síntesis de voz (TTS) en persa para audiolibros y narración: el modelo etiqueta cada palabra con o sin ezafe en 15,7 ms en CPU, permitiendo que el motor TTS pronuncie correctamente las terminaciones -e y -ye sin que el texto las marque de forma explícita. Es adecuado por su baja latencia y por su rendimiento de referencia en ezafe en el corpus de audiobook de SentenceBench/mana-tts (2,63% PER).
- Pipeline modular de G2P en producción: el modelo se acopla como capa de desambiguación sintáctica delante de cualquier backbone G2P persa (por ejemplo, negara-g2p-clean-v7.1), sin necesidad de sustituir el sistema base, consiguiendo un tiempo total de 42,5 ms en CPU.
- Asistentes de voz y lectura de texto en tiempo real en dispositivos sin GPU: la combinación completa corre en CPU en decenas de milisegundos, lo que permite desplegar lectura de textos persas en móviles, navegadores o sistemas embebidos sin depender de aceleradores gráficos.
- Sistemas de accesibilidad para personas con discapacidad visual: la correcta pronunciación de la ezafe mejora la inteligibilidad de lectores de pantalla que leen documentos legales, prensa o literatura persa, donde errores de ezafe alteran el significado (por ejemplo, estructuras atributivas frente a predicativas).
- Procesamiento de texto persa para tareas de análisis sintáctico ligero: al etiquetar la ezafe se identifica el modificador nominal de una frase, lo que sirve para extracción de sintagmas nominales, normalización de texto y preprocesado de datasets de voz.
- Localización y doblaje automatizado de contenido en persa: el modelo actúa como paso de preanotación fonética en la generación de guiones de voz, reduciendo la intervención manual de revisión sobre las ezafes ambiguas.
- Investigación en G2P persa: el modelo y sus artefactos de benchmark permiten reproducir evaluaciones contrastivas de pares mínimos y comparar con modelos como Homo-GE2PE-Persian, negara-g2p-clean-v7.1 o persian-g2p-0.6b.

## Benchmarks y rendimiento

La model card presenta una comparativa completa de pipelines G2P persa en el benchmark externo MahtaFetrat/SentenceBench (400 oraciones doradas: 88 de CommonVoice, 100 de Mana-TTS y 212 de homógrafos) y en el conjunto contrastivo Nimruz de pares mínimos (60 oraciones no vistas, 30 pares). La tabla siguiente resume los datos proporcionados:

| Modelo | Parametros | Dispositivo y p50 en caliente | Ezafe F1 SentenceBench (Acc) | PER SentenceBench (Global · CV / Mana / Homo) | Homografos SentenceBench (212) | Ezafe pares minimos Acc (F1) | Pares exactos (30) | PER pares minimos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MahtaFetrat/Homo-GE2PE-Persian* | 8,3M | CPU 31,2 ms | 82,18% (94,73%) | 3,61% (3,29 / 3,63 / 3,74) | 147/212 (69,3%) | 61,7% (63,5%) | 7/30 (23,3%) | 3,23% |
| Reza2kn/negara-g2p-clean-v7.1 | 8,1M | CPU 27,8 ms | 83,25% (94,76%) | 3,70% (3,67 / 2,56 / 4,74) | 129/212 (60,8%) | 58,3% (59,0%) | 6/30 (20,0%) | 2,62% |
| mehdi-hf/persian-g2p-0.6b (Qwen3-0.6B) | 596,1M | GPU M4 304,4 ms | 83,40% (94,90%) | 3,54% (3,15 / 3,27 / 3,97) | 147/212 (69,3%) | 76,7% (78,1%) | 16/30 (53,3%) | 1,97% |
| Nimruz/Persian-Ezafe-ParsBERT + Negara v7.1 | 125,8M | CPU 42,5 ms (7,2x mas rapido) | 84,39% (95,18%) | 3,64% (3,38 / 2,63 / 4,66) | 129/212 (60,8%) | 96,7% (96,8%) | 28/30 (93,3%) | 0,38% |

*\*Comunidad documenta que el corpus HomoRich-G2P-Persian usado para entrenar Homo-GE2PE tenía 403 filas solapadas con SentenceBench; tanto mehdi-hf/persian-g2p-0.6b como Nimruz/Persian-Ezafe-ParsBERT tienen 0/400 de solapamiento.*

La model card también incluye una comparativa independiente de clasificadores de ezafe:

| Modelo standalone | Parametros | p50 CPU en caliente | Ezafe SentenceBench (2.787 palabras, 360 oraciones alineadas) | Ezafe pares minimos (60 oraciones) |
|---|---:|---:|---|---|
| abreza/persian-ezafe-albert | 11,1M | 16,7 ms | F1 83,64% (P 74,4% / R 95,5% / Acc 94,65%) | 96,7% (F1 96,8%, 28/30 pares) |
| Nimruz/Persian-Ezafe-ParsBERT | 117,7M | 15,7 ms | F1 83,31% (P 76,1% / R 92,0% / Acc 94,73%) | 96,7% (F1 96,8%, 28/30 pares) |

La model card señala como compromisos honestos que, en homógrafos literarios raros, persian-g2p-0.6b (69,3%) y Homo-GE2PE (69,3%) superan a negara-g2p-clean-v7.1 (60,8%) porque el modelo conserva las elecciones de homógrafos del modelo base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval o GSM8K) en la información disponible, al no tratarse de un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la información; el modelo tiene 117,7 millones de parámetros y se ejecuta en CPU en 15,7 ms (mediana en caliente), por lo que las necesidades de memoria son reducidas. El tamaño del repositorio es de 0,5 GB.
- GPU recomendadas: no se detallan GPU concretas en la información disponible. La model card se centra en ejecución en CPU y compara con LLMs de 0,6B que corren en GPU de Apple M4; no se especifican modelos como A100, H100 o RTX 4090 para este modelo.
- Si cabe en GPU de consumo: no disponible de forma explícita, pero por el tamaño del modelo (117,7M) sería viable en GPU de consumo; no se enumeran cuales.
- Opciones de despliegue: la librería indicada es transformers, y el tag "endpoints_compatible" está presente en el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: mediana en caliente en CPU de 15,7 ms para el clasificador de ezafe; 42,5 ms para el pipeline completo con negara-g2p-clean-v7.1 en CPU, descrito como 7,2 veces más rápido que el LLM de 0,6B en GPU de Apple M4 (304,4 ms). No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Ezafe SentenceBench | Ezafe pares minimos | Latencia CPU | Licencia / disponibilidad |
|---|---:|---|---:|---:|---:|---|
| Nimruz/Persian-Ezafe-ParsBERT | 117,7M | Clasificador de ezafe + capa modular G2P | 84,39% F1 / 95,18% Acc (pipeline); 83,31% F1 / 94,73% Acc (standalone) | 96,7% Acc / 96,8% F1 / 28/30 | 15,7 ms standalone; 42,5 ms pipeline | Apache-2.0, en Hugging Face |
| abreza/persian-ezafe-albert | 11,1M | Clasificador de ezafe standalone | F1 83,64% / Acc 94,65% | 96,7% Acc / 96,8% F1 / 28/30 | 16,7 ms | Informacion de licencia no disponible en la busqueda proporcionada |
| MahtaFetrat/Homo-GE2PE-Persian | 8,3M | Pipeline G2P completo | 82,18% F1 / 94,73% Acc | 61,7% Acc / 63,5% F1 / 7/30 | 31,2 ms | Disponible en Hugging Face; datos de entrenamiento con 403 filas solapadas con SentenceBench segun la comunidad |
| mehdi-hf/persian-g2p-0.6b (Qwen3-0.6B) | 596,1M | Pipeline G2P basado en LLM | 83,40% F1 / 94,90% Acc | 76,7% Acc / 78,1% F1 / 16/30 | 304,4 ms en GPU M4; CPU no disponible | 0/400 de solapamiento con SentenceBench |
| Reza2kn/negara-g2p-clean-v7.1 | 8,1M | Backbone G2P (ByT5) | 83,25% F1 / 94,76% Acc | 58,3% Acc / 59,0% F1 / 6/30 | 27,8 ms | Disponible en Hugging Face; se usa como componente base en el pipeline |

## Limitaciones y advertencias

- El modelo conserva las elecciones de homógrafos del modelo base mediante el guard HOMOGRAPH_SURFACES, por lo que en homógrafos literarios raros (212 homógrafos de SentenceBench) se queda en 60,8%, por detrás de modelos como persian-g2p-0.6b y Homo-GE2PE (69,3%).
- Es un modelo específico para ezafe y G2P persa: no es un modelo de propósito general y no sirve para generación de texto, código, matemáticas, visión ni otras tareas fuera de la clasificación de tokens en persa.
- Solo soporta el idioma persa (fa); no se documenta cobertura de otros idiomas.
- La longitud de contexto máxima no está indicada en la información disponible; conviene verificar el límite de la arquitectura BERT base antes de usarse en documentos muy largos.
- No se publican las oraciones de entrenamiento, por lo que no se puede auditar completamente la composición ni el sesgo de los datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero se debe comprobar la compatibilidad de licencias del modelo base y de los componentes externos (por ejemplo, negara-g2p-clean-v7.1) al combinarlos en producción.
- En el benchmark de SentenceBench, la combinación con negara-g2p-clean-v7.1 obtiene 3,64% PER global, ligeramente por encima del 3,54% de persian-g2p-0.6b, por lo que hay un compromiso entre latencia y calidad para ciertos homógrafos.
- Como todo modelo probabilístico, existe riesgo de errores de etiquetado en construcciones sintácticas ambiguas; conviene validar con datos propios del dominio de aplicación.
- Los datos de benchmarks provienen de la model card del propio autor; no están verificados de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nimruz/Persian-Ezafe-ParsBERT
- Modelo base: https://huggingface.co/HooshvareLab/bert-fa-zwnj-base
- Benchmark académico externo MahtaFetrat/SentenceBench: https://huggingface.co/datasets/MahtaFetrat/SentenceBench
- Backbone G2P partnerario negara-g2p-clean-v7.1: https://huggingface.co/Reza2kn/negara-g2p-clean-v7.1
- Comparativa Homo-GE2PE-Persian: https://huggingface.co/MahtaFetrat/Homo-GE2PE-Persian
- Comparativa persian-g2p-0.6b: https://huggingface.co/mehdi-hf/persian-g2p-0.6b
- Comparativa abreza/persian-ezafe-albert: https://huggingface.co/abreza/persian-ezafe-albert
- Perfil del autor: https://huggingface.co/Nimruz
- Imagen de comparativa de benchmarks referenciada en la model card: assets/benchmark_comparison.png (ruta relativa en el repositorio del modelo)
