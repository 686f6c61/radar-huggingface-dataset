# OpenVINO/person-reidentification-retail-0277-int8-ov

## Resumen

`person-reidentification-retail-0277-int8-ov` es la version cuantizada a INT8 y convertida a OpenVINO IR del modelo `person-reidentification-retail-0277` de Intel Open Model Zoo. No es un modelo generativo: es un extractor de caracteristicas de imagen especializado en re-identificacion de personas (person re-ID), es decir, produce un embedding de 256 dimensiones a partir de un recorte de una persona para determinar si corresponde a la misma identidad vista en otra imagen o camara.

El modelo lo desarrolla Intel dentro de Open Model Zoo y esta distribuido bajo licencia Apache 2.0. Su relevancia practica reside en que permite desplegar re-ID de personas en CPU, GPU integrada o NPU de Intel mediante OpenVINO Runtime, con cuantizacion INT8 que reduce el coste computacional y el tamano del artefacto, algo adecuado para vigilancia, analitica de video en edge y sistemas de conteo o seguimiento de personas en retail.

La entrada es un recorte BGR de `1x3x256x128` en rango 0-255 y la salida es un vector de 256 dimensiones que debe normalizarse en L2 y compararse mediante similitud coseno. El repositorio de Hugging Face contiene unicamente los ficheros `person-reidentification-retail-0277.xml` y `person-reidentification-retail-0277.bin`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red convolucional de extraccion de caracteristicas; detalles en la model card original de Open Model Zoo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 (pesos y activaciones) mediante NNCF 3.4.0, preset MIXED, calibracion con 300 recortes de personas del conjunto de entrenamiento de Market-1501 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original: la model card solo indica que es un modelo de re-identificacion de personas procedente de Intel Open Model Zoo y que el artefacto publicado es la conversion a OpenVINO IR del IR FP32 oficial de Open Model Zoo 2023.0, seguida de cuantizacion post-entrenamiento.

La cuantizacion se realizo con `nncf.quantize` (NNCF 3.4.0) usando el preset MIXED y un conjunto de calibracion de 300 recortes de personas del train set de Market-1501. Tanto pesos como activaciones se cuantizan a INT8. No se dispone de datos sobre el numero de tokens, composicion del dataset de entrenamiento original ni sobre tecnicas de entrenamiento como RLHF o DPO, que no aplican a un modelo de vision de este tipo. El IR resultante requiere OpenVINO 2026.5.0 o superior.

## Capacidades

- Extraccion de embeddings de identidad de personas: genera un vector de 256 dimensiones por recorte de persona.
- Comparacion de identidades mediante similitud coseno sobre embeddings normalizados en L2.
- Procesamiento de recortes BGR de 256x128 (ancho x alto) en formato NCHW float32, con reescalado bilineal.
- Inferencia en CPU, GPU y NPU de Intel a traves de OpenVINO Runtime.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Seguimiento de personas entre camaras: el modelo genera un embedding por recorte de persona que se compara con una galeria de identidades mediante similitud coseno, permitiendo asociar detecciones de la misma persona en vistas o camaras distintas.
- Analitica de video en retail: conteo de visitantes unicos y analisis de recorridos combinando un detector de personas con este extractor de caracteristicas para deduplicar apariciones.
- Despliegue en edge con CPU o NPU Intel: la cuantizacion INT8 y el formato OpenVINO IR permiten ejecutar la inferencia en dispositivos de bajo consumo sin GPU dedicada.
- Sistemas de control de aforo y seguridad: verificacion de que una persona detectada en una zona corresponde a una identidad ya registrada en la galeria del sistema.
- Re-identificacion en aplicaciones de transporte y espacios publicos: asociacion de trayectos de personas entre estaciones o puntos de camara mediante comparacion de embeddings.
- Integracion en pipelines de vision por computador: el modelo actua como etapa de extraccion de caracteristicas despues de un detector de personas, con salida directamente consumible por indices vectoriales o comparadores de similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al ser un modelo cuantizado a INT8 y ejecutable en CPU, el requisito de memoria es reducido, pero no se especifica una cifra.
- GPU recomendadas: no disponible; la documentacion de OpenVINO indica soporte para CPU, GPU y NPU, sin modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el modelo esta pensado para ejecutarse en dispositivos Intel mediante OpenVINO Runtime.
- Opciones de despliegue: OpenVINO Runtime (CPU, GPU, NPU), con compilacion del IR mediante `ov.Core().compile_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables de re-identificacion de personas.

## Limitaciones y advertencias

- La model card remite a la documentacion del modelo original `person-reidentification-retail-0277` en Open Model Zoo para conocer sus limitaciones; no se detallan en la informacion disponible.
- Al ser un modelo de re-identificacion de personas, su uso implica tratamiento de datos biometricos y puede estar sujeto a normativa de proteccion de datos; la propia model card incluye un aviso de derechos humanos de Intel.
- La cuantizacion INT8 puede introducir una perdida de precision en los embeddings frente al modelo FP32 original; no se proporcionan metricas que cuantifiquen esa perdida.
- El modelo requiere recortes de persona ya detectados y reescalados a 256x128; no incluye deteccion de personas.
- La compatibilidad esta restringida a OpenVINO 2026.5.0 o superior.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a un extractor de caracteristicas) ni restricciones adicionales de licencia mas alla de Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/person-reidentification-retail-0277-int8-ov
- Modelo original en Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/models/intel/person-reidentification-retail-0277/README.md
- Licencia del modelo original: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/LICENSE
- OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de cuantizacion de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/quantizing-models-post-training.html
- OpenVINO Runtime: https://docs.openvino.ai/2026/index.html
- Repositorio de OpenVINO: https://github.com/openvinotoolkit/openvino
- Repositorio de NNCF: https://github.com/openvinotoolkit/nncf
- IR FP32 oficial: https://storage.openvinotoolkit.org/repositories/open_model_zoo/2023.0/models_bin/1/person-reidentification-retail-0277/
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Instalacion de OpenVINO: https://docs.openvino.ai/install
