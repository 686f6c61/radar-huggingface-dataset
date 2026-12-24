# UGREENDEV/RK182X-DEPTH-DA3-BASE

## Resumen

RK182X-DEPTH-DA3-BASE es una conversion a formato RKNN del modelo de estimacion de profundidad monocular depth-anything/DA3-BASE, publicada por UGREENDEV para su despliegue sobre los aceleradores NPU Rockchip RK1820 y RK1828. El repositorio no contiene los pesos originales sin modificar, sino artefactos derivados generados con RKNN Toolkit y pensados para ejecutarse con RKNN Runtime v1.1.0 sobre el hardware objetivo.

La ficha del repositorio se publica bajo el identificador UGREENDEV/RK182X-DEPTH-DA3-BASE, aunque la model card interna denomina al artefacto DEPTH-DA3-BASE-T20. La unica configuracion disponible es DA3-BASE-280x280-fp16-8-1view, que fija una resolucion de entrada de 280x280 pixeles, cuantizacion fp16 y uso de 8 nucleos NPU. El tamano total del repositorio es de 0,2 GB.

Su relevancia radica en que permite llevar un modelo de profundidad monocular de la familia Depth Anything 3 a dispositivos embebidos con NPU Rockchip, un escenario habitual en robotica, camaras inteligentes y sistemas de vision en el borde donde no es viable ejecutar el modelo en GPU. La informacion disponible no detalla parametros, contexto ni datos de entrenamiento del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base depth-anything/DA3-BASE; artefacto convertido a RKNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision para estimacion de profundidad) |
| Tipos de cuantizacion | fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (artefactos derivados; runtime RKNN v1.1.0) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base depth-anything/DA3-BASE en la documentacion proporcionada. El repositorio describe unicamente el proceso de conversion: los pesos originales del modelo Depth Anything 3 Base se transforman mediante RKNN Toolkit a un grafo RKNN optimizado para los chips RK1820 y RK1828, con una configuracion concreta de 280x280 de resolucion de entrada, precision fp16 y reparto en 8 nucleos NPU.

Tampoco se documentan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si el modelo base empleo tecnicas de ajuste como RLHF o DPO. El repositorio incluye un fichero NOTICE con la atribucion y las modificaciones de conversion, y ficheros SHA256SUMS para verificar la integridad de los artefactos.

## Capacidades

- Estimacion de profundidad monocular a partir de una unica imagen (single-image depth estimation), segun se indica explicitamente en la seccion de compatibilidad y limitaciones.
- Inferencia acelerada en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Ejecucion con resolucion de entrada fija de 280x280 pixeles en la unica configuracion publicada.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general ni multilingues; el pipeline declarado es depth-estimation.

## Casos de uso

- Robotica movil en el borde: el modelo puede estimar mapas de profundidad por fotograma en un robot equipado con RK1820 o RK1828, alimentando modulos de evitacion de obstaculos o navegacion reactiva sin depender de GPU.
- Camaras inteligentes y videovigilancia: integrado en el pipeline de captura de un dispositivo con NPU Rockchip, permite generar profundidad para segmentacion de primer plano o deteccion de intrusiones con bajo consumo.
- Drones y vehiculos no tripulados de bajo coste: la estimacion monocular de profundidad a 280x280 es suficiente para tareas de seguimiento de terreno o mantenimiento de distancia en plataformas embebidas.
- Realidad aumentada en dispositivos empotrados: la profundidad por imagen facilita la colocacion de elementos virtuales y la oclusion basica en gafas o pantallas con NPU Rockchip.
- Escaneo 3D de proximidad: combinando la estimacion de profundidad por fotograma con el movimiento de la camara se pueden generar nubes de puntos aproximadas en aplicaciones de medicion o inspeccion.
- Automatizacion industrial: inspeccion de piezas o control de presencia en cintas transportadoras usando la profundidad como senal auxiliar para separar objetos del fondo en entornos con iluminacion variable.
- Prototipado de vision en el borde: permite validar flujos de percepcion 3D en hardware Rockchip antes de invertir en plataformas con GPU o NPU de mayor prestacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1820 o RK1828, con RKNN Runtime v1.1.0 y driver compatible (verificable con `rknn-smi -v`).
- VRAM estimada: no disponible; el despliegue es sobre NPU embebida, no sobre GPU.
- GPU recomendadas: no aplica; el artefacto RKNN no esta pensado para ejecucion en GPU.
- Compatibilidad con GPU de consumo: no disponible para este artefacto; para ejecutar el modelo base depth-anything/DA3-BASE habria que usar los pesos originales, no incluidos aqui.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre los chips soportados; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Integridad: verificar los ficheros con `sha256sum -c SHA256SUMS` dentro del directorio de configuracion antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-DEPTH-DA3-BASE | no disponible | no aplica (vision) | no disponible | Apache 2.0 | Hugging Face, artefacto RKNN para RK1820/RK1828 |
| depth-anything/DA3-BASE (modelo base) | no disponible | no aplica (vision) | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| Otras alternativas de depth-estimation monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos comparables.

## Limitaciones y advertencias

- Solo se soporta estimacion de profundidad de una unica imagen; no hay soporte multi-vista en esta configuracion.
- El artefacto esta restringido a los chips RK1820 y RK1828; no es portable a otras NPU ni a GPU sin reconversion.
- Es obligatorio usar la version correspondiente de RKNN Runtime y driver; comprobar la version en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Los ficheros de un directorio de configuracion deben usarse conjuntamente; mezclar configuraciones puede producir resultados incorrectos.
- Los artefactos son derivados convertidos de los pesos originales, no pesos sin modificar, y siguen sujetos a la licencia Apache 2.0 del modelo base y a las restricciones de uso del NOTICE.
- Las licencias de RKNN Toolkit y RKNN Runtime tambien aplican; las librerias de runtime no se incluyen en el paquete.
- La resolucion fija de 280x280 puede limitar la precision en escenas con detalles finos o campos de vision amplios.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo de vision, el riesgo principal es la imprecision en la estimacion de profundidad.
- Uso comercial: permitido bajo Apache 2.0, siempre que se cumplan las condiciones de atribucion del NOTICE y las licencias del runtime de Rockchip.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-DEPTH-DA3-BASE
- Modelo base: https://huggingface.co/depth-anything/DA3-BASE
- Documentacion de la configuracion (ingles): DA3-BASE-280x280-fp16-8-1view/README.md dentro del repositorio
- Documentacion de la configuracion (chino): DA3-BASE-280x280-fp16-8-1view/README_CN.md dentro del repositorio
- Licencia del modelo base: LICENSE dentro del repositorio
- Atribucion y modificaciones de conversion: NOTICE dentro del repositorio
- Sumas de verificacion: DA3-BASE-280x280-fp16-8-1view/SHA256SUMS dentro del repositorio
