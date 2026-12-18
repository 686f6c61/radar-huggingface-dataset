# nel020513/word2energy-v1

## Resumen

Word2Energy v1 es un modelo de representación léxica desarrollado por el usuario nel020513 que asigna a cada una de 150.000 palabras del inglés una distribución de probabilidad sobre espines binarios, modelada como un paisaje de energía de Ising. No es un modelo generativo de texto al uso: es un word embedding de tipo energy-based model (EBM) entrenado con ratios de partición exactos clásicos y pensado para explorar la compatibilidad con hardware probabilístico de bajo consumo (referencias a THRML y a la plataforma Z1 de Extropic AI).

La arquitectura interna de cada palabra consta de 128 espines visibles, 21 selectores ocultos y 126 acoplamientos selector-a-visible, con dos espines visibles sin vecinos. El repositorio ocupa 0,2 GB con 41.250.129 parámetros totales en formato safetensors. El checkpoint se entrenó sobre la partición de entrenamiento de WikiText-103 (79.770.058 tokens en vocabulario) con una receta estilo skip-gram: ventana aleatoria de hasta cinco, cinco negativos por positivo, SGD, semilla 17 y cinco pasadas.

Su relevancia actual es de investigación: demuestra que se pueden aprender representaciones léxicas como distribuciones de Boltzmann sobre grafos de Ising y muestrearlas mediante Gibbs sampling con la librería THRML, sin depender de Transformers ni de endpoints de inferencia alojados. Es un release experimental, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Energy-based model de Ising por palabra (128 espines visibles, 21 selectores ocultos, 126 acoplamientos selector-visible) |
| Parametros totales | 41.250.129 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje autoregresivo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el export por palabra usa NumPy) |
| Idiomas soportados | Inglés (150.000 tipos de palabra) |
| Licencia | No disponible |
| Formato de pesos | safetensors (con exportación a .npz por palabra) |

## Arquitectura y entrenamiento

Cada palabra se representa mediante un grafo de Ising con energía E(v,s) = −Σ h_i v_i − Σ a_b s_b − Σ J_bj s_b v_(6b+j), donde v son 128 espines visibles y s son 21 selectores ocultos. Cada selector controla un grupo disjunto de seis espines visibles, y dos espines visibles no tienen vecinos. Los espines toman valores −1 y +1 con β = 1, y la energía es adimensional. La probabilidad de una configuración es P(v,s) = exp(−E(v,s))/Z.

El muestreo se realiza con Gibbs sampling alternando los dos bloques de color de THRML: una cadena por palabra, ocho barridos de calentamiento, 32 muestras, semilla 1818 combinada con el ID de vocabulario y lotes de 512. Las probabilidades de los selectores se estiman promediando sus probabilidades condicionales dadas las hojas muestreadas; el host enumera los 64 estados visibles condicionales a cada valor de selector y los mezcla con esas estimaciones, resolviendo analíticamente los dos espines libres. La distancia entre palabras se calcula como suma negativa de logaritmos de solapamientos (equivalente a distancia de Hellinger) a lo largo de los 21 módulos y los dos espines libres.

El entrenamiento utilizó ratios de partición exactos clásicos sobre WikiText-103, con 79.770.058 tokens en vocabulario, ventana aleatoria de hasta cinco, cinco negativos por positivo, SGD, semilla 17 y cinco pasadas. Existe además un grafo de pares en `pair_graph.json` con 298 espines y 380 aristas (128 acoplamientos cruzados con signo), aunque la CLI compara distribuciones por separado y no muestrea ese grafo conjuntamente.

## Capacidades

- Asignación de una distribución de probabilidad sobre espines binarios a cada una de 150.000 palabras inglesas.
- Comparación entre dos palabras mediante distancia y solapamiento (overlap de 1 indica distribuciones idénticas).
- Búsqueda de vecinos más cercanos sobre el vocabulario completo mediante muestreo de los 150.000 grafos y ranking por distancia de Hellinger.
- Exportación de los campos y acoplamientos aprendidos de una palabra a formato .npz.
- Verificación de integridad: SHA-256 de pesos y vocabulario, comprobación del grafo de pares y comparación de 512 representaciones muestreadas frente a las probabilidades analíticas del selector (umbral RMSE de 0,04 como smoke check).
- Muestreo de un fixture de pares de 14 espines frente a 16.384 estados enumerados.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Investigación en representaciones léxicas basadas en energía: permite estudiar cómo se organiza el vocabulario inglés en paisajes de Ising y comparar distancias de Hellinger entre palabras con métricas clásicas de embeddings.
- Exploración de similitud semántica: el comando `nearest` devuelve los 1–100 vecinos más cercanos de una palabra (por ejemplo, para `king` la ejecución de referencia devolvió prince, munster, pretender, queen, darnley, harclay, crown, thelburg, coenwulf y amalric), útil para analizar asociaciones y nombres propios.
- Prototipado de hardware probabilístico: el modelo sirve como banco de pruebas para evaluar la compatibilidad de grafos de Ising con plataformas como Z1 de Extropic AI, aunque la propia model card advierte de que la compatibilidad física, la velocidad y el ahorro energético no están verificados.
- Extracción de parámetros para simuladores: `export bank bank.npz` permite obtener los campos y acoplamientos de una palabra concreta para alimentar simuladores externos o análisis propios sin ejecutar el sampler.
- Validación de pipelines de muestreo: `run_fixture_thrml.py` compara un fixture de 14 espines con 16.384 estados enumerados, útil para verificar implementaciones de Gibbs sampling antes de escalar.
- Docencia y divulgación sobre modelos de Boltzmann: la formulación explícita de energía y partición, junto con la CLI, facilita explicar EBM y muestreo de Gibbs con un caso concreto y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una ejecución de referencia en CPU para `king` (vecinos: prince, munster, pretender, queen, darnley, harclay, crown, thelburg, coenwulf, amalric) y una distancia estimada entre `king` y `queen` de 1,3573, además de un smoke check con umbral RMSE de 0,04 sobre 512 representaciones muestreadas.

## Requisitos de hardware

- Inferencia en CPU: el muestreo de la CLI se ejecuta en CPU; Windows es la plataforma de referencia y los wheels de otras plataformas pueden variar.
- VRAM estimada: no aplica; no se requiere GPU para la CLI ni para el export con NumPy y Safetensors.
- GPU recomendadas: no disponible (no se documenta uso de GPU).
- Cabe en consumer GPU: no aplica, el modelo corre en CPU.
- Opciones de despliegue: loader Python independiente (`energy_embedding.EnergyEmbedding`), CLI `w2e.py` y librería THRML; no requiere Transformers ni endpoint alojado.
- Latencia y throughput: no disponibles; `nearest` muestrea los 150.000 grafos de palabras y descarta cada lote, sin caché de probabilidades precomputada. La model card indica que la velocidad y el ahorro energético en hardware físico están sin verificar.
- Entorno: Python 3.13 en sistema de 64 bits, con `requirements.txt` del repositorio y `huggingface_hub` para la descarga.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Word2Energy v1 | EBM de Ising por palabra | 41.250.129 | No aplica | No disponible | Hugging Face (nel020513/word2energy-v1) |
| word2vec (skip-gram) | Word embedding clásico | No disponible | No aplica | No disponible | Múltiples implementaciones |
| GloVe | Word embedding por coocurrencia | No disponible | No aplica | No disponible | Descarga pública |
| FastText | Word embedding con subpalabras | No disponible | No aplica | No disponible | Descarga pública |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Word2Energy v1 con estas alternativas; la comparación se limita a la naturaleza del modelo y a su disponibilidad.

## Limitaciones y advertencias

- Es un release de investigación: la compatibilidad con hardware físico Z1, la velocidad y el ahorro energético no están verificados.
- El umbral RMSE de 0,04 de `verify` es un smoke check y no certifica el mezclado (mixing) para todas las palabras.
- El solapamiento entre dos palabras no es una probabilidad de sinonimia; un valor de 1 indica distribuciones idénticas, no equivalencia semántica.
- Los rankings de vecinos pueden incluir nombres propios y asociaciones; el muestreo y las versiones de las librerías pueden alterar rankings cercanos.
- Solo cubre inglés y un vocabulario fijo de 150.000 tipos de palabra; no hay soporte multilingüe ni de subpalabras.
- No es un modelo generativo: no produce texto, código ni razonamiento, y no soporta tool calling ni agentes.
- La licencia no está especificada, por lo que el uso comercial queda sin autorización explícita.
- El grafo de pares de `pair_graph.json` es un export de investigación separado; la CLI no muestrea ese grafo conjuntamente y sus coordenadas de rejilla ideal no certifican un backend físico.
- Requiere Python 3.13 en 64 bits y la disponibilidad de wheels de CPU puede variar según la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nel020513/word2energy-v1
- Librería THRML: https://github.com/Extropic-AI/thrml
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Paper de referencia (Pointer Sentinel Mixture Models): https://arxiv.org/abs/1609.07843
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
