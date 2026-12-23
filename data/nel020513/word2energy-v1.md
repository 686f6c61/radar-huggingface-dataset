# nel020513/word2energy-v1

## Resumen

Word2Energy v1 es un checkpoint de investigación desarrollado por el usuario nel020513 que representa palabras en inglés como paisajes de energía Ising. En lugar de vectores densos convencionales (como en Word2Vec o GloVe), el modelo codifica cada uno de los 150.000 tipos de palabra del vocabulario como un grafo de 149 espines con sesgos y acoplamientos, de modo que la similitud semántica se calcula mediante el solapamiento de distribuciones de Boltzmann muestreadas con el simulador THRML sobre CPU.

El modelo está implementado en JAX y exporta sus pesos en formato safetensors (FP32, 165.000.988 bytes) junto con un vocabulario (`vocab.json`), un grafo de pares (`pair_graph.json`) y un CLI de inferencia en CPU. Se entrenó o construyó a partir del dataset Salesforce/wikitext, aunque la model card no detalla el procedimiento de entrenamiento ni el número de tokens.

Su relevancia radica en explorar una alternativa basada en modelos de energía y hardware termodinámico (THRML, Z1) al embedding clásico, con un panel de evaluación reproducible de recuperación de sinónimos sobre WordNet 3.0. Es un checkpoint de investigación con 39 descargas y 1 like, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de energía Ising (word-embedding); 149 espines por palabra |
| Parámetros totales | 41.250.129 (metadatos Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32), más checkpoint Equinox (.eqx) y exportación NPZ |

## Arquitectura y entrenamiento

Word2Energy representa cada palabra como un programa Ising de 149 espines con sesgos (`bias`) y acoplamientos (`weights`), simulable con THRML. La similitud entre dos palabras se obtiene calculando el solapamiento entre sus distribuciones de probabilidad marginal; una distancia menor indica mayor solapamiento. El modelo incluye además un grafo de pares de 298 espines y 380 aristas (por ejemplo, para el par *bank*–*money*) pensado para experimentos de backend.

La model card no especifica la arquitectura de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO ni objetivos de pérdida). El único dato de datos de entrenamiento es el dataset Salesforce/wikitext. El checkpoint se distribuye con un CLI (`w2e.py`) que verifica hashes de pesos y vocabulario, estructura del grafo y una muestra de probabilidades del selector. La ejecución física en hardware Z1 no está verificada; todas las mediciones son en CPU clásica o con el simulador THRML en CPU.

## Capacidades

- Representación de 150.000 tipos de palabra en inglés como paisajes de energía Ising.
- Cálculo de similitud semántica mediante solapamiento de distribuciones (distancia menor = mayor solapamiento).
- Búsqueda de vecinos más cercanos sobre el vocabulario completo (149.999 candidatos por consulta).
- Recuperación de sinónimos, asociaciones y nombres propios (no solo sinónimos).
- Exportación de programas Ising de una palabra a NPZ (`w2e.py export`).
- Comparación de distribuciones de palabras individuales vía CLI (`w2e.py compare`).
- Inferencia en CPU con JAX y el simulador THRML; la primera llamada incluye compilación JAX.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Recuperación de sinónimos y asociaciones léxicas: el CLI `nearest` permite consultar los 10 vecinos más cercanos de una palabra sobre 149.999 candidatos, útil para explorar relaciones semánticas en inglés.
- Investigación en modelos de energía: el checkpoint permite reproducir experimentos de embeddings basados en Ising y comparar con embeddings vectoriales clásicos.
- Experimentos con hardware termodinámico: el grafo de pares de 298 espines y 380 aristas está pensado para probar backends de muestreo (THRML, Z1), aunque la ejecución en Z1 no está verificada.
- Evaluación reproducible de recuperación: el script `benchmark.py` con WordNet 3.0 permite medir MRR@10, Hit@10 y Recall@10 sobre 60 consultas fijas.
- Validación de backends de muestreo: `run_fixture_thrml.py` compara medias de espines y aristas muestreadas con valores exactos (RMSE de espín 0,00357 y de arista 0,00461 en CPU).
- Exportación de programas Ising: `w2e.py export bank bank.npz` extrae sesgos y acoplamientos de una palabra para su uso en simuladores externos.
- Análisis léxico exploratorio: la búsqueda puede devolver asociaciones y nombres además de sinónimos, útil para estudiar el espacio semántico inducido por el modelo.

## Benchmarks y rendimiento

Panel de recuperación de sinónimos sobre 60 consultas fijas (WordNet 3.0, 149.999 candidatos por consulta, 434 de 476 pares consulta–sinónimo en vocabulario):

| Ejecución de referencia | MRR@10 | Hit@10 | Recall@10 |
|---|---:|---:|---:|
| Exacta en CPU | 0,121151 | 13/60 (21,67 %) | 0,072751 |
| THRML en CPU, semilla 1818 | 0,122540 | 13/60 (21,67 %) | 0,072751 |

La ejecución muestreada usó una cadena por palabra, ocho barridos de calentamiento y 32 muestras. Para *like*, el primer sinónimo coincidente pasó de la cuarta a la tercera posición; los otros 59 rangos recíprocos coincidieron. El autor advierte que la diferencia es una observación de una sola semilla y que el panel es de desarrollo, sin establecer ventaja general de un método sobre otro.

Precisión del simulador (fixture de 14 espines): RMSE de espín 0,00357 y RMSE de arista 0,00461.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. El checkpoint FP32 ocupa 165.000.988 bytes (repo de 0,3 GB).
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en cualquier CPU con Python 3.13 y JAX instalado; el simulador THRML muestrea un grafo de 149 espines por palabra en CPU.
- Despliegue: CLI propio (`w2e.py`), script de benchmark (`benchmark.py`), fixture de backend (`run_fixture_thrml.py`) y carga en Python vía `equinox_export.load_eqx`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: la primera llamada incluye compilación JAX; el arranque incluye carga, comprobaciones SHA, compilación y prueba del muestreador. Cada búsqueda escanea 149.999 candidatos. No se publican cifras concretas de latencia; el benchmark comparte el cálculo de candidatos entre consultas, por lo que dividir `ranking_seconds` entre 60 subestima la latencia de una consulta individual.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Como referencia cualitativa, los embeddings vectoriales clásicos (Word2Vec, GloVe, FastText) representan palabras con vectores densos y similitud coseno, mientras que Word2Energy usa paisajes Ising de 149 espines y solapamiento de distribuciones; no se dispone de datos de parámetros, contexto ni rendimiento de esos modelos en esta ficha.

## Limitaciones y advertencias

- Es un checkpoint de investigación con 39 descargas y 1 like; no está orientado a producción.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Solo inglés; no hay capacidades multilingües.
- No genera texto ni resuelve tareas de razonamiento, código o matemáticas.
- El rendimiento en recuperación de sinónimos es bajo en términos absolutos (MRR@10 de 0,121; Hit@10 del 21,67 %), y el propio autor indica que los resultados no establecen ventaja frente a métodos alternativos.
- La ejecución en hardware físico Z1 no está verificada; todas las mediciones son en CPU clásica o simulador THRML.
- La diferencia entre ejecución exacta y muestreada se basa en una sola semilla (1818) y un panel de desarrollo.
- El benchmark requiere descargar WordNet 3.0 por separado y verificar su SHA-256; el archivo y las etiquetas de sinónimos no se incluyen.
- El formato Equinox por sí solo no garantiza compatibilidad con Z1 físico.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las asociaciones devueltas por la búsqueda pueden incluir nombres o relaciones no sinónimas.
- No se documenta el procedimiento de entrenamiento ni sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/nel020513/word2energy-v1
- WordNet 3.0 (archivo): https://wordnetcode.princeton.edu/3.0/WNdb-3.0.tar.gz
- WordNet (términos y uso comercial): https://wordnet.princeton.edu/license-and-commercial-use
