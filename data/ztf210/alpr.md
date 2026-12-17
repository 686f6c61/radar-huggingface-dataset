# ztf210/alpr

## Resumen

ALPR v2 es un sistema de deteccion y lectura automatica de matriculas (ALPR, por sus siglas en ingles) desarrollado por el usuario ztf210 y publicado en Hugging Face bajo licencia AGPL-3.0. No es un modelo de lenguaje, sino un pipeline de vision por computador compuesto por dos redes neuronales: un detector de matriculas y un lector de caracteres, ambos exportados a formato ONNX para ejecucion en CPU y a formato DXNN para la NPU DEEPX DX-M1.

El sistema cubre 75 paises y se distribuye con scripts de inferencia (`plates.py`) que procesan imagenes sueltas o videos con muestreo de fotogramas configurable. La version v2 se centra en mejorar el rendimiento en condiciones de baja iluminacion, fotos nocturnas y placas oscuras, reduciendo ademas los falsos positivos en imagenes sin matricula.

El repositorio ocupa aproximadamente 0,1 GB y no registra descargas ni likes en el momento de redactar esta ficha, lo que indica un proyecto pequeno y de nicho orientado a despliegue en dispositivos de borde (Raspberry Pi 5 con acelerador DEEPX DX-M1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de placas (entrada 384x640) y lector de caracteres (entrada 64x128); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en ONNX (CPU) y DXNN (NPU DEEPX DX-M1) |
| Idiomas soportados | no disponibles (el lector cubre simbolos de matriculas de 75 paises, segun el fichero `alpr-v2-alphabet.json`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (CPU) y DXNN (DEEPX DX-M1); alfabeto en JSON |

## Arquitectura y entrenamiento

El sistema se compone de dos modelos independientes: un detector que localiza las matriculas en la imagen con resolucion de entrada 384x640, y un lector que reconoce los caracteres de cada recorte con resolucion 64x128. El alfabeto de simbolos del lector se distribuye por separado en `alpr-v2-alphabet.json`. No se detalla la arquitectura interna de ninguna de las dos redes (tipo de backbone, numero de capas o parametros).

Respecto al entrenamiento, la model card indica que la version v2 continuo entrenando el detector con fotos nocturnas, oscuras y en blanco y negro, y el lector con recortes de placas oscuras. No se especifica el numero de tokens ni de imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste adicionales. La evaluacion se realizo sobre 54.215 placas de 75 paises no vistas durante el entrenamiento.

## Capacidades

- Deteccion de matriculas en imagenes y videos (procesamiento de video con muestreo configurable mediante `--every N`).
- Lectura de caracteres de matricula para 75 paises.
- Ejecucion en CPU mediante ONNX Runtime y en NPU DEEPX DX-M1 mediante el motor `dx_engine`.
- Procesamiento de fotos nocturnas, con poca luz y en blanco y negro (mejora principal de v2).
- Reduccion de falsos positivos en imagenes sin matricula.
- No dispone de tool calling, razonamiento multi-paso, capacidades de lenguaje natural ni modo de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Control de acceso en parkings y urbanizaciones: el detector localiza la matricula y el lector extrae el texto para compararlo con una lista de vehiculos autorizados, con ejecucion en CPU o en NPU de borde.
- Vigilancia de trafico en dispositivos de borde: con el modelo DXNN sobre un Raspberry Pi 5 y un DEEPX DX-M1 se puede procesar video en campo sin depender de la nube, usando el muestreo de fotogramas (`--every 3`) para ajustar la carga.
- Auditoria de flotas: procesar videos grabados de accesos a naves o garajes para registrar matriculas y horarios de entrada y salida.
- Analisis forense de imagenes: extraer matriculas de fotografias aportadas como evidencia, incluyendo capturas nocturnas o de baja calidad gracias a la mejora de v2 en condiciones de poca luz.
- Sistemas de peaje o gestion de aparcamientos: integracion del lector en pipelines de facturacion por tiempo de estancia, con cobertura de 75 paises para flotas internacionales.
- Prototipado en investigacion: base para experimentos de reidentificacion de vehiculos o analisis de movilidad, con pesos ONNX faciles de integrar en Python.
- Despliegue en paises con matriculas de formatos diversos: el alfabeto JSON permite adaptar el lector a distintos juegos de simbolos sin reentrenar el detector.

## Benchmarks y rendimiento

La model card reporta exactitud de lectura completa (se cuenta como acierto solo si toda la matricula es correcta) sobre 54.215 placas de 75 paises no vistas en entrenamiento:

| Conjunto | CPU | DX-M1 |
|---|---:|---:|
| Todos los paises | 97,6% | 97,5% |
| Europa | 98,9% | 98,9% |

Peores resultados en DX-M1: Japon 88%, India 89%, Filipinas 89%; en CPU los tres paises estan en 88%.

Comparativa v1 frente a v2 en fotos de prueba CCPD de matriculas chinas (CPU):

| Condicion | v1 | v2 |
|---|---:|---:|
| Luz normal (4.477 fotos) | 98,9% | 99,7% |
| Luz oscura o desigual (311 fotos) | 64,3% | 85,2% |
| Fotos sin matricula con falso recuadro (130 fotos) | 42% | 11% |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP del detector o latencias) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: los modelos ONNX (`alpr-v2-detector-384x640.onnx` y `alpr-v2-reader-64x128.onnx`) estan pensados para ejecucion en CPU; el tamano del repositorio (0,1 GB) sugiere requisitos de memoria moderados, aunque no se detalla la VRAM/RAM exacta.
- Aceleracion en NPU: los ficheros DXNN requieren un DEEPX DX-M1 y el wheel `dx_engine` (disponible en `/usr/share/libdxrt-bin/python/`), con Raspberry Pi 5 como plataforma de referencia.
- GPU: no se menciona soporte para GPU NVIDIA ni CUDA en la model card.
- Opciones de despliegue: scripts Python propios (`plates.py`) con ONNX Runtime o el motor DXRT; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros sistemas ALPR (como OpenALPR, Plate Recognizer o YOLO-based plate detectors) en la informacion disponible. Los unicos datos comparativos son internos: v1 frente a v2 en el mismo repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALPR v2 (ztf210) | no disponible | no aplica | 97,6% CPU / 97,5% DX-M1 (75 paises) | AGPL-3.0 | Hugging Face |
| Alternativas comerciales/open source | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en red de una version modificada obliga a liberar el codigo fuente; puede ser restrictiva para productos comerciales cerrados.
- Rendimiento desigual por pais: Japon, India y Filipinas se quedan en torno al 88%, notablemente por debajo de la media europea (98,9%).
- Riesgo de falsos positivos en imagenes sin matricula: aunque v2 reduce la tasa del 42% al 11% en el conjunto CCPD, sigue habiendo un 11% de recuadros falsos.
- Condiciones de baja luz: la exactitud en luz oscura o desigual sube al 85,2% en v2, pero sigue muy por debajo del 99,7% en luz normal.
- No se documentan sesgos por region, tipo de placa o camara; la cobertura de 75 paises no garantiza el mismo rendimiento en todos.
- No hay informacion sobre parametros, arquitectura interna ni cuantizaciones alternativas, lo que dificulta estimar requisitos de recursos con precision.
- El proyecto tiene 0 descargas y 0 likes, sin pipeline declarado en Hugging Face: el soporte y mantenimiento no estan garantizados.
- La integracion con NPU DEEPX DX-M1 depende de un wheel especifico (`dx_engine`) y de hardware propietario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ztf210/alpr
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
