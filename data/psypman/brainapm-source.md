# psypman/BrainAPM-source

## Resumen

BrainAPM es un paquete de software de investigacion, no un modelo neuronal con pesos publicados, que implementa un pipeline de dos etapas para la estimacion de la edad cerebral ("brain age") a partir de tablas de mediciones de resonancia magnetica estructural procesadas con FreeSurfer. Lo desarrolla el usuario psypman y se publica bajo licencia Apache-2.0 en Hugging Face, con el identificador `psypman/BrainAPM-source`. El repositorio incluye el codigo de entrenamiento y prediccion, validacion de entradas, pruebas unitarias y un ejemplo sintetico.

El pipeline consta de dos fases: la fase 1 produce una estimacion continua de la edad en anos mediante meta-regresores de primer nivel, y la fase 2 redondea esa estimacion y asigna correcciones enteras sobre un lote ordenado de consultas. El software informa de ambas fases para que el investigador pueda separar el efecto de la correccion. Es relevante ahora porque se trata de una reconstruccion del algoritmo original en la que no se distribuyen los checkpoints entrenados ni los datos reales, de modo que el investigador debe aportar sus propios datos y tres checkpoints con licencias separadas (PriorLabs-TabPFN entre ellos).

El aviso del propio autor es explicito: las predicciones pueden depender de que otras filas acompanan a la consulta y del orden de estas, por lo que el lote debe definirse antes de predecir, y las estimaciones no deben usarse para diagnostico, pronostico ni decisiones sobre individuos. La arquitectura se etiqueta como `tabular-regression` y el proyecto esta disenado para Linux x86-64 con Python 3.12 y GPU NVIDIA CUDA; no dispone de respaldo en CPU para el flujo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline tabular de dos etapas: meta-regresores de primer nivel (fase 1) mas correccion entera por lote ordenado (fase 2); construido sobre PriorLabs-TabPFN |
| Parametros totales | no disponible (los checkpoints no se distribuyen y deben aportarse por separado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; no es un modelo de lenguaje |
| Tipos de cuantizacion | no disponible; el flujo completo no tiene respaldo en CPU y requiere la pila fijada de PyTorch |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; el repositorio contiene codigo fuente, no pesos. Los checkpoints se cargan desde un directorio privado externo y el estado ajustado usa ficheros pickle |

## Arquitectura y entrenamiento

BrainAPM es un estimador tabular de regresion supervisada que trabaja sobre 409 entradas por fila, extraidas de mediciones de FreeSurfer, mas metadatos de edad y escaner. La fase 1 combina meta-regresores y produce una puntuacion continua calibrada (`continuous`, en anos) junto con la media de los meta-regresores (`raw`). La fase 2 convierte esa estimacion continua en una edad entera redondeada, propone una correccion (`action`) y aplica un recorte al rango de 15 a 85 anos para obtener `final`. La correccion de la fase 2 es dependiente del lote: se calcula sobre un conjunto ordenado de consultas, de modo que la prediccion de una fila puede variar segun las demas filas presentes y su orden. El propio autor senala que la correccion puede mover la estimacion incluso cuando todas las puntuaciones candidatas son negativas.

El repositorio no incluye el estimador ajustado original, los registros individuales, los ficheros de prediccion, las imagenes de resonancia ni los pesos de terceros. Lo que se publica es la reconstruccion de las recetas de la fase 1 y la fase 2, incluido el codigo que genera las predicciones intermedias de entrenamiento. El entrenamiento genera predicciones out-of-fold intermedias y varias transformaciones usan la tabla completa de entrenamiento, por lo que el procedimiento no es cross-validation anidada y las predicciones internas no sirven para estimar la precision independiente. El autor no afirma equivalencia bit a bit con el ajuste historico. No se detalla el numero de tokens ni la composicion del dataset (no aplica), ni se indica uso de RLHF o DPO; si se menciona que el presupuesto historico de correccion empleo retroalimentacion publica de una competicion y no paso el cribado de estabilidad del equipo de desarrollo.

## Capacidades

- Regresion tabular sobre mediciones morfometricas de FreeSurfer derivadas de resonancia magnetica estructural.
- Estimacion de edad en anos en dos salidas distintas: continua calibrada y entera con correccion.
- Correccion entera dependiente de lote ordenado, registrada de forma explicita en la columna `action`.
- Validacion de entradas mediante el comando `validate`, con esquemas separados para `features`, `metadata`, `labels` y consultas.
- Generacion de un ejemplo sintetico reproducible (200 filas de entrenamiento y 12 consultas de 409 entradas) con el subcomando `example`.
- Comprobacion de checkpoints con el subcomando `checkpoints` y control de integridad del estado local con `--trust-local-state`.
- Verificacion opcional del pipeline completo: `examples/verify_pipeline.py --checkpoints` y una variante `--cpu-correction` que prueba la correccion entera con entradas simuladas.
- No incluye capacidades de generacion de texto, vision, audio, razonamiento conversacional, tool calling ni agentes; el tag `inference: false` indica que la inferencia no esta habilitada en la plataforma.

## Casos de uso

- Analisis de envejecimiento cerebral en cohortes de investigacion: el software procesa tablas de 409 mediciones FreeSurfer y devuelve una edad cerebral continua por sujeto; es adecuado porque expone por separado la estimacion cruda y la corregida, lo que permite estudiar la magnitud del efecto de la fase 2.
- Estudio de la deriva por lote en pipelines de neuroimagen: al documentar que las predicciones dependen del conjunto de consultas y de su orden, el codigo sirve para caracterizar experimentalmente cuanta varianza introduce el lote en una cohorte antes de fijar el protocolo de analisis.
- Reproduccion y auditoria metodologica: el repositorio contiene codigo de entrenamiento, validacion y pruebas, con un script de verificacion que ajusta una vez y puntua dos veces la misma consulta, lo que facilita comprobar el comportamiento del procedimiento en un entorno propio.
- Docencia y formacion en pipelines tabulares: el ejemplo sintetico de 200 filas y 12 consultas permite ejecutar el ciclo completo (`fit` y `predict`) con datos inventados y valores con permisos de redistribucion, sin tratar informacion clinica real.
- Integracion en un flujo de preprocesado FreeSurfer existente: el comando `headers` imprime los tres encabezados CSV en orden, lo que permite generar las tablas de features, metadata y labels a partir de los ficheros de salida de FreeSurfer antes de invocar `validate`.
- Evaluacion comparativa de un estimador reconstruido frente a un ajuste propio: dado que no se publica el estimador original, el uso realista es reentrenar con datos propios y checkpoints autorizados y comparar las dos salidas (`continuous` y `final`) en un conjunto de evaluacion sin solapamiento de participantes.
- Calibracion de umbrales de recorte: las salidas se recortan al rango de 15-85 anos, por lo que el codigo es util para estudiar como se comporta `action` frente al cambio real de la edad entera informada cerca de esos limites.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta metricas (MAE, correlacion, RMSE ni valores de competicion) y tampoco cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica que el flujo completo estaba disenado para Linux x86-64 con GPU NVIDIA CUDA y que no existe respaldo en CPU.
- GPU recomendadas: no se especifica modelo concreto (A100, H100, RTX 4090 u otras) en la informacion disponible; se exige una GPU CUDA compatible con los drivers y la pila fijada de PyTorch.
- Uso en GPU de consumo: no confirmado. La informacion solo menciona "NVIDIA CUDA GPU"; el autor advierte que la instalacion de la pila de PyTorch fijada puede requerir varios gigabytes.
- CPU: suficiente para las comprobaciones de entrada y las pruebas unitarias; el script `examples/verify_pipeline.py --cpu-correction` permite verificar la correccion entera con entradas simuladas, pero el ajuste y la prediccion completos no tienen alternativa en CPU.
- Opciones de despliegue: ejecucion como paquete Python (`python -m brainapm` con los subcomandos `example`, `validate`, `headers`, `checkpoints`, `fit` y `predict`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje de pesos publicados.
- Entorno: Python 3.12, entorno virtual limpio, compilador de C, drivers compatibles y las versiones de librerias de `pyproject.toml` y `requirements-linux-x86_64.txt`.
- Memoria y tiempo: el `fit` ejecuta miles de operaciones; hay que mantener el equipo activo, usar un solo proceso y reservar memoria, disco y tiempo de GPU amplios. El comando fija cuatro hilos numericos por defecto y ciertas operaciones historicas de BLAS solicitan 28 hilos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / software | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrainAPM (psypman) | Pipeline tabular de regresion de edad cerebral (codigo fuente, dos etapas) | No disponible (checkpoints externos) | No aplica | Apache-2.0 | Codigo en Hugging Face; sin pesos ni datos; `inference: false` |
| PriorLabs-TabPFN | Modelo tabular base preentrenado, dependencia del pipeline | No disponible en la informacion facilitada | No aplica | Licencia separada (terceros) | Requiere descarga y aceptar su licencia |
| Alternativas de estimacion de brain age (regresores tipo SVR, GPR o CNN 3D sobre MRI) | No disponible: no se facilita ningun modelo comparable concreto | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables con datos verificables de parametros, contexto o rendimiento; cualquier comparacion numerica seria especulativa.

## Limitaciones y advertencias

- Uso clinico prohibido por el autor: las estimaciones no deben usarse para diagnostico, pronostico ni decisiones sobre individuos.
- Dependencia del lote: las predicciones pueden cambiar segun las demas filas de la consulta y segun su orden; el lote debe definirse antes de predecir y la correccion puede modificar la edad incluso con todas las puntuaciones candidatas negativas.
- Falta de pesos y datos: el repositorio excluye el estimador ajustado original, los registros individuales, las predicciones, las imagenes MRI y los pesos de terceros; se requieren tres checkpoints con licencias separadas y datos de entrenamiento con permisos de uso.
- Riesgo de seguridad del estado: un ajuste puede retener mediciones de entrada, filas de referencia, edades y contextos; los ficheros pickle pueden ejecutar codigo y una suma de comprobacion no autentica al autor, por lo que la CLI exige `--trust-local-state` y verifica el inventario guardado.
- Reproducibilidad limitada: es una reconstruccion del algoritmo fijo, no hay matrices de entrenamiento historicas y no se garantiza equivalencia bit a bit con el ajuste historico.
- Metodologia de evaluacion debil: usa predicciones out-of-fold intermedias, algunas transformaciones emplean la tabla completa de entrenamiento y el procedimiento no es cross-validation anidada; las predicciones internas no sirven para estimar precision independiente. Se recomienda un conjunto de evaluacion separado y sin solapamiento de participantes.
- Presupuesto de correccion inestable: el autor indica que el presupuesto historico de correccion uso retroalimentacion publica de una competicion y fallo el cribado de estabilidad del propio equipo.
- Idiomas: el paquete esta etiquetado unicamente como ingles (`en`); la salida CSV y la documentacion estan en ese idioma.
- Infraestructura: sin respaldo en CPU para el flujo completo, instalacion pesada de PyTorch, requisitos de drivers y compilador de C, y advertencia sobre operaciones BLAS que solicitan 28 hilos.
- Ambiguedad de salidas: `action` puede diferir del cambio en la edad entera informada cerca de los limites de recorte; hay que declarar que salida (`continuous` o `final`) se analiza.
- Licencia: el codigo del repositorio es Apache-2.0, pero las dependencias y los checkpoints de terceros tienen sus propias licencias y restricciones de uso comercial que deben revisarse por separado.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/psypman/BrainAPM-source
- Documentación de entradas y salidas (referenciada en la model card): `INPUTS.md` dentro del repositorio
- Componentes externos y licencias de terceros: `THIRD_PARTY.md` dentro del repositorio
- Guía de verificación y entorno probado: `VERIFICATION.md` dentro del repositorio
- Restricciones de versiones: `requirements-linux-x86_64.txt` y `pyproject.toml` dentro del repositorio
- Script de verificación del pipeline: `examples/verify_pipeline.py` dentro del repositorio
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
