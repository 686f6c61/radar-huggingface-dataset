# qleap/Eval_by_NAGISA_V4

## Resumen

`qleap/Eval_by_NAGISA_V4` no es un modelo de lenguaje, sino una colección de funciones de evaluación de shogi destiladas a partir del motor NAGISA_V4. El autor, qleap, publica tres familias de evaluaciones (material, seguridad del rey y movilidad), cada una en dos variantes: una lineal ajustada por regresión ridge y otra no lineal basada en un perceptrón multicapa. El objetivo es ofrecer evaluaciones artesanales ligeras y explicables que aproximen los scores de un motor fuerte, útiles para motores de shogi propios, análisis o investigación.

Cada familia se entrena sobre las mismas 455 millones de posiciones de un dataset reescorado por NAGISA_V4 a profundidad 9 con MultiPV 5, con el score del lado al turno comprimido en el intervalo (−1, 1) mediante `atanh`. Las familias son independientes entre sí: ningún modelo consume características ni salidas de otra familia. Los pesos se distribuyen en formato binario junto con ficheros JSON que documentan las características, los ajustes y el error en validación.

El repositorio ocupa 0,9 GB y se publica bajo licencia MIT. No incluye pipeline de Hugging Face ni idiomas declarados, y no es un modelo generativo: es una pieza de infraestructura para motores de shogi, no un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Funciones de evaluacion de shogi: regresion ridge lineal y perceptron multicapa (MLP) sobre caracteristicas artesanales |
| Parametros totales | no disponible (pesos de 17, 50 y 210 caracteristicas segun familia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (pesos binarios propios y JSON; exportacion ONNX segun tags) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | binarios propios (`*_Lv1.bin`, `*_MLP.bin`), JSON (`weights.json`, `mlp.json`), ONNX segun tags |

## Arquitectura y entrenamiento

Hay tres familias de caracteristicas, nunca mezcladas. Material usa 17 columnas (piezas en el tablero, promociones agrupadas y piezas en mano). Seguridad del rey usa 50 columnas calculadas para ambos reyes y almacenadas como diferencia negro menos blanco, con anillos de Chebyshev 1 y 2, tipos de guarda, atacantes enemigos por tipo de pieza y exposicion segun la mano del rival. Movilidad usa 210 columnas. Cada familia tiene una variante lineal (`*_Lv1`), suma ponderada ajustada por ridge, y una no lineal (`*_MLP`), un MLP pequeno sobre las mismas caracteristicas ajustado por descenso de gradiente.

El entrenamiento usa el dataset `qleap/Rescored_dataset_by_NAGISA_V4` (revision `8075dbd`), con 256 fragmentos parquet de 1.953.125 filas: 255 para entrenamiento (498.046.875 posiciones, de las que se usan 455.090.813) y uno reservado (1.784.668 filas usadas). Solo se leen las columnas `packed` y `value_q`. El objetivo se reconstruye con `y = atanh(value_q) × 1512.173 × 0.9`, con signo invertido si mueven blancas; `1512.173` es el `eval_coef` del pie de cada fragmento y `0.9` convierte centipeones a unidades internas (con `PawnValue` igual a 90). Se descartan filas con `value_q` exactamente ±1 (mates, posiciones sin jugada y scores superiores a unos 15.000 cp) y se recortan los objetivos fuera de ±3000 unidades internas (42.956.062 filas de entrenamiento afectadas).

Las caracteristicas se cuentan siempre desde el lado negro. Los ataques se calculan como en un tablero sin cambios, sin considerar clavadas, jaques ni legalidad, y las piezas en mano no atacan. Cada carpeta incluye el registro del ajuste con caracteristicas columna a columna, datos, ajustes y error en validacion.

## Capacidades

- Evaluacion estatica de posiciones de shogi a partir de un SFEN, mediante `hce_eval.py` incluido en el repositorio.
- Tres evaluaciones independientes y completas: material, seguridad del rey y movilidad.
- Variante lineal interpretable (coeficientes por caracteristica) y variante no lineal (MLP) para mayor precision.
- Reproduccion del motor de referencia con las definiciones exactas de caracteristicas documentadas.
- Inspeccion del ajuste mediante `weights.json` y `mlp.json`.
- Exportacion a ONNX segun los tags del repositorio.
- No soporta tool calling, agentes, vision, audio ni generacion de texto.

## Casos de uso

- Integracion en un motor de shogi propio: las funciones `*_Lv1` o `*_MLP` pueden sustituir o complementar la evaluacion de un motor tipo YaneuraOu, con coste computacional muy bajo al operar sobre 17, 50 o 210 caracteristicas.
- Analisis explicable de partidas: la variante lineal permite atribuir la evaluacion a caracteristicas concretas (material, guardas del rey, movilidad), util para entrenadores o herramientas de estudio.
- Destilacion y comparacion de motores: sirve como referencia ligera para medir cuanto de un motor fuerte como NAGISA_V4 se captura con caracteristicas artesanales.
- Investigacion en evaluacion de juegos: el par lineal/MLP sobre las mismas caracteristicas permite aislar el efecto de la no linealidad en el error de validacion.
- Prototipado rapido en entornos con pocos recursos: los modelos MLP pequenos y las sumas ponderadas se ejecutan en CPU sin GPU.
- Validacion de pipelines de datos: `hce_eval.py` y las definiciones documentadas permiten verificar la extraccion de caracteristicas antes de entrenar modelos mayores.
- Educacion: ejemplo completo de ajuste ridge frente a MLP con datos y errores de validacion publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cada JSON incluye el error en validacion del ajuste correspondiente, pero no se proporcionan las cifras en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; los modelos son funciones ligeras sobre 17, 50 o 210 caracteristicas y caben en memoria principal sin GPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. Una GPU solo tendria sentido para procesar lotes masivos de posiciones.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Despliegue: scripts Python del repositorio (`hce_eval.py`), exportacion ONNX segun tags; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `qleap/Eval_by_NAGISA_V4` | Evaluacion destilada lineal y MLP | 17, 50 y 210 por familia | MIT | Hugging Face |
| NAGISA_V4 | Motor de shogi de referencia | no disponible | no disponible | no disponible en la informacion |
| Evaluaciones hand-crafted clasicas de shogi | Sumas ponderadas manuales | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta agentes ni tool calling.
- Las familias no deben mezclarse; cada modelo lee solo sus propias caracteristicas y ninguna toma la salida de otra.
- Los ataques ignoran clavadas, jaques y legalidad, y las piezas en mano no atacan; esto introduce sesgo estructural en seguridad del rey y movilidad.
- Se descartan posiciones con `value_q` exactamente ±1 y se recortan objetivos fuera de ±3000 unidades internas, lo que limita la fidelidad en posiciones de mate o ventajas extremas.
- El objetivo depende de una conversion concreta (`eval_coef` 1512.173 y factor 0.9); usarlo con otra convencion de unidades produce evaluaciones inconsistentes.
- Riesgo de sobreajuste a la distribucion del corpus de origen y a la busqueda de NAGISA_V4 a profundidad 9 con MultiPV 5.
- No hay datos publicados de benchmarks ni de latencia; la calidad debe validarse contra el motor de referencia en el propio entorno.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del dataset de origen por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qleap/Eval_by_NAGISA_V4
- Dataset de entrenamiento: https://huggingface.co/datasets/qleap/Rescored_dataset_by_NAGISA_V4
- Revision del dataset: `8075dbd8537e25980e695afed84350768e171c39`
- Referencia de implementacion: `hce_eval.py` en el repositorio del modelo
