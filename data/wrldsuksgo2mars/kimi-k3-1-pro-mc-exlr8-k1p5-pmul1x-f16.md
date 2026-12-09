# wrldsuksgo2mars/Kimi-K3.1-Pro-MC-EXLR8-K1P5-PMUL1X-F16

## Resumen

Kimi-K3.1-Pro-MC-EXLR8-K1P5-PMUL1X-F16 es un repack de almacenamiento cuantizado del modelo Kimi-K3.1-Pro de Moonshot AI, publicado por el usuario wrldsuksgo2mars. No se trata de un modelo entrenado desde cero, sino de una redistribucion de los pesos del modelo base en la que los expertos enrutados (routed experts) de la arquitectura MoE se almacenan en un formato propietario denominado EXLR8 v4 con anchura efectiva de 1,5 bits (PMUL1X-F16), mientras que el nucleo del modelo conserva vistas compactas EXL3-MCG en K6/K8 y los pesos originales en BF16.

El checkpoint declarado suma 569.274.342.144 parametros (unos 569 mil millones) y ocupa 721 GB en el repositorio. La motivacion del autor es puramente de almacenamiento: reducir el espacio en disco de un modelo de gran tamano mediante una representacion mixta, sin afirmar fidelidad de ejecucion ni resultados de calidad o velocidad. Es relevante ahora porque ejemplifica una tendencia creciente de repacks comunitarios de modelos MoE masivos, pero tambien porque ilustra sus riesgos: el propio autor advierte que la carga con Hugging Face Transformers estandar no esta cualificada.

La model card es explicita en que no se reclama fidelidad en tiempo de ejecucion ("Runtime fidelity is not claimed by this lossless storage repack") y que no hay un unico ancho de bits entero, por lo que se omite el campo generico `bits`. Se trata, por tanto, de un artefacto de almacenamiento mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con nucleo transformer; formato kimi_k31, codigo personalizado |
| Parametros totales | 569.274.342.144 (569,27 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados en EXLR8 v4 1,5 bits (PMUL1X-F16); nucleo en EXL3-MCG K6/K8; BF16 original retenido; FP8 compact derivado en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (other; enlace a la licencia del modelo base en Moonshot AI) |
| Formato de pesos | safetensors (con codigo personalizado, custom_code) |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro emplea una arquitectura de mezcla de expertos (MoE), segun indican las etiquetas `moe` y `kimi_k31` del repositorio. Este repack no aporta informacion sobre el entrenamiento original: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Toda la informacion disponible se refiere al proceso de cuantizacion y reempaquetado, no al entrenamiento.

La innovacion tecnica del artefacto es el esquema de almacenamiento mixto. Los expertos enrutados se guardan en EXLR8 v4 con formato PMUL1X-F16 y anchura de 1,5 bits, mientras que el nucleo del modelo mantiene vistas compactas EXL3-MCG en K6 y K8, ademas de los pesos BF16 originales. El FP8 compacto se deriva en tiempo de ejecucion a partir del BF16 original. La seleccion de vistas se realiza mediante los metadatos estandar de vista MC. El autor documenta la integridad del almacenamiento y el linaje en `package-validation.json` y `package-provenance.json`, pero no cualifica la fidelidad de ejecucion ni el rendimiento.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Kimi-K3.1-Pro, aunque no verificadas en este repack.
- Capacidades de codigo y matematicas: presumiblemente presentes en el modelo base, sin datos especificos en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Carga con Transformers estandar: no cualificada por el autor, que advierte explicitamente de que no esta soportada de forma general.

## Casos de uso

- Archivado y distribucion de pesos: el formato EXLR8 v4 con expertos a 1,5 bits reduce el espacio en disco de un modelo de 569 mil millones de parametros a 721 GB, lo que facilita su almacenamiento y transferencia en entornos con cuotas de disco limitadas.
- Investigacion sobre cuantizacion extrema de MoE: sirve como material de estudio para analizar hasta que punto se puede comprimir la representacion de expertos enrutados conservando el nucleo en BF16/EXL3.
- Reproduccion de linaje y procedencia: los ficheros `package-provenance.json` y `package-validation.json` permiten auditar el origen exacto de los pesos y verificar la integridad del almacenamiento en pipelines de investigacion.
- Base para experimentos de decodificacion con kernels personalizados: al requerir `custom_code`, es adecuado para equipos que desarrollan o adaptan kernels de inferencia para formatos EXL3/EXLR8.
- Comparacion de esquemas de compresion: util para medir el impacto del almacenamiento mixto (1,5 bits en expertos frente a K6/K8 en el nucleo) en el tamano final del checkpoint.
- No recomendado para atencion al cliente, generacion de codigo en produccion ni despliegue en agentes: el autor no cualifica la fidelidad de ejecucion ni el rendimiento, por lo que estos escenarios no estan respaldados por la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se reclaman resultados de velocidad ni de calidad ("No speed or quality results are claimed").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 721 GB en disco, pero no se especifica el consumo de memoria en tiempo de ejecucion para las distintas vistas.
- GPU recomendadas: no disponible. Un modelo de 569 mil millones de parametros excede con holgura la memoria de cualquier GPU consumer, pero no hay datos oficiales de despliegue para este repack.
- Cabe en GPU consumer: no. El tamano del checkpoint (721 GB) y el numero de parametros descartan su ejecucion en GPUs de consumo.
- Opciones de despliegue: no disponible. El autor advierte que la carga con Hugging Face Transformers estandar no esta cualificada; el formato requiere `custom_code` y kernels especificos de EXL3/EXLR8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-MC-EXLR8-K1P5-PMUL1X-F16 (este) | 569,27 mil millones | no disponible | kimi-k3.1-pro (other) | safetensors mixto (EXLR8/EXL3/BF16) | Hugging Face, 31 descargas |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible en la informacion | no disponible | kimi-k3.1-pro | no disponible | Hugging Face (oficial) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva este repack.

## Limitaciones y advertencias

- Fidelidad de ejecucion no garantizada: el autor declara que el repack es de almacenamiento sin perdidas, pero no reclama fidelidad en tiempo de ejecucion.
- Carga no cualificada: la carga con Hugging Face Transformers estandar no esta soportada de forma general; requiere `custom_code` y posiblemente kernels especificos.
- Sin datos de calidad ni velocidad: no se han publicado benchmarks, por lo que no se puede evaluar la degradacion introducida por la cuantizacion a 1,5 bits en los expertos.
- Formato propietario: EXLR8 v4 y EXL3-MCG son esquemas no estandar, lo que limita la portabilidad a otros runtimes.
- Licencia restrictiva: la licencia kimi-k3.1-pro (other) remite a los terminos del modelo base de Moonshot AI; es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- Idiomas no declarados: el repositorio no especifica los idiomas soportados.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se heredarian del modelo base, pero no estan documentados en este repack.
- Baja adopcion: 31 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria de su funcionamiento.
- Parametros activos desconocidos: al ser un MoE, el coste real de inferencia depende de los expertos activados por token, dato que no se proporciona.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Kimi-K3.1-Pro-MC-EXLR8-K1P5-PMUL1X-F16
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/6d0a0202956796543364d666ab19c6ad1a494ee1/LICENSE
