# tech006/Qwen4-35B-A3B-Turkish-LoRA

## Resumen

Qwen4-35B-A3B-Turkish-LoRA es un adaptador LoRA publicado por el usuario tech006 sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a mejorar el turco del modelo en ortografía, puntuación, refranes y expresiones idiomáticas. No es un modelo completo, sino un conjunto de pesos delta distribuidos en formato GGUF (f16, aproximadamente 77 MB) que se aplican sobre el modelo base mediante llama.cpp u Ollama. La versión publicada es la v5, entrenada en cuatro rondas sucesivas sobre la v4.

El adaptador se entrenó con un objetivo muy concreto: corregir problemas detectados en el turco del modelo base, como la mezcla de caracteres chinos y palabras en inglés en respuestas turcas, errores en el uso del apóstrofo, en la escritura separada de "de/da" y "ki", y en la ortografía de palabras con caracteres turcos. También incorpora la capacidad de invocar una herramienta (`yazim_kurali_ara`) que recupera el texto de la guía ortográfica de la TDK (Türk Dil Kurumu) y obliga al modelo a basar su respuesta únicamente en ese texto.

El modelo base, Qwen4-35B-A3B, es un modelo de arquitectura MoE con atención lineal en algunas capas, pero la información disponible en esta ficha no detalla sus especificaciones completas. El adaptador declara licencia Apache 2.0 y está etiquetado únicamente para el idioma turco. El repositorio tiene 116 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen/Qwen4-35B-A3B; el base es un transformer MoE con capas de atención lineal |
| Parametros totales | 50.135.040 (solo el adaptador LoRA, según safetensors) |
| Parametros activos | no disponible (corresponde al modelo base, no al adaptador) |
| Longitud de contexto | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF f16 para el adaptador; la cuantización del base es independiente |
| Idiomas soportados | tr (turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos variantes: `qwen4_turkce_lora_v5.gguf` y `qwen4_turkce_lora_v5_birlesik.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 32, alpha 64 y dropout 0,05, entrenado con transformers y PEFT en bf16 (sin Unsloth), sobre una GPU RTX PRO 6000 de 96 GB en Colab. Los módulos objetivo incluyen las proyecciones de atención completa (q, k, v, o), las proyecciones de atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y el experto compartido del MoE. La pérdida se calcula únicamente sobre las respuestas del asistente, con 1 época, tamaño de lote 16, programación cosine y longitud máxima de ejemplo de 2048 tokens.

El entrenamiento se realizó en cuatro rondas acumulativas. La primera ronda usó 9.698 ejemplos (pares pregunta-respuesta de la Enciclopedia del Islam, 3.000 ejemplos de Aya en turco escritos por humanos y 3.762 ejemplos de conversación general, uso de herramientas y escritura). La tercera ronda añadió 6.686 ejemplos centrados en reglas ortográficas de la TDK, apóstrofos y caracteres turcos. La cuarta ronda incorporó 5.938 ejemplos de respuesta basada en el texto de la guía de la TDK mediante herramienta, preguntas gramaticales con justificación y repeticiones. La quinta ronda sumó 9.853 ejemplos, principalmente de refranes y expresiones idiomáticas (5.743), apóstrofos y sus excepciones (1.110) y repeticiones. Una segunda ronda con rango 64 fue descartada por olvidar el uso del apóstrofo.

Las fuentes de datos incluyen la guía ortográfica de la TDK (yazim.tdk.gov.tr), el dataset Aya de CohereLabs, el diccionario ortográfico turco de asimokby, turkish-grammar-mmlu y el Wikcionario turco (CC BY-SA) para refranes y expresiones. Parte de los datos de entrenamiento se generó con asistencia de IA, según indica la model card.

## Capacidades

- Generación de texto en turco con menor mezcla de caracteres chinos y palabras en inglés que el modelo base.
- Corrección ortográfica: apóstrofo (`Ankara'da`), escritura separada de "de/da" y "ki", uso de "hâlâ", corrección de caracteres turcos (`şöför` → `şoför`).
- Conocimiento de refranes y expresiones idiomáticas: identificación, significado y distinción entre refrán y expresión.
- Uso de herramienta (`yazim_kurali_ara`) para consultar el texto de la guía ortográfica de la TDK y basar la respuesta en esa fuente, citándola.
- Respuesta razonada a preguntas gramaticales de opción múltiple.
- Capacidad de decidir cuándo invocar la herramienta: en una prueba de 12 preguntas, acertó 12/12 (invocó en 10 preguntas ortográficas y no invocó en 2 preguntas generales).
- El adaptador se usa con el modo de razonamiento desactivado (`reasoning_effort: off`, `enable_thinking: false`) según la configuración recomendada por el autor.

## Casos de uso

- Corrección ortográfica y de puntuación en turco: el adaptador mejora la detección de apóstrofos, "de/da" y "ki" separados, y errores de caracteres turcos, por lo que puede integrarse en un corrector previo a la publicación de textos en turco.
- Asistencia de escritura en turco para hablantes no nativos: el modelo corrige y justifica las reglas ortográficas, apoyándose en la herramienta de consulta a la TDK para reducir invenciones de reglas.
- Atención al cliente en turco: al reducir la mezcla de idiomas en las respuestas, el adaptador es adecuado para conversaciones multi-turno donde se requiere que la respuesta sea íntegramente en turco.
- Enseñanza de refranes y expresiones idiomáticas: con un 82,0 % de acierto en un examen de opción múltiple de 300 preguntas, puede usarse como apoyo en materiales didácticos de turco, con revisión humana.
- Verificación de textos administrativos o formales: el adaptador se entrenó con ejemplos de escritura formal y correspondencia oficial, por lo que puede asistir en la revisión de documentos con requisitos ortográficos estrictos.
- Integración en pipelines de CI/CD para documentación en turco: mediante llama.cpp u Ollama, el adaptador puede aplicarse como paso de revisión ortográfica en la generación automática de documentación.
- Asistente local personal en turco: el autor lo entrenó para un proyecto de asistente local; el tamaño reducido del adaptador (unos 77 MB) permite aplicarlo sobre el base sin duplicar el modelo completo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Prueba | Taban (sin LoRA) | v4 (escala 0,8) | v5 (escala 0,8) | v5 (escala 1,0) |
|---|---|---|---|---|
| Refranes y expresiones (300 preguntas, opción múltiple) | 66,7 % | 79,7 % | 82,0 % (246/300) | 81,3 % (244/300) |
| Gramática (667 preguntas, opción múltiple) | 38,1 % | 41,1 % | 40,9 % | 23,8 % |
| Invocación de herramienta TDK (12 preguntas) | no disponible | no disponible | 12/12 | no disponible |

Desglose de v5 a escala 0,8: refranes 83,3 %, expresiones 80,7 %. En una prueba manual de 14 preguntas puntuada por Google Gemini (escala sobre 100), la v4 obtuvo 82,5 a escala 0,8 y 70,0 a escala 1,0, frente a 61,8 del base; esta prueba no se repitió con la v5. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 77 MB en f16; el requisito de VRAM lo determina el modelo base Qwen4-35B-A3B, no el adaptador.
- Al ser un modelo MoE de 35B con aproximadamente 3B de parámetros activos (según el nombre), el base requiere VRAM considerable; no se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas: el autor entrenó en una RTX PRO 6000 de 96 GB; para inferencia del base se necesita una GPU con VRAM suficiente para el modelo completo o cuantizado, dato no disponible.
- Despliegue mediante llama.cpp (`llama-server` con `--lora-scaled`) u Ollama, usando el archivo `qwen4_turkce_lora_v5_birlesik.gguf` para la base de Ollama.
- Configuración recomendada: escala 0,8; razonamiento desactivado mediante `chat_template_kwargs`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turkish-LoRA (v5) | LoRA sobre MoE | 50,1 M (adaptador) | no disponible | Apache 2.0 | Turco: ortografía, refranes, gramática |
| Qwen/Qwen4-35B-A3B (base) | MoE | 35B totales / ~3B activos | no disponible | no disponible | Modelo general |
| v4 del mismo adaptador | LoRA sobre MoE | no disponible | no disponible | Apache 2.0 | Versión anterior, sin refranes |

No se dispone de información sobre otros adaptadores LoRA comparables para turco en la documentación proporcionada.

## Limitaciones y advertencias

- La gramática no mejora: en la prueba de 667 preguntas, la v5 obtiene 40,9 % frente al 41,1 % de la v4 y el 38,1 % del base; sigue siendo un punto débil.
- A escala 1,0 el rendimiento en gramática cae al 23,8 %; el autor recomienda usar escala 0,8.
- Las excepciones del apóstrofo se confunden sin herramienta: el modelo puede aceptar formas incorrectas como "Türkçe'nin", "Ankaralı'ların", "Türk Dil Kurumu'ndan" o "TBMMye" en lugar de las correctas.
- No rechaza refranes inventados: en 2 de 2 casos probados, atribuyó significado a refranes falsos como si fueran reales.
- Asigna significados incorrectos a algunos refranes, por ejemplo "Taş yerinde ağırdır".
- Con la herramienta activada, puede mostrarse demasiado conservador y no corregir errores que no aparecen literalmente en la salida de la herramienta ("gelicem", "hiç bir", "Herkez").
- Puede inventar justificaciones gramaticales aunque la corrección sea correcta.
- El adaptador está orientado exclusivamente al turco; no se declaran capacidades multilingües.
- La información sobre el modelo base (contexto, cuantizaciones, requisitos de hardware) no está disponible en esta ficha.
- Parte de los datos de entrenamiento se generó con asistencia de IA, lo que puede introducir sesgos o errores en los ejemplos.

## Enlaces

- [Hugging Face: tech006/Qwen4-35B-A3B-Turkish-LoRA](https://huggingface.co/tech006/Qwen4-35B-A3B-Turkish-LoRA)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Dataset CohereLabs/aya_dataset](https://huggingface.co/datasets/CohereLabs/aya_dataset)
- [Dataset asimokby/Turkish-Spelling-Dictionary](https://huggingface.co/datasets/asimokby/Turkish-Spelling-Dictionary)
- [Guía ortográfica de la TDK](https://yazim.tdk.gov.tr)
- [Wikcionario turco](https://tr.wiktionary.org)
