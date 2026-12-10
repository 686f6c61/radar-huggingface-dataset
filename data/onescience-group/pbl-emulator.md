# OneScience-Group/PBL-Emulator

## Resumen

PBL-Emulator es un emulador neuronal de la parametrizacion de la capa limite planetaria (PBL, por sus siglas en ingles) de un modelo numerico de prediccion meteorologica. Lo desarrolla OneScience-Group como reproduccion de ingenieria de un metodo publicado por equipos de la Division de Ciencias Ambientales y la Division de Matematica y Ciencias de la Computacion de Argonne National Laboratory. El modelo diagnostica, en modo offline, perfiles verticales de viento, temperatura y vapor de agua en un mismo instante temporal a partir de estados de superficie y variables de forzamiento.

El problema que resuelve es el coste computacional de la parametrizacion fisica de la PBL dentro de modelos como WRF: en lugar de ejecutar el esquema YSU completo, una red neuronal entrenada con sus salidas aproxima el diagnostico de perfiles verticales con menor coste. El articulo de referencia (gmd-12-4261-2019) entrena con datos de 1984-2005 generados por WRF v3.3.1 con forzamiento NCEP-R2 y el esquema YSU.

Es relevante como ejemplo de emulacion de parametrizaciones fisicas con redes neuronales conscientes de dominio en ciencias de la Tierra, y como plantilla reproducible de flujo de trabajo (generacion de datos, entrenamiento distribuido, inferencia, evaluacion y visualizacion). Conviene subrayar que el repositorio no incluye pesos preentrenados oficiales del articulo: el checkpoint que se genera es de validacion de ingenieria sobre datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal consciente de dominio (domain-aware neural network); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 16 variables, salida de 17 niveles x 5 variables) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y etiquetas) |
| Licencia | apache-2.0 (repositorio); articulo CC BY 4.0; codigo oficial del articulo BSD-3-Clause |
| Formato de pesos | checkpoint PyTorch (`.pt`) generado localmente; no se distribuyen pesos oficiales |

## Arquitectura y entrenamiento

La model card describe el modelo como una red neuronal consciente de dominio que mapea 16 entradas de estado de superficie y forzamiento a cinco salidas en 17 posiciones verticales para el mismo instante temporal, es decir, de `[N,16]` a `[N,17,5]`. El metodo subyacente, publicado en Geoscientific Model Development, emplea condicionamiento por niveles: la variante HPC condiciona con el nivel inferior adyacente y la variante HAC con todos los niveles inferiores. No se detalla en la informacion disponible el numero de capas, funciones de activacion ni dimensiones ocultas.

El entrenamiento de referencia usa datos de 1984-2005 generados por WRF v3.3.1 con forzamiento NCEP-R2 y el esquema de PBL YSU. El protocolo del articulo contempla 1.000 epocas; la configuracion por defecto del repositorio reduce la duracion a seis epocas sin alterar las dimensiones de entrada o salida. Los datos sinteticos incluidos (`scripts/fake_data.py`) incorporan ciclos diurnos y estacionales, estructura vertical y relaciones fisicas entre calor, humedad y viento, y sirven unicamente para validacion de ingenieria. Se soporta entrenamiento distribuido con `torchrun` y entornos GPU y DCU (DTK 25.04.2 o superior).

## Capacidades

- Diagnostico offline de perfiles verticales de viento, temperatura y vapor de agua en el mismo instante temporal.
- Emulacion de la parametrizacion de la PBL del esquema YSU de WRF.
- Condicionamiento por niveles inferiores (variantes HPC y HAC) para estudios de dependencia vertical.
- Generacion de datos estructurados sinteticos para validacion del flujo completo.
- Entrenamiento en un solo dispositivo o multi-GPU mediante `torchrun`.
- Evaluacion con metricas por variable (errores y correlaciones) y visualizacion de perfiles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Diagnostico offline de perfiles de PBL: dado un conjunto de estados de superficie y forzamientos existentes, el modelo produce perfiles verticales de viento, temperatura y humedad en el mismo instante, util para analisis retrospectivos sin reejecutar el esquema fisico.
- Estudios de dependencia vertical: permite comparar el condicionamiento con el nivel inferior adyacente (HPC) frente al condicionamiento con todos los niveles inferiores (HAC), aislando el efecto de la estructura de entrada en la calidad del diagnostico.
- Aceleracion de pipelines de investigacion meteorologica: sustituye la llamada al esquema YSU por una inferencia neuronal en experimentos donde el coste de la parametrizacion fisica domina, manteniendo el mismo formato de entrada y salida.
- Validacion de ingenieria de extremo a extremo: con los datos sinteticos incluidos se valida el ciclo completo de generacion de datos, entrenamiento, inferencia, evaluacion y visualizacion antes de escalar a datos reales de WRF.
- Formacion y reproduccion cientifica: el repositorio sirve como plantilla reproducible para equipos que quieran reimplementar emuladores de parametrizaciones fisicas con entrenamiento distribuido.
- Despliegue en infraestructura HPC/DCU: el soporte de `torchrun` y de entornos DCU con DTK permite ejecutar entrenamiento e inferencia en clusters nacionales o aceleradores domesticos.
- Integracion en entornos ModelScope/OneCode: validacion de datos estructurados, metricas de perfil y visualizacion dentro de plataformas de programacion AI4S.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente que los resultados sobre datos sinteticos son solo para validacion de ingenieria y no representan el rendimiento del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del modelo no se especifica. Por la dimension de entrada y salida (`[N,16]` a `[N,17,5]`) se trata previsiblemente de una red pequena, pero no hay datos confirmados.
- GPU recomendadas: no disponible. La model card recomienda GPU o DCU; para CPU se indica que sirve para validar el flujo con la configuracion de muestra pequena.
- Cabe en GPU de consumo: probablemente si, dado el reducido tamano de entrada/salida, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: PyTorch nativo, `torchrun` para multi-GPU, paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.11, DTK 25.04.2 o superior para DCU, y dependencias `numpy`, `pyyaml`, `matplotlib`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros emuladores de PBL ni resultados comparativos con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; su unica funcion es el diagnostico de perfiles de PBL.
- Solo diagnostica el mismo instante temporal; no pronostica estados futuros.
- No se distribuyen pesos preentrenados oficiales del articulo; el checkpoint `result/checkpoints/pbl_emulator.pt` es de validacion de ingenieria y no debe presentarse como peso oficial.
- Los datos sinteticos incluidos no representan la distribucion, escala ni rendimiento del dataset real de WRF; los resultados sobre ellos no son extrapolables.
- Para experimentos formales se requieren los datos WRF/NCEP-R2/YSU de 1984-2005 y las 1.000 epocas del protocolo; la configuracion por defecto de seis epocas es insuficiente para resultados cientificos.
- La licencia del repositorio es Apache-2.0, pero el uso del codigo oficial, pesos y datos queda sujeto a sus respectivas licencias (CC BY 4.0 para el texto del articulo, BSD-3-Clause para el codigo oficial); conviene revisar los terminos antes de uso comercial.
- Sesgos y riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos, pero el emulador puede desviarse de la fisica del esquema YSU fuera del dominio de entrenamiento (periodo, region y forzamiento NCEP-R2).
- Idioma: documentacion y etiquetas solo en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/PBL-Emulator
- Articulo: https://doi.org/10.5194/gmd-12-4261-2019
- OneCode (entorno online): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
