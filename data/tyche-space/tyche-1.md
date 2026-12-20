# tyche-space/tyche-1

## Resumen

Tyche-1 (etiqueta de release `tyche-1-1216`, código interno `tyche-astro-v4.9`) es un modelo de lenguaje multimodal de 26 000 millones de parámetros desarrollado por tyche-space, obtenido mediante post-entrenamiento sobre el checkpoint base `thinkingmachines/Inkling-2-Mini`. Está especializado en astronomía observacional ejecutable: escribe, ejecuta y autorrepara código Python científico (astropy, scipy, numpy) sobre datos de archivo en óptico, infrarrojo medio y lejano, submilimétrico, radio y rayos X.

El modelo se distribuye con licencia Apache-2.0 y pesos en formato NVFP4 más BF16 (unos 19 GB en disco, repositorio de 20,2 GB), con una ventana de contexto declarada de 1 millón de tokens. Su propuesta diferencial es ejecutarse en local a coste cero por token en una única estación de trabajo, un MacBook Pro o un NVIDIA DGX Spark, compitiendo en benchmarks de metodología astrofísica con modelos fronterizos alojados vía API.

Es relevante ahora porque demuestra un patrón de especialización vertical sobre un modelo base abierto: en lugar de escalar parámetros, se post-entrena un modelo de tamaño medio para un dominio científico concreto con un protocolo de ejecución de herramientas (ReTool, reparación en dos turnos) y se publican resultados auditados, incluidos los negativos de transferencia fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de `thinkingmachines/Inkling-2-Mini`; detalles internos de capas y atención no disponibles |
| Parametros totales | 26 000 millones (según la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1 000 000 de tokens |
| Tipos de cuantizacion | NVFP4 combinado con BF16; etiquetas adicionales de 8-bit y modelopt |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); compatibilidad con endpoints y sglang |

## Arquitectura y entrenamiento

Tyche-1 parte de `thinkingmachines/Inkling-2-Mini` como modelo base y aplica un post-entrenamiento orientado a astronomía observacional. La model card no detalla el número de capas, el mecanismo de atención ni el volumen de tokens de entrenamiento, por lo que esos datos deben considerarse no disponibles. Sí se documenta que el pipeline de evaluación y ajuste gira en torno a la ejecución de código generado en subprocesos aislados sobre ficheros FITS y CSV reales, con corrección numérica frente a una verdad de referencia oculta.

La innovación técnica destacable es el protocolo ReTool: el modelo produce Python, lo ejecuta, observa el error y se autorrepara en un segundo turno. Los resultados se reportan separando explícitamente `pass@1` de un solo turno y `pass@1` con reparación ReTool de dos turnos, lo que permite medir la ganancia real del bucle de ejecución. También se publican mediciones de fiabilidad con `k=3` a temperatura 0,2 (media y desviación estándar muestral) y sondas de transferencia cruzada que documentan explícitamente la pérdida de rendimiento fuera del dominio astronómico.

## Capacidades

- Generación de código científico en Python con bibliotecas astropy, scipy y numpy, orientado a análisis de datos astronómicos.
- Ejecución y autorreparación de código en bucle (protocolo ReTool de dos turnos), con mejora medida en el benchmark de 181 tareas (86,50 % en `pass@1` frente a 89,75 % con reparación, en configuración `low`).
- Procesamiento de datos multiwavelength: óptico, infrarrojo medio y lejano, submilimétrico, radio y rayos X.
- Trabajo con formatos y archivos astronómicos reales: FITS, CSV, curvas de luz, catálogos.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text), aplicables a imágenes de archivo astronómico.
- Razonamiento multi-paso y uso de herramientas dentro de flujos agénticos.
- Dominios específicos declarados: búsqueda de Planet Nine, objetos transneptunianos, exoplanetas, datos TESS, catálogos Gaia, Pan-STARRS, NOIRLab NSC, unWISE y MAST.
- Capacidad conversacional y de generación de texto general, heredada del modelo base.
- Soporte de modo de razonamiento configurable por niveles (`low`, `medium`, `high`), con impacto medido en precisión y tiempo de ejecución.
- Idiomas: únicamente inglés.

## Casos de uso

- Análisis de curvas de luz de TESS: el modelo genera y ejecuta scripts de astropy sobre ficheros FITS de MAST SPOC para detectar tránsitos y calcular parámetros orbitales, aprovechando su entrenamiento específico en datos TESS y su capacidad de autorreparar el código cuando la ejecución falla.
- Cruce de catálogos astronómicos: consulta y cruce de fuentes entre Gaia DR3, Pan-STARRS1 DR2, NOIRLab NSC DR2 y unWISE, con verificación cruzada en SIMBAD y VizieR, tarea para la que el modelo fue evaluado en campañas reales de descubrimiento.
- Búsqueda de objetos transneptunianos y candidatos a Planet Nine: reducción de imágenes DECam y Legacy Survey, cálculo de movimientos propios y filtrado de candidatos, un flujo que el modelo cubre de extremo a extremo con ejecución local a coste cero por token.
- Reducción de datos multiwavelength para astrofísica de galaxias: combinación de observaciones en radio, submilimétrico e infrarrojo en un mismo pipeline reproducible, con el modelo escribiendo el código de calibración y ajuste espectral.
- Automatización de pipelines de observatorio: integración del modelo como agente que escribe, ejecuta y corrige scripts de reducción dentro de un flujo de CI o de procesamiento nocturno, gracias a su ventana de 1 millón de tokens para mantener contexto de catálogos y logs extensos.
- Asistencia a investigadores en metodología astrofísica: resolución de problemas de análisis y estadística astronómica con ejecución verificable del código resultante, donde el benchmark Astro2Method-50 sitúa al modelo en 86,0 % frente a 78,0 % de Claude Opus 5.5 en `pass@1`.
- Despliegue en hardware de borde para observatorios: inferencia local en un DGX Spark o MacBook Pro sin coste de API, adecuada para entornos con conectividad limitada o requisitos de confidencialidad de datos.
- Clasificación y caracterización de fuentes en imágenes de archivo: uso de la entrada multimodal image-text-to-text para tareas de inspección visual de campos estelares combinada con análisis numérico posterior.

## Benchmarks y rendimiento

Benchmark público sin contaminación `Xingzhongfan/Astro2Method-50` (50 tareas, eval-only):

| Modelo | Precisión | Aciertos | Tiempo | Coste marginal |
|---|---:|---:|---:|---:|
| `gpt-6.3-astra` (High, `pass@1`) | 90,0 % | 45/50 | 329,9 s | API con tarifa |
| `gpt-6.2-sol` (High, `pass@1`) | 88,0 % | 44/50 | 227,6 s | API con tarifa |
| Tyche-1 (`v4.9`, `medium`, local) | 86,0 % | 43/50 | 36,7 s | 0 $/token |
| Claude Opus 5.5 (`pass@1`) | 78,0 % | 39/50 | 241,5 s | API con tarifa |
| Claude Fable 5.2 (`pass@1`) | 74,0 % | 37/50 | 113,5 s | API con tarifa |

Benchmark ejecutable unificado de 181 tareas (media de las ocho suites):

| Modelo / protocolo | Media 181 tareas |
|---|---:|
| Claude Fable 5.2 (`pass@1`) | 94,4 % |
| Claude Opus 5.5 (`pass@1`) | 94,0 % |
| Tyche-1 (`v4.9`, `low`, ReTool 2 turnos) | 89,75 % |
| Tyche-1 (`v4.9`, `low`, `pass@1`) | 86,50 % |
| Tyche-1 (`v4.9`, `high`, `pass@1`) | 83,96 % |
| `gpt-6.3-astra` (High, `pass@1`) | 82,6 % |
| `gpt-6.2-sol` (High, `pass@1`) | 82,1 % |

Fiabilidad con `k=3` a temperatura 0,2 sobre suites NASA bloqueadas:

| Suite NASA | `T=0` `pass@1` | `k=3` `avg@3 ± std` | `k=3` `pass@3` | Referencia fronteriza `pass@1` |
|---|---:|---:|---:|---|
| NASA AstroAKD-Bench (N=25, `high`) | 98,4 % | 97,6 % ± 0,8 % | 96,0 % | Sol/Astra 99,2 %; Opus/Fable 100,0 % |
| NASA ExoMiner TOI (N=20, `medium`) | 95,0 % | 90,0 % ± 5,0 % | 95,0 % | Sol/Astra/Opus/Fable 100,0 % |

Sondas de transferencia cruzada (N=24), que documentan el coste de la especialización:

| Sonda | Inkling-2-Mini base | Tyche-1 (`T=0`) | Tyche-1 `avg@3 ± std` | Referencia fronteriza `pass@1` |
|---|---:|---:|---:|---|
| ESA SpotGEO v2 (seguimiento de satélites GEO) | 8,3 % | 5,6 % | 0,2 % ± 0,4 % | Astra 98,6 %; Fable 82,6 %; Opus 62,5 %; Sol 48,6 % |
| Sentinel-2 EO OSCD (detección de cambios urbanos) | 94,4 % | 37,5 % | 35,4 % ± 4,2 % | Sol/Astra/Opus/Fable 95,8 % |

Resultados de campañas de descubrimiento en cielo real: nueve campañas autónomas ejecutadas en local sobre un único NVIDIA DGX Spark, con 4 candidatos Tier-5 verificados en VizieR no enviados previamente (0 de 35 catálogos especializados de Harvard CfA a 5" y 15", más MWDD, UltracoolSheet v2.0 y SIMBAD), encabezados por la compañera enana blanca fría `NSC_170857_529`.

## Requisitos de hardware

- Tamaño del repositorio: 20,2 GB; pesos NVFP4 más BF16 de aproximadamente 19 GB según la model card.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos, el despliegue completo en NVFP4 requiere del orden de 20 GB de memoria, más el espacio de la caché KV para el contexto de 1 millón de tokens, que no se cuantifica en la información proporcionada.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor en campañas reales) y Apple MacBook Pro (soportado según la model card); no se especifican modelos de GPU de datacenter como A100 o H100.
- Encaje en GPU de consumo: no hay confirmación explícita; el formato NVFP4 y el tamaño de pesos sugieren que es viable en GPU de consumo de gama alta con suficiente VRAM, pero el dato no está publicado.
- Opciones de despliegue: transformers (librería declarada), sglang (etiqueta explícita), endpoints compatibles; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican tasas de tokens por segundo. Como referencia de tiempo de ejecución, en Astro2Method-50 el modelo completa las 50 tareas en 36,7 s frente a 227,6-329,9 s de los modelos fronterizos vía API.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Astro2Method-50 | Media 181 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tyche-1 (`v4.9`) | 26 000 M | 1 000 000 | 86,0 % | 86,50 % (`pass@1`, `low`) / 89,75 % (ReTool) | Apache-2.0 | Pesos abiertos en Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | 78,0 % | 94,0 % | Propietaria | Solo API |
| Claude Fable 5.2 | no disponible | no disponible | 74,0 % | 94,4 % | Propietaria | Solo API |
| `gpt-6.3-astra` | no disponible | no disponible | 90,0 % | 82,6 % | Propietaria | Solo API |
| `gpt-6.2-sol` | no disponible | no disponible | 88,0 % | 82,1 % | Propietaria | Solo API |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Pesos abiertos en Hugging Face |

La comparación relevante es de doble filo: Tyche-1 supera a los modelos fronterizos en metodología astrofísica pura (Astro2Method-50) y ejecuta en local sin coste por token, pero queda por detrás en la media del benchmark ejecutable de 181 tareas (86,50 % frente a 94,0-94,4 % de los Claude) y pierde capacidad en tareas de observación de la Tierra y seguimiento de satélites respecto a su propio modelo base.

## Limitaciones y advertencias

- Especialización estrecha: la sonda Sentinel-2 EO OSCD cae del 94,4 % del modelo base al 37,5 % en Tyche-1, y en ESA SpotGEO v2 el rendimiento es de 5,6 % frente a 8,3 % del base. No debe usarse como modelo generalista de teledetección ni de visión por satélite.
- No se observa ninguna mejora emergente en seguimiento de satélites GEO tras el post-entrenamiento astronómico; el autor lo documenta explícitamente como resultado negativo.
- Idioma: solo inglés. No hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación en referencias astronómicas: aunque el protocolo ReTool ejecuta y verifica código, las afirmaciones textuales sobre objetos, catálogos o resultados deben validarse contra fuentes primarias (VizieR, SIMBAD, MAST).
- Los benchmarks son mayoritariamente autoinformados por el autor y auditados contra sus propios ficheros JSON; no se han replicado de forma independiente en la información disponible.
- El nivel de razonamiento `high` rinde peor que `low` en el benchmark de 181 tareas (83,96 % frente a 86,50 % en `pass@1`), por lo que la configuración por defecto requiere ajuste empírico.
- La varianza en `k=3` es apreciable en NASA ExoMiner TOI (90,0 % ± 5,0 %), lo que desaconseja fiarse de una única ejecución en producción.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `NOTICE` y `CITATION.cff` del repositorio para obligaciones de atribución y citación.
- El contexto de 1 millón de tokens no está acompañado de datos sobre el coste de memoria de la caché KV ni sobre degradación de calidad a longitudes extremas.
- El recuento de parámetros (26 000 millones) procede de la model card y no está verificado de forma independiente; el tamaño del repositorio (20,2 GB) es coherente con pesos cuantizados en NVFP4 más BF16, no con pesos en BF16 completos.
- La fecha de creación del repositorio (diciembre de 2026) y los nombres de modelos fronterizos citados en los benchmarks son los que figuran en la información proporcionada; no se ha podido contrastar su existencia con fuentes externas en esta búsqueda.

## Enlaces

- Hugging Face: https://huggingface.co/tyche-space/tyche-1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio web del proyecto: https://tychelabs.space
- Guía de prompting: https://tychelabs.space/prompting/
- DOI del modelo: https://doi.org/10.57967/hf/12508
- Benchmark Astro2Method-50: https://huggingface.co/datasets/Xingzhongfan/Astro2Method-50

Nota: los resultados de la búsqueda web devuelven únicamente páginas sobre la figura mitológica griega Tique (Wikipedia, World History Encyclopedia, Wikcionario) y no guardan relación con el modelo. No se han encontrado artículos, papers, repositorios ni demos adicionales del modelo en la búsqueda realizada.
