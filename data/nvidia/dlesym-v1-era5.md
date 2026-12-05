# nvidia/dlesym-v1-era5

## Resumen

DLESyM-V1-ERA5 es un modelo de predicción por conjuntos (ensemble) para modelado global del sistema Tierra, desarrollado por NVIDIA dentro de su linea Earth-2. No es un modelo de lenguaje: es un modelo cientifico de prediccion meteorologica y climatica que combina un componente atmosferico y otro oceanico, operando sobre una malla HEALPix de nside=64 (resolucion aproximada de 1 grado). El paquete incluye varios checkpoints entrenados independientemente para cada componente, pensados para mejorar la variabilidad del ensemble.

El modelo resuelve el problema de la prediccion subestacional a estacional (S2S) y la simulacion climatica mediante aprendizaje profundo, ofreciendo una alternativa computacionalmente mucho mas barata que los modelos fisicos tradicionales. Los checkpoints incluidos por defecto son los empleados en la competicion ECMWF AI Weather Quest S2S y se entrenaron con perdida CRPS, incorporando ruido aleatorio muestreado en cada pasada para generar variabilidad de ensemble.

Es relevante ahora porque representa la consolidacion de los modelos de IA para ciencias del clima en un ecosistema de codigo abierto (PhysicsNeMo para entrenamiento, Earth2Studio para inferencia) y porque esta publicado bajo la licencia NVIDIA Community Model License, que permite uso comercial y no comercial. El repositorio ocupa aproximadamente 0,2 GB y esta etiquetado con dos papers de referencia sobre la malla HEALPix y el modelo DLESyM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes UNet adaptadas a malla HEALPix (una atmosferica, una oceanica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de pronostico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | NVIDIA Community Model License (uso comercial y no comercial) |
| Formato de pesos | checkpoints PyTorch (paquete de modelo con `config.yaml`) |
| Resolucion de malla | HEALPix nside=64 (aprox. 1 grado), entrada/salida remuestreada desde 0,25 grados (721 x 1440) |
| Variables de entrada/salida | 9 variables: `z500`, `tau300-700`, `z1000`, `t2m`, `tcwv`, `t850`, `z250`, `ws10m`, `sst` |
| Formato de tensor | 6D (batch, lead time, variable, face, height, width) |
| Motor de ejecucion | PyTorch |
| Hardware compatible | NVIDIA Ampere, Hopper, Turing |
| Sistema operativo | Linux |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

DLESyM emplea dos arquitecturas UNet adaptadas a la malla HEALPix, una para la componente atmosferica y otra para la oceanica. La modificacion clave respecto a una UNet convencional son las operaciones de padding, rediseñadas para operar sobre la topologia de la malla HEALPix en formato "XY" con origen norte y orden horario (implementado como `HEALPIX_PAD_XY` en el paquete `earth2grid`). La entrada y la salida son tensores de seis dimensiones y el modelo procesa simultaneamente variables de superficie y de niveles de presion, incluyendo la temperatura superficial del mar.

El entrenamiento se realizo sobre ERA5 para el periodo 1980-2015, con particiones del 90 % para entrenamiento, 5 % para test y 5 % para validacion, sobre un total de 110.960 puntos de datos. Los datos originales de ERA5 (rejilla de 30 km, 137 niveles) se remuestrean a la malla HEALPix de nside=64. Los checkpoints por defecto se entrenaron con perdida CRPS e incorporan ruido aleatorio muestreado en cada pasada (sembrado mediante el metodo `set_rng`) para producir variabilidad de ensemble. El conjunto de test corresponde a ERA5 de 2016-2017.

## Capacidades

- Prediccion meteorologica global por conjuntos a partir de un estado inicial de 9 variables.
- Modelado acoplado atmosfera-oceano, incluyendo temperatura superficial del mar como variable de estado.
- Generacion de variabilidad de ensemble mediante ruido aleatorio muestreado en cada pasada (perdida CRPS).
- Prediccion subestacional a estacional (S2S), el caso de uso principal segun la model card.
- Simulacion climatica eficiente del clima observado.
- Multiples checkpoints por componente para diversificar el ensemble.
- Entrada y salida en rejilla lat/lon de 0,25 grados (721 x 1440) remuestreada internamente a HEALPix.
- No soporta tool calling, function calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Prediccion S2S operativa: el modelo genera pronosticos por conjuntos a partir de un estado inicial ERA5, adecuado para horizontes subestacionales donde los modelos fisicos requieren grandes recursos de computo.
- Investigacion climatica: simulacion eficiente del clima observado para estudiar variabilidad y tendencias con un coste computacional muy inferior al de los modelos fisicos acoplados.
- Competiciones y benchmarks meteorologicos: los checkpoints incluidos son los usados en la ECMWF AI Weather Quest S2S, por lo que sirven como linea base reproducible en evaluaciones.
- Generacion de ensembles de bajo coste: el ruido muestreado por pasada y los multiples checkpoints permiten construir ensembles con diversidad controlada mediante `set_rng`.
- Prototipado en Earth2Studio: integracion directa en pipelines de inferencia con el ejemplo oficial `14_dlesym_example.py` para experimentar con estados iniciales y horizontes.
- Docencia y formacion: el paquete ligero (0,2 GB) y el codigo de entrenamiento en PhysicsNeMo permiten reproducir el flujo completo en entornos academicos.
- Evaluacion de riesgos climaticos regionales: la salida en rejilla de 0,25 grados permite alimentar analisis de variables como `t2m` o `ws10m` a escala regional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: arquitecturas NVIDIA Ampere (A100, A10), Hopper (H100) y Turing, segun la model card.
- Compatibilidad con GPU de consumo: no se especifica; la model card solo lista microarquitecturas, no modelos concretos como RTX 4090.
- Opciones de despliegue: PyTorch como motor de ejecucion, con Earth2Studio para inferencia y PhysicsNeMo para recetas de entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Sistema operativo soportado: Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLESyM-V1-ERA5 | no disponible | HEALPix nside=64 (aprox. 1 grado) | UNet doble atmosfera/oceano, ensemble CRPS | NVIDIA Community Model License | Hugging Face, NGC |
| Modelos fisicos S2S (p. ej. ECMWF) | no aplica | variable | Modelos numericos acoplados | no disponible | Operativos, no abiertos |
| Otros modelos de IA meteorologica (p. ej. GraphCast, Pangu-Weather) | no disponible | rejilla lat/lon | Grafos o transformers, deterministas o ensemble | varian | publicaciones y repositorios |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; no se han publicado metricas comparativas en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo con ERA5 1980-2015, puede heredar los sesgos y limitaciones del reanalisis.
- Riesgo de deriva y de alucinacion fisica: como todo modelo de IA climatico, puede generar estados fisicamente inconsistentes en horizontes largos; la model card no documenta evaluaciones de estabilidad a largo plazo.
- Limitacion de variables: solo 9 variables de estado; no cubre el conjunto completo de variables de ERA5.
- Limitacion de resolucion: la malla HEALPix nside=64 (aprox. 1 grado) es mas gruesa que la rejilla original de 0,25 grados; los detalles de escala fina se pierden en el remuestreo.
- Restricciones de licencia: uso gobernado por la NVIDIA Community Model License; conviene revisar sus terminos antes de un despliegue comercial, aunque la model card indica que es apta para uso comercial y no comercial.
- Dependencia de hardware NVIDIA: la model card declara optimizacion para GPUs NVIDIA (Ampere, Hopper, Turing) y Linux; no se garantiza funcionamiento en otros aceleradores.
- Fechas de publicacion inconsistentes en los metadatos (creacion 2025-11-12, actualizacion 2026-11-30, fecha NGC 05/12/2025); verificar la version antes de desplegar.

## Enlaces

- [Hugging Face: nvidia/dlesym-v1-era5](https://huggingface.co/nvidia/dlesym-v1-era5)
- [NVIDIA Community Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-community-models-license/)
- [Paper: Advancing Parsimonious Deep Learning Weather Prediction using the HEALPix Mesh (arXiv:2311.06253)](https://arxiv.org/abs/2311.06253)
- [Paper: A Deep Learning Earth System Model for Efficient Simulation of the Observed Climate (arXiv:2409.16247)](https://arxiv.org/abs/2409.16247)
- [PhysicsNeMo (recetas de entrenamiento)](https://github.com/NVIDIA/physicsnemo/tree/main/examples/weather/dlwp_healpix)
- [Earth2Studio (ejemplo de inferencia DLESyM)](https://nvidia.github.io/earth2studio/examples/14_dlesym_example.html#sphx-glr-examples-14-dlesym-example-py)
- [earth2grid (paquete de mallas)](https://github.com/NVlabs/earth2grid)
- [Earth2Studio (repositorio)](https://github.com/NVIDIA/earth2studio)
- [ERA5 (Copernicus CDS)](https://cds.climate.copernicus.eu/)
