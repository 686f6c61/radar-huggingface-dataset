# ztf210/alpr

## Resumen

ALPR v3.1 es un sistema de deteccion y lectura automatica de matriculas (ALPR, por sus siglas en ingles) publicado por el usuario ztf210 en Hugging Face. No es un modelo de lenguaje, sino un par de redes neuronales de vision por computador empaquetadas en formato ONNX: un detector de matriculas de 384x640 y un lector de recortes de 64x128, acompanados de un fichero de alfabeto JSON. El repositorio incluye el script `plates.py`, que procesa fotos, videos y flujos de camara.

El objetivo practico es el reconocimiento de matriculas en entornos con recursos limitados: el README documenta ejecucion en CPU con ONNX Runtime, en NPU DEEPX DX-M1 mediante el wheel `dx_engine` y en Raspberry Pi 5, ademas de una variante con OpenVINO. La version 3.1 introduce cambios en el entrenamiento del detector (uso de los limites completos de la matricula) y en el lector (recortes de tamanos variables), con mejoras modestas pero consistentes frente a la version 2 en los conjuntos de evaluacion reportados.

La relevancia actual radica en su empaquetado ligero (repositorio de 0,1 GB), su soporte para aceleradores de borde y una licencia AGPL-3.0 que condiciona su uso en productos cerrados. Las metricas publicadas cubren recortes de 75 paises y fotos de 29 paises, aunque no se ha medido la precision de la variante DX-M1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolutional para deteccion y lectura de matriculas (dos modelos complementarios); detalles de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision); tamanos de entrada 384x640 (detector) y 64x128 (lector) |
| Tipos de cuantizacion | No disponible; pesos ONNX y DXNN (compilados para NPU) |
| Idiomas soportados | No disponible como idioma del modelo; evaluado con matriculas de 75 paises en recortes y 29 paises en fotos completas |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (CPU y OpenVINO) y DXNN (DEEPX DX-M1) |

Ficheros incluidos:

| Dispositivo | Detector | Lector | Alfabeto |
|---|---|---|---|
| CPU | `alpr-v3.1-detector-384x640.onnx` | `alpr-v3.1-reader-64x128.onnx` | `alpr-v3.1-alphabet.json` |
| DX-M1 | `alpr-v3.1-detector-384x640-dxm1.dxnn` | `alpr-v3.1-reader-64x128-dxm1.dxnn` | `alpr-v3.1-alphabet.json` |

## Arquitectura y entrenamiento

La solucion sigue un esquema en dos etapas: un detector que localiza las matriculas en la imagen completa (entrada de 384x640) y un lector que transcribe el texto de cada recorte (entrada de 64x128). Ambos modelos se distribuyen como grafo ONNX para CPU o como DXNN compilado para la NPU DEEPX DX-M1. La documentacion no detalla el numero de capas, parametros ni la familia concreta de red de cada etapa.

En cuanto al entrenamiento, la model card indica que la version 3.1 emplea los limites completos de la matricula para entrenar el detector, mientras que el lector se entrena con recortes de tamanos variables. El script lee cada rectangulo detectado sin margen adicional. El detector original se entreno con las fotos de OpenALPR, y el subconjunto de baja luminosidad de la evaluacion contiene matriculas chinas. No se informa del numero de tokens (no aplica), del tamano del dataset, de la composicion completa ni de tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Deteccion de matriculas en fotos, videos (con muestreo configurable mediante `--every`) y flujos de camara.
- Lectura del texto completo de la matricula con un alfabeto configurable (`alpr-v3.1-alphabet.json`).
- Cobertura multirregional: el lector se evaluo con recortes de 75 paises y el pipeline completo con fotos de 29 paises.
- Ejecucion en CPU mediante ONNX Runtime.
- Aceleracion con OpenVINO mediante `--device openvino` tras instalar el paquete `openvino`.
- Aceleracion en NPU DEEPX DX-M1 usando el wheel `dx_engine`; el script usa la NPU por defecto si esa dependencia esta instalada.
- Despliegue en Raspberry Pi 5 con DX-M1.
- Modo de lectura sin margen adicional sobre los rectangulos detectados.

## Casos de uso

- Control de acceso a aparcamientos: el pipeline procesa cada fotograma de una camara y compara la matricula leida con una lista de autorizados. Los modelos ONNX de entrada fija (384x640 y 64x128) están pensados para ejecutarse de forma continua en hardware de bajo consumo.
- Peajes o vias de paso con Raspberry Pi 5: con la NPU DX-M1, el par detector-lector puede ejecutarse en un dispositivo de borde sin depender de la nube, evitando enviar imagenes de vehiculos a servicios externos.
- Revision de flotas y vehiculos de empresa: procesado por lotes de fotos con `python plates.py photo.jpg` para contrastar matriculas registradas frente a las detectadas en imagenes de inventario.
- Analisis de video grabado: `python plates.py video.mp4 --every 3` permite muestrear cada tres fotogramas y extraer matriculas de grabaciones de trafico sin procesar todo el material.
- Auditoria de matrices a nivel municipal: el soporte de un alfabeto JSON configurable y la cobertura reportada en matriculas de 75 paises permiten adaptar el lector a regiones concretas.
- Prototipado e investigacion en vision por computador: la distribucion en ONNX facilita la integracion con ONNX Runtime o OpenVINO en pipelines de experimentacion y la comparacion con otros detectores.
- Entornos con iluminacion deficiente: la evaluacion incluye el subconjunto de baja luminosidad de CCPD DB, donde v3.1 obtiene 191/215, lo que da una referencia concreta para escenarios nocturnos o con poca luz.

## Benchmarks y rendimiento

La model card reporta aciertos exactos del texto completo de la matricula, con identicas condiciones de evaluacion para v2 y v3.1:

| Prueba | V2 | V3.1 |
|---|---:|---:|
| Lector sobre recortes suministrados de 75 paises | 52.777 / 54.084 | 52.781 / 54.084 |
| Fotos completas de 29 paises | 2.822 / 3.073 | 2.842 / 3.073 |
| Fotos de EE. UU. (OpenALPR) | 148 / 222 | 189 / 222 |
| Iluminacion mixta (CCPD DB) | 255 / 311 | 263 / 311 |
| Subconjunto con poca luz de CCPD DB | 186 / 215 | 191 / 215 |

No se han publicado resultados de benchmarks adicionales ni mediciones de la precision en DX-M1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB; la memoria de trabajo depende del motor (ONNX Runtime, OpenVINO o `dx_engine`) y no se documenta.
- GPU recomendadas: no se especifican. El material solo menciona CPU, OpenVINO y la NPU DEEPX DX-M1.
- Compatibilidad con GPU de consumidor: no documentada explicitamente; OpenVINO puede ejecutar en hardware Intel.
- Opciones de despliegue: ONNX Runtime en CPU, OpenVINO (`--device openvino`) y NPU DEEPX DX-M1 con el wheel `dx_engine` de `/usr/share/libdxrt-bin/python/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Hardware de borde documentado: Raspberry Pi 5 con DX-M1; seleccion de CPU explicita con `--device cpu`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | ALPR v3.1 (ztf210) | Alternativas |
|---|---|---|
| Tipo de tarea | Deteccion y lectura de matriculas | No disponible en la informacion proporcionada |
| Licencia | AGPL-3.0 | No disponible |
| Formatos | ONNX, DXNN | No disponible |
| Precisión reportada | 2.842/3.073 en fotos de 29 paises; 189/222 en OpenALPR | No disponible |
| Hardware de borde | CPU, OpenVINO, DX-M1, Raspberry Pi 5 | No disponible |

Los conjuntos de referencia citados (OpenALPR y CCPD DB) son los puntos de comparacion publicos mas evidentes para este tipo de sistema, pero la informacion disponible no incluye metricas de modelos competidores concretos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en productos o servicios de red exige liberar el codigo fuente correspondiente bajo la misma licencia; condiciona el uso comercial cerrado.
- Repositorio sin descargas ni "likes" registrados en el momento de la consulta; no hay senales de validacion independiente.
- La precision en DX-M1 no se ha medido, por lo que el rendimiento en la NPU no esta verificado.
- Las metricas de v3.1 se usaron para seleccionar el modelo, lo que introduce un posible sesgo de seleccion en los resultados reportados.
- El detector original se entreno con fotos de OpenALPR, conjunto que tambien aparece en la evaluacion; la generalizacion fuera de los paises cubiertos es una incognita.
- No se documentan sesgos, tasas de falsos positivos por region, ni comportamiento con matriculas danadas, parcialmente ocultas o inclinadas.
- Restricciones legales y de privacidad en la captura y almacenamiento de matriculas no se abordan en la model card.
- El lector requiere el fichero `alpr-v3.1-alphabet.json` y el alfabeto adecuado al pais; un alfabeto incorrecto degrada la transcripcion.
- Compatibilidad de Python requerida para el wheel `dx_engine`: hay que instalar la version que coincida con el interprete; no se detallan las versiones soportadas.
- Requisitos de dependencias no detallados en la model card (`requirements.txt` se menciona pero no se incluye su contenido en la informacion disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ztf210/alpr
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
