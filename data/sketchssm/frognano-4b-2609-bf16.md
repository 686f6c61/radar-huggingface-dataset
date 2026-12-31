# SketchSSM/FrogNano-4B-2609-BF16

## Resumen

SketchSSM/FrogNano-4B-2609-BF16 es un fichero de calibracion portable del proyecto SketchSSM (SNU-ARC) para el modelo base microsoft/FrogNano-4B-2609, un modelo de espacio de estados con arquitectura Gated DeltaNet. No contiene pesos del modelo: incluye la base de sketches compartida por grupos, las puntuaciones de asignacion Full-Gram de las que se derivan las tablas de rango por cabeza y los indices de las capas recurrentes calibradas.

Su relevancia es practica: permite aplicar compresion SketchSSM a las capas recurrentes del modelo base en el momento de la carga, sin recalibrar. La calibracion se recolecto con pesos en BF16 en la revision 1844d06083df631f634e417938b3b8feda5f9f48 del modelo base, por lo que esta ligada a esos pesos concretos y a esa precision.

El repositorio ocupa 0,0 GB en Hugging Face (el fichero calibration.pt pesa 15.824.325 bytes), tiene 0 descargas y 0 likes, y se publica bajo licencia Apache 2.0, con la salvedad de que, al derivarse de los pesos del modelo base, debe usarse tambien bajo la licencia de este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet (state-space-model recurrente) en el modelo base; el repositorio es un fichero de calibracion SketchSSM |
| Parametros totales | no disponible (el repositorio no contiene pesos; el modelo base se denomina FrogNano 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica al fichero de calibracion; calibrado con pesos BF16 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (y la del modelo base, por derivarse de sus pesos) |
| Formato de pesos | calibration.pt (torch.load con weights_only=True); no contiene pesos del modelo |

Datos adicionales del fichero de calibracion:

| Campo | Valor |
|---|---|
| Modelo base | FrogNano 4B 2609 (Gated DeltaNet) |
| Capas recurrentes | 24 (capas 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22, 24, 25, 26, 28, 29, 30) |
| Cabezas de estado por capa | 32 |
| Dimension de clave K / valor V | 128 / 128 |
| Grupos de base por capa | 16 |
| Ventana W | 16 |
| Factor de borrado | si |
| Limite de rango de asignacion | 60 |
| Base omega | float32, forma (24, 16, 78, 128) |
| Tamano del fichero | 15.824.325 bytes |
| Revision de pesos calibrados | 1844d06083df631f634e417938b3b8feda5f9f48 |

Rangos medios verificados (las tablas derivadas coinciden con las del bundle y los frames exportados con los del bundle):

| Rango medio | Cabezas densas | Cabezas sketch |
|---|---|---|
| 2 | 0 | 768 |
| 4 | 1 | 767 |
| 8 | 4 | 764 |
| 16 | 18 | 750 |

## Arquitectura y entrenamiento

El modelo base, microsoft/FrogNano-4B-2609, emplea Gated DeltaNet, una arquitectura de espacio de estados recurrente con memoria asociativa de tipo delta. Sobre ella actua SketchSSM, un metodo de compresion que sustituye las matrices de estado recurrentes por una base de sketches compartida por grupos (16 grupos por capa) y una asignacion de rangos por cabeza derivada de puntuaciones Full-Gram, con un limite de rango de 60 y una ventana W de 16. El fichero de calibracion almacena la base omega en float32 con forma (24, 16, 78, 128), las puntuaciones de asignacion y el indice de las 24 capas recurrentes calibradas.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones de entrenamiento. La calibracion se genero con el pipeline publico del repositorio SketchSSM (release 0.1.15) y el fichero collect.yaml del repositorio, mediante los comandos calibrate, package y manifest; el paso package reasigna cada rango medio configurado y falla si alguna tabla no coincide con la del bundle. El manifest.json incluye el SHA-256 de calibration.pt y los resultados verificados.

## Capacidades

- El repositorio no es un modelo ejecutable por si mismo: es un fichero de calibracion que habilita la compresion SketchSSM en el modelo base FrogNano-4B-2609.
- Carga en vLLM con soporte SketchSSM (flag --sketchssm), asignando los rangos al cargar el modelo segun el rango medio solicitado.
- Exportacion de frames para un rango medio arbitrario mediante el paquete sketchssm (comando python -m sketchssm.calibration export).
- Verificacion de integridad y reproducibilidad mediante manifest.json (SHA-256 y tablas verificadas para rangos medios 2, 4, 8 y 16).
- Capacidades del modelo base (generacion de texto, razonamiento, codigo, tool calling, multilingue, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue comprimido del modelo base en vLLM: servir microsoft/FrogNano-4B-2609 con --sketchssm SketchSSM/FrogNano-4B-2609-BF16 y --sketchssm-mean-rank 8, de modo que las 24 capas recurrentes operen con 764 cabezas sketch y 4 densas, reduciendo el coste de memoria del estado recurrente sin recalibrar.
- Ajuste de la relacion compresion-calidad: seleccionar el rango medio (2, 4, 8 o 16) segun el presupuesto de memoria o latencia; con rango medio 2 todas las 768 cabezas pasan a sketch, con rango medio 16 solo 18 cabezas permanecen densas.
- Integracion en pipelines de evaluacion reproducibles: descargar calibration.pt y exportar frames con sketchssm.calibration export para alimentar entornos de inferencia personalizados fuera de vLLM.
- Auditoria de despliegues: comprobar el SHA-256 de calibration.pt frente a manifest.json antes de servir el modelo en produccion, garantizando que los frames corresponden a los pesos calibrados.
- Investigacion en compresion de modelos de espacio de estados: usar la calibracion como referencia para comparar estrategias de asignacion de rangos por cabeza en Gated DeltaNet.
- Recalibracion para otras precisiones: servir como plantilla de configuracion (collect.yaml) y de flujo de trabajo (calibrate, package, manifest) para generar calibraciones con pesos en otra precision o con otro checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es la coincidencia de las tablas derivadas y los frames exportados con los del bundle para los rangos medios 2, 4, 8 y 16 (0, 1, 4 y 18 cabezas densas respectivamente, sobre 768 cabezas sketch).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base FrogNano-4B-2609 y del rango medio SketchSSM elegido.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte SketchSSM (--sketchssm, --sketchssm-mean-rank, --mamba-ssm-cache-dtype float32); paquete sketchssm para exportar frames; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no puede usarse por si solo para inferencia; requiere microsoft/FrogNano-4B-2609.
- La calibracion depende de los pesos y la precision: se recolecto con BF16 en la revision 1844d06083df631f634e417938b3b8feda5f9f48; para otra precision o checkpoint debe recalibrarse.
- Solo se verifican explicitamente los rangos medios 2, 4, 8 y 16; otros rangos medios se asignan con la misma regla, pero no figuran como verificados en la informacion disponible.
- Licencia: Apache 2.0 para el fichero, pero al derivarse de los pesos del modelo base debe cumplirse tambien la licencia de este.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (31 de diciembre de 2026), sin senales de adopcion ni mantenimiento posterior.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base.
- El despliegue con vLLM exige soporte SketchSSM y el uso de --mamba-ssm-cache-dtype float32; no se documentan otras rutas de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SketchSSM/FrogNano-4B-2609-BF16
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion (fichero de calibracion portable): https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
