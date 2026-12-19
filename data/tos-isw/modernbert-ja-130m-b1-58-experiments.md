# tos-isw/modernbert-ja-130m-b1.58-experiments

## Resumen

`tos-isw/modernbert-ja-130m-b1.58-experiments` es un repositorio de experimentos sobre un modelo de lenguaje enmascarado (MLM) de tipo encoder, derivado de `sbintuitions/modernbert-ja-130m` (130 millones de parametros) mediante cuantizacion ternaria de pesos al estilo BitNet b1.58. El autor, `tos-isw`, parte de su propio modelo ya ternarizado (`modernbert-ja-130m-b1.58-jaen`) y explora variantes estructurales: ternarizacion tambien de las activaciones de entrada y conexiones densas entre todas las capas (Depth-Weighted-Average de DenseFormer).

El interes del repositorio es fundamentalmente metodologico: documenta resultados negativos y hallazgos de entrenamiento (necesidad de un STE recortado para activaciones ternarias, comportamiento de las conexiones entre capas) junto con los pesos, los logs y el codigo de reproduccion. No es un modelo listo para produccion, sino un banco de pruebas sobre eficiencia de modelos ternarios en japones e ingles.

El pipeline declarado es `fill-mask`, con licencia MIT, y el repositorio ocupa 1,6 GB e incluye varias subcarpetas (`int8-more`, `tact`, `tact-dense`) que corresponden a cada configuracion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con pesos ternarios (-1, 0, +1); variantes con activaciones de entrada ternarias y con conexiones densas entre capas (DenseFormer) |
| Parametros totales | 130 millones (heredados de ModernBERT-ja-130m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ModernBERT soporta hasta 8192, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Pesos ternarios (1.58 bits: -1, 0, +1); activaciones de entrada en 8 bits o ternarias segun variante |
| Idiomas soportados | Japones y ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 130 millones de parametros con pesos ternarios al estilo BitNet b1.58: cada peso se restringe a {-1, 0, +1} con un factor de escala por bloque, de modo que las multiplicaciones se reducen a sumas y restas. Sobre esa base, el autor ejecuta tres experimentos de 1.500 pasos adicionales de preentrenamiento con datos de Wikipedia en japones e ingles (version 20231101, aproximadamente 1.100 millones de tokens, 57 % en ingles), con una funcion de perdida combinada: 0,5 x MLM con 30 % de mascaras mas 0,5 x destilacion desde el modelo de alta precision `sbintuitions/modernbert-ja-130m`. El optimizador es AdamW con tasa de aprendizaje 2e-4, warmup del 2 % y decaimiento coseno hasta 0,1x.

Las variantes son: `int8-more` (activaciones de entrada en 8 bits, sin cambios estructurales), `tact` (activaciones de entrada tambien ternarias) y `tact-dense` (activaciones ternarias mas conexiones densas entre capas, donde la salida de cada capa es una combinacion lineal aprendible de la entrada y de todas las salidas anteriores, inicializada para reproducir el comportamiento secuencial original). El hallazgo tecnico principal es que la ternarizacion de activaciones con STE estandar provoca una explosion del gradiente de aproximadamente 10x por capa (hasta 10^10 en la capa 0) debido a componentes atipicos de 20 a 38 veces la media en los vectores de tokens; el autor lo corrige con un STE recortado (`clipped STE`) que anula el gradiente de los componentes truncados, reduciendo la amplificacion a unas 600 veces. Las conexiones densas no mejoraron la precision frente a `tact` (diferencia dentro del margen de ruido de ±0,3 puntos).

## Capacidades

- Relleno de mascaras (fill-mask) en japones e ingles, evaluado con precision de acierto sobre tokens enmascarados al 30 %.
- Representaciones contextuales de texto para tareas encoder: clasificacion de secuencias, extraccion de caracteristicas y fine-tuning supervisado.
- Destilacion de un modelo de alta precision durante el preentrenamiento (capacidad del proceso de entrenamiento, no del modelo en inferencia).
- No dispone de generacion autoregresiva, tool calling, modo de razonamiento, vision ni audio: es un encoder MLM.
- Multilingue limitado a japones e ingles.

## Casos de uso

- Investigacion sobre cuantizacion ternaria: el repositorio sirve como referencia reproducible para estudiar el efecto de ternarizar activaciones y pesos en un encoder pequeno, con codigo y logs incluidos.
- Clasificacion de texto en japones e ingles: fine-tuning con `AutoModelForSequenceClassification` para tareas como analisis de sentimiento o deteccion de spam, aprovechando el bajo coste de un encoder de 130 millones de parametros.
- Relleno de huecos en textos japoneses: correccion o autocompletado de palabras enmascaradas en documentos, util como componente en pipelines de edicion asistida.
- Extraccion de caracteristicas para busqueda semantica: generar embeddings de frases en japones e ingles para indexacion y recuperacion de informacion.
- Banco de pruebas de eficiencia: medir el impacto de la ternarizacion en precision y velocidad frente a la version en 8 bits, como paso previo a desplegar modelos ternarios con motores de inferencia especializados.
- Educacion y divulgacion tecnica: el material de `code/bitnet.py` y los logs de entrenamiento permiten ilustrar conceptos de STE, cuantizacion y conexiones residuales densas en cursos o articulos.

## Benchmarks y rendimiento

Evaluacion propia del autor: precision de relleno de mascaras (30 % de tokens enmascarados) sobre texto no visto, 512 tokens x 64 columnas por idioma.

| Variante | Entrada | Conexiones densas | Japones | Ingles | Velocidad (tokens/s) |
|---|---|---|---|---|---|
| Modelo de partida | 8 bits | No | 52,8 % | 56,1 % | No disponible |
| `int8-more` | 8 bits | No | 53,7 % | 57,5 % | 14.800 |
| `tact` | Ternaria | No | 42,8 % | 49,0 % | 12.800 |
| `tact-dense` | Ternaria | Si | 42,5 % | 48,4 % | 10.800 |

Las velocidades son medidas con cuantizacion simulada en PyTorch; el autor indica que la ventaja de velocidad de la entrada ternaria solo se materializa con un motor de inferencia dedicado.

Ablacion de `tact-dense` eliminando las conexiones densas tras el entrenamiento:

| Condicion | Japones | Ingles |
|---|---|---|
| Sin cambios | 42,6 % | 48,8 % |
| Restaurar capas 0-12 | 29,6 % | 36,8 % |
| Restaurar capas 13-18 | 35,5 % | 43,0 % |
| Restaurar solo capa 18 | 41,8 % | 48,1 % |
| Restaurar todas | 25,4 % | 32,7 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 130 millones de parametros; en pesos ternarios empaquetados y activaciones en 8 bits el peso deberia rondar unas decenas de MB, pero no se proporciona una cifra concreta en la informacion disponible.
- GPU de entrenamiento usada por el autor: AMD Radeon RX 9070 XT (16 GB, ROCm), 2 a 2,5 horas por ejecucion de 1.500 pasos.
- Cabe holgadamente en cualquier GPU de consumo actual (8 GB o menos) para inferencia, aunque no se aportan medidas.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder MLM no es compatible con los flujos habituales de generacion.
- Latencia y throughput: solo se reportan velocidades de entrenamiento (10.800 a 14.800 tokens/s en PyTorch con cuantizacion simulada); no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `tos-isw/modernbert-ja-130m-b1.58-experiments` | 130 M | No disponible | MIT | Pesos ternarios, experimentos de activacion y conexiones densas |
| `tos-isw/modernbert-ja-130m-b1.58-jaen` | 130 M | No disponible | MIT | Modelo de partida, pesos ternarios, preentrenado en Wikipedia ja/en |
| `sbintuitions/modernbert-ja-130m` | 130 M | No disponible | MIT | Modelo original en alta precision; referencia de destilacion |
| BitNet b1.58 (Ma et al., 2024) | No disponible | No disponible | No disponible | Metodo de referencia para pesos ternarios, no un modelo japones |

No se dispone de comparativas con otros encoders ternarios japoneses en la informacion proporcionada.

## Limitaciones y advertencias

- Es un repositorio de experimentos, no un modelo final: las variantes ternarias pierden entre 8,5 y 11 puntos de precision frente a la version en 8 bits en la evaluacion MLM.
- Las conexiones densas (`tact-dense`) no aportan mejora y anaden complejidad; el propio autor lo documenta como resultado negativo.
- La ternarizacion de activaciones exige `clipped STE`; un STE estandar provoca explosion de gradientes y divergencia del entrenamiento.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones fuera del relleno de mascaras.
- La cobertura linguistica se limita a japones e ingles; no se garantiza un buen comportamiento en castellano.
- El uso requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `code/bitnet.py` antes de desplegarlo.
- Las velocidades reportadas corresponden a cuantizacion simulada en PyTorch y no reflejan el rendimiento real con motores especializados.
- Licencia MIT, permisiva para uso comercial, pero el modelo deriva de `sbintuitions/modernbert-ja-130m` (MIT) y los datos de entrenamiento son Wikipedia bajo CC BY-SA 4.0; el autor indica que no se incluyen textos originales en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tos-isw/modernbert-ja-130m-b1.58-experiments
- Modelo de partida: https://huggingface.co/tos-isw/modernbert-ja-130m-b1.58-jaen
- Modelo original de alta precision: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
- BitNet b1.58 (Ma et al., 2024): no disponible como enlace en la informacion proporcionada
- DenseFormer (Pagliardini et al., 2024): no disponible como enlace en la informacion proporcionada
