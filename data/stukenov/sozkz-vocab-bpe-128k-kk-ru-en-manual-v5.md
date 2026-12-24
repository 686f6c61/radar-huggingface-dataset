# stukenov/sozkz-vocab-bpe-128k-kk-ru-en-manual-v5

## Resumen

SozKZ Manual BPE 128K es un tokenizador byte-level BPE disenado manualmente por el autor stukenov para texto multilingue en kazajo, ruso e ingles, asi como para codigo y llamadas a herramientas. No es un modelo de lenguaje con pesos: es un vocabulario de 128.000 IDs y 127.741 fusiones BPE que compila tablas escritas a mano (raices, sufijos, frases comunes, nombres de librerias, identificadores y fragmentos JSON) mediante un compilador determinista, sin entrenamiento por frecuencia de corpus.

Su relevancia practica radica en la eficiencia de tokenizacion en dominios concretos: reduce entre un 2,7% y un 4,5% los tokens frente a su piloto EXP-163 en FLORES-200 y hasta un 19,7% en JSON compacto de BFCL v3, ademas de preservar exactamente la cadena original en decodificacion (espaciado, saltos de linea y mayusculas). Es util para quienes entrenan o adaptan modelos de generacion de texto que deban cubrir kazajo con calidad morfologica y llamadas a funciones con serializacion compacta.

La version v5 se publico en diciembre de 2026 bajo licencia MIT y se distribuye como repositorio de la libreria `tokenizers`, compatible con `AutoTokenizer` de Transformers sin codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con vocabulario compilado manualmente (sin entrenamiento por frecuencia) |
| Parametros totales | No aplica (tokenizador, sin pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en), mas codigo y JSON |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json` (formato nativo de la libreria Tokenizers) |
| Tamano del vocabulario | 128.000 IDs |
| Fusiones BPE | 127.741 |
| Tokens reservados | 0: `<|endoftext|>` (EOS), 1: `<|padding|>`, 2: `<|startoftext|>` (BOS) |
| Libreria | `tokenizers` / `transformers` (`AutoTokenizer`, `trust_remote_code=False`) |

## Arquitectura y entrenamiento

El tokenizador es de tipo byte-level BPE, por lo que puede representar cualquier secuencia Unicode sin tokens desconocidos y garantiza la reconstruccion exacta de la entrada al decodificar. A diferencia de un BPE convencional entrenado sobre corpus, aqui las reglas de fusion provienen de un compilador determinista que expande tablas de vocabulario escritas a mano: morfologia kazaja (tallos y combinaciones de sufijos), frases rusas, expresiones inglesas frecuentes, nombres de librerias, identificadores de codigo y plantillas JSON. No se utilizo entrenamiento por frecuencia de corpus.

El diseno sigue el enfoque por etapas de SuperBPE (arXiv:2503.13423), pero las coincidencias entre palabras se derivan de reglas explicitas: las frases ordinarias se emparejan como palabras completas separadas por un unico espacio ASCII, y las plantillas de codigo y JSON dependen de la ortografia y puntuacion exactas. Los primeros 91.201 IDs conservan el vocabulario interno del piloto EXP-163, por lo que la segmentacion puede cambiar respecto a versiones previas. Para usar este tokenizador en un modelo nuevo hay que fijar el tamano de vocabulario en 128.000; en un checkpoint existente hacen falta IDs compatibles, embeddings y pesos de salida, ademas de re-tokenizar los datos de entrenamiento y entrenar las filas anadidas.

## Capacidades

- Tokenizacion y decodificacion exactas de texto multilingue en kazajo, ruso e ingles, preservando espaciado, saltos de linea y mayusculas.
- Segmentacion especifica para morfologia kazaja: por ejemplo, `кітаптарымыздан` se mapea a un unico ID (92168).
- Frases completas en ruso e ingles como tokens unicos (por ejemplo, `в связи с этим` = 119000, `one of the most` = 112505).
- Codigo fuente y nombres de librerias compactados en un token (por ejemplo, `torch.no_grad` = 109784).
- Plantillas de llamadas a herramientas y JSON compacto optimizadas para schemas de funciones: el mensaje `{"role":"user","content":"read_file"}` se reduce a tres IDs (124814, 15682, 570).
- Instrucciones de asistente como tokens unicos (por ejemplo, `You are a helpful assistant` = 122352).
- Compatible con la API rapida de `transformers` sin codigo remoto (`trust_remote_code=False`) y con la libreria Rust `tokenizers` cargando `tokenizer.json` directamente.

## Casos de uso

- Entrenamiento de modelos de lenguaje para kazajo: reduce el coste de secuencia en FLORES-200 dev kazajo un 2,72% frente al piloto, lo que se traduce en ventanas de contexto mas largas y menor coste por token al entrenar modelos multilingues centrados en Asia Central.
- Agentes con llamadas a funciones: en BFCL v3 Live Multiple con JSON compacto, el tokenizador usa 87.177 tokens frente a 108.588 del piloto (-19,72%), lo que permite encajar mas schemas de herramientas en la misma ventana de contexto y reduce el coste de inferencia en pipelines de agentes.
- Generacion de codigo en produccion: los identificadores y nombres de librerias Python se compactan en tokens unicos (MBPP: 63.558 tokens frente a 64.274 del piloto), util en pipelines de autocompletado y revision de codigo donde la latencia depende del numero de tokens.
- Atencion al cliente bilingue kazajo-ruso: la morfologia aglutinante del kazajo se representa con menos tokens, lo que abarata conversaciones multi-turno con clientes que alternan ambos idiomas.
- Procesamiento de documentos estructurados: la optimizacion de JSON compacto, separadores Python por defecto y sangria de dos espacios (reducciones del 19,72%, 8,19% y 11,08% respectivamente) beneficia a sistemas que ingieren respuestas de API o registros JSON.
- Investigacion de tokenizacion multilingue: sirve como linea base reproducible para comparar vocabularios construidos manualmente frente a BPE entrenado por frecuencia en lenguas de bajos recursos.
- Integracion en pipelines existentes de `transformers` o `tokenizers`: al no requerir codigo remoto ni pesos, se puede sustituir el tokenizador en prototipos rapidamente para medir el impacto en longitud de secuencia antes de escalar a entrenamiento.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de recuento de tokens (suma de tokens sobre las mismas cadenas, sin chat wrapper, BOS ni EOS). Son resultados de desarrollo que informaron la asignacion de vocabulario de v5; los distintos tamanos de vocabulario afectan a la comparacion.

| Conjunto de evaluacion | Registros | Piloto EXP-163 (91.201) | v5 (128.000) | Reduccion |
|---|---:|---:|---:|---:|
| FLORES-200 dev · kazajo | 997 | 34.769 | 33.824 | 2,72% |
| FLORES-200 dev · ruso | 997 | 41.822 | 40.265 | 3,72% |
| FLORES-200 dev · ingles | 997 | 30.807 | 29.436 | 4,45% |
| MBPP · soluciones Python | 974 | 64.274 | 63.558 | 1,11% |
| BFCL v3 Live Multiple · JSON compacto | 128 | 108.588 | 87.177 | 19,72% |

Comparativa por diseno de serializacion JSON (mismas 128 tareas BFCL, muestreadas sin reemplazo de 1.053 registros con semilla 42):

| Diseno JSON | v5 | GPT-4o · o200k_base | Llama 3.2 · 1B | Reduccion vs piloto |
|---|---:|---:|---:|---:|
| Compacto | 87.177 | 100.413 | 99.383 | 19,72% |
| Separadores Python por defecto | 107.349 | 119.320 | 119.764 | 8,19% |
| Sangria de dos espacios | 131.982 | 147.834 | 148.279 | 11,08% |

En FLORES dev ingles, o200k_base uso 25.536 tokens y en MBPP Llama 3.2 uso 56.064; en ambos conjuntos v5 produjo secuencias mas largas. La calidad de generacion, la velocidad de inferencia y la precision en llamadas a herramientas quedaron fuera de la evaluacion. En 25 conjuntos, v5 recupero exactamente las 8.406 cadenas de entrada; frente al piloto, 5.184 secuencias se acortaron (la informacion disponible se corta en ese punto).

## Requisitos de hardware

- Un tokenizador no requiere GPU ni VRAM: el coste computacional es despreciable en CPU.
- La carga con `transformers` o `tokenizers` usa el respaldo Rust y consume unos pocos MB de memoria, dado que el repositorio de pesos ocupa 0,0 GB y el archivo principal es `tokenizer.json`.
- No aplican GPU recomendadas (A100, H100, RTX 4090) ni opciones de despliegue de inferencia como vLLM, llama.cpp, Ollama o TGI, ya que no existen pesos de modelo.
- Latencia y throughput de tokenizacion: no disponible. No obstante, el uso de tunelizacion Rust en `tokenizers` hace que el impacto en un pipeline de entrenamiento o inferencia sea marginal frente al coste del modelo.

## Comparativa con modelos similares

Comparativa centrada en el ambito del tokenizador (vocabulario y eficiencia de tokenizacion); no hay modelos equivalentes del mismo autor con la misma configuracion publicados.

| Tokenizador | Vocabulario | Idiomas | Licencia | Notas |
|---|---:|---|---|---|
| SozKZ Manual BPE 128K (este) | 128.000 | kk, ru, en + codigo/JSON | MIT | BPE manual sin entrenamiento por frecuencia |
| SozKZ Kazakh BPE 32K | 32.000 | kk (base) | MIT (segun repo) | Version kazaja de 32K del mismo autor |
| SozUZ Manual 47K | 47.000 | uz (manual) | MIT (segun repo) | Variante uzbeca manual del mismo autor |
| GPT-4o · o200k_base | no disponible en la informacion | multilingue | propietaria | Usado como referencia: 25.536 tokens en FLORES dev ingles y 100.413 en BFCL compacto |
| Llama 3.2 · 1B | no disponible en la informacion | multilingue | Llama 3.2 | Usado como referencia: 56.064 tokens en MBPP y 99.383 en BFCL compacto |

## Limitaciones y advertencias

- El vocabulario se construyo manualmente sin entrenamiento por frecuencia, por lo que algunas combinaciones generadas pueden ser poco comunes o agramaticales.
- Las coincidencias entre palabras y las plantillas de codigo/JSON dependen de la ortografia y puntuacion exactas; un cambio de espacio o de mayusculas puede seleccionar un ID diferente.
- En FLORES dev ingles y MBPP, v5 produjo mas tokens que o200k_base y Llama 3.2 respectivamente, por lo que no es universalmente mas eficiente.
- Los resultados publicados son mediciones de desarrollo que informaron la asignacion de vocabulario de v5 y comparan tamanos de vocabulario distintos (91.201 frente a 128.000); no deben interpretarse como evaluacion final.
- No se evaluaron calidad de generacion, velocidad de inferencia ni precision de llamadas a herramientas.
- Los tokens reservados (0, 1, 2) no se insertan en el texto del usuario con la configuracion de Transformers suministrada: las cadenas marcadoras permanecen literales y hay que insertar los IDs explicitamente.
- Los primeros 91.201 IDs conservan el vocabulario del piloto EXP-163 y la segmentacion puede cambiar; un checkpoint existente necesita IDs compatibles, embeddings y pesos de salida, ademas de re-tokenizacion y entrenamiento de las filas nuevas.
- El repositorio contiene solo el tokenizador: no incluye pesos de modelo ni plantilla de chat.
- Licencia MIT: sin restricciones conocidas para uso comercial, aunque conviene conservar el aviso de copyright.

## Enlaces

- Repositorio principal: https://huggingface.co/stukenov/sozkz-vocab-bpe-128k-kk-ru-en-manual-v5
- Coleccion SozKZ Vocab: https://huggingface.co/collections/stukenov/sozkz-vocab-kazakh-tokenizers-69c3b6308aa0f673ea8b416a
- SozKZ Kazakh BPE 32K: https://huggingface.co/stukenov/sozkz-vocab-bpe-32k-kk-base-v1
- SozUZ Manual 47K: https://huggingface.co/stukenov/sozuz-vocab-bpe-47k-uz-manual
- Paper SuperBPE (arXiv:2503.13423): https://arxiv.org/abs/2503.13423
- Conjunto MBPP (GitHub): https://github.com/google-research/google-research/blob/f82046ba5aabbbb427dbfd38a254d26bff08b533/mbpp/mbpp.jsonl
- Conjunto BFCL v3 Live Multiple: https://huggingface.co/datasets/gorilla-llm/berkeley-function-calling-leaderboard/blob/61fc0608cfd831fcfbbaa676ebdfef0ed963eeda/BFCL_v3_live_multiple.json
- Patrocinador CloudRift: https://www.cloudrift.ai/
