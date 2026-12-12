# ric912/en-km-phonetic-byt5-lora

## Resumen

en-km-phonetic-byt5-lora es un adaptador LoRA sobre el modelo base google/byt5-small, desarrollado por el usuario ric912 (Richard Cheam), que convierte una palabra o nombre en ingles en su representacion fonetica en escritura jemer. No traduce: escribe como suena la palabra usando el alfabeto jemer. Por ejemplo, "coffee" produce ខូហ្វី y "london" produce ឡុនដុន.

El modelo resuelve un problema concreto de transcripcion fonetica para prestatarios ingleses en contextos jemeres, como glosarios, subtitulos o sintesis de voz. Se distribuye como adaptador LoRA que requiere la libreria `khmer-translit` y el modelo base google/byt5-small (aproximadamente 1,2 GB), y funciona en CPU convencional sin necesidad de GPU.

Es relevante por su enfoque especializado y sus limitaciones explicitas: es una vista previa de investigacion con calidad no validada de forma independiente, entrenada con 4.764 pares de palabras ingles-jemer extraidos de web jemer y del corpus ALT. Su licencia CC BY-SA 4.0 permite uso comercial con atribucion, y su evaluacion humana reporta entre un 64% y un 75% de aceptabilidad en palabras no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre google/byt5-small (transformer encoder-decoder byte-level) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base byt5-small tiene aproximadamente 300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada a 32 letras por palabra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (entrada), km (salida) |
| Licencia | CC BY-SA 4.0 (adaptador); Apache 2.0 (modelo base google/byt5-small) |
| Formato de pesos | adaptador LoRA; requiere la libreria `khmer-translit` (no compatible con AutoModel ni PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre google/byt5-small, un transformer encoder-decoder byte-level de Google. El adaptador no es un modelo independiente: se carga exclusivamente mediante la libreria `khmer-translit` (version 0.3.0 o superior, licencia MIT), que descarga tanto el adaptador como el modelo base con verificacion sha256. No puede cargarse con `AutoModel` ni con PEFT.

El entrenamiento utilizo 4.764 pares de palabras ingles-jemer (3.585 palabras inglesas distintas). La mayoria de los pares se extrajeron de texto web jemer donde una grafia jemer aparece seguida de la palabra inglesa entre parentesis, usando FineWeb-2 (subconjunto jemer) y Wikipedia en jemer. El resto proviene de nombres y prestamos en las traducciones humanas del corpus paralelo ALT. Los pares se validaron automaticamente contra la pronunciacion inglesa; no se usaron grafias generadas por LLM ni escritas a mano. No se menciona uso de RLHF ni DPO.

## Capacidades

- Transliteracion fonetica de una palabra o nombre ingles a escritura jemer (no traduccion).
- Generacion de hasta N alternativas de grafia con `--top-k N`, ordenadas por puntuacion (no son valores de confianza).
- Procesamiento por lotes mediante entrada JSONL y modo offline.
- Normalizacion de entrada: ignora mayusculas, acentos, apostrofes y guiones (por ejemplo, "O'Neil" se trata como "oneil").
- Rechazo controlado de entradas invalidas: texto vacio, varias palabras, digitos, caracteres no latinos o palabras de mas de 32 letras devuelven un estado en lugar de una suposicion.
- Ejecucion en CPU convencional sin GPU.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Elaboracion de glosarios de prestamos y nombres: el modelo genera borradores de grafia jemer para terminos ingleses que un revisor jemer valida antes de publicar, agilizando el trabajo lexicografico.
- Sintesis de voz (TTS) en jemer: convertir nombres propios ingleses a su forma fonetica jemer para que un motor TTS los pronuncie de forma comprensible.
- Localizacion de subtitulos y doblaje: obtener una primera aproximacion de como suenan nombres y marcas extranjeras para el publico jemer, sujeta a revision humana.
- Normalizacion de nombres en bases de datos: generar representaciones foneticas jemeres de nombres de clientes o contactos para busquedas o visualizacion.
- Preprocesamiento en pipelines NLP multilingues: producir variantes jemeres de terminos ingleses para indexacion o comparacion de cadenas.
- Herramienta educativa: mostrar a estudiantes de jemer como se representa foneticamente una palabra inglesa, con alternativas para comparar.
- Prototipado rapido en CPU: al ejecutarse sin GPU (aproximadamente 2 GB de memoria y 0,5 s por palabra en un i7-8750H), sirve para validar ideas antes de invertir en infraestructura.

## Benchmarks y rendimiento

Evaluacion humana sobre dos muestras separadas de 120 palabras no vistas, con 40 palabras cotidianas, 40 con ortografia inglesa irregular y 40 nombres. El juez estaba afiliado al proyecto y evaluo a ciegas.

| Muestra | Aceptables | Cotidianas | Ortografia irregular | Nombres |
|---|---|---|---|---|
| 1 | 64% (77/120) | 27/40 | 14/40 | 36/40 |
| 2 | 75% (90/120) | 34/40 | 20/40 | 36/40 |

Cada cifra tiene una incertidumbre de aproximadamente ±8 puntos. Las muestras contienen mas palabras dificiles y nombres que el texto cotidiano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento en CPU (Intel i7-8750H): carga en unos 6 s, 0,5 s por palabra, aproximadamente 14 palabras por segundo en lotes y unos 2 GB de memoria.

## Requisitos de hardware

- VRAM: no requiere GPU; funciona en CPU con aproximadamente 2 GB de memoria RAM.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU compatible con PyTorch podria ejecutarlo, pero no es el objetivo.
- Cabe en cualquier ordenador de consumo: el modelo base ocupa aproximadamente 1,2 GB y el adaptador es de tamano reducido (repositorio de 0,0 GB).
- Despliegue: exclusivamente mediante la libreria `khmer-translit` (backend `byt5`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,5 s por palabra y 14 palabras por segundo en lotes en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| en-km-phonetic-byt5-lora | Adaptador sobre byt5-small (~300M) | 32 letras por palabra | Transliteracion fonetica en-km con LoRA | CC BY-SA 4.0 | Hugging Face, requiere `khmer-translit` |
| ric912/en-km-phonetic-transliterator | No disponible (mas pequeno y rapido, sin PyTorch) | No disponible | Transliteracion fonetica en-km standalone | No disponible en la informacion | Hugging Face |
| google/byt5-small | ~300M | No disponible | Modelo base byte-level multilingue | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Vista previa de investigacion: la calidad no ha sido validada de forma independiente.
- Las palabras con ortografia inglesa irregular son el grupo mas debil; a veces se pronuncian letras mudas o se leen letras individuales.
- La mayoria de los errores se concentran en las vocales.
- La pronunciacion sigue una lectura del ingles estadounidense; palabras con dos pronunciaciones ("record", "live") reciben solo una.
- No genera formas jemeres establecidas: escribe el sonido ingles ("coffee" da ខូហ្វី, no la forma habitual កាហ្វេ).
- Puede reproducir habitos del corpus web, como nombres escritos segun su idioma original.
- No sirve para traduccion, frases completas, jemer romanizado ni nombres leidos en su idioma original.
- No debe publicarse una grafia sin revision de un lector jemer.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir adaptaciones bajo la misma licencia. El modelo base google/byt5-small es de Google bajo Apache 2.0 y no se incluye en el repositorio.
- La libreria `khmer-translit` es MIT desde la version 0.3.0; la version 0.2.0 tenia otra licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ric912/en-km-phonetic-byt5-lora
- Modelo base: https://huggingface.co/google/byt5-small
- Modelo standalone alternativo: https://huggingface.co/ric912/en-km-phonetic-transliterator
- Codigo y datos de entrenamiento: https://github.com/richardcheam/khmer-transliterator
- Informe tecnico: technical-report.pdf (11 paginas, no revisado por pares)
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Corpus ALT: https://www2.nict.go.jp/astrec-att/member/mutiyama/ALT/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia MIT: https://opensource.org/license/mit
