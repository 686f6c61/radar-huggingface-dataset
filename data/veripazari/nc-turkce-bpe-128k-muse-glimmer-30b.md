# veripazari/nc-turkce-bpe-128k-muse-glimmer-30b

## Resumen

El repositorio `veripazari/nc-turkce-bpe-128k-muse-glimmer-30b` no contiene un modelo de lenguaje, sino un **tokenizer** de tipo byte-level BPE para `transformers`. Se trata de una extensión del tokenizer de Muse-Glimmer-30B con el vocabulario turco de NC-128k, un BPE entrenado desde cero sobre corpus turco. El autor original es `nesicn`, y VeriPazarı lo archiva bajo licencia Apache 2.0 para la comunidad de IA turca.

El objetivo es reducir el coste de tokenización del turco, un idioma aglutinante con morfología compleja que los tokenizers multilingües genéricos fragmentan en exceso. Según la model card, el mismo texto turco consume un 30,8 % menos de tokens (de 275,4 a 189,4 tokens por cada 1.000 caracteres) y la F1 de fronteras morfológicas sube de 36,20 a 57,32. El precio es un ligero empeoramiento en inglés (+4,9 % de tokens) y en código (+2,6 %).

Es relevante porque demuestra una técnica de sustitución de vocabulario que preserva el tamaño del vocabulario (202.048) y los IDs de tokens especiales, lo que simplifica la integración en pipelines existentes. Aun así, no es un modelo utilizable por sí solo: los nuevos tokens carecen de embeddings entrenados y no debe usarse directamente con los pesos originales de Muse-Glimmer-30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (tokenizer, no modelo de lenguaje) |
| Parametros totales | no disponible (no es un modelo de pesos; el repo ocupa 0,0 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo base Muse-Glimmer-30B) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` y ficheros auxiliares de tokenizer (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El tokenizer es un BPE de nivel de byte con un vocabulario de 202.048 entradas, idéntico en tamaño al de Muse-Glimmer-30B. La construcción se realizó con la herramienta `bpe-tokenizer-editor` 0.2.0 mediante `merge_from(nc, max_vocab_size=202048)`: las reglas de fusión de NC-128k se anteponen a las del tokenizer base y se insertan 100.567 tokens turcos en los IDs de los 100.567 tokens de mayor ID del tokenizer original, que se descartan. El resto de IDs no cambia. Los tokens de un solo carácter, los especiales con formato `<…>` o `[…]` y los ya presentes en el vocabulario base se conservan; se excluyeron 163 tokens de NC que eran fragmentos UTF-8 incompletos.

El resultado es sin pérdidas: `decode(encode(x)) == x` en todos los textos de prueba y no se genera `<unk>`. El normalizador, la pre-segmentación, el decoder, la plantilla y la plantilla de chat son los del tokenizer de destino. El repositorio incluye `merged-to-original-token-ids.json`, que mapea cada ID al token o fragmentos correspondientes en el tokenizer original, útil para inicializar los embeddings de los tokens nuevos antes de reentrenar.

## Capacidades

- Tokenización y detokenización sin pérdidas de texto turco e inglés, incluyendo código fuente.
- Reducción del consumo de tokens en turco: −30,8 % (275,4 → 189,4 tokens por 1.000 caracteres).
- Mejora de la segmentación morfológica: F1 de fronteras de 36,20 a 57,32 sobre el corpus `turkish-nlp-suite/turkish-morph-analysis`.
- Preservación de IDs de tokens especiales y del tamaño de vocabulario, lo que permite reutilizar plantillas de chat y configuración existentes.
- Compatibilidad con `transformers` (carga como `TokenizersBackend` con `tokenizer.json`); la model card indica la versión 5.22.2.
- No incluye tool calling, razonamiento, visión ni capacidades generativas propias: estas dependen del modelo al que se acople.
- Mantiene la segmentación de palabras inglesas y de código original en un 92,5 % de los casos.

## Casos de uso

- **Adaptación de Muse-Glimmer-30B al turco:** sustituir el tokenizer original por este y reentrenar los embeddings de los 100.567 tokens nuevos usando `merged-to-original-token-ids.json` para inicializarlos a partir de los fragmentos originales; el ahorro de tokens reduce el coste de entrenamiento y de inferencia en turco.
- **Reducción de costes de inferencia en producción turca:** con un 30,8 % menos de tokens por el mismo texto, se recorta proporcionalmente el coste por petición y se amplía el contexto efectivo en aplicaciones de chat, resumen o clasificación en turco.
- **Preprocesamiento de corpus turcos para entrenamiento:** usar el tokenizer para tokenizar grandes volúmenes de texto (prensa, Wikipedia, foros) antes de entrenar o hacer fine-tuning, con mejor alineación morfológica que facilita tareas de etiquetado y análisis.
- **Sistemas de búsqueda y recuperación (RAG) en turco:** al reducir el número de tokens, caben más documentos en la ventana de contexto del modelo base, lo que mejora la cobertura de recuperación en asistentes documentales.
- **Análisis morfológico y NLP lingüístico:** emplear la segmentación mejorada (F1 57,32) en pipelines de análisis de sufijos, lematización o etiquetado morfológico del turco.
- **Evaluación comparativa de tokenizers:** usar el repositorio como referencia reproducible para medir fertility y coste de tokenización frente a NC-128k, Arcus o el tokenizer original en experimentos académicos.

## Benchmarks y rendimiento

Datos de la model card (tokenizer, no benchmarks de modelo):

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | Morfología F1 ↑ | EN tok/1.000 ↓ | Código tok/1.000 ↓ | EN segmentado como original ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-30B (original) | 202.048 | 275,4 | 2,131 | 36,20 | 224,3 | 293,3 | 100 % |
| Este tokenizer | 202.048 | 189,4 | 1,464 | 57,32 | 235,4 | 300,9 | 92,5 % |
| NC-128k | 128.000 | 184,8 | 1,429 | 57,28 | 268,1 | 349,0 | no disponible |
| Arcus (Magibu) | 245.353 | 204,7 | 1,583 | 46,08 | 225,1 | 293,8 | 97,6 % |

Corpus de evaluación: 2.128 documentos turcos (2,37 M de caracteres) de cuatro dominios equiponderados (Resmî Gazete, Wikipedia, prensa y Ekşi Sözlük), todos de 2026; inglés sobre `Salesforce/wikitext` (`wikitext-103-raw-v1`, test); código sobre `openai/openai_humaneval` (test, prompt + `canonical_solution`); morfología sobre `turkish-nlp-suite/turkish-morph-analysis` (`cekimli`, 163.112 palabras).

## Requisitos de hardware

- El tokenizer en sí no requiere GPU: se ejecuta en CPU y su huella de memoria es de unos pocos megabytes (el repo ocupa 0,0 GB).
- El coste real de hardware depende del modelo base Muse-Glimmer-30B al que se acople, del cual no se proporcionan datos de VRAM en la información disponible.
- Para el reentrenamiento de los embeddings nuevos se necesita hardware suficiente para el modelo base, no disponible en esta ficha.
- Despliegue del tokenizer: cualquier entorno con `transformers` (incluida la versión 5.22.2 citada); no requiere vLLM, llama.cpp ni TGI para la tokenización, aunque estos motores pueden cargarlo si el modelo base lo soporta.
- Latencia y throughput de tokenización: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 | Morfología F1 | EN tok/1.000 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este tokenizer | 202.048 | 189,4 | 57,32 | 235,4 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (original) | 202.048 | 275,4 | 36,20 | 224,3 | no disponible | Hugging Face |
| NC-128k | 128.000 | 184,8 | 57,28 | 268,1 | no disponible | Hugging Face |
| Arcus (Magibu) | 245.353 | 204,7 | 46,08 | 225,1 | no disponible | Hugging Face |

Este tokenizer ofrece el mejor equilibrio entre turco e inglés de la comparativa: supera a Arcus en turco y morfología con un vocabulario menor, y mantiene el inglés mucho mejor que NC-128k, a costa de un 4,9 % más de tokens en inglés que el original.

## Limitaciones y advertencias

- **No usar directamente con los pesos originales de Muse-Glimmer-30B:** los tokens nuevos ocupan IDs de tokens descartados cuyos embeddings pertenecen a otros tokens; hay que inicializar y entrenar los embeddings nuevos antes de usar el modelo.
- Los 100.567 tokens turcos nuevos no tienen embeddings entrenados; sin fine-tuning el modelo producirá salidas incorrectas con ellos.
- Ligero empeoramiento en inglés (+4,9 % de tokens) y en código (+2,6 %); solo el 92,5 % de los fragmentos ingleses se segmentan igual que en el original.
- No se conservaron 163 tokens de NC por ser fragmentos UTF-8 incompletos, lo que puede afectar a casos límite con caracteres poco frecuentes.
- No hay datos publicados sobre sesgos, alucinación o rendimiento generativo, porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación externa.
- La licencia Apache 2.0 cubre el tokenizer; el uso comercial del modelo base resultante depende de la licencia de Muse-Glimmer-30B, no disponible en esta información.

## Enlaces

- Hugging Face (archivo de VeriPazarı): https://huggingface.co/veripazari/nc-turkce-bpe-128k-muse-glimmer-30b
- Fuente original (nesicn): https://huggingface.co/nesicn/nc-turkce-bpe-128k-muse-glimmer-30b
- Tokenizer NC-128k: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Modelo base Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Herramienta `bpe-tokenizer-editor`: https://github.com/malibayram/bpe-tokenizer-editor
- Tokenizer Arcus (Magibu): https://huggingface.co/magibu/Arcus
- Plataforma VeriPazarı: https://veripazari.com.tr
