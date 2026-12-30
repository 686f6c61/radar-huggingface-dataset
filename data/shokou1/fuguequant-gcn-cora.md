# Shokou1/FugueQuant-GCN-Cora

## Resumen

FugueQuant-GCN-Cora es una version cuantizada en formato FugueQuant del checkpoint GCN (red convolucional de grafos) `xaitalk/gcn-cora`, publicado por el usuario Shokou1. En lugar de un modelo de lenguaje, se trata de un modelo de graph machine learning: una GCN que opera sobre nodos con 1.433 caracteristicas de entrada por nodo, orientada a clasificacion de nodos en grafos como el dataset Cora.

El repositorio contiene un unico archivo de pesos de 51.115 bytes empaquetado en el formato portable FugueQuant, que se ejecuta en CPU con Python 3.10+ y NumPy, sin necesidad de codigo remoto ni GPU. El ejemplo incluido utiliza un grafo sintetico de tres nodos con self-loops; no se distribuyen datos de Cora ni splits de entrenamiento o test.

Su relevancia practica es acotada: sirve como demostracion de la cadena de conversion lossy de FugueQuant sobre un checkpoint JAX/NPZ (369.266 bytes -> 51.115 bytes) y como ejemplo minimo reproducible de inferencia GCN sin dependencias de GPU. No es un modelo listo para produccion sin evaluacion previa sobre datos representativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GCN (red convolucional de grafos) |
| Parametros totales | no disponible (pesos en archivo de 51.115 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion lossy propietaria del formato FugueQuant; sin calibracion ni ejemplos de calibracion |
| Idiomas soportados | no disponible (modelo de grafos, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | FugueQuant (`.fq`), archivo unico `model.fq`; pesos originales en NPZ (`gcn_cora_jax.npz`) |

## Arquitectura y entrenamiento

El modelo base `xaitalk/gcn-cora` es una red convolucional de grafos con 1.433 caracteristicas de entrada por nodo, típica del dataset Cora. El checkpoint upstream está almacenado en formato JAX/NPZ (`gcn_cora_jax.npz`, 369.266 bytes), con digest SHA-256 `d2fe17181659b033c06512fa5f24e56ffbfb1467b30696bfd6112575679c193f`.

La conversion a FugueQuant aplica un codificador basado en roles y genera `model.fq` (51.115 bytes, SHA-256 `3de5464f9ffb5589291cccaf160eaf8bb9ed5827c8a9eddcedeae6a9f7a45c6c`). Segun la model card, la conversion es lossy: modifica la representacion de los pesos sin reentrenamiento ni uso de ejemplos de calibracion. El archivo resultante contiene unicamente tensores. No hay informacion disponible sobre datos de entrenamiento originales, numero de tokens, composicion del dataset, RLHF/DPO ni proceso de optimizacion.

## Capacidades

- Inferencia GCN sobre grafos: propaga caracteristicas de nodo (1.433 dimensiones por nodo) a traves de la convolucion de grafo.
- Clasificacion de nodos: genera IDs de clase como salida; los IDs del ejemplo son ilustrativos.
- Ejecucion en CPU con Python 3.10+ y NumPy, sin GPU y sin codigo remoto del modelo.
- Evaluacion con grafo sintetico de ejemplo (tres nodos con self-loops).
- Verificacion de integridad mediante SHA-256 del archivo descargado y del archivo reconstruido.
- Reconstruccion desde el checkpoint original con `python -m fuguequant.play gcn rebuilt.fq --rebuild original.npz --download`.
- No dispone de generacion de texto, razonamiento en lenguaje natural, codigo, matematicas, vision, tool calling, capacidades de agente ni multilingües.

## Casos de uso

- Clasificacion de nodos en grafos de citas: usar como base para inferir la categoria de un articulo a partir de sus caracteristicas de nodo y la estructura del grafo; adecuado por su tamano minimo y ejecucion en CPU.
- Prototipado de pipelines de graph ML: validar el flujo completo de carga, inferencia y verificacion de digest antes de escalar a un modelo mayor.
- Evaluacion del formato FugueQuant: comparar la salida del archivo `model.fq` frente al checkpoint original para medir la perdida introducida por la cuantizacion.
- Demos educativas de GCN: ilustrar convolucion de grafo con un grafo sintetico de tres nodos y self-loops en entornos sin GPU.
- Reconstruccion reproducible de checkpoints: partir del NPZ upstream y regenerar el archivo cuantizado verificando el SHA-256 de referencia.
- Integracion en entornos con restricciones de recursos: inferencia sobre CPU con NumPy y un unico archivo de 51 KB, sin dependencias de servidores de modelos ni frameworks pesados.
- Pruebas de regresion de convertidores: usar como caso de prueba con digests conocidos para validar versiones de FugueQuant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se incluye ningun dataset de Cora ni split de entrenamiento o test, y recomienda evaluar sobre datos representativos antes del despliegue.

## Requisitos de hardware

- VRAM estimada: 0 GB; la ejecucion es en CPU con NumPy.
- GPU recomendadas: no aplica; el flujo documentado no utiliza GPU.
- Cabe en hardware de consumo: si, incluso en entornos sin GPU; el requisito es Python 3.10+ y NumPy.
- Opciones de despliegue: paquete `fuguequant` instalado desde Git (`fuguequant @ git+https://github.com/ShokouP/FugueQuant.git@v0.2`) y ejecucion con `python -m fuguequant.play gcn gcn.fq --download`; reconstruccion con `safetensors` y `ml_dtypes`.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shokou1/FugueQuant-GCN-Cora | GCN cuantizada (FugueQuant) | archivo de 51.115 bytes; parametros no disponibles | no disponible | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| xaitalk/gcn-cora (upstream) | GCN en NPZ/JAX | archivo de 369.266 bytes; parametros no disponibles | no disponible | Apache-2.0 (segun model card) | Hugging Face, revision fijada `dc1f446` |
| Alternativas GCN para Cora | GCN | no disponible | no disponible | varias | no disponible |

No se dispone de datos de rendimiento de ninguna de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a formato, tamano de archivo y licencia.

## Limitaciones y advertencias

- La cuantizacion es lossy y no emplea calibracion ni ejemplos de entrenamiento; puede degradar la precision respecto al checkpoint original.
- No se incluyen datos de Cora ni splits de entrenamiento/test; los IDs de clase del ejemplo son ilustrativos y no deben interpretarse como resultados.
- El archivo contiene solo tensores: es necesario usar las funciones NumPy especificas del modelo (`fuguequant/play.py`) para construir las entradas.
- No hay informacion sobre sesgos, idiomas ni dominio de aplicacion; el modelo no es de lenguaje.
- Riesgo de alucinacion no aplica en sentido estricto, pero la prediccion sobre datos no representativos puede ser incorrecta.
- Antes del despliegue se debe evaluar sobre datos representativos, segun recomienda la model card.
- Licencia Apache-2.0: se deben respetar los ficheros LICENSE y NOTICE del repositorio para atribucion y cambios.
- Repositorio con 0 descargas y 0 likes y creado el 2026-12-30: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/FugueQuant-GCN-Cora
- Checkpoint original: https://huggingface.co/xaitalk/gcn-cora/tree/dc1f44657e4a80ef5adc76c322c6b2ff42f10c3d
- Archivo upstream directo: https://huggingface.co/xaitalk/gcn-cora/resolve/dc1f44657e4a80ef5adc76c322c6b2ff42f10c3d/gcn_cora_jax.npz
- Codigo y ejemplos: https://github.com/ShokouP/FugueQuant
- Tutorial paso a paso: https://github.com/ShokouP/FugueQuant/blob/v0.2/docs/TUTORIAL.md
- Tutorial en chino: https://github.com/ShokouP/FugueQuant/blob/v0.2/docs/TUTORIAL.zh-CN.md
- Funciones de inferencia NumPy: https://github.com/ShokouP/FugueQuant/blob/v0.2/fuguequant/play.py
