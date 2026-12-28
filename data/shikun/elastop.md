# Shikun/ElastOp

## Resumen

ElastOp es un modelo fundacional para mecánica de sólidos desarrollado por Shikun (repositorio `redcican/ElastOp`) que predice operadores gruesos (coarse operators) para la propagación de ondas y el equilibrio en sólidos elásticos heterogéneos. En lugar de resolver directamente la dinámica de alta resolución, una red convolucional lee el mapa de rigidez logarítmica a escala fina y devuelve un tensor de rigidez simétrico definido positivo sobre una malla más gruesa que la malla de desplazamientos de un solver pseudo-espectral clásico.

La relevancia del enfoque reside en que la red no ve cargas ni campos de onda: un único conjunto de pesos sirve para cualquier carga, estado inicial, horizonte temporal y tamaño de dominio, tanto en dinámica como en equilibrio estático. El modelo se publica en variantes 2D (mallas de solución 64² y 32², con rejillas de rigidez de 128², 96², 80² y 64²) y 3D (mallas de solución 32³, rejillas de 48³ y 40³). La variante por defecto del artículo, `2d-n64-p2`, alcanza un error relativo de test del 0,96 % frente al 4,80 % de la mejor regla clásica de coeficientes.

El repo de pesos ocupa 0,1 GB en `safetensors` y la licencia es MIT. El proyecto incluye código de reproducción, datos de entrenamiento y scripts de evaluación en GitHub y Hugging Face Datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) que predice un operador de rigidez SPD sobre una malla gruesa, acoplada a un solver pseudo-espectral clásico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 512² (2D) o 128³ (3D) nodos del mapa de rigidez logarítmica |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por variante) |

## Arquitectura y entrenamiento

ElastOp combina una red convolucional con un solver pseudo-espectral inalterado. La CNN recibe como entrada un mapa de rigidez logarítmica (log del módulo de Young) de 512² nodos en 2D o 128³ en 3D y produce una rigidez simétrica definida positiva sobre una malla más fina que la malla de desplazamientos del solver (por ejemplo, 128² de rigidez para 64² de solución en `2d-n64-p2`, con factor de refinamiento p=2). El solver clásico utiliza ese operador tal cual; la red nunca observa la carga ni el campo de onda, lo que permite reutilizar los pesos para cualquier condición de contorno, estado inicial, horizonte temporal o tamaño de dominio.

El entrenamiento se realizó con trayectorias de ondas elásticas generadas desde el reposo por fuerzas de volumen en medios periódicos aleatorios (bifásicos, multinivel y suaves), calculadas con un solver pseudo-espectral sobre 512² nodos en 2D (3218 trayectorias de entrenamiento) y 128³ en 3D (360 trayectorias). El corpus y los conjuntos de test están alojados en `huggingface.co/datasets/Shikun/ElastOp-data`. No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de ajuste fino.

## Capacidades

- Predicción de operadores de rigidez gruesos para sólidos elásticos heterogéneos periódicos, válidos para cualquier carga, estado inicial, horizonte temporal y tamaño de dominio.
- Resolución tanto de dinámica de ondas elásticas (elastodinámica) como de equilibrio estático con los mismos pesos.
- Aprendizaje de coarse-graining con red convolucional que generaliza a medios no vistos en entrenamiento (contraste de rigidez hasta 50 en 2D y hasta 20 en 3D).
- Salida con garantía estructural: rigidez simétrica definida positiva, directamente integrable en el solver pseudo-espectral sin modificaciones.
- Variantes con distintos factores de refinamiento (p = 2, 1,5, 1,25) que permiten intercambiar precisión por coste computacional por paso temporal.
- Soporte 2D y 3D con variantes específicas por dimensionalidad.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües; es un modelo puramente numérico para simulación científica.

## Casos de uso

- Simulación sísmica en medios heterogéneos: la variante `3d-n32-p1.5` (error de test del 1,08 % en contraste hasta 20) permite propagar ondas sísmicas sobre una malla gruesa de 32³ con rigidez en 48³, reduciendo el coste frente a resolver directamente el medio a resolución fina.
- Caracterización de materiales compuestos: a partir de un mapa de rigidez estimado por imagen (micro-CT o microscopía), ElastOp predice el operador grueso y permite simular respuesta dinámica y equilibrio sin mallar explícitamente cada interfaz.
- Estudios de homogeneización y metamateriales: las variantes periódicas sirven para explorar rápidamente la respuesta efectiva de celdas unitarias bifásicas o multinivel antes de recurrir a homogeneización clásica, aceptando la menor precisión en rigidez efectiva documentada por el autor.
- Ingeniería inversa de medios: al ser los pesos independientes de la carga, se puede iterar sobre mapas de rigidez propuestos en un bucle de optimización sin reentrenar ni recalcular trayectorias, útil en problemas de diseño de materiales.
- Aceleración de solvers de producción: integración directa en pipelines de simulación pseudo-espectral existentes, sustituyendo la regla clásica de coeficientes (4,80 % de error en test 2D) por el operador aprendido (0,96 %) sin cambiar el solver.
- Validación y ablación de métodos: el conjunto de variantes (`2d-n64-p2`, `2d-n64-p1.5`, `2d-n64-p1.25`, `2d-n64-p1`, `2d-n32-p2`, `3d-n32-p1.5`, `3d-n32-p1.25`) y los scripts de reproducción permiten comparar curvas de precisión-coste frente a reglas clásicas y modelos de campo aprendidos.
- Investigación en scientific machine learning: como referencia reproducible (código, datos y pesos abiertos con licencia MIT) para estudiar coarse-graining aprendido en PDEs elípticas y de ondas con garantías estructurales.

## Benchmarks y rendimiento

Resultados de error relativo de test (velocidad y deformación en la malla de solución, promediado sobre la trayectoria, en medios no usados en entrenamiento). En 2D: 184 trayectorias con contraste hasta 50. En 3D: 64 trayectorias con contraste hasta 20.

| Variante | Incógnitas / rejilla de rigidez | Entrada | Error de test |
|---|---|---|---|
| `2d-n64-p2` (por defecto 2D) | 64² / 128² | 512² | 0,96 % |
| `2d-n64-p2-seed1` | 64² / 128² | 512² | 0,95 % |
| `2d-n64-p2-seed2` | 64² / 128² | 512² | 0,95 % |
| `2d-n64-p1.5` | 64² / 96² | 512² | 1,08 % |
| `2d-n64-p1.25` | 64² / 80² | 512² | 1,31 % |
| `2d-n64-p1` | 64² / 64² | 512² | 2,66 % |
| `2d-n32-p2` | 32² / 64² | 512² | 3,34 % |
| `3d-n32-p1.5` (por defecto 3D) | 32³ / 48³ | 128³ | 1,08 % |
| `3d-n32-p1.25` | 32³ / 40³ | 128³ | 1,15 % |
| Mejor regla clásica de coeficientes (2D) | — | — | 4,80 % |
| Mejor de cuatro modelos de campo aprendidos (2D) | — | — | 2,67 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio de pesos completo ocupa 0,1 GB en safetensors, por lo que la carga de una variante individual es pequeña.
- GPU recomendadas: el script de ejemplo acepta `--device cuda:0`; el autor no especifica modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Encaje en GPU de consumo: no disponible de forma explícita; por el tamaño del repositorio, presumiblemente es viable en GPU de consumo, pero no se documenta.
- Opciones de despliegue: carga mediante PyTorch (`weights.load("2d-n64-p2")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. La inferencia se integra con el solver pseudo-espectral del repositorio GitHub.
- Latencia y throughput: no disponibles; el autor señala que cerca de un 1 % de error un solver clásico sobre malla más fina resulta más barato que ElastOp, lo que acota el régimen donde el modelo aporta ventaja computacional.

## Comparativa con modelos similares

| Modelo | Tipo | Error en test 2D | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ElastOp (`2d-n64-p2`) | CNN + solver pseudo-espectral | 0,96 % | mapa 512² | MIT | Pesos en HF y código en GitHub |
| Mejor regla clásica de coeficientes | Regla analítica | 4,80 % | — | — | Integrada en solvers clásicos |
| Mejor de cuatro modelos de campo aprendidos | Modelo de campo | 2,67 % | — | no disponible | Citados en el artículo, sin datos de licencia ni disponibilidad |

No se dispone de comparativas con otros modelos fundacionales de mecánica de sólidos en la información proporcionada.

## Limitaciones y advertencias

- Dominios estrictamente periódicos: no se garantiza su validez fuera de esa condición.
- Medios lineales, isótropos, con coeficiente de Poisson 0,3 y densidad unitaria; no cubre materiales anisótropos, no lineales o con densidad variable.
- Las interfaces deben estar resueltas por la malla fina; si la malla no resuelve el salto de rigidez, la predicción no es fiable.
- Solo cargas lentas respecto a los modos sub-malla; cargas rápidas o impulsivas pueden quedar fuera del régimen de validez.
- El error crece con el contraste de rigidez: 0,14 % con contraste < 3, 2,3 % entre 25 y 50, 7,2 % entre 50 y 100 (fuera del rango de entrenamiento).
- Por debajo de un error de aproximadamente 1 %, un solver clásico en malla más fina resulta más barato computacionalmente que ElastOp; el modelo no siempre compensa su coste.
- La rigidez efectiva homogeneizada de una celda se predice con menor precisión que la homogeneización no periódica, por lo que no es adecuado si el objetivo principal es obtener propiedades efectivas exactas.
- Licencia MIT: permite uso comercial, pero conviene verificar el cumplimiento de atribución y revisar el repositorio para términos adicionales del código y de los datos (`ElastOp-data`).
- Riesgo de alucinación en el sentido numérico: no se documentan análisis de incertidumbre ni cotas de error fuera del rango de contraste probado; en producción conviene monitorizar el error frente a referencias.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shikun/ElastOp
- Dataset de entrenamiento: https://huggingface.co/datasets/Shikun/ElastOp-data
- Repositorio de código y documentación: https://github.com/redcican/ElastOp
