# tyche-space/tyche-1

## Resumen

Tyche-1 (`tyche-space/tyche-1`, release `tyche-1-1216`, internamente `tyche-astro-v4.9`) es un modelo de pesos abiertos de 26.000 millones de parametros, publicado bajo licencia Apache-2.0 y afinado a partir de `thinkingmachines/Inkling-2-Mini`. Esta especializado en astronomia observacional ejecutable: escribe, ejecuta y autorrepara codigo Python cientifico (`astropy`, `scipy`, `numpy`) sobre datos de archivo en optico, infrarrojo medio y lejano, submilimetrico, radio y rayos X.

El modelo se distribuye con un contexto de 1 millon de tokens y un peso en disco de aproximadamente 19 GB en formato NVFP4+BF16 (el repositorio completo ocupa 20,2 GB). Su propuesta es ejecutar flujos de analisis astronomico de forma local a coste cero por token en una unica estacion de trabajo, MacBook Pro o NVIDIA DGX Spark, sin depender de API facturada.

Su relevancia actual radica en que combina entrenamiento posterior especifico de dominio con un protocolo de ejecucion y reparacion en dos turnos (ReTool), y publica resultados auditados contra benchmarks publicos de astrofisica y campanas de descubrimiento sobre cielo real (NOIRLab NSC DR2, Legacy Survey DR10, unWISE-neo7, Gaia DR3, Pan-STARRS1 DR2 y MAST TESS SPOC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text, derivado por finetune de `thinkingmachines/Inkling-2-Mini` (tag de arquitectura `inkling2_loop`) |
| Parametros totales | 26B (segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 + BF16 (pesos publicados); 8-bit (tag `8-bit`, `modelopt`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Tyche-1 es un finetune de `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de tipo image-text-to-text con pipeline declarado de generacion de texto. El tag `inkling2_loop` sugiere un mecanismo de bucle iterativo interno en la arquitectura base, aunque la model card no detalla su implementacion. El modelo conserva la modalidad de entrada de imagen y texto del checkpoint base y anade entrenamiento posterior orientado a astronomia observacional.

El post-entrenamiento se centra en generar codigo Python ejecutable que se lanza en subprocesos aislados sobre ficheros FITS y CSV crudos, con calificacion numerica estricta contra verdad de referencia oculta. El protocolo ReTool permite un segundo turno de autorreparacion: el modelo recibe la salida del interprete y corrige el script. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La model card documenta explicitamente los trade-offs de transferencia fuera de dominio, con degradacion medida en teledeteccion terrestre.

## Capacidades

- Generacion de codigo cientifico Python ejecutable con `astropy`, `scipy` y `numpy`.
- Ejecucion y autorreparacion en dos turnos (ReTool) a partir de la salida del interprete.
- Analisis multiwavelength sobre datos de archivo: optico, infrarrojo medio y lejano, submilimetrico, radio y rayos X.
- Procesamiento de ficheros FITS y CSV crudos con calificacion numerica de resultados.
- Entrada multimodal image-text-to-text heredada del checkpoint base.
- Razonamiento de multiples pasos orientado a flujos de analisis astronomico.
- Capacidades especificas de dominio: busqueda de Planet Nine, objetos transneptunianos, exoplanetas, datos TESS, catalogos Gaia y estudios de enanas blancas.
- Ventana de contexto de 1M tokens para series temporales y catalogos extensos.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles.
- Modo de razonamiento configurable por niveles de esfuerzo (`low`, `medium`, `high`) segun los resultados publicados.

## Casos de uso

- Analisis de curvas de luz de TESS: el modelo ingiere ficheros FITS de MAST TESS SPOC, genera el pipeline de deteccion de transitos y valida los resultados numericos, con 95,0% de acierto en el benchmark NASA ExoMiner TOI a `T=0`.
- Busqueda de candidatos en catalogos de gran volumen: con 1M tokens de contexto puede procesar listas extensas de objetos transneptunianos y cruzar posiciones contra Gaia DR3, Pan-STARRS1 DR2 y unWISE-neo7 en una sola pasada.
- Fotometria multiwavelength automatizada: genera y ejecuta scripts de calibracion y extraccion fotometrica sobre imagenes DECam de NOIRLab NSC DR2, reparando el codigo cuando el interprete devuelve errores.
- Validacion cruzada de candidatos astronomicos: el modelo consulta y contrasta catalogos especializados (VizieR, SIMBAD, MWDD, UltracoolSheet) para descartar falsos positivos antes de proponer un objeto.
- Investigacion reproducible sin coste de API: al ejecutarse en local sobre una DGX Spark o un MacBook Pro, permite repetir campanas de analisis completas con coste marginal cero por token.
- Clasificacion y caracterizacion de fuentes en estudios de galaxias: los benchmarks ELG y Skydex muestran precision superior al 85% en tareas de identificacion de lineas de emision y clasificacion de fuentes.
- Docencia y formacion en astrofisica computacional: el modelo actua como asistente que escribe el codigo, lo ejecuta y explica la correccion aplicada, con trazabilidad completa del proceso.

## Benchmarks y rendimiento

Benchmark publico de metodologia astrofisica `Xingzhongfan/Astro2Method-50` (CC-BY-4.0, solo evaluacion):

| Modelo | Precision | Aciertos | Tiempo | Coste marginal |
|---|---:|---:|---:|---:|
| `gpt-6.3-astra` (High, pass@1) | 90,0% | 45/50 | 329,9 s | API facturada |
| `gpt-6.2-sol` (High, pass@1) | 88,0% | 44/50 | 227,6 s | API facturada |
| Tyche-1 (`v4.9`, medium, local) | 86,0% | 43/50 | 36,7 s | 0 $/token |
| Claude Opus 5.5 (pass@1) | 78,0% | 39/50 | 241,5 s | API facturada |
| Claude Fable 5.2 (pass@1) | 74,0% | 37/50 | 113,5 s | API facturada |

Benchmark unificado de 181 tareas ejecutables (media por modelo):

| Modelo / protocolo | Media 181 tareas |
|---|---:|
| Claude Fable 5.2 (pass@1) | 94,4% |
| Claude Opus 5.5 (pass@1) | 94,0% |
| Tyche-1 (`v4.9`, low, 2-turn ReTool) | 89,75% |
| Tyche-1 (`v4.9`, low, pass@1) | 86,50% |
| Tyche-1 (`v4.9`, high, pass@1) | 83,96% |
| `gpt-6.3-astra` (High, pass@1) | 82,6% |
| `gpt-6.2-sol` (High, pass@1) | 82,1% |

Desglose de Tyche-1 (`low`, 2-turn ReTool) por subconjunto: `dev1` 97,22%, `dev2` 93,06%, `E13 v2` 87,50%, Codex 90,00%, ELG 85,17%, Skydex 92,78%, `hard_v1` 81,25%, `mw_v1` 84,79%.

Suites NASA bloqueadas y fiabilidad `k=3` a `T=0,2`:

| Suite | T=0 pass@1 | k=3 avg@3 ± std | k=3 pass@3 | Referencia frontier pass@1 |
|---|---:|---:|---:|---|
| NASA AstroAKD-Bench (N=25, high) | 98,4% | 97,6% ± 0,8% | 96,0% | Sol/Astra 99,2%; Opus/Fable 100,0% |
| NASA ExoMiner TOI (N=20, medium) | 95,0% | 90,0% ± 5,0% | 95,0% | Sol/Astra/Opus/Fable 100,0% |

Sondas de transferencia fuera de dominio (N=24):

| Sonda | Base Inkling-2-Mini | Tyche-1 (T=0) | Tyche-1 avg@3 ± std | Referencia frontier pass@1 |
|---|---:|---:|---:|---|
| ESA SpotGEO v2 (seguimiento de satelites GEO) | 8,3% | 5,6% | 0,2% ± 0,4% | Astra 98,6%; Fable 82,6%; Opus 62,5%; Sol 48,6% |
| Sentinel-2 EO OSCD (deteccion de cambios urbanos) | 94,4% | 37,5% | 35,4% ± 4,2% | Sol/Astra/Opus/Fable 95,8% |

## Requisitos de hardware

- Peso en disco del repositorio: 20,2 GB; pesos publicados en NVFP4+BF16 con aproximadamente 19 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica ejecucion local en una unica estacion de trabajo, MacBook Pro o NVIDIA DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (validada por el autor en las campanas de cielo real); el resto de configuraciones no se detalla.
- Cabe en GPU de consumo: no disponible; no se especifica el modelo concreto de GPU consumer.
- Opciones de despliegue: `sglang` (tag explicito), `transformers` (libreria declarada) y `modelopt` para cuantizacion 8-bit. No se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de tokens por segundo; en el benchmark Astro2Method-50 el modelo completo tarda 36,7 s frente a 227-330 s de los modelos frontier en API.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Astro2Method-50 | 181 tareas | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Tyche-1 (`v4.9`) | 26B | 1M | 86,0% | 89,75% (ReTool) | Apache-2.0 | Pesos abiertos |
| `gpt-6.3-astra` | no disponible | no disponible | 90,0% | 82,6% | Propietaria | API facturada |
| `gpt-6.2-sol` | no disponible | no disponible | 88,0% | 82,1% | Propietaria | API facturada |
| Claude Opus 5.5 | no disponible | no disponible | 78,0% | 94,0% | Propietaria | API facturada |
| Claude Fable 5.2 | no disponible | no disponible | 74,0% | 94,4% | Propietaria | API facturada |

## Limitaciones y advertencias

- Transferencia negativa documentada: en teledeteccion terrestre (Sentinel-2 EO OSCD) la precision cae del 94,4% del modelo base al 37,5%, y en seguimiento de satelites GEO (ESA SpotGEO v2) se queda en 5,6%. No debe usarse fuera de astronomia.
- Riesgo de alucinacion: no se han publicado tasas especificas de alucinacion; el modelo ejecuta codigo y valida contra datos, pero la model card no cuantifica errores silenciosos.
- Idiomas: solo ingles; no hay soporte declarado de castellano.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` impone sus propios terminos que deben verificarse antes de redistribuir.
- Dependencia de ejecucion: el rendimiento reportado se obtiene con un protocolo concreto (ReTool en dos turnos, niveles de esfuerzo `low`/`medium`/`high`); sin ese andamiaje los resultados bajan (86,50% en `low` pass@1 frente a 89,75% en ReTool).
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Fiabilidad estocastica: en NASA ExoMiner TOI la desviacion estandar a `k=3` es de ±5,0 puntos porcentuales, lo que implica variabilidad apreciable entre ejecuciones.
- No se detallan datos de entrenamiento, composicion del dataset ni si hubo RLHF/DPO, lo que dificulta auditar el origen de los sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tyche-space/tyche-1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio web del proyecto: https://tychelabs.space
- Guia de prompting: https://tychelabs.space/prompting/
- DOI: 10.57967/hf/12508
- Guia de prompting incluida en el repositorio: `PROMPTING_GUIDE.md`
- Licencia y aviso: `LICENSE`, `NOTICE`
- Cita: `CITATION.cff`
- Benchmark Astro2Method-50: https://huggingface.co/datasets/Xingzhongfan/Astro2Method-50
