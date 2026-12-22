# OpenVINO/face-reidentification-retail-0095-fp16-ov

## Resumen

face-reidentification-retail-0095-fp16-ov es un modelo de extraccion de caracteristicas faciales (re-identificacion y verificacion de rostros) desarrollado por Intel y distribuido a traves de OpenVINO y del Open Model Zoo. No es un modelo generativo ni un LLM: se trata de una red convolucional de vision que, dada una recorte facial BGR de 128x128 pixeles, produce un embedding de 256 dimensiones que permite comparar identidades mediante similitud coseno sobre vectores normalizados en L2.

El modelo resuelve el problema de verificar si dos imagenes de rostro pertenecen a la misma persona, algo util en control de acceso, analitica de video y sistemas de reconocimiento biométrico. Esta version concreta es la conversion del modelo original FP32 del Open Model Zoo a formato OpenVINO IR (Intermediate Representation) con pesos comprimidos a FP16, pensada para inferencia de baja latencia en CPU, GPU y NPU de Intel.

Su relevancia practica radica en que ofrece un pipeline de re-identificacion listo para produccion sobre hardware Intel sin necesidad de GPU dedicada, integrandose con el runtime de OpenVINO 2026.5.0 o superior y con detectores de rostro como face-detection-0206.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) de extraccion de caracteristicas faciales; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x3x128x128) |
| Tipos de cuantizacion | FP16 (pesos comprimidos); el modelo original existe en FP32 en el Open Model Zoo |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml y .bin) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de vision disenada para extraer un descriptor facial de 256 dimensiones a partir de un recorte de rostro de 128x128 pixeles en formato BGR con valores 0-255 y layout NCHW en float32. La salida es un vector que debe normalizarse en L2 antes de comparar dos rostros mediante similitud coseno. La arquitectura interna exacta (capas, bloques y numero de parametros) no se detalla en la informacion proporcionada.

No se dispone de datos sobre el conjunto de entrenamiento, el numero de tokens o imagenes empleadas, ni sobre el uso de tecnicas de ajuste fino o metric learning especificas. El modelo procede del Open Model Zoo de Intel, donde se publica como face-reidentification-retail-0095; esta version es una conversion directa del IR FP32 oficial a FP16 para reducir el tamano y acelerar la inferencia en hardware Intel.

## Capacidades

- Extraccion de embeddings faciales de 256 dimensiones a partir de recortes de 128x128 pixeles.
- Verificacion de identidad (1:1) y re-identificacion (1:N) mediante similitud coseno entre embeddings normalizados en L2.
- Inferencia en CPU, GPU y NPU de Intel a traves de OpenVINO Runtime.
- Integracion con detectores de rostro del Open Model Zoo, como face-detection-0206, para construir pipelines completos de deteccion y reconocimiento.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agentes ni soporte multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Control de acceso biometrico: el modelo compara el embedding del rostro capturado con una galeria de empleados y concede o deniega el acceso segun la similitud coseno, con inferencia en CPU de bajo coste.
- Analitica de video en retail: se detectan rostros con face-detection-0206 y se extraen embeddings para contar visitantes recurrentes o medir tiempos de permanencia sin almacenar imagenes identificables.
- Verificacion de identidad en quioscos: se compara el rostro del usuario con la foto de su documento de identidad en un dispositivo con NPU Intel, manteniendo los datos en el borde.
- Deduplicacion de galerias fotograficas: se generan embeddings de todos los rostros de un archivo y se agrupan por similitud para eliminar duplicados o etiquetar personas.
- Seguridad perimetral en el borde: el modelo se despliega en camaras o gateways con CPU Intel para alertar de la presencia de personas en listas de vigilancia, con latencia baja y sin enviar video a la nube.
- Autenticacion en aplicaciones de banca o RRHH: se usa como segundo factor biometrico tras la contrasena, comparando el embedding en vivo con el registro previo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de vision pequeno en FP16 y ejecutarse habitualmente en CPU o NPU, el consumo de memoria es reducido, pero no se especifica una cifra concreta.
- GPU recomendadas: no se detallan modelos concretos; el modelo es compatible con GPU y NPU de Intel a traves de OpenVINO Runtime.
- Cabe en GPU consumer: si, en principio cualquier GPU Intel compatible con OpenVINO, aunque no se proporcionan cifras de memoria.
- Opciones de despliegue: OpenVINO Runtime 2026.5.0 o superior (CPU, GPU, NPU), con Python mediante `openvino` y `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| face-reidentification-retail-0095-fp16-ov | no disponible | no aplica (entrada 128x128) | no disponible | Apache 2.0 | Hugging Face (OpenVINO) |
| face-reidentification-retail-0095 (FP32 original) | no disponible | no aplica (entrada 128x128) | no disponible | Apache 2.0 | Open Model Zoo (Intel) |
| face-detection-0206 | no disponible | no aplica | no disponible | Apache 2.0 | Open Model Zoo (Intel) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no incluye alineacion facial; para mejores resultados se recomienda alinear los rostros con cinco puntos de referencia (ojos, punta de nariz y comisuras de la boca) antes de la inferencia.
- Los recortes de ejemplo del detector pueden degradar la precision si no estan bien alineados o si el rostro aparece con oclusiones o angulos extremos.
- No se dispone de informacion sobre sesgos demograficos, robustez ante cambios de iluminacion o rendimiento en distintos grupos de edad y etnia.
- Riesgo de falsos positivos y falsos negativos en la comparacion por similitud coseno; el umbral debe calibrarse para cada aplicacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de reconocimiento facial esta sujeto a normativa de proteccion de datos (RGPD en la UE) y a las directrices de derechos humanos de Intel.
- La version FP16 puede introducir una ligera perdida de precision frente al modelo FP32 original; si se requiere maxima exactitud, debe evaluarse el IR FP32.
- El modelo requiere OpenVINO 2026.5.0 o superior; versiones anteriores pueden no ser compatibles con el IR proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/face-reidentification-retail-0095-fp16-ov
- Modelo original en Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/models/intel/face-reidentification-retail-0095/README.md
- Repositorio Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo
- Pesos FP32 originales: https://storage.openvinotoolkit.org/repositories/open_model_zoo/2023.0/models_bin/1/face-reidentification-retail-0095/
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio de OpenVINO: https://github.com/openvinotoolkit/openvino
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Instalacion de OpenVINO: https://docs.openvino.ai/install
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
