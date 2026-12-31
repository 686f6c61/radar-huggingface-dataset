# taranek/nib-grammar

## Resumen

nib-grammar es un modelo de corrección gramatical, ortográfica y de puntuación (GEC, grammar error correction) obtenido mediante fine-tuning de google/gemma-4-E2B-it. Lo desarrolla el autor taranek como pieza central de Nib, un asistente de escritura para macOS. Su objetivo es corregir texto en inglés, alemán y polaco con cambios mínimos, preservando el registro y el estilo del autor: si el texto está bien, lo devuelve sin tocar.

El modelo se distribuye como un único archivo GGUF cuantizado en Q4_K_M de 1,88 GB, con unos 2 GB de memoria en uso según mediciones con llama.cpp en un M1 Max. Frente al Gemma 4 E2B original con un prompt largo, reduce el tiempo por comprobación de 0,51 s a 0,23 s y mejora notablemente la tasa de falsos positivos: de 95 textos correctos, modifica 3 frente a los 27 del original.

La relevancia actual está en su enfoque "on-device": un corrector especializado, pequeño y rápido que se ejecuta localmente sin depender de API, con un vocabulario reducido a 113.229 piezas (de las 262.144 de Gemma) seleccionadas para inglés, alemán y polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (fine-tuning); detalles internos no disponibles |
| Parametros totales | 3.084.438.307 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (configuración recomendada en llama.cpp) |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante publicada) |
| Idiomas soportados | en, de, pl (otros idiomas funcionan carácter a carácter con peores resultados) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

nib-grammar es un fine-tuning de google/gemma-4-E2B-it, un modelo de la familia Gemma 4 con unos 3,08 mil millones de parámetros. El autor no detalla la arquitectura interna más allá de indicar que deriva del modelo base; tampoco especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO. Los conjuntos de datos declarados son juancavallotti/multilingual-gec y fahiiim/TypoFormer-Synthetic-Dataset.

Una innovación destacable es la poda del vocabulario: se conservan 113.229 de las 262.144 piezas de Gemma, elegidas para inglés, alemán y polaco, lo que reduce el tamaño del archivo y acelera la inferencia. Además, el modelo se ha entrenado para responder en JSON con la forma `{"corrected": "..."}` ante un system prompt fijo, de modo que no requiere forzar el formato en tiempo de inferencia. También se eliminaron las partes de imagen y audio del modelo base: solo procesa texto.

## Capacidades

- Corrección de gramática, ortografía y puntuación en inglés, alemán y polaco.
- Preservación del estilo: no reescribe ni acorta frases; mantiene jerga y registro ("gonna" se queda como "gonna").
- Detección de texto correcto: devuelve la entrada sin cambios cuando no hay errores.
- Salida estructurada en JSON (`{"corrected": "..."}`) aprendida durante el entrenamiento.
- Instrucciones mediante system prompt fijo; temperatura 0 recomendada.
- Soporte de la etiqueta de razonamiento `enable_thinking` como marcador de entrenamiento, sin efecto real en la calidad (desactivarla cambió 2 de 136 respuestas).
- Procesamiento por frases individuales, no de documentos largos.
- Capacidades multilingües limitadas a los tres idiomas entrenados; el resto se procesa carácter a carácter.
- No incluye visión ni audio.

## Casos de uso

- Corrección en tiempo real en editores de texto: integrado vía llama-server local, el modelo corrige cada frase en unos 0,23 s en un M1 Max, adecuado para sugerencias mientras se escribe.
- Asistentes de escritura de escritorio: Nib lo usa como motor de proofreading en macOS, aprovechando su bajo consumo de memoria (unos 2 GB) para ejecutarse junto a otras aplicaciones.
- Revisión de mensajes de trabajo en inglés y alemán: los tests del autor se basan en mensajes cortos de ámbito laboral, donde el modelo muestra su mejor rendimiento (81/84 en inglés, 45/47 en alemán).
- Normalización de texto polaco sin diacríticos: corrige textos escritos sin letras polacas (chrF de 68,7 frente a 58,6 del modelo base en traducción posterior), útil para usuarios que escriben rápido sin teclado polaco.
- Pipeline de preprocesado para traducción: al mejorar la calidad del texto de entrada en polaco, incrementa la fidelidad de traducciones posteriores (chrF 73,2 frente a 71,5).
- Filtrado de falsos positivos en herramientas de corrección: su alta tasa de textos correctos sin modificar (92 de 95) lo hace apto para entornos donde cambiar texto válido es costoso, como documentación técnica o comunicaciones formales.
- Servicio local con múltiples slots: con `-c 8192` y cuatro slots en llama.cpp, puede atender varias peticiones concurrentes en una máquina de escritorio.

## Benchmarks y rendimiento

| Test | Gemma 4 E2B | nib-grammar |
|---|---|---|
| Mensajes en inglés (84) | 77 | 81 |
| Mensajes en alemán (47) | 34 | 45 |
| Texto correcto dejado intacto (95) | 68 | 92 |
| Pares held-out, F0.5 (primeros 300) | 0,42 | 0,85 |
| Conjunto de regresión de Nib (52) | 52 | 49 |
| Polaco a inglés, chrF (200 frases) | 71,5 | 73,2 |
| Polaco a inglés sin letras polacas, chrF (100) | 58,6 | 68,7 |
| Tiempo típico por comprobación | 0,51 s | 0,23 s |

Notas del autor: los conjuntos son pequeños, por lo que diferencias de uno o dos puntos son poco significativas; los textos held-out provienen de las mismas fuentes que el entrenamiento, lo que favorece a nib-grammar; el conjunto de regresión de Nib favorece al Gemma original porque su prompt se ajustó sobre él. El tiempo se midió como mediana en un M1 Max.

## Requisitos de hardware

- VRAM/memoria estimada: unos 2,08 GB en uso con Q4_K_M, medido con llama.cpp en un M1 Max con contexto de 8.192 tokens y cuatro slots tras 35 mensajes.
- Archivo único de 1,88 GB (nib-grammar-Q4_K_M.gguf).
- Cabe en GPU de consumo: cualquier tarjeta con 3 GB o más de VRAM; también en Apple Silicon (probado en M1 Max).
- GPU recomendadas: no se especifican; por tamaño, cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100 sin problemas.
- Despliegue: llama.cpp (llama-server), con la opción `--cache-ram 0` recomendada para servidores de larga duración.
- Latencia: 0,23 s por comprobación (mediana en M1 Max); throughput no disponible.
- Nota: evitar `response_format` en llama.cpp build b9158 (92 de 136 mensajes sin respuesta usable); usar gramática GBNF si se necesita JSON garantizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nib-grammar | ~3,08 B | 8.192 | GEC en, de, pl on-device | apache-2.0 | GGUF en HF |
| google/gemma-4-E2B-it | ~3,08 B | no disponible | Modelo generalista multimodal | Gemma 4 | HF |
| Modelos GEC especializados (p. ej. TypoFormer) | no disponible | no disponible | Corrección de typos | no disponible | dataset en HF |

Frente al Gemma 4 E2B original, nib-grammar es más rápido (0,23 s frente a 0,51 s), más preciso en corrección (F0.5 de 0,85 frente a 0,42) y mucho más conservador con texto correcto (92/95 frente a 68/95), a costa de perder multimodalidad y cobertura de idiomas. No se dispone de comparativas con otros modelos GEC publicados en la información proporcionada.

## Limitaciones y advertencias

- Puede corregir un typo a la palabra equivocada: "i have thee roommates" se convirtió en "I have the roommates" en lugar de "three".
- No acorta ni reescribe frases largas; es una decisión de diseño.
- El polaco es más débil que el inglés y el alemán, y las traducciones de polaco a inglés a veces son incorrectas.
- No comprende la intención del autor: las correcciones deben revisarse antes de enviar.
- Vocabulario reducido a 113.229 piezas: otros idiomas funcionan carácter a carácter con resultados peores.
- Sin soporte de imagen ni audio (eliminados del modelo base).
- Evitar `response_format` en llama.cpp build b9158; usar gramática GBNF para JSON garantizado.
- La etiqueta `enable_thinking` no implica razonamiento real; es solo un marcador de entrenamiento.
- En servidores de larga duración, usar `--cache-ram 0` para evitar que llama.cpp retenga prompts antiguos en memoria.
- Los benchmarks son pequeños y algunos favorecen al modelo por proceder de las mismas fuentes de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taranek/nib-grammar
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Proyecto Nib: https://github.com/taranek/nib
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset juancavallotti/multilingual-gec: https://huggingface.co/datasets/juancavallotti/multilingual-gec
- Dataset fahiiim/TypoFormer-Synthetic-Dataset: https://huggingface.co/datasets/fahiiim/TypoFormer-Synthetic-Dataset
