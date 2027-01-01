# Yurup/kaeru-models-v2

## Resumen

Kaeru Models v2 (`kaeru-v2-20m`) es un sistema de conversión kana-kanji para entrada de texto en japonés, desarrollado por Yurup para su integración en Kaeru IME, un IME local y bilingüe japonés-inglés. A diferencia de los modelos de lenguaje generativos, el sistema restringe la salida a candidatos existentes en el diccionario, eliminando por diseño las generaciones fuera de la lectura de entrada.

El sistema emplea una arquitectura de dos etapas: un modelo explorador (`explorer.k3`, 1,43 millones de parámetros) que filtra candidatos desde una red de lattice construida a partir del diccionario en aproximadamente 1,6 ms, y un modelo de puntuación contextual (`charlm.kclm`, 17,29 millones de parámetros) que evalúa los candidatos finalistas usando tanto el contexto izquierdo como el derecho respecto al cursor. En total suma 18,72 millones de parámetros en 19,86 MiB con cuantización INT8, ejecutándose en Rust puro sin dependencias de llama.cpp ni ONNX Runtime.

La relevancia del modelo radica en su eficiencia: la conversión tiene una mediana de 11,39 ms en un solo hilo de CPU (Core i5-12600), con un 88,00% de coincidencia exacta Top-1 en AJIMEE-Bench v1 y un 1,02% de tasa de error de caracteres (CER), superando en precisión al modelo anterior `kaeru-large` (97,7M parámetros) con una fracción del tamaño y del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: explorador de candidatos (lattice) + modelo de lenguaje de caracteres para puntuación contextual |
| Parametros totales | 18,72 millones (explorer: 1,43M; charlm: 17,29M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (soporta contexto izquierdo y derecho respecto al cursor, sin longitud máxima especificada) |
| Tipos de cuantizacion | INT8 (formato de producción); FP32 (pesos originales en safetensors) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | `.k3` / `.kclm` (formato propietario Rust, INT8); `safetensors` (FP32, para investigación y reentrenamiento) |

## Arquitectura y entrenamiento

El sistema no es un transformer generativo convencional, sino un pipeline de conversión en dos fases diseñado para IME. La primera fase (`explorer.k3`) construye y recorre una red de lattice de candidatos derivada del diccionario, seleccionando los candidatos más prometedores en aproximadamente 1,6 ms. La segunda fase (`charlm.kclm`) puntúa únicamente los candidatos finalistas usando un modelo de lenguaje de caracteres que evalúa tanto la lectura completa como el contexto anterior y posterior al cursor. Cuando el primer candidato del explorador es claramente dominante, la fase de puntuación puede omitirse para reducir la latencia.

El modelo de puntuación contextual emplea una arquitectura de lenguaje de caracteres con un vocabulario de 8.188 caracteres (definido en `vocab.json`). El entrenamiento se realizó excluyendo todos los problemas de los benchmarks de evaluación (Kaeru-Bench: 1.668 preguntas; AJIMEE: 628 preguntas) del conjunto de entrenamiento, y el conjunto de test ciego (`blind`) se evaluó una sola vez tras la finalización del modelo. La model card no proporciona detalles sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO. La innovación principal es la restricción de salida al diccionario: el modelo solo puede producir candidatos existentes en el diccionario, eliminando la generación de caracteres fuera de la lectura introducida por el usuario.

## Capacidades

- Conversión kana-kanji de precisión para IME en japonés, con selección del candidato más probable dada una lectura en hiragana o katakana.
- Uso de contexto bilateral: lee tanto el texto ya confirmado a la izquierda del cursor como el texto pendiente a la derecha, lo que permite desambiguar homófonos en función de la evolución de la frase.
- Desambiguación de homófonos en compuestos (熟語同音) y predicados (述語同音) con tasas de acierto Top-1 del 89,2% y 85,3% respectivamente en el conjunto ciego.
- Soporte bilingüe japonés-inglés: la puntuación `Bilingual-All` alcanza 83,89 (85% japonés, 15% inglés mixto) en el conjunto ciego.
- Tolerancia a contextos de 10 dominios distintos evaluada con Top-1 del 82,7% y CER del 2,38% en el conjunto ciego.
- Garantía de salida restringida al diccionario: tasa de generación fuera de la lectura igual a 0% por diseño.
- Ejecución en Rust puro sin runtimes C++ externos, con carga de diccionarios mediante mmap read-only (arranque en aproximadamente 44 ms, heap dedicado de 44,2 MiB).

## Casos de uso

- Integración en IME de escritorio local: el modelo puede sustituir motores de conversión basados en llama.cpp en Kaeru IME v0.4.0+ o en cualquier IME que admita un backend Rust, reduciendo el tamaño de distribución a 19,86 MiB en producción y eliminando la necesidad de empaquetar bibliotecas C++ compartidas por plataforma.
- Conversión de texto japonés en aplicaciones con requisitos de baja latencia: con una mediana de 11,39 ms en un solo hilo de CPU, es adecuado para entradas interactivas en tiempo real donde la respuesta perceptible al usuario debe estar por debajo de los 20 ms.
- Sistemas embebidos o de bajos recursos: al ejecutarse en CPU sin GPU y con un heap de 44,2 MiB además de los diccionarios mmap, puede desplegarse en dispositivos con memoria RAM limitada donde no es viable un modelo generativo.
- Procesamiento por lotes de normalización de lecturas kana: con la garantía de salida restringida al diccionario, puede usarse en pipelines de normalización de texto japonés donde no se toleran errores de generación (transcripción, indexación, búsqueda).
- Aplicaciones bilingües japonés-inglés en documentación técnica: la puntuación `Bilingual-All` de 83,89 y el diccionario complementario `bilingual_spare.klex` orientado a términos técnicos en inglés y katakana lo hacen apto para entornos mixtos de documentación técnica en japonés.
- Verificación de modelos de conversión en investigación: los pesos FP32 en `safetensors/` permiten cargar el modelo en PyTorch para reentrenamiento, re-cuantización o análisis de puntuaciones, con vocabulario y configuración incluidos (`config.json`, `vocab.json`).
- Evaluación comparativa de IME en entornos de desarrollo: al ser reproducible en un solo hilo de CPU con tiempos deterministas y métricas públicas (AJIMEE-Bench), puede usarse como referencia en pipelines de evaluación continua de sistemas IME.

## Benchmarks y rendimiento

Resultados de AJIMEE-Bench v1 (200 preguntas):

| Modelo | Parametros / tamano | Runtime / idiomas | Top-1 exacto | CER | Latencia p50 |
|---|---:|---|---:|---:|---:|
| `kaeru-v2-20m` (conversion directa) | 18,7M / 19,86 MiB (INT8) | Rust puro / ja, en | 88,00% | 1,02% | 11,4 ms (Core i5-12600, 1 hilo) |
| `kaeru-v2-20m` (corte por comas en lecturas de 35+ caracteres) | 18,7M / 19,86 MiB (INT8) | Rust puro / ja, en | 88,00% | 0,88% | No disponible |
| `kaeru-large` (v1) | 97,7M / 67,3 MiB (Q5_K_M) | llama.cpp / ja, en | 85,5–87,5% | 1,20–1,47% | 50,9 ms (Core i5-12600, 4 hilos) |
| `mitsume-v1-nano` (valor oficial) | 9,95M / 18,8 MB (FP16) | mitsume-engine / ja | 90,0% | 1,22% | 6,8 ms (M4) / 8,1 ms (Core Ultra 7 265F) |
| `mitsume-v1-xsmall` (valor oficial) | 27,6M / 50,9 MB (FP16) | mitsume-engine / ja | 90,0% | 1,33% | 10,7 ms (M4) / 13,7 ms (Core Ultra 7 265F) |
| `mitsume-v1-small` (valor oficial) | 47,7M / 83,5 MB (FP16) | mitsume-engine / ja | 91,0% (FP16 90,5%) | 1,09% | 18,3 ms (M4) / 21,9 ms (Core Ultra 7 265F) |
| `mitsume-v1-medium` (valor oficial) | 252,5M / 422,5 MB (FP16) | mitsume-engine / ja | 95,5% | 0,49% | 33,5 ms (M4) / 41,3 ms (Core Ultra 7 265F) |

Resultados de Kaeru-Bench v1.0 (conjunto ciego `blind`, 595 preguntas, evaluado una vez):

| Modelo | Evaluacion | JP-Core | Bilingual-All | Cobertura homofonos (top 10) | Homofonos compuestos (Top-1) | Homofonos predicado (Top-1) | 10 dominios (Top-1 / CER) | Contexto bilateral (Top-1 / Top-3) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `kaeru-v2-20m` | `blind` (595 preguntas) | 87,22 | 83,89 | 85,8% | 89,2% | 85,3% | 82,7% (2,38%) | 94,6% (100%) |
| `kaeru-v2-20m` | `dev` (1.073 preguntas) | 87,94 | 87,38 | 88,1% | 91,3% | 91,9% | 81,9% (2,14%) | No disponible |

La comparación de velocidad entre `kaeru-v2-20m` y `mitsume-v1` no es directa: proceden de entornos, hilos y conjuntos de prueba distintos, por lo que los datos de latencia deben interpretarse como referencia orientativa.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse íntegramente en CPU.
- CPU: requiere soporte de instrucciones AVX2; la latencia de referencia (11,39 ms de mediana) se midió en un Core i5-12600 con un único hilo fijado.
- Memoria RAM: 19,86 MiB para los modelos en producción (INT8) más 44,2 MiB de heap dedicado y los diccionarios mmap (102,99 MiB para `vocab_trie.klex`, 69,80 MiB para `words.klex`, 173,65 MiB para `reserve.klex`, 25,91 MiB para `bilingual_spare.klex`).
- GPU: no se requiere ni se menciona soporte GPU en la documentación proporcionada.
- Despliegue: runtime Rust propio (aproximadamente 200 líneas de código de carga); no utiliza vLLM, llama.cpp, Ollama ni TGI. Para investigación, los pesos FP32 en safetensors pueden cargarse en PyTorch.
- Latencia y throughput: conversión con mediana de 11,39 ms (Core i5-12600, 1 hilo); arranque en aproximadamente 44 ms con diccionarios mmap; fase de exploración de candidatos en aproximadamente 1,6 ms. No se proporciona throughput en conversiones por segundo.

## Comparativa con modelos similares

| Aspecto | `kaeru-v2-20m` | `kaeru-large` (v1) | `mitsume-v1-medium` | `mitsume-v1-xsmall` |
|---|---|---|---|---|
| Parametros | 18,72M | 97,7M | 252,5M | 27,6M |
| Tamano | 19,86 MiB (INT8) | 67,3 MiB (Q5_K_M) | 422,5 MB (FP16) | 50,9 MB (FP16) |
| Runtime | Rust puro | llama.cpp | mitsume-engine | mitsume-engine |
| Idiomas | ja, en | ja, en | ja | ja |
| Contexto bilateral | Si | Si | No disponible | No disponible |
| AJIMEE v1 Top-1 | 88,00% | 85,5–87,5% | 95,5% | 90,0% |
| CER | 1,02% | 1,20–1,47% | 0,49% | 1,33% |
| Licencia | CC-BY-SA-4.0 | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |
| Disponibilidad | Hugging Face + GitHub | Hugging Face | Hugging Face (sizumita) | Hugging Face (sizumita) |

## Limitaciones y advertencias

- La licencia CC-BY-SA-4.0 exige atribución y compartir las obras derivadas bajo la misma licencia; hay que verificar la compatibilidad antes de integración en productos de código cerrado.
- El modelo está especializado exclusivamente en conversión kana-kanji para japonés e inglés; no es un modelo de lenguaje general y no sirve para generación de texto libre, razonamiento o código.
- La evaluación de benchmarks se realizó en hardware concreto (Core i5-12600) y las comparaciones de latencia con modelos de terceros se hicieron en entornos distintos, por lo que no son directamente equiparables.
- Aunque la salida está restringida al diccionario (0% de generación fuera de lectura), la calidad de la conversión depende de la cobertura del diccionario; los términos no presentes (nombres propios raros, neologismos) pueden no tener candidato correcto.
- Los datos de benchmarks de `dev` y `blind` deben interpretarse de forma distinta: el conjunto `blind` se midió una sola vez y es una estimación menos precisa estadísticamente (595 preguntas) que el conjunto `dev` (1.073 preguntas).
- El formato propietario `.k3`/`.kclm` limita la inferencia a runtimes compatibles; para ejecutar en otro entorno es necesario usar o convertir los pesos safetensors FP32.
- No se dispone de información sobre sesgos, composición detallada del dataset de entrenamiento, tokens de entrenamiento ni técnicas de alineación (RLHF/DPO) en la documentación proporcionada.
- La ventana de contexto máxima no está documentada explícitamente; el rendimiento en lecturas muy largas (más de 35 caracteres) puede requerir el particionado por comas que se documenta en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yurup/kaeru-models-v2
- Repositorio Kaeru IME: https://github.com/yuru-lab/kaeru-ime
- Modelo v1 (kaeru-models): https://huggingface.co/Yurup/kaeru-models
- AJIMEE-Bench: https://github.com/nyanko3141592/AJIMEE-Bench
- Modelos mitsume-v1: https://huggingface.co/sizumita
