# quran-program/practice-listener-models

## Resumen

Practice listener models es un repositorio de artefactos ONNX publicado por quran-program que contiene la version cuantizada a 8 bits del modelo Hisnlabs/tajweed-v2, un modelo de audio orientado a la evaluacion de recitacion coranica con reglas de tajwid. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada del modelo base (revision `b3b0503d32b4d9a8a0447880b4564fd3e9d69c15`) para su ejecucion en el navegador del usuario mediante onnxruntime, de modo que el audio de la recitacion no abandona el dispositivo.

El artefacto principal es `tajweed-v2/model-int8-matmul.onnx`, de 25.902.589 bytes (aproximadamente 25,9 MB), obtenido aplicando `quantize_dynamic` con onnxruntime 1.20.1 sobre el `model-fp32.onnx` original: pesos en QInt8 y cuantizacion limitada a los productos matriciales, dejando las convoluciones en precision completa. Segun el autor, el modelo cuantizado obtiene la misma puntuacion que la version fp32 en sus grabaciones de prueba.

Su relevancia es acotada pero concreta: demuestra un patron de despliegue de inferencia de audio en el cliente (privacidad por diseno, sin subida de datos) y sirve como referencia para quien necesite un detector de tajwid ligero y ejecutable en WebAssembly o entornos edge. La informacion publica disponible es muy escasa: no hay model card propia con metricas, idiomas declarados ni pipeline asignado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Hisnlabs/tajweed-v2; el artefacto es un grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (QInt8 en pesos, solo productos matriciales; convoluciones en fp32) |
| Idiomas soportados | no disponible (dominio: recitacion coranica en arabe) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model-int8-matmul.onnx`); el modelo base ofrece `model-fp32.onnx` |
| Tamano del artefacto | 25.902.589 bytes (~25,9 MB) |
| SHA-256 | `7e87e867afff6561a4238df33b84ddc9a685c6265eb5e6294693ed97c20be459` |
| Runtime | onnxruntime 1.20.1 (cuantizacion), onnxruntime como libreria de inferencia |
| Modelo base | Hisnlabs/tajweed-v2 (revision `b3b0503d32b4d9a8a0447880b4564fd3e9d69c15`) |

## Arquitectura y entrenamiento

Este repositorio no documenta arquitectura ni entrenamiento propios: es un proceso de cuantizacion post-entrenamiento sobre Hisnlabs/tajweed-v2. La transformacion aplicada es `quantize_dynamic` de onnxruntime 1.20.1, con pesos QInt8 y cuantizacion restringida a las multiplicaciones matriciales; las capas convolucionales se mantienen en precision completa. El fichero de configuracion `tajweed-v2/config.json` es el original sin modificar.

No se especifican en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otra fase de alineacion. Tampoco se detalla si la arquitectura del modelo base es un transformer de audio, un modelo convolucional o una combinacion; solo puede afirmarse que contiene operaciones convolucionales y productos matriciales, dado que la cuantizacion distingue explicitamente entre ambas. La innovacion tecnica del repositorio es de despliegue, no de modelado: empaquetar el modelo para inferencia local en el navegador con un peso reducido y verificable por hash.

## Capacidades

- Evaluacion de recitacion coranica con reglas de tajwid, segun el proposito declarado del modelo base.
- Procesamiento de audio en el propio dispositivo del usuario (in-browser), sin envio del sonido a servidores externos.
- Inferencia via onnxruntime, lo que permite ejecucion en entornos WebAssembly, moviles y edge.
- Clasificacion o puntuacion de fragmentos de recitacion (la forma exacta de salida no esta documentada en la informacion disponible).
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio declarado es la recitacion en arabe.
- Capacidades especiales (modo thinking, vision, audio general): unicamente audio en el dominio de tajwid; el resto no disponible.

## Casos de uso

- Aplicacion web de practica de recitacion: el modelo se carga en el navegador y evalua al recitador en tiempo real, de forma que el audio nunca sale del dispositivo; encaja por su tamano de ~26 MB y su runtime ONNX.
- Verificacion de privacidad en productos educativos: al ejecutarse en el cliente, permite ofrecer analisis de voz a menores o en contextos sensibles sin cumplir requisitos de transferencia de datos a terceros.
- Modo offline en movil o zonas con conectividad limitada: al no requerir backend, la evaluacion de tajwid funciona sin red una vez descargado el artefacto.
- Integracion en plataformas de aprendizaje del Coran existentes: el fichero ONNX puede incorporarse a un pipeline onnxruntime ya presente en la aplicacion, sustituyendo al modelo fp32 para reducir peso y consumo.
- Distribucion reproducible y auditables: el hash SHA-256 publicado permite verificar la integridad del artefacto en una cadena de suministro de modelos, util en entornos con requisitos de trazabilidad.
- Prototipado de investigacion en evaluacion automatica de recitacion: sirve como linea base cuantizada para comparar tecnicas de cuantizacion (int8 dinamica frente a fp32) en tareas de audio.
- Despliegue en dispositivos de bajo consumo: la cuantizacion de productos matriciales reduce el coste de memoria y computo, adecuado para CPUs sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor es cualitativo: en sus grabaciones de prueba, la version int8 obtiene la misma puntuacion que el modelo en precision completa (fp32). No se aportan cifras de exactitud, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa ~25,9 MB; la huella en memoria durante la inferencia sera del orden de decenas de MB, aunque no se publica una cifra exacta.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante onnxruntime y para el navegador.
- Cabe en GPU consumer: si, por tamano, aunque no se documenta soporte CUDA especifico; el caso de uso declarado es CPU/cliente.
- Opciones de despliegue: onnxruntime (libreria declarada), incluido onnxruntime-web para navegador; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| quran-program/practice-listener-models (este) | no disponible (~25,9 MB en int8) | no disponible | ONNX int8 | Apache-2.0 | Cuantizacion de tajweed-v2 para navegador |
| Hisnlabs/tajweed-v2 (base) | no disponible | no disponible | ONNX fp32 | Apache-2.0 | Precision completa; mayor peso |
| Alternativas de evaluacion de tajwid | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo original: cualquier limitacion del modelo base Hisnlabs/tajweed-v2 se hereda sin cambios; consultar su model card para sesgos y errores conocidos.
- La cuantizacion int8 dinamica puede degradar la precision en grabaciones fuera de la distribucion de prueba del autor; la equivalencia con fp32 solo se afirma sobre "nuestras grabaciones de prueba", sin detalle del conjunto.
- Dominio muy restringido: recitacion coranica con reglas de tajwid; no es un modelo de audio general ni de texto.
- Ausencia de metricas publicas: no hay benchmarks, tamanos de parametros, contexto ni idiomas declarados, lo que impide una evaluacion cuantitativa previa a su adopcion.
- Riesgo de falsos positivos o negativos en la evaluacion de recitacion: al no documentarse el umbral ni la calibracion de salidas, no debe usarse como unica fuente de correccion en contextos educativos formales.
- Licencia Apache-2.0: permite uso comercial y modificacion, con obligacion de conservar avisos y atribucion; el autor declara explicitamente el cambio realizado sobre el modelo base, como exige la licencia.
- Verificar el hash SHA-256 antes de desplegar para garantizar la integridad del artefacto.
- Fecha de creacion del repositorio (2026-12-04) y cero descargas: sin validacion por parte de la comunidad en el momento de redactar esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quran-program/practice-listener-models
- Modelo base Hisnlabs/tajweed-v2: https://huggingface.co/Hisnlabs/tajweed-v2
- onnxruntime (runtime de inferencia): https://onnxruntime.ai/
- Documentacion de cuantizacion de onnxruntime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
