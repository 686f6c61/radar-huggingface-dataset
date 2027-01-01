# SLM-Records/BananaMind__BananaMind-2.1-Pico-Preview

## Resumen

BananaMind-2.1-Pico-Preview es un modelo de lenguaje base de tipo decoder-only, entrenado desde cero por BananaMind (repositorio SLM-Records), con 1.480.516 parámetros totales y 2.000 millones de tokens de entrenamiento procedentes de FineWeb-Edu. Se publica como checkpoint de vista previa (preview) de la línea arquitectónica 2.1, y el objetivo declarado del lanzamiento es la arquitectura, no el rendimiento del checkpoint.

Técnicamente destaca por ser un transformer con pesos compartidos (*looped transformer*): tiene tres bloques físicos pero ejecuta cuatro bloques por pasada, reutilizando el bloque 2 (L1 → L2 → L2 → L3). Sobre la versión 2.0 añade tres mecanismos: atención entre cabezas con resta de valor (XSA), una compuerta de refresco de embedding con atención desacoplada del grafo de gradientes, y una tabla de embeddings de trigramas causales con hash inyectada antes del bloque 2.

Su relevancia para desarrolladores e investigadores no reside en las capacidades lingüísticas —es un modelo base de tamaño diminuto, sin ajuste instruccional ni modo chat—, sino en que permite estudiar y reproducir técnicas de compartición de pesos, looping parcial y enriquecimiento n-grama en un modelo que se ejecuta en CPU y cabe íntegramente en memoria en cualquier portátil. La ventana de contexto es de 3.072 tokens y no soporta caché de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BananaMind21Test: transformer decoder-only con pesos compartidos (looped), 3 bloques fisicos y 4 ejecuciones efectivas (L1 → L2 → L2 → L3) |
| Parametros totales | 1.480.516 (980.547 nucleo + 499.969 tabla n-grama) |
| Parametros activos | No es MoE. Cifra no disponible en la model card; con 3 bloques fisicos ejecutados 4 veces, el modelo paga 3 bloques de parametros y 4 bloques de computo |
| Longitud de contexto | 3.072 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code=True y codigo de modelado personalizado) |

Datos adicionales de configuracion:

| Campo | Valor |
|---|---|
| Tamano oculto / intermedio | 128 / 384 |
| Cabezas de atencion / KV | 4 / 1 (GQA, dimension de cabeza 32) |
| MLP | SwiGLU |
| Posicion | RoPE, theta 100.000 |
| Normalizacion | RMSNorm, epsilon 1e-5 |
| Vocabulario | 2.048 tokens, embeddings de entrada y salida atados |
| Tabla de trigramas | 3.906 cubetas (33,77 % de los parametros) |
| Compuerta de refresco | Atencion desacoplada + convolucion depthwise causal, kernel 9, escalar alpha inicializado a cero |
| Loop | Controlado por `loop_mode` y `loop_passes` en `config.json` (checkpoint entrenado con `partial`, 2 pasadas) |
| Clase HF / tipo | `BananaMind21TestForCausalLM` / `bananamind21_test` |
| Tokens de entrenamiento | 2.000.000.000 |

## Arquitectura y entrenamiento

Los tokens pasan por un embedding de entrada atado y escalado por `sqrt(hidden_size)`, la pila de bloques con looping, un RMSNorm final y la cabeza de lenguaje atada. Cada bloque esta pre-normalizado e incluye atencion propia causal con grouped-query attention, la compuerta de refresco de embedding y una red feed-forward SwiGLU, con conexiones residuales alrededor de cada subcapa.

El *looping parcial* reutiliza unicamente el bloque 2: el primero y el ultimo se ejecutan una sola vez. La model card indica que un ablation muestra que esta configuracion supera tanto a una pila completamente repetida (todos los bloques dos veces) como a una pila simple de tres bloques, aunque los valores numericos de ese ablation no se detallan en la informacion disponible. La XSA proyecta fuera, en la salida de cada cabeza, la componente paralela al vector de valor del token actual; al compartirse un KV head entre cuatro cabezas de consulta, la resta se aplica por grupo KV. La compuerta de refresco reinyecta el embedding original mediante una senal de control tomada de la salida de atencion del propio bloque, desconectada del grafo de gradientes, combinada con una convolucion depthwise estrictamente causal (padding a la izquierda, kernel 9); el resultado se multiplica por un escalar `alpha` inicializado a cero, de modo que la ruta arranca como una operacion nula. Por ultimo, la tabla de trigramas causales con hash (3.906 cubetas, indexada por el token actual y los dos precedentes) se suma una vez, antes del bloque 2, en cada pasada del loop.

No se informa de composicion detallada del dataset, de uso de RLHF, DPO o SFT, ni de procesos de filtrado mas alla de indicar FineWeb-Edu como fuente. El reparto de parametros es: embedding atado 262.144 (17,71 %), tabla de trigramas 499.969 (33,77 %), bloques 718.275 (48,52 %, 239.425 cada uno) y norma final 128 (0,01 %). Por bloque: atencion 41.024, compuerta de refresco 50.689, SwiGLU 147.456 y normas 256.

## Capacidades

- Generacion de texto por continuacion libre: es un modelo base, orientado a prompts de tipo continuacion, no a instrucciones ni chat.
- Modelado causal de lenguaje en ingles, con un vocabulario muy reducido de 2.048 tokens y contexto de 3.072 tokens.
- Soporte de contexto de hasta 3.072 tokens sin memoria de estado persistente: al no implementar cache de generacion, cada nuevo token requiere recalcular la secuencia completa.
- Representaciones de secuencia enriquecidas con trigramas causales con hash, utiles para tareas de modelado estadistico local a corta distancia.
- Capacidad de ejecucion con pesos compartidos y loop configurable, que permite evaluar `loop_mode` y `loop_passes` distintos de los de entrenamiento para investigacion.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think) segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en arquitecturas con comparticion de pesos: el modelo sirve como banco de pruebas economico para medir el efecto del numero de pasadas del loop (`loop_passes`) con 3 bloques fisicos, comparando coste computacional frente a calidad.
- Estudio experimental de XSA y compuertas de refresco: al ser codigo personalizado y abierto con Apache-2.0, permite reproducir ablaciones sobre la resta de valor en GQA y sobre la reinyeccion de embedding con senal desacoplada, modificando la implementacion en `BananaMind21TestForCausalLM`.
- Docencia y experimentos de tokenizacion: con un vocabulario de 2.048 tokens y 3.906 cubetas de trigramas, se puede ilustrar de forma practica el efecto de vocabularios pequenos en la perplejidad y en la dependencia de modelos n-grama.
- Pruebas de infraestructura de inferencia en entornos sin GPU: con 1,48 millones de parametros, el checkpoint se puede cargar en CPU y servir en pipelines de test de transformers con `trust_remote_code=True` para validar integraciones antes de escalar a modelos reales.
- Generacion de continuaciones cortas en herramientas de benchmark propio (BananaMindBench 1.1): el modelo obtiene un Elo de 885 y un 34,57 % de precision en esa suite, por lo que puede usarse como linea base interna para comparar checkpoints de la familia.
- Prototipado educativo de evaluacion zero-shot: es viable ejecutar suites como ARC Easy, ARC Challenge, HellaSwag y PIQA sin coste de hardware, para depurar scripts de evaluacion de modelos de lenguaje.
- Analisis de latencia y memoria de esquemas GQA (4 cabezas de consulta, 1 KV head): sirve para validar implemented de attention y estimaciones teoricas de ahorro de memoria KV en entornos academicos.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion zero-shot (`acc_norm,none` en ARC Easy, ARC Challenge, PIQA y HellaSwag), aritmetica con ArithMark 3 (precision normalizada por longitud) y la suite BananaMindBench 1.1 (350 items).

| Benchmark | BananaMind-2.1-Pico-Preview | BananaMind-2-Micro | GPT-S-1.4M |
|---|---:|---:|---:|
| Parametros entrenables | 1.480.516 | 2.933.193 | 1.426.000 |
| Tokens de entrenamiento | 2B | 75B | 6B |
| ARC Easy | 29,50 % | 33,12 % | 31,27 % |
| ARC Challenge | 22,53 % | 21,93 % | 21,93 % |
| HellaSwag | 27,04 % | 28,27 % | 26,89 % |
| PIQA | 54,30 % | 53,21 % | 55,17 % |
| ArithMark 3 | 33,00 % | 34,00 % | 30,20 % |
| INT Index | 5,369 | 6,01 | 5,34 |
| Base Bench Elo | 885 | 874 | No disponible |
| Base Bench accuracy | 34,57 % | 34,57 % | No disponible |

No se han publicado en la informacion disponible datos de MMLU, HumanEval, GSM8K ni de otros benchmarks de razonamiento o codigo. Los resultados deben interpretarse con cautela: con 2B tokens de entrenamiento y 1,48 millones de parametros, los valores absolutos son propios de modelos base muy pequenos, y la comparacion con BananaMind-2-Micro esta desequilibrada en tokens (2B frente a 75B).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 20 MB en fp32 para los 1,48 millones de parametros (en torno a 6 MB en fp16/BF16), mas el estado de activaciones, que crece con la longitud de secuencia (contexto de hasta 3.072 tokens y ausencia de cache de generacion).
- GPU recomendadas: el modelo no requiere GPU; cualquier GTX 1050 Ti, GTX 1660, RTX 3060 en adelante o incluso CPU moderna de escritorio lo ejecuta sobradamente.
- Cabe en GPU de consumo y en CPU: si, en cualquiera; el cuello de botella sera el recalculado completo de la secuencia al no haber cache.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. No se publican pesos GGUF ni integraciones de Ollama, llama.cpp, vLLM o TGI; con esta clase personalizada habria que validar compatibilidad antes de asumirlas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la ausencia de cache de generacion, la latencia por token crecera de forma cuadratica con la longitud de la secuencia, por lo que la generacion larga es previsiblemente lenta incluso con un numero de parametros minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Base Bench accuracy | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| BananaMind-2.1-Pico-Preview | 1.480.516 | 3.072 | 2B | 34,57 % | Apache-2.0 | Hugging Face (SLM-Records), preview |
| BananaMind-2-Micro | 2.933.193 | No disponible | 75B | 34,57 % | No disponible en la informacion | Huella de la misma familia; datos de la tabla anterior |
| GPT-S-1.4M | 1.426.000 | No disponible | 6B | No disponible | No disponible | No disponible |

La comparativa se limita a los dos modelos con los que el autor publica cifras. Frente a BananaMind-2-Micro, el Pico gana en ARC Challenge (22,53 % frente a 21,93 %), PIQA (54,30 % frente a 53,21 %) y Base Bench Elo (885 frente a 874), a pesar de tener la mitad de parametros y 37 veces menos tokens; pierde en ARC Easy, HellaSwag, ArithMark 3 e INT Index. Frente a GPT-S-1.4M, con practicamente el mismo numero de parametros, el resultado es mixto: mejor en ARC Challenge, HellaSwag, ArithMark 3 e INT Index, y peor en ARC Easy y PIQA. No se dispone de datos de contexto, licencia ni formato de pesos de los dos comparadores.

## Limitaciones y advertencias

- Es un modelo base, no un chat ni un modelo ajustado por instrucciones: no debe usarse esperando seguir instrucciones o formato conversacional.
- Solo ingles, con vocabulario de 2.048 tokens y 3.072 tokens de contexto: cualquier tarea multilingue o de contexto extenso queda fuera de su alcance.
- Sin cache de generacion: cada token nuevo recalcula la secuencia completa, lo que hace impractico generar textos largos en produccion.
- Riesgo elevado de alucinacion y de texto incoherente por la escala (1,48 millones de parametros, 2B tokens) y por los resultados de benchmark, en torno al 30-34 % en varias tareas.
- Estado de preview: el propio autor advierte de que el lanzamiento es un checkpoint de vista previa y que lo relevante es la arquitectura, no el peso publicado. No hay garantia de estabilidad del codigo ni de continuidad de la version.
- Requiere `trust_remote_code=True` y ejecuta codigo de modelado personalizado; hay que auditar el repositorio antes de integrarlo en entornos de produccion.
- Sesgos: no se documentan sesgos conocidos ni composicion detallada del dataset mas alla de FineWeb-Edu, que es una fuente filtrada por calidad educativa pero sin control de sesgos reportado.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion, pero conviene mantener el aviso de copyright y la atribucion al autor.
- El loop configurable (`loop_mode`, `loop_passes`) permite configuraciones distintas de la entrenada, pero no se documenta su comportamiento fuera de `partial` con 2 pasadas; usarlas sin validacion es una fuente de degradacion.
- No hay evidencia publicada de calidad multilingue, de tool calling ni de integracion con agentes; no deberia asumirse ninguna de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2.1-Pico-Preview
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos del modelo.
