# OneScience-Group/CLM5-Emulator

## Resumen

CLM5-Emulator es un emulador de aprendizaje automatico del modelo de superficie terrestre Community Land Model version 5 (CLM5), desarrollado originalmente por investigadores de NCAR y CERFACS y reproducido como implementacion de ingenieria por el grupo OneScience. El modelo sustituye la ejecucion del simulador fisico completo por dos redes neuronales feed-forward independientes que predicen, a partir de seis parametros biofisicos, las componentes EOF de la productividad primaria bruta (GPP) y del flujo de calor latente (LHF).

El problema que resuelve es el coste computacional de la calibracion de parametros en modelos climaticos: ejecutar CLM5 repetidamente para explorar el espacio de parametros es prohibitivo, mientras que un emulador permite evaluar miles de combinaciones en segundos y aplicar busqueda de parametros con cotas. Esto lo hace relevante para la estimacion de parametros biofisicos a escala global y para la reconstruccion espacial de respuestas a partir de sus componentes EOF.

La arquitectura concreta (numero de capas, neuronas por capa y numero total de parametros) no esta detallada en la informacion disponible; la model card solo especifica que son dos redes feed-forward entrenadas con ensembles de perturbacion de parametros de CLM5 forzados con GSWP3 y objetivos observacionales FLUXNET-MTE. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes neuronales feed-forward independientes (una para GPP, una para LHF) sobre componentes EOF |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 6 parametros, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y etiquetado; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`result/checkpoints/clm5_emulator.pt`) |
| Framework | PyTorch |
| Entrada | Vector de 6 parametros normalizados con cotas, forma `[B,6]` |
| Salida | Componentes EOF con forma `[8,2,3]` y campos espaciales con forma `[8,2,46,72]` |
| Rejilla espacial | Rejilla logica de 4x5 grados (46x72 celdas) |
| Modos EOF | 3 |
| Descargas en Hugging Face | 33 |
| Fecha de creacion | 2026-09-16 |

## Arquitectura y entrenamiento

El modelo consta de dos redes feed-forward independientes que emulan las componentes espaciales de GPP y LHF. Cada red recibe como entrada un vector de seis parametros biofisicos normalizados y acotados, y produce las componentes EOF correspondientes (tres modos), a partir de las cuales se reconstruye la respuesta espacial global sobre una rejilla logica de 4x5 grados con 46x72 celdas. Ambos cabezales participan conjuntamente en la retropropagacion durante el entrenamiento.

Los datos de entrenamiento proceden de ensembles de perturbacion de parametros de CLM5 forzados con el reanalisis GSWP3, con objetivos observacionales de FLUXNET-MTE. La model card no especifica el numero de muestras del ensemble, el numero de tokens (concepto no aplicable) ni detalles de regularizacion, inicializacion o funciones de perdida mas alla de que las salidas se validan como finitas. Se ha verificado entrenamiento en un solo proceso y en dos procesos con DDP mediante `torchrun`, lo que indica que el modelo es lo bastante pequeno para caber en una sola GPU y que el paralelismo es opcional.

La innovacion principal no es arquitectonica sino metodologica: el uso de un emulador como sustituto del simulador fisico dentro de un bucle de estimacion de parametros con cotas, combinado con la descomposicion en EOF para reducir la dimensionalidad de la salida espacial.

## Capacidades

- Emulacion de CLM5: prediccion de las componentes EOF de GPP y LHF a partir de seis parametros biofisicos.
- Estimacion de parametros: busqueda en el espacio normalizado y acotado de seis dimensiones para ajustar el emulador a objetivos observacionales.
- Reconstruccion espacial: generacion de campos globales de 46x72 celdas a partir de las componentes EOF predichas.
- Entrenamiento multi-GPU: soporte de entrenamiento distribuido con `torchrun` y DDP en dos procesos.
- Ejecucion en GPU y en DCU (aceleradores domesticos), con perfiles de instalacion separados (`onescience[earth-gpu]` y `onescience[earth-dcu]`).
- Validacion de pipeline completo: generacion de datos sinteticos, entrenamiento, inferencia, metricas y visualizacion mediante los scripts `fake_data.py`, `train.py`, `inference.py` y `result.py`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.

## Casos de uso

- Calibracion de parametros de CLM5: el emulador permite evaluar miles de combinaciones de los seis parametros en segundos en lugar de ejecutar el simulador fisico completo, haciendo viable la busqueda con cotas sobre el espacio normalizado.
- Analisis de sensibilidad global: al ser una funcion diferenciable de seis entradas, permite calcular sensibilidades de GPP y LHF respecto a cada parametro mediante gradientes automaticos, algo imposible con el simulador original.
- Reconstruccion de campos globales: a partir de las componentes EOF predichas se reconstruyen mapas de 46x72 celdas, utiles para comparar patrones espaciales entre configuraciones de parametros.
- Asimilacion de observaciones FLUXNET-MTE: el emulador actua como modelo de observacion rapido dentro de un esquema de estimacion bayesiana o minimizacion de coste contra objetivos observacionales.
- Docencia y prototipado en ciencias de la Tierra: permite a estudiantes e investigadores experimentar con la respuesta biofisica de CLM5 sin acceso a clusters de simulacion, usando el modo CPU con la configuracion de muestra pequena.
- Validacion de pipelines de ML cientifico: los scripts incluidos permiten verificar extremo a extremo la generacion de datos sinteticos, el entrenamiento DDP, la inferencia y la evaluacion de metricas antes de escalar a datos reales.
- Despliegue en infraestructura con aceleradores domesticos: los perfiles de DCU con DTK 25.04.2 permiten ejecutar el entrenamiento en hardware no NVIDIA, relevante en entornos con requisitos de soberania tecnologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por la naturaleza del modelo (dos redes feed-forward sobre entradas de 6 dimensiones y salidas de baja dimensionalidad) se espera un consumo muy reducido, pero no hay cifras publicadas.
- GPU recomendada: cualquiera con soporte PyTorch; la model card indica que se recomienda GPU o DCU, sin especificar modelos concretos.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo moderna, aunque no se confirma con cifras.
- CPU: soportada para validacion de conectividad con la configuracion de muestra pequena por defecto.
- DCU: requiere DTK 25.04.2 o una version compatible recomendada por OneScience.
- Despliegue: scripts nativos de PyTorch (`scripts/train.py`, `scripts/inference.py`) y entrenamiento distribuido con `torchrun`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLM5-Emulator (OneScience) | Emulador feed-forward de CLM5 | 6 parametros | EOF de GPP y LHF, campos 46x72 | Apache 2.0 | Hugging Face |
| Emulador original NCAR/CERFACS (paper 2020) | Emulador feed-forward de CLM5 | 6 parametros | EOF de GPP y LHF | Paper CC BY 4.0; codigo no disponible en la informacion | Publicacion cientifica |
| CLM5 (simulador fisico) | Modelo de superficie terrestre | Forzamientos climaticos completos | Multiples variables biofisicas | No disponible en la informacion | Codigo comunitario CESM |

No se dispone de datos de rendimiento comparativo entre el emulador de OneScience y el emulador original del paper, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo es valido dentro del rango de parametros y de las condiciones climaticas representadas en el ensemble de entrenamiento (forzamiento GSWP3); extrapolar fuera de ese dominio no esta garantizado.
- Emula unicamente GPP y LHF mediante tres modos EOF; no reproduce el resto de variables de CLM5 ni procesos no representados en esos campos.
- La salida espacial esta ligada a una rejilla logica fija de 4x5 grados (46x72 celdas); no admite resoluciones arbitrarias.
- Es una reproduccion de ingenieria independiente de las especificaciones publicas, no el codigo original de los autores del paper; puede haber divergencias no documentadas respecto al emulador de referencia.
- La licencia Apache 2.0 cubre este repositorio, pero el paper original (CC BY 4.0) y los datos CLM5, GSWP3 y FLUXNET-MTE estan sujetos a sus propias licencias y terminos, que deben respetarse en uso comercial o redistribucion.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generacion de texto; cualquier uso en ese sentido es un error de categoria.
- No hay datos publicados de benchmarks, error de emulacion ni metricas de fidelidad frente a CLM5 en la informacion disponible, lo que impide evaluar su precision antes de desplegarlo.
- El numero de descargas (33) y de likes (0) es muy bajo, lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/CLM5-Emulator
- Paper original (ASCIMO, 2020): https://doi.org/10.5194/ascmo-6-223-2020
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
