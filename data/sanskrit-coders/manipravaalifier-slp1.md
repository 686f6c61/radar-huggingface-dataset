# sanskrit-coders/manipravaalifier-slp1

## Resumen

`sanskrit-coders/manipravaalifier-slp1` es un modelo neuronal compacto, publicado por el equipo `sanskrit-coders`, disenado para restaurar palabras sánscritas que han quedado deformadas al escribirse en el alfabeto tamil (una escritura deficiente para representar el sánscrito) y convertirse posteriormente a devanagari mediante la transliteración `sanscript::tamil::transliterate_tamil`. El problema que resuelve es el de la reconstrucción de la ortografía sánscrita correcta dentro de textos de manipravala (textos híbridos sánscrito-tamil), dejando intacto el tamil auténtico. Se distribuye como un grafo ONNX en versión FP32 y cuantizada dinámicamente a INT8, junto con dos diccionarios FST (uno sánscrito de 648.251 entradas y otro tamil nativo de 168.555 entradas).

La arquitectura es una conformer bidireccional del tipo "edit-tagger" denominada Extended-SLP1, con una cabeza de identificación de idioma sánscrito/tamil. El tamaño del repositorio es de 0,1 GB y está pensado para inferencia en CPU, sin necesidad de GPU. La relevancia actual reside en que, a diferencia de la transliteración mecánica o la de tablas manuales, combina una red neuronal con diccionarios FST para reducir el CER del 6,39% al 1,32% sobre textos reales no vistos, sin falsos positivos en tamil puro (0 de 56).

Se trata de un lanzamiento reciente (creado y actualizado el 29 de diciembre de 2026) con licencia MIT, orientado a desarrolladores y filólogos que trabajan con corpus indicios y necesitan corrección lingüística de alta precisión en un flujo de transliteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer bidireccional (Extended-SLP1 Edit-Tagger) con cabeza de identificación sánscrito/tamil |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y cuantización dinámica INT8 |
| Idiomas soportados | sánscrito (sa), tamil (ta) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18) y ONNX INT8; diccionarios FST |

## Arquitectura y entrenamiento

El modelo implementa una conformer bidireccional "edit-tagger" que etiqueta cada posición de la secuencia para decidir qué ediciones aplicar sobre el texto transliterado, apoyándose en una cabeza de clasificación para distinguir sánscrito de tamil nativo. Se acompaña de dos diccionarios FST compilados: `sanskrit.fst` (648.251 entradas, a partir de Monier-Williams, Apte, Śabdasāgara y stems de `doc_curation`) y `tamil_native.fst` (168.555 entradas, a partir del Madras University Tamil Lexicon, CRE-A y el *Nālāyira Divya Prabandham*). El pipeline usa un códec Extended-SLP1 descrito en `codec_spec.json`.

La información de entrenamiento disponible procede del kernel de Kaggle `vishvasvasuki/manipravaalifier-slp1-conformer-train` y del dataset `vishvasvasuki/manipravaalifier-slp1-data`. No se detalla en la model card el número exacto de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La innovación principal es híbrida: la red neuronal sobre ONNX combinada con los dos FST bidireccionales, lo que permite restaurar no solo palabras sánscritas completas sino también raíces sánscritas dentro de palabras híbridas con flexión tamil.

## Capacidades

- Restauración de palabras sánscritas deformadas tras escribir en escritura tamil y transliterar a devanagari.
- Detección y preservación de tamil nativo (sin falsos positivos reportados en la evaluación de 56 casos de tamil puro).
- Manejo de palabras híbridas manipravala: identifica raíces sánscritas dentro de palabras con terminaciones morfológicas tamil.
- Etiquetado de ediciones carácter a carácter y nivel de palabra (edit-tagger).
- Inferencia en CPU con dos variantes de precisión (FP32 y INT8 dinámico).
- Integración con flujos de transliteración basados en `sanscript::tamil::transliterate_tamil`.
- No se reportan capacidades de generación libre de texto, chat, tool calling, agentes ni razonamiento multi-paso; su ámbito es específicamente la corrección de transliteración.

## Casos de uso

- Limpieza de corpus manipravala para edición filológica digital: aplicar el modelo tras la transliteración tamil→devanagari para restituir la ortografía sánscrita y reducir el CER del 6,39% al 1,32% en textos reales no vistos.
- Normalización de corpus devanagari procedentes de fuentes tamil-escribanas, mejorando la calidad de vocabulario para entrenamiento posterior de modelos lingüísticos en sánscrito.
- Búsqueda y recuperación documental sobre textos híbridos: la restauración ortográfica permite indexar correctamente las palabras sánscritas en un motor de búsqueda léxica antes de consultar.
- Pipeline de digitalización de manuscritos impresos en tamil con abundante léxico sánscrito, donde la transliteración mecánica produce formas irreconocibles y el modelo corrige con 79,42% de F1 en edición de palabras.
- Integración en herramientas de anotación (por ejemplo, editores de texto con pipeline CLI en Rust) para que traductores revisen las sugerencias del modelo, que decide de forma explícita qué posiciones editar.
- Procesamiento en servidores sin GPU: al ser ONNX compacto con cuantización INT8, puede ejecutarse en entornos con CPU y baja latencia (51,0 ms de referencia) para validación masiva de corpus.
- Preprocesamiento de texto en educación o estudios religiosos (por ejemplo, comentarios como el *Rahasyatraya-sāra*), donde se requiere precisión carácter a carácter con falsos positivos nulos en tamil.

## Benchmarks y rendimiento

Evaluación sobre `eval/gold_benchmark.toml` con textos reales 100% no vistos:

| Motor | CER ↓ | WER ↓ | Word Edit Prec ↑ | Word Edit Rec ↑ | Word Edit F1 ↑ | Pure Tamil FP ↓ | Latencia CPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| No-op (transliteración tamil cruda) | 6,39% | 37,27% | 100,00% | 0,00% | 0,00% | 0 / 56 | 0,10 ms |
| Legacy `sanscript::tamil::manipravaalify` (`manual.tsv`) | 4,97% | 29,81% | 87,80% | 20,00% | 32,58% | 0 / 56 | 0,75 ms |
| Neural ONNX + dual FST | 1,32% | 10,14% | 83,03% | 76,11% | 79,42% | 0 / 56 | 51,0 ms |

Validación *Rahasyatraya-sāra* (3.142 secuencias): F1 de edición de caracteres del 93,77% con FPR de caracteres tamil del 0,10%.

No se han publicado otros benchmarks (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible; el modelo no es de propósito general.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye como ONNX FP32 (~0,1 GB de repositorio) y ONNX INT8 de un solo archivo, optimizado para CPU.
- VRAM estimada: no disponible, ya que el diseño es CPU-first y no requiere GPU para funcionar.
- GPUs recomendadas: no aplica; no hay recomendaciones de GPU en la documentación. Cualquier GPU con soporte ONNX Runtime podría ejecutarlo, pero no se reportan cifras.
- Consumo en GPU de consumo (RTX 4090, etc.): no aplica como requisito; el tamaño es muy reducido y cabe con holgura en cualquier GPU si se desea, aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo); CLI Rust `indic-transliteration/manipravaalifier` con subcomandos `download-model` y `run`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no son formatos aplicables).
- Latencia y throughput: latencia de CPU de 51,0 ms por referencia en el benchmark; throughput no disponible.

## Comparativa con modelos similares

| Método | Enfoque | CER ↓ | Word Edit F1 ↑ | Falsos positivos en tamil puro | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `manipravaalifier-slp1` | Conformer ONNX + dual FST | 1,32% | 79,42% | 0 / 56 | MIT | Hugging Face + GitHub |
| `sanscript::tamil::manipravaalify` (`manual.tsv`) | Tablas manuales | 4,97% | 32,58% | 0 / 56 | No disponible (depende de la librería) | Librería Rust `sanscript` |
| `transliterate_tamil` (no-op) | Transliteración mecánica | 6,39% | 0,00% | 0 / 56 | No disponible (depende de la librería) | Librería Rust `sanscript` |
| Modelos neuronales de transliteración Indic genéricos | Seq2seq | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los métodos evaluados en el mismo benchmark; no hay otras alternativas con cifras comparables publicadas en la información disponible.

## Limitaciones y advertencias

- Es un modelo especializado en una única tarea (restauración de ortografía sánscrita tras transliteración tamil→devanagari); no sirve como modelo generativo general ni de conversación.
- No se documenta el número de parámetros, la longitud máxima de contexto ni los datos de entrenamiento; conviene asumir capacidad secuencial limitada hasta verificar `config.json` y `codec_spec.json`.
- El rendimiento depende de la calidad de los diccionarios FST y de la tabla `manual.tsv` heredada; palabras sánscritas raras o ausentes del léxico pueden quedar sin restaurar o corregirse de modo incorrecto.
- La evaluación global es limitada: 56 casos de tamil puro para falsos positivos y un benchmark de texto manipravala; no se reportan métricas por dialecto, período o dominio.
- Riesgo de alucinación léxica: el edit-tagger puede proponer formas sánscritas plausibles que no correspondan al original, aunque el F1 de edición de palabras es del 79,42%.
- Licencia MIT: permite uso comercial y modificación con atribución; no obstante, las fuentes léxicas subyacentes (Monier-Williams, Apte, Śabdasāgara, Madras University Tamil Lexicon, CRE-A) tienen sus propias condiciones que conviene revisar antes de redistribuir los FST.
- El proyecto tiene 0 descargas y 1 like en Hugging Face; es un lanzamiento muy reciente sin madurez ni comunidad verificada en producción.
- No se documentan sesgos ni comportamiento en idiomas distintos de sánscrito y tamil.

## Enlaces

- Hugging Face: https://huggingface.co/sanskrit-coders/manipravaalifier-slp1
- Repositorio Rust y CLI: https://github.com/indic-transliteration/manipravaalifier
- Dataset de entrenamiento en Kaggle: `vishvasvasuki/manipravaalifier-slp1-data`
- Kernel de entrenamiento en Kaggle: `vishvasvasuki/manipravaalifier-slp1-conformer-train`
- Referencia de `sanscript::tamil::transliterate_tamil` (citada en la model card; sin URL directa disponible)
- Papel o blog del modelo: no disponible
