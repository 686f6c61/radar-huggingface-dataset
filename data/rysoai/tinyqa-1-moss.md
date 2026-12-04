# RysoAI/tinyqa-1-moss

## Resumen

RysoAI TinyQA-1 Moss es un sistema de respuesta a preguntas (QA) de tipo extractivo y con verificacion, desarrollado por RysoAI y publicado en noviembre de 2026. No es un modelo generativo unico, sino una tuberia de pequenos codificadores transformer especializados: un ranker de 22M de parametros, un verificador de 33M y un lector de 33M, que en conjunto suman unos 89M de parametros en la ruta principal de respuesta. Opcionalmente incorpora tres decodificadores de 113M cada uno para redactar la linea de respuesta, elevando el total a 429M.

El modelo resuelve un problema concreto: obtener respuestas con cita textual y verificacion de fuentes sobre corpus locales o resultados de busqueda web, con un coste de inferencia minimo. Esta disenado para ejecutarse en CPU, incluso en placas de una sola tarjeta (single-board computers), y para funcionar completamente offline contra una coleccion de documentos. Segun el autor, el coste por pregunta ronda los 0,25 segundos en la CPU de un portatil.

Su relevancia actual radica en dos frentes: la verificacion automatica de hechos a gran escala (el autor lo usa para recolectar millones de puntos de evidencia para sus modelos de forecasting) y su uso como complemento de modelos grandes, aportando contexto verificado y con fuente antes de que un LLM razone sobre el. La licencia Apache 2.0 y el soporte de GGUF facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tuberia de codificadores transformer pequenos (ranker, verificador, lector) + decodificadores opcionales |
| Parametros totales | 113.314.560 (safetensors); 89M en ruta principal, 429M con los tres decodificadores opcionales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 para los decodificadores GGUF; fp32 para los codificadores principales |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es una composicion de encoders MS MARCO: el ranker ordena las frases candidatas por relevancia respecto a la pregunta, el verificador puntua si una frase enuncia la respuesta (esa puntuacion actua como confianza) y el lector, basado en `deepset/minilm-uncased-squad2`, marca el span exacto de la respuesta dentro de la frase elegida. Los tres decodificadores opcionales (verbaliser, glue y planner) son modelos de 113M preentrenados desde cero sobre texto web educativo publico y posteriormente ajustados; se usan para redactar la linea de respuesta, como respaldo y para reescribir consultas en reintentos.

El ranker y el verificador se ajustaron finamente a partir de cross-encoders publicos de MS MARCO (`ms-marco-MiniLM-L6-v2` y `ms-marco-MiniLM-L12-v2`). Los datos de entrenamiento provienen de fuentes publicas y generacion sintetica, filtrados y deduplicados. El autor declara que no se usaron preguntas de benchmark en el entrenamiento, que las preguntas de entrenamiento del verificador excluyen las materias presentes en los benchmarks y que los sitios web que alojan los benchmarks se excluyeron como fuentes en las ejecuciones de evaluacion. La verificacion se activa cuando el verificador puntua 1,5 o mas, o cuando tres fuentes independientes coinciden en la respuesta corta sin que el verificador puntue en contra.

## Capacidades

- Respuesta a preguntas extractiva en ingles con cita textual literal de la fuente.
- Verificacion de respuestas con etiqueta explicita de verificado o no verificado y recuento de fuentes independientes que coinciden.
- Busqueda web integrada mediante DuckDuckGo (sin clave) o Google (con `SERPER_API_KEY`) y reintentos condicionados por el verificador.
- Indexacion de corpus local en `.txt`, `.md` o `.jsonl` con campos `title` y `text`, para uso totalmente offline.
- Generacion opcional de una linea de respuesta en una frase mediante decodificadores GGUF (verbaliser, glue, planner).
- No dispone de tool calling, razonamiento multi-paso generativo ni capacidades multimodales; su funcion es la recuperacion y verificacion, no la generacion libre.

## Casos de uso

- Verificacion de hechos a gran escala: el modelo puede procesar grandes volumenes de preguntas contra un corpus o la web y devolver evidencia citada con marca de verificacion, lo que permite construir conjuntos de datos de hechos con trazabilidad.
- Complemento de un LLM en produccion: Moss recupera y verifica la evidencia con coste casi nulo y el resultado con fuente se pasa al modelo grande para que razone sobre el, reduciendo alucinaciones.
- Asistente offline en dispositivos restringidos: con solo CPU y unos 360 MB en fp32, puede desplegarse en placas de una sola tarjeta o portatiles para responder preguntas sobre manuales tecnicos o documentacion interna sin red.
- Atencion al cliente con base documental: indexando la documentacion de producto en `.txt` o `.md`, responde con la frase exacta del manual y su fuente, lo que facilita la auditoria de respuestas.
- Busqueda interna con citas en intranet: sobre un corpus JSONL de registros `title`/`text`, devuelve la cita literal y el enlace, adecuado para entornos corporativos sin acceso a LLM.
- Enriquecimiento de pipelines de datos: integrado como paso previo a modelos de forecasting o analitica, recolecta y verifica puntos de evidencia de forma masiva con un coste de computo de aproximadamente 0,25 s por pregunta en CPU de portatil.
- Prototipado rapido con `sentence-transformers`: al estar publicado en esa libreria, puede cargarse en scripts de Python existentes para evaluar calidad de recuperacion antes de escalar a un sistema mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| SimpleQA Verified (split eval) | Open-book QA | F-score (open-book, DuckDuckGo) | 77,1 |
| SimpleQA Verified (split eval) | Open-book QA | Correct (open-book, DuckDuckGo) | 71,3 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM: no requiere GPU; los codificadores principales ocupan aproximadamente 360 MB en fp32 y cada decodificador opcional 117 MB en Q8_0.
- GPU recomendadas: ninguna necesaria; el modelo esta disenado para CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada (placas de una sola tarjeta).
- Opciones de despliegue: `sentence-transformers` para los encoders, llama.cpp para los decodificadores GGUF, y el script `moss.sh` incluido por el autor para setup, arranque y consulta.
- Latencia: aproximadamente 0,25 s de computo por pregunta en CPU de portatil; con corpus local una respuesta completa tarda unos cientos de milisegundos; en busqueda web el tiempo de busqueda domina la latencia. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RysoAI TinyQA-1 Moss | 89M (ruta principal) / 429M con decodificadores | No disponible | QA extractivo con verificacion y citas | Apache 2.0 | Hugging Face, GGUF, sentence-transformers |
| cross-encoder/ms-marco-MiniLM-L12-v2 | ~33M | No disponible | Cross-encoder de ranking para MS MARCO | Apache 2.0 | Hugging Face |
| deepset/minilm-uncased-squad2 | ~33M | No disponible | QA extractivo SQuAD2 | Apache 2.0 | Hugging Face |
| Modelos generativos de QA de ~100M-1B | Variable | Variable | QA generativo | Variable | Variable |

La comparativa con modelos generativos de QA de tamano similar no esta disponible en la informacion proporcionada; Moss se distingue por combinar ranking, verificacion y extraccion de span en una sola tuberia con salida citada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un sistema extractivo: no genera respuestas libres salvo la linea opcional de los decodificadores, y depende de que la respuesta este presente en las fuentes recuperadas.
- La calidad depende de la busqueda o del corpus indexado; si la evidencia no aparece, el modelo no puede responder correctamente.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el F-score y la precision corresponden a un unico escenario open-book con DuckDuckGo.
- Riesgo de respuestas no verificadas: el sistema las etiqueta explicitamente, pero un consumidor que ignore la etiqueta puede tratar como respuesta algo no confirmado.
- La verificacion por umbral (1,5) o por triple coincidencia de fuentes es heuristica y puede producir falsos positivos o negativos.
- El lector se descarga en tiempo de ejecucion desde `deepset/minilm-uncased-squad2`, lo que introduce una dependencia externa en el primer uso.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de las fuentes consultadas (DuckDuckGo, Google via Serper) y de los modelos base de MS MARCO.
- Para produccion, conviene monitorizar la tasa de respuestas no verificadas y la cobertura del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RysoAI/tinyqa-1-moss
- Sitio del autor: https://ryso.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base ranker: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Modelo base verificador: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L12-v2
- Lector: https://huggingface.co/deepset/minilm-uncased-squad2
- Dataset de evaluacion: https://huggingface.co/datasets/google/simpleqa-verified
