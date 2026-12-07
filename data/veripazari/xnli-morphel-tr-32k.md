# veripazari/xnli-morphel-tr-32k

## Resumen

MorpheL TR-32K es un tokenizador especializado para turco, desarrollado originalmente por NIRVLab y redistribuido en Hugging Face por VeriPazarı bajo el identificador `veripazari/xnli-morphel-tr-32k`. No es un modelo de lenguaje generativo, sino un componente de preprocesado léxico: un tokenizador de vocabulario fijo (32.071 piezas) entrenado sobre el subconjunto turco del corpus XNLI de Facebook (800.404 frases). Su propósito es adaptar la segmentación subpalabra a la morfología aglutinante del turco, un idioma en el que los tokenizadores BPE estándar fragmentan excesivamente las palabras por la acumulación de sufijos.

La innovación técnica es el algoritmo MorpheL, que combina información mutua puntual (PMI) entre prefijos y sufijos candidatos con perturbación de Gumbel para seleccionar de forma estocástica los puntos de corte dentro de cada palabra. Frente a BPE-Dropout, la aleatoriedad queda guiada por señal morfológica y se filtra mediante una heurística de transición vocal-consonante, lo que reduce cortes lingüísticamente implausibles. El resultado son métricas de fertilidad (1,4363 tokens por palabra), cobertura de vocabulario completa y tasa OOV nula sobre el corpus de entrenamiento.

Es relevante para investigadores de PLN en lenguas de bajos recursos y morfológicamente ricas que necesiten un tokenizador con menor longitud de secuencia y mejor alineación morfológica antes de entrenar o afinar modelos transformer en turco. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB (solo artefactos de tokenizador, sin pesos de modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador MorpheL (segmentación MI + Gumbel); no es un modelo neuronal |
| Parametros totales | no disponible (tokenizador, sin pesos de red) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos de tokenizador Hugging Face (tokenizer.json / vocab / merges); sin safetensors ni GGUF |
| Tamano de vocabulario | 32.071 tokens |
| Tokens especiales | `<s>`, `<pad>`, `</s>`, `<unk>`, `<mask>` |
| Top-k | 4 |
| Temperatura (entrenamiento) | 1,0 (derivación de vocabulario con T=0) |
| Umbral de MI | 0,0 (se conservan cortes con MI > 0) |
| Frecuencia mínima | 2 |
| Corpus de entrenamiento | `facebook/xnli` subconjunto `tr`, todos los splits (800.404 frases) |
| Conjunto de vocales | turco (ı, İ, ö, ü, â, î, û + ASCII) |

## Arquitectura y entrenamiento

MorpheL no es una red neuronal, sino un algoritmo de segmentación estadística. Para cada palabra, puntúa los límites intra-palabra candidatos mediante información mutua puntual entre el prefijo y el sufijo resultantes; solo los límites con MI positiva entran en el pool de candidatos. Sobre ese pool aplica perturbación de Gumbel para muestrear el número de cortes de forma estocástica durante el entrenamiento (temperatura 1,0), mientras que en inferencia se usa temperatura 0 para una segmentación determinista. Una heurística de transición vocal-consonante descarta de antemano posiciones lingüísticamente implausibles. La tabla global de MI se acumula sobre todo el corpus, no por frase, para garantizar estabilidad.

El entrenamiento se realizó sobre las 800.404 frases del subconjunto turco de XNLI (todas las particiones), con frecuencia mínima 2 y top-k 4. El vocabulario resultante tiene 32.071 piezas. No se documenta en la información disponible el uso de RLHF, DPO ni fases posteriores de ajuste, algo esperable al tratarse de un tokenizador. La model card menciona que la documentación original fue traducida al turco por VeriPazarı y que el tokenizador original pertenece a NIRVLab.

## Capacidades

- Segmentación subpalabra morfológicamente consciente para turco, con menor fertilidad que BPE, WordPiece y Unigram según la tabla de la model card.
- Cobertura de vocabulario completa (1,0000) y tasa OOV nula (0,0000) sobre el corpus de entrenamiento.
- Reducción de la longitud media de secuencia a 16,97 tokens por frase y ratio de 0,1918 tokens por carácter.
- Modo estocástico para entrenamiento (temperatura 1,0) y modo determinista para inferencia (temperatura 0).
- Integración directa con `transformers` mediante `AutoTokenizer`.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un tokenizador.
- Capacidad multilingüe limitada al turco; no se documenta soporte para otras lenguas.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos transformer: el tokenizador reduce la longitud de secuencia (16,97 tokens por frase de media), lo que baja el coste computacional de atención y permite cubrir más texto por ventana.
- Investigación en morfología computacional: permite comparar segmentaciones MorpheL frente a BPE o WordPiece sobre el mismo corpus XNLI para estudiar el impacto de la alineación morfológica en tareas posteriores.
- Clasificación de texto en turco (NLI, análisis de sentimiento): al preservar mejor los límites morfológicos, se espera una representación más informativa de palabras aglutinadas antes de pasar por un encoder.
- Sistemas de bajos recursos: su entrenamiento sobre un corpus público (XNLI) y licencia Apache 2.0 facilitan su reutilización en proyectos académicos sin coste de licencia.
- Etiquetado y análisis lingüístico: la segmentación determinista en inferencia sirve para tokenizar de forma reproducible corpus turcos en pipelines de anotación.
- Baseline en experimentos de tokenización: sirve como referencia frente a tokenizadores estándar en estudios comparativos de fertilidad, cobertura y OOV en turco.

## Benchmarks y rendimiento

La model card incluye métricas del tokenizador sobre el corpus de entrenamiento, pero las columnas de BPE, WordPiece y Unigram están sin rellenar (el autor indica que deben completarse tras ejecutar los notebooks de baseline). No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K, etc.) en la información disponible, algo coherente con que no sea un modelo generativo.

| Metrica | BPE | WordPiece | Unigram | MorpheL |
|---|---|---|---|---|
| Fertilidad (tokens/palabra) ↓ | no disponible | no disponible | no disponible | 1,4363 |
| Tokens/caracter ↓ | no disponible | no disponible | no disponible | 0,1918 |
| Longitud media de secuencia ↓ | no disponible | no disponible | no disponible | 16,97 |
| Cobertura de vocabulario ↑ | no disponible | no disponible | no disponible | 1,0000 |
| Tasa OOV ↓ | no disponible | no disponible | no disponible | 0,0000 |

## Requisitos de hardware

- VRAM para inferencia: despreciable; un tokenizador no requiere GPU y se ejecuta en CPU con memoria en el orden de decenas de MB.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para tokenizar.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Despliegue: biblioteca `transformers` (`AutoTokenizer.from_pretrained`), o exportación a `tokenizers` para uso en pipelines de preprocesado.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un tokenizador estadístico con tabla de MI, el coste por palabra es bajo pero no se documentan cifras.

## Comparativa con modelos similares

| Tokenizador | Idioma | Vocabulario | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MorpheL TR-32K (este) | turco | 32.071 | MI + Gumbel, morfológico | Apache 2.0 | Hugging Face (0 descargas) |
| BPE estándar (p. ej. GPT-2 / Llama) | multilingüe | 32k–128k | fusiones por frecuencia | variable | amplia |
| WordPiece (BERT multilingual) | multilingüe | ~119k | verosimilitud de subpalabras | Apache 2.0 (BERT) | amplia |
| Unigram (SentencePiece, T5/mT5) | multilingüe | 32k–250k | modelo probabilístico | Apache 2.0 | amplia |

No se dispone de métricas comparativas publicadas para BPE, WordPiece ni Unigram en el mismo corpus en la información proporcionada, por lo que la comparación cuantitativa queda pendiente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; solo tokeniza.
- Entrenado exclusivamente sobre el subconjunto turco de XNLI (800.404 frases); puede presentar sesgos de dominio y de registro propios de ese corpus.
- La cobertura de vocabulario de 1,0000 y la tasa OOV de 0,0000 se miden sobre el propio corpus de entrenamiento; en texto fuera de dominio la cobertura real será menor.
- Las métricas comparativas frente a BPE, WordPiece y Unigram no están publicadas; no se puede afirmar superioridad empírica frente a esos tokenizadores sin datos.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribución a NIRVLab y a VeriPazarı según la model card.
- El repositorio redistribuido por VeriPazarı tiene 0 descargas y 0 likes; conviene verificar la integridad de los artefactos frente al repositorio original de NIRVLab.
- La documentación original está en turco; la versión en castellano de esta ficha es una síntesis y puede omitir matices del texto original.

## Enlaces

- Repositorio Hugging Face (redistribución): https://huggingface.co/veripazari/xnli-morphel-tr-32k
- Repositorio original del autor: https://huggingface.co/NIRVLab/xnli-morphel-tr-32k
- Plataforma de distribución: https://veripazari.com.tr
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/xnli
