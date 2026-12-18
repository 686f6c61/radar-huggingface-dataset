# StarNetLaboratory/skypatch100-v4-seed42-c2-50

## Resumen

MOSAIC — SkyPatch100 v4 (`skypatch100-v4-seed42-c2-50`) es un modelo fundacional multimodal para astrofisica de galaxias desarrollado por StarNetLaboratory. Aprende las relaciones entre observables heterogeneos de galaxias (fotometria en multiples filtros, redshift, historias de formacion estelar, distribuciones de energia espectral) y propiedades fisicas nativas, permitiendo reconstruccion condicional a partir de entradas multimodales parcialmente observadas.

El modelo emplea una arquitectura numerica propia denominada FoundationBert, con un encoder ModernBERT de 18 capas, dimension oculta 768, 12 cabezas de atencion y anchura feed-forward de 3.072, entrenado desde cero. Gestiona 26 modalidades distintas (cuatro campos de historia, nueve vectores fotometricos/magnitudes absolutas, un SED y doce escalares) sobre una representacion numerica fija de 712 posiciones. Cuenta con 184.924.914 parametros almacenados en FP32.

Es relevante porque propone una interfaz numerica compartida para fotometria con bandas ausentes, redshift e historias de formacion estelar, e incluye un servidor MCP local con nueve herramientas y cuatro skills cientificas. Se trata de una research preview entrenada sobre simulaciones (SkyPatch100 SuperMock, HACC LastJourney, UniverseMachine SMDPL), no calibrada para galaxias observadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FoundationBert: encoder ModernBERT (18 capas, hidden 768, 12 cabezas, FFN 3.072) con proyecciones por modalidad y cabezas de reconstruccion numerica; entrenado desde cero |
| Parametros totales | 184.924.914 (FP32, incluye parametros congelados almacenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (representacion numerica fija de 712 posiciones; SED en parches de 100 muestras) |
| Tipos de cuantizacion | no disponible (inferencia en FP32) |
| Idiomas soportados | no disponible (modelo numerico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

Cada valor numerico observado se representa mediante una proyeccion especifica de su modalidad; los valores enmascarados se ponen a cero antes de la proyeccion. Las muestras del SED se agrupan en parches de 100 bins (11.149 bins SED con 51 bins de padding excluidos de la salida). El encoder procesa conjuntamente la representacion multimodal ordenada y las cabezas numericas reconstruyen los objetivos solicitados. No es un `AutoModel` de texto generico ni un pipeline de generacion de lenguaje, y el paquete independiente no requiere `trust_remote_code`.

El entrenamiento usa regresion SmoothL1 elemento a elemento sobre elementos fisicos validos normalizados (visibles y enmascarados). Las contribuciones vectoriales se reducen por media y el grupo de escalares se pondera por sus doce cantidades; se excluyen elementos de historia invalidos y el padding del SED. El enmascaramiento insignia C2-50 combina un 50% de rama estructurada informada por fisica (combinaciones observacion/objetivo registradas) y un 50% de rama de mascara aleatoria (mascaras de modalidad completa o spans, con presupuesto nominal `ceil(0.2 * width)` y probabilidad 0,5 para escalares). La inferencia no muestrea mascaras. Datos: prefijo de entrenamiento seleccionado de 32.918.400 ejemplos galaxia/lightcone (pool completo de 32.919.441 filas y 32.907.519 identidades `core_tag` distintas), con 65.836.800 presentaciones acumuladas (dos pasadas) y 20.574 actualizaciones con batch global de 3.200. Splits de validacion/test de 100.000 y 200.000 identidades unicas disjuntas por identidad.

## Capacidades

- Reconstruccion condicional de propiedades fisicas de galaxias a partir de entradas multimodales parcialmente observadas.
- Imputacion de fotometria en bandas ausentes (2MASS, COSMOS, F784, LEGACYSURVEY, LSST, SPHEREx, WISE).
- Prediccion de redshift, magnitudes absolutas y propiedades escalares nativas.
- Modelado de historias de formacion estelar (`sfh`), historias de masa de halo (`mah`, `mah_host`) y `core_state_history`.
- Reconstruccion de distribuciones de energia espectral (SED) en parches de 100 muestras.
- Regresion continua en cabezas relacionadas con estados.
- Interfaz Python independiente (`mosaic_inference`).
- Servidor MCP local en CPU con nueve herramientas y cuatro skills cientificas.
- Soporte multimodal nativo sobre 26 modalidades con esquema y ordenamiento fijos.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, tool calling generico ni razonamiento multi-paso conversacional.

## Casos de uso

- Imputacion de fotometria faltante en catalogos simulados: dado un conjunto de bandas observadas, el modelo reconstruye las bandas ausentes (por ejemplo LSST o SPHEREx) respetando el esquema fijo de modalidades y la normalizacion nativa.
- Estimacion de redshift en poblaciones sinteticas: a partir de fotometria multibanda y campos de historia, se predice el redshift como propiedad escalar para validar metodologia antes de aplicar pipelines a datos reales.
- Reconstruccion de historias de formacion estelar: usando `sfh[117]` y `mah[101]` como objetivos o entradas parciales, se explora la coherencia entre observables fotometricos y evolucion estelar simulada.
- Generacion de SED sinteticas condicionadas: el modelo reconstruye parches SED de 100 muestras a partir de observables parciales, util para estudiar degeneraciones entre bandas y propiedades fisicas.
- Integracion en flujos cientificos via MCP: un investigador conecta el servidor MCP local (nueve herramientas, cuatro skills) a un asistente para ejecutar reconstrucciones sobre catalogos simulados dentro de un notebook o pipeline reproducible.
- Validacion de pipelines de analisis: los splits disjuntos por identidad (100.000 validacion, 200.000 test) permiten evaluar la generalizacion del modelo frente a metodos alternativos de imputacion en entornos simulados.
- Exploracion de poblaciones de galaxias sinteticas: analisis de correlaciones entre propiedades de halo y fotometria sobre los catalogos SuperMock y HACC LastJourney antes de trasladar hipotesis a datos observacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7 GB en FP32 para los 184.924.914 parametros almacenados (mas overhead de activaciones y del runtime PyTorch).
- Inferencia cualificada en CPU: el autor documenta ejecucion en NERSC AMD EPYC y PACE Phoenix Intel Xeon Gold 6226 con PyTorch 2.6.0+cpu.
- GPU recomendadas: no disponible; el stack cualificado es exclusivamente CPU (Linux x86_64, CPython 3.11, PyTorch 2.6.0+cpu, Transformers 4.57.1, NumPy 2.2.3, safetensors 0.5.3).
- Cabe en cualquier GPU consumer con suficiente memoria para 0,7 GB de pesos en FP32, aunque no hay evidencia publicada de ejecucion en GPU.
- Opciones de despliegue: paquete Python `mosaic_inference` y servidor MCP local en CPU; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a esta arquitectura numerica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modelos fundacionales multimodales para astrofisica de galaxias con reconstruccion condicional numerica).

## Limitaciones y advertencias

- Es una research preview entrenada sobre simulaciones: la transferencia de sintetico a observacional sigue sin resolverse.
- Las salidas no son estimaciones cuantitativas calibradas para galaxias observadas, ni muestras posteriores, ni distribuciones de incertidumbre.
- El esquema y el ordenamiento de las 26 modalidades son fijos; deben respetarse nombres nativos de filtros, coordenadas, unidades, normalizacion y transformaciones.
- La seleccion del dataset y las suposiciones del simulador limitan la generalizacion.
- El recuento de identidades unicas del prefijo de entrenamiento no esta certificado por separado y no debe equipararse al numero de filas; una identidad es un proxy `core_tag` de simulacion, no un recuento de galaxias observadas.
- Las 65.836.800 presentaciones cuentan exposiciones repetidas, no galaxias adicionales.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo ni tareas conversacionales.
- Licencia Apache 2.0 para el software y los pesos insignia de MOSAIC, con avisos de terceros originales retenidos; conviene revisar dichos avisos antes de uso comercial.
- No hay datos publicados de sesgos, tasas de alucinacion ni rendimiento en benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarNetLaboratory/skypatch100-v4-seed42-c2-50
- Software publico: https://github.com/StarNetLaboratory/mosaic-server
- Release del software: https://github.com/StarNetLaboratory/mosaic-server/releases/tag/research-preview-v0.2.0.dev1
- Instalacion en CPU: https://github.com/StarNetLaboratory/mosaic-server/blob/088a670b7d0a7f3392658295142cebea384fb8f3/installation/README.md
- Integracion HEP-KE (PR): https://github.com/HEP-KE/hep-servers/pull/1
