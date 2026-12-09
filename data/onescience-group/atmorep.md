# OneScience-Group/AtmoRep

## Resumen

AtmoRep es un modelo estocastico de dinamica atmosferica basado en aprendizaje de representaciones a gran escala, desarrollado en el marco del proyecto OneScience y publicado originalmente en el articulo "AtmoRep: A stochastic model of atmosphere dynamics using large scale representation learning" (arXiv:2308.13280). A diferencia de los modelos de lenguaje, AtmoRep captura la distribucion de estados atmosfericos mediante entrenamiento con enmascaramiento de tokens (masked-token training) sobre datos de reanalisis ERA5, generando salidas de tipo ensemble en lugar de una unica prediccion determinista.

El repositorio de Hugging Face aloja los pesos oficiales del modelo de vorticidad de campo unico (formato `.mod`), su configuracion y normalizacion, junto con un modelo "tiny" de estilo AtmoRep pensado para verificar localmente el flujo completo de entrenamiento e inferencia. Segun la model card, el modelo oficial completo del articulo tiene 3.500 millones de parametros, mientras que el modelo tiny es una version reducida para pruebas de humo (smoke tests) que no reproduce el entrenamiento del modelo oficial.

La relevancia actual del modelo radica en su enfoque: aplicar tecnicas de representacion aprendida a gran escala (analogas a las de los LLM) al dominio de las ciencias de la Tierra, con capacidad de reconstruccion, nowcasting e interpolacion atmosferica a partir de vecindades espacio-temporales 4D de ERA5. La licencia es "other", lo que exige revisar los terminos concretos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo transformer de representacion con enmascaramiento de tokens (masked-token training); tokens 4D correlacionados por variable con condicionamiento absoluto espacio-temporal y de nivel |
| Parametros totales | 3.500 millones (modelo oficial del articulo); el modelo tiny incluido no especifica recuento |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre vecindades locales 4D de ERA5, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (segun metadatos del repositorio) |
| Licencia | other |
| Formato de pesos | `.mod` (pesos oficiales de vorticidad) y `.pth` (modelo tiny, PyTorch) |

## Arquitectura y entrenamiento

AtmoRep se basa en aprendizaje de representaciones a gran escala mediante enmascaramiento de tokens sobre estados atmosfericos. El modelo oficial procesa vecindades locales 4D de ERA5 con 5 niveles de modelo y multiples campos fisicos, construyendo tokens 4D correlacionados por variable con condicionamiento absoluto de espacio, tiempo y nivel. La salida es multi-cabeza y de tipo ensemble, lo que permite abordar tareas de reconstruccion, nowcasting e interpolacion bajo una formulacion estocastica: el modelo aprende la distribucion de estados atmosfericos en lugar de ajustar una unica trayectoria determinista.

El entrenamiento consiste en aprendizaje a gran escala de la distribucion mediante masked-token training. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). El repositorio incluye ademas un modelo tiny con parches de 1x4x4, 16 tokens, coordenadas relativas y condicionamiento de un solo nivel, entrenado sobre datos sinteticos con DataLoader, AdamW, validacion, planificacion de learning rate, early stopping y checkpoints; este flujo sirve para validar la tuberia, no para reproducir el modelo oficial.

## Capacidades

- Prediccion y modelado de dinamica atmosferica estocastica sobre datos ERA5.
- Generacion de ensembles: la inferencia produce ensemble, media del ensemble, desviacion estandar y mascara.
- Reconstruccion de estados atmosfericos a partir de observaciones parciales (masked-token).
- Nowcasting (prediccion a corto plazo) e interpolacion temporal.
- Aprendizaje de representaciones atmosfericas reutilizables para tareas posteriores.
- Procesamiento de campos fisicos multiples con condicionamiento de niveles de modelo (niveles 96/105/114/123/137 en el modelo oficial de vorticidad).
- Soporte de datos en formato GRIB y Zarr para la inferencia oficial con datos reales.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplicables al dominio; los metadatos declaran en y zh.

## Casos de uso

- Validacion de recursos oficiales: cargar los pesos oficiales `.mod` de vorticidad y verificar la configuracion y la normalizacion incluidas en el repositorio, como paso previo a integrar el modelo en un pipeline propio.
- Verificacion rapida local: ejecutar el entrenamiento con enmascaramiento de tokens y la inferencia del modelo tiny en CPU para comprobar que la tuberia (train.py, inference.py, result.py) funciona antes de escalar a datos reales.
- Investigacion en representaciones atmosfericas: usar el modelo como extractor de representaciones sobre ERA5 para alimentar tareas posteriores de analisis o modelos descendentes.
- Nowcasting operativo de vorticidad: generar ensembles de prediccion a corto plazo de vorticidad a partir de estados recientes, aprovechando la salida estocastica para cuantificar incertidumbre.
- Interpolacion de campos atmosfericos: reconstruir estados intermedios entre observaciones disponibles, util en reanalisis y control de calidad de datos.
- Experimentacion con incertidumbre: emplear la media y la desviacion estandar del ensemble para analisis de spread y evaluacion de riesgo meteorologico.
- Formacion y prototipado: el modelo tiny permite a equipos sin GPU grande experimentar con el paradigma de masked-token training en ciencias de la Tierra antes de abordar el modelo de 3.500 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte que las metricas que genera el script de inspeccion (RMSE de ensemble, media y spread en espacio de tokens normalizado) no equivalen a las metricas fisicas del articulo (RMSE en unidades fisicas, ACC, CRPS o spread-skill). No se inventan cifras.

## Requisitos de hardware

- Modelo tiny: funciona en CPU; no requiere GPU.
- Modelo oficial (3.500 millones de parametros): se recomienda GPU para la inferencia con datos reales; la VRAM estimada no esta disponible en la informacion proporcionada.
- Entorno DCU: soportado mediante el extra `onescience[earth-dcu]`.
- Entorno GPU: soportado mediante el extra `onescience[earth-gpu]`.
- GPU recomendadas: no disponible (la model card no especifica modelos concretos como A100, H100 o RTX 4090).
- Cabida en GPU de consumo: no confirmado; el modelo tiny si cabe, el oficial no esta verificado.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos estocasticos de dinamica atmosferica basados en representacion aprendida) con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye una inferencia oficial con datos reales directamente ejecutable: requiere datos de vorticidad ERA5 en GRIB/Zarr, entorno ecCodes y parametrizacion de rutas en el `evaluate.py` oficial.
- El modelo tiny y el modelo oficial son mutuamente incompatibles en pesos; no deben confundirse.
- Las metricas del flujo tiny se calculan en espacio de tokens normalizado y no son comparables con las metricas fisicas del articulo.
- El script de descarga de recursos oficiales solo funciona sobre un directorio vacio; el snapshot actual no es un checkout de Git y no puede re-clonarse sobre `vendor/atmorep-official` no vacio.
- Licencia "other": es imprescindible revisar los terminos concretos antes de uso comercial o redistribucion.
- Riesgo de alucinacion y sesgos: no aplicables en el sentido de los LLM, pero el modelo puede producir predicciones fisicamente inconsistentes fuera de la distribucion de entrenamiento (ERA5); no se documentan evaluaciones de sesgo.
- Limitaciones de idioma: el modelo no procesa lenguaje natural; los campos en/zh de los metadatos no implican capacidades linguisticas.
- El modelo oficial de vorticidad esta restringido a vorticidad y a los niveles 96/105/114/123/137 con eje temporal horario; otros campos o niveles requieren otros pesos no incluidos.
- No se documentan requisitos de VRAM, latencia ni throughput para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/AtmoRep
- Articulo: https://arxiv.org/abs/2308.13280
- Dataset ERA5 referenciado: OneScience/ERA5 (en Hugging Face)
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio de paquetes OneScience: http://mirrors.onescience.ai:3141/pypi/simple/
