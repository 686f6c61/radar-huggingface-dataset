# sankity/opus-mt-en-de-ct2-int8

## Resumen

`opus-mt-en-de-ct2-int8` es una conversión a CTranslate2 en cuantización int8 del modelo de traducción automática `Helsinki-NLP/opus-mt-en-de`, desarrollado por el Grupo de Investigación en Tecnología del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. No es un modelo nuevo: se trata del mismo conjunto de pesos del checkpoint original, reempaquetado para inferencia eficiente en CPU con CTranslate2 4.9.4.

El modelo resuelve traducción neuronal inglés-alemán con una arquitectura transformer encoder-decoder y tokenización SentencePiece, y su interés práctico radica en el tamaño reducido del artefacto (0,1 GB de repositorio, 75,9 MB el fichero `model.bin`) y en la latencia medida por el autor (51,0 ms de media por frase en CPU con 4 hilos y beam 1). Es relevante para despliegues de traducción en entornos sin GPU, servicios de bajo coste o pipelines de procesamiento por lotes donde el rendimiento por vatio y la huella de memoria importan más que la calidad estado del arte.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT), tokenizador SentencePiece |
| Parametros totales | no disponible (peso `model.bin` int8 de 75 979 635 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles como origen y aleman como destino (par en-de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), con `source.spm`, `target.spm`, `shared_vocabulary.json`, `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint `Helsinki-NLP/opus-mt-en-de` de OPUS-MT, un transformer encoder-decoder con tokenización SentencePiece independiente para origen y destino. El artefacto publicado se generó con `ct2-transformers-converter` de CTranslate2 4.9.4 aplicando cuantización int8 y copiando los ficheros `source.spm`, `target.spm` y `vocab.json` junto al binario de pesos.

La model card no documenta el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de ajuste fino con RLHF o DPO; esos datos corresponden al proyecto OPUS-MT original y no se detallan en esta conversión. Tampoco se describe ninguna innovación técnica adicional más allá de la propia conversión a CTranslate2 int8, que reduce la huella de memoria y acelera la inferencia en CPU.

## Capacidades

- Traducción de texto inglés a alemán, tarea única del pipeline `translation`.
- Inferencia en CPU con CTranslate2, sin necesidad de GPU.
- Ejecución con beam search configurable (el autor valida con beam 1).
- Tokenización SentencePiece mediante `source.spm` y `target.spm`.
- Soporte de vocabulario compartido (`shared_vocabulary.json`) para mapear tokens entre origen y destino.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se declara soporte multilingüe más allá del par inglés-alemán.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el artefacto de 75,9 MB puede integrarse en un contenedor ligero que traduzca ficheros Markdown o cadenas de recursos durante la build, sin depender de GPU ni de servicios externos.
- Localización de interfaces y catálogos de producto: con 51,0 ms por frase en CPU de 4 hilos, un servidor modesto puede traducir lotes de cadenas en segundo plano y mantener la latencia por debajo de lo perceptible en tareas asíncronas.
- Atención al cliente con traducción de tickets: el modelo puede preprocesar mensajes de usuarios en inglés antes de enrutarlos a equipos germanoparlantes, usando CTranslate2 para servir peticiones concurrentes con poca memoria.
- Procesamiento por lotes de corpus de investigación: al ser int8 y caber en memoria de cualquier máquina, permite traducir grandes volúmenes de texto en entornos académicos sin infraestructura GPU.
- Servicios de traducción en el borde (edge) o en dispositivos con recursos limitados: el tamaño reducido del binario facilita despliegues en Raspberry Pi o contenedores pequeños donde un modelo de varios GB no cabría.
- Generación de subtítulos o transcripciones bilingües: combinado con un ASR en inglés, el modelo puede producir la versión alemana de transcripciones en tiempo casi real gracias a la baja latencia medida en CPU.
- Evaluación comparativa de cuantizaciones: sirve como referencia int8 frente al checkpoint original en float32 para medir pérdida de calidad y ganancia de velocidad en experimentos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica proporcionada por el autor es una validación de latencia sobre 5 frases curadas EN→DE en CPU con 4 hilos, beam 1 y tokens de origen terminados en `</s>`:

| Metrica | Valor |
|---|---|
| Latencia media por frase | 51,0 ms |
| Latencia p95 | 63,2 ms |
| Entorno | CPU, 4 hilos, beam 1 |
| Ejemplo | `Good morning, how are you today?` → `Guten Morgen, wie geht's dir heute?` |

No hay datos de BLEU, chrF, MMLU, HumanEval ni GSM8K en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el fichero de pesos int8 ocupa 75,9 MB, por lo que la memoria residente es del orden de cientos de MB incluyendo vocabulario y buffers.
- GPU recomendadas: no se especifican; CTranslate2 puede ejecutar en GPU, pero el autor solo valida en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU convencional; también en dispositivos de baja potencia.
- Opciones de despliegue: CTranslate2 (formato nativo del artefacto), con bindings de Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son el formato objetivo de este artefacto.
- Latencia y throughput estimados: 51,0 ms de media y 63,2 ms p95 por frase en CPU con 4 hilos y beam 1; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-de-ct2-int8` | no disponible (binario int8 de 75,9 MB) | no disponible | 51,0 ms/frase en CPU (4 hilos, beam 1) | CC BY 4.0 | Hugging Face, 21 descargas |
| `Helsinki-NLP/opus-mt-en-de` (original) | no disponible | no disponible | no disponible en esta ficha | CC BY 4.0 | Hugging Face |
| Otros modelos OPUS-MT en-de convertidos a CTranslate2 | no disponible | no disponible | no disponible | CC BY 4.0 (según upstream) | no disponible |

La comparativa se limita al checkpoint original del que deriva, ya que no se han proporcionado datos de alternativas comparables en la información disponible.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo nuevo: cualquier sesgo o limitación del checkpoint `Helsinki-NLP/opus-mt-en-de` se hereda íntegramente.
- La cuantización int8 puede introducir degradación de calidad frente al modelo en float32; no se publican métricas de BLEU o chrF que cuantifiquen esa pérdida.
- Solo cubre el par inglés-alemán; no traduce otros idiomas ni direcciones inversas.
- No hay información sobre longitud máxima de contexto ni sobre comportamiento en frases muy largas.
- Riesgo de alucinación en traducción automática: el modelo puede generar traducciones plausibles pero incorrectas en terminología especializada, nombres propios o texto ambiguo.
- La licencia CC BY 4.0 exige atribución a OPUS-MT y a la Universidad de Helsinki; es compatible con uso comercial siempre que se cumpla la atribución.
- El autor declara que no se usan pesos de NLLB, lo que conviene tener en cuenta si se compara con modelos de la familia NLLB.
- El repositorio tiene 21 descargas y 0 likes; no hay evidencia comunitaria de uso en producción ni informes independientes de calidad.
- El autor no publica la versión de CTranslate2 recomendada para cargar el binario, aunque la conversión se hizo con 4.9.4.

## Enlaces

- Hugging Face: https://huggingface.co/sankity/opus-mt-en-de-ct2-int8
- Checkpoint original: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- OPUS-MT modelo en-de (zip): https://object.pouta.csc.fi/OPUS-MT-models/en-de/opus-2020-02-26.zip
