# stukenov/sozkz-vocab-bpe-128k-kk-ru-en-manual-v5

## Resumen

SozKZ Manual BPE 128K es un tokenizador byte-level BPE disenado manualmente para texto multilingue en kazajo (kk), ruso (ru) e ingles (en), con soporte adicional para codigo y llamadas a herramientas. Lo desarrolla el usuario de Hugging Face stukenov dentro de la coleccion SozKZ Vocab, orientada a construir tokenizadores para lenguas de Asia Central. No es un modelo de lenguaje: el repositorio contiene unicamente el tokenizador, sin pesos ni plantilla de chat.

El problema que aborda es la ineficiencia de los tokenizadores genericos (entrenados por frecuencia de corpus) con lenguas de morfologia aglutinante como el kazajo, donde las combinaciones de raiz y sufijos generan un vocabulario enorme. SozKZ resuelve esto mediante tablas de vocabulario escritas a mano (raices, combinaciones de sufijos, frases frecuentes, nombres de librerias, identificadores y fragmentos JSON) que un compilador determinista expande a 127.741 reglas de merge BPE. El vocabulario tiene 128.000 IDs.

Su relevancia actual radica en que reduce el numero de tokens necesarios para representar texto kazajo, ruso, ingles, codigo Python y llamadas a funciones en formato JSON, algo critico para reducir coste de inferencia y longitud de contexto en modelos entrenados sobre estas lenguas. La version v5 se publico el 17 de diciembre de 2026 bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador; 128.000 IDs de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en), con cobertura de codigo y JSON |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json` (libreria Tokenizers) y ficheros de configuracion de Transformers; sin pesos de modelo |

## Arquitectura y entrenamiento

El tokenizador es un byte-level BPE con 128.000 IDs y 127.741 merges. A diferencia de los tokenizadores habituales, no se entreno por frecuencia de corpus: las tablas de vocabulario se escribieron manualmente especificando raices, combinaciones de sufijos, frases comunes, nombres de librerias, identificadores y fragmentos JSON, y un compilador determinista las expande a reglas de merge. Esto implica que pueden aparecer combinaciones generadas poco frecuentes o agramaticales.

El diseno sigue el enfoque por etapas de SuperBPE (arXiv:2503.13423), pero las coincidencias entre palabras provienen de reglas explicitas: las frases ordinarias coinciden con palabras completas separadas por un unico espacio ASCII, y las plantillas de codigo y JSON dependen de la ortografia y puntuacion exactas. Los primeros 91.201 IDs preservan el vocabulario interno EXP-163. Los IDs reservados son: 0 para `<|endoftext|>` (EOS), 1 para `<|padding|>` (padding) y 2 para `<|startoftext|>` (BOS). Con la configuracion de Transformers suministrada, las cadenas marcadoras en texto de usuario permanecen literales y los IDs reservados deben insertarse explicitamente al construir entradas.

## Capacidades

- Codificacion y decodificacion exacta de cadenas Unicode, preservando espacios, saltos de linea y mayusculas/minusculas.
- Tokenizacion multilingue de kazajo, ruso e ingles.
- Cobertura de morfologia kazaja: por ejemplo, `кітаптарымыздан` se codifica como un unico token (ID 92168).
- Cobertura de frases en ruso (por ejemplo, `в связи с этим`, ID 119000) e ingles (por ejemplo, `one of the most`, ID 112505).
- Cobertura de codigo Python y librerias (por ejemplo, `torch.no_grad`, ID 109784).
- Cobertura de instrucciones de asistente (por ejemplo, `You are a helpful assistant`, ID 122352).
- Optimizacion para JSON compacto y llamadas a herramientas: `{"role":"user","content":"read_file"}` se codifica en tres tokens (124814, 15682 y 570).
- Carga con el tokenizador rapido integrado de Transformers sin codigo remoto (`trust_remote_code=False`), o directamente con la libreria Rust-backed Tokenizers.

## Casos de uso

- Entrenamiento de modelos de lenguaje para kazajo: el tokenizador reduce la longitud de las secuencias en FLORES-200 dev kazajo entre un 2,72% y un 4,45% frente al piloto EXP-163, lo que abarata el entrenamiento y amplia la cobertura efectiva de contexto en modelos nuevos con vocabulario de 128.000.
- Servicios de traduccion automatica kk-ru-en: la cobertura de frases completas y morfologia reduce el numero de tokens por oracion, disminuyendo el coste de inferencia en pipelines de traduccion neuronal.
- Agentes con tool calling: con JSON compacto, las 128 tareas de BFCL v3 Live Multiple pasan de 108.588 tokens (piloto) a 87.177 tokens, un 19,72% menos; esto permite incluir mas esquemas de funciones dentro de la ventana de contexto de un agente.
- Asistentes conversacionales en produccion: el tokenizador preserva exactamente espacios, saltos de linea y mayusculas en la decodificacion, requisito para reconstruir mensajes y plantillas de chat sin perdidas.
- Generacion de codigo Python: la inclusion de nombres de librerias e identificadores como tokens unicos (por ejemplo, `torch.no_grad`) reduce la longitud de las soluciones de MBPP un 1,11% frente al piloto.
- Integracion en pipelines existentes: al cargarse con `AutoTokenizer` sin codigo remoto y exponer `tokenizer.json`, puede sustituir al tokenizador en frameworks de Transformers o Tokenizers sin cambios de infraestructura.
- Analisis de morfologia kazaja: las tablas manuales de raices y sufijos permiten segmentaciones controladas de formas aglutinantes, util en tareas de procesamiento morfologico.

## Benchmarks y rendimiento

Las mediciones publicadas son de tokenizacion (suma de tokens sobre las mismas cadenas, sin plantilla de chat, BOS ni EOS). Son resultados de desarrollo, ya que la comparacion piloto informo la asignacion de vocabulario de v5, y los tamanos de vocabulario difieren.

| Conjunto de evaluacion | Registros | EXP-163 piloto (91.201) | v5 (128.000) | Reduccion |
|---|---:|---:|---:|---:|
| FLORES-200 dev · kazajo | 997 | 34.769 | 33.824 | 2,72% |
| FLORES-200 dev · ruso | 997 | 41.822 | 40.265 | 3,72% |
| FLORES-200 dev · ingles | 997 | 30.807 | 29.436 | 4,45% |
| MBPP · soluciones Python | 974 | 64.274 | 63.558 | 1,11% |
| BFCL v3 Live Multiple · JSON compacto | 128 | 108.588 | 87.177 | 19,72% |

El formato del JSON afecta al ahorro. Las 128 tareas de BFCL se muestrearon sin reemplazo de 1.053 registros con semilla Python 42:

| Disposicion JSON | v5 | GPT-4o · o200k_base | Llama 3.2 · 1B | Reduccion vs piloto |
|---|---:|---:|---:|---:|
| Compacto | 87.177 | 100.413 | 99.383 | 19,72% |
| Separadores por defecto de Python | 107.349 | 119.320 | 119.764 | 8,19% |
| Indentacion de dos espacios | 131.982 | 147.834 | 148.279 | 11,08% |

En FLORES dev ingles, o200k_base uso 25.536 tokens y en MBPP Llama 3.2 uso 56.064; en ambos conjuntos v5 produjo secuencias mas largas. La calidad de generacion, la velocidad de inferencia y la precision de las llamadas a herramientas quedaron fuera de la evaluacion. En 25 conjuntos, v5 recupero exactamente las 8.406 cadenas de entrada; frente al piloto, 5.184 secuencias se acortaron, 3.220 mantuvieron la longitud y dos se alargaron.

## Requisitos de hardware

- No aplica VRAM de inferencia: el repositorio contiene solo el tokenizador, sin pesos de modelo.
- El consumo de memoria es minimo (del orden de megabytes para las tablas de vocabulario y merges); se ejecuta en CPU.
- No requiere GPU dedicada; funciona en cualquier maquina capaz de ejecutar Python con Transformers o la libreria Tokenizers.
- Carga via `AutoTokenizer.from_pretrained(..., trust_remote_code=False)` o `Tokenizer.from_pretrained` con `tokenizer.json`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas principales | Licencia | Disponibilidad |
|---|---:|---|---|---|
| SozKZ Manual BPE 128K v5 | 128.000 | kk, ru, en, codigo, tool calling | MIT | Hugging Face (stukenov) |
| SozKZ Kazakh BPE 32K | 32.000 | kk (base) | no disponible en la informacion | Hugging Face (stukenov) |
| SozUZ Manual 47K | 47.000 | uz | no disponible en la informacion | Hugging Face (stukenov) |
| GPT-4o o200k_base | no disponible | multilingue general | propietaria | API de OpenAI |
| Llama 3.2 1B (tokenizador) | no disponible | multilingue general | licencia de Llama 3.2 | Hugging Face (Meta) |

En los datos publicados, v5 requiere menos tokens que o200k_base y que Llama 3.2 en las tareas BFCL con JSON compacto (87.177 frente a 100.413 y 99.383), pero mas tokens en FLORES dev ingles (29.436 frente a 25.536 de o200k_base) y en MBPP (63.558 frente a 56.064 de Llama 3.2).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene pesos; usarlo requiere emparejarlo con un modelo entrenado con este vocabulario.
- Las combinaciones generadas por el compilador deterministico pueden incluir formas poco frecuentes o agramaticales.
- El vocabulario esta optimizado para kk, ru, en, codigo y JSON; el rendimiento en otros idiomas no esta evaluado.
- La segmentacion puede cambiar respecto a versiones anteriores; los primeros 91.201 IDs preservan EXP-163, pero un checkpoint existente necesita IDs compatibles, embeddings y pesos de salida, y hay que retokenizar los datos de entrenamiento.
- Con la configuracion de Transformers suministrada, las cadenas marcadoras en texto de usuario quedan literales; los IDs reservados deben insertarse explicitamente.
- La evaluacion publicada cubre solo tokenizacion; no hay datos de calidad de generacion, velocidad ni precision de tool calling.
- La comparacion con el piloto es de desarrollo (informo el diseno de v5) y los vocabularios tienen tamanos distintos.
- El ahorro en JSON depende fuertemente del serializador: compacto 19,72%, separadores por defecto 8,19%, indentacion de dos espacios 11,08%.
- Licencia MIT: permite uso comercial, pero conviene verificar los terminos de los modelos con los que se combine.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stukenov/sozkz-vocab-bpe-128k-kk-ru-en-manual-v5
- Coleccion SozKZ Vocab: https://huggingface.co/collections/stukenov/sozkz-vocab-kazakh-tokenizers-69c3b6308aa0f673ea8b416a
- SozKZ Kazakh BPE 32K: https://huggingface.co/stukenov/sozkz-vocab-bpe-32k-kk-base-v1
- SozUZ Manual 47K: https://huggingface.co/stukenov/sozuz-vocab-bpe-47k-uz-manual
- Paper SuperBPE: https://arxiv.org/abs/2503.13423
- MBPP (Google Research): https://github.com/google-research/google-research/blob/f82046ba5aabbbb427dbfd38a254d26bff08b533/mbpp/mbpp.jsonl
- BFCL v3 Live Multiple (dataset): https://huggingface.co/datasets/gorilla-llm/berkeley-function-calling-leaderboard/blob/61fc0608cfd831fcfbbaa676ebdfef0ed963eeda/BFCL_v3_live_multiple.json
