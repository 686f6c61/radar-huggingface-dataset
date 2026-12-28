# stdlogits/drowse-web-gemma3-1b-pt

## Resumen

`stdlogits/drowse-web-gemma3-1b-pt` es un artefacto para navegador derivado de `google/gemma-3-1b-pt`, el modelo base de 1.000 millones de parametros de la familia Gemma 3 de Google. Lo publica el usuario `stdlogits` como pieza central de drowse.ai, una aplicacion que ejecuta el modelo en el dispositivo mediante WebGPU, lee sus activaciones internas durante la generacion y permite orientar o "dirigir" la salida en tiempo real. No es un checkpoint de Transformers al uso: el repositorio contiene pesos cuantizados, el tokenizador y un paquete de geometria ("core geometry pack") con estadisticas neutras y variedades conceptuales por contexto.

La relevancia es doble. Por un lado, demuestra un flujo de trabajo de interpretabilidad en el navegador: el modelo se ejecuta con el motor WebGPU propio `melatonin` y se instrumenta con lentes R, S y de unidades que viven en un repositorio separado (`stdlogits/drowse-web-gemma3-1b-pt-instruments`). Por otro, sirve como caso de estudio de redistribucion cuantizada con licencias mixtas: los pesos derivan de Gemma 3 (licencia propia de Google) pero el autor aplica una licencia `mixed-artifact-licenses` por componente, documentada en `LICENSES.md`.

El modelo es de completado puro (base, sin ajuste de instrucciones), con una ventana de contexto declarada de 2.048 tokens, pesos en cuantizacion 4 bits `q4f32_1` (computo en float32) y un tamano de repositorio de 0,8 GB. Su uso previsto esta ligado a la aplicacion drowse.ai, no a un pipeline generico de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-1b-pt); no se detalla en la informacion disponible |
| Parametros totales | 1.000 millones (modelo base google/gemma-3-1b-pt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (segun el repositorio de drowse) |
| Tipos de cuantizacion | q4f32_1: pesos de 4 bits con computo en float32 (cuantizacion de MLC LLM) |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencias por componente; ver LICENSES.md). El modelo base google/gemma-3-1b-pt tiene licencia propia de Google |
| Formato de pesos | Artefactos de navegador para el motor melatonin (MLC LLM); no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura ni el proceso de entrenamiento de forma propia: es una redistribucion cuantizada de `google/gemma-3-1b-pt`, fijada a una revision concreta del repositorio original (`fcf18a2a879aab110ca39f8bffbccd5d49d8eb29`). Los pesos `q4f32_1` son la cuantizacion de 4 bits de MLC LLM del modelo fuente, que el motor `melatonin` lee tal cual se publican. No hay informacion disponible en el repositorio sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica del artefacto no esta en el modelo sino en el andamiaje que lo acompana: el paquete de geometria central (estadisticas neutras y variedades conceptuales por defecto para cada contexto) se ajusta sobre melatonin mediante el script `webui/scripts/build-hosted-whitener.mjs` del repositorio `stdlogits/drowse.ai`, y el archivo `hosted-pack-artifacts.json` enumera sus ficheros con sus digests. Las lentes R, S y de unidades se distribuyen por separado en `stdlogits/drowse-web-gemma3-1b-pt-instruments`. Todo ello apunta a un uso de interpretabilidad y control de activaciones en el navegador, no a un ajuste fino del modelo.

## Capacidades

- Generacion de texto en modo completado puro (modelo base, sin ajuste de instrucciones ni formato de chat).
- Lectura de activaciones internas durante la generacion, con lentes R y S y lentes de unidades disponibles en el repositorio de instrumentos.
- Direccionamiento ("steering") de la generacion en tiempo real gracias a las variedades conceptuales del paquete de geometria.
- Ejecucion local en navegador mediante WebGPU con el motor melatonin.
- Verificacion de integridad: la aplicacion drowse.ai fija cada descarga a una revision inmutable y comprueba el SHA-256 de cada fichero.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Interpretabilidad educativa en el navegador: cargar el modelo en drowse.ai y observar las lentes R y S mientras se genera texto, para estudiar que direcciones de activacion se asocian a un concepto. Es adecuado porque el paquete de geometria y las lentes estan disenados especificamente para ese flujo.
- Experimentos de steering de conceptos: usar las variedades conceptuales por defecto para ampliar o suprimir un concepto durante la generacion y comparar salidas con y sin intervencion, sin necesidad de infraestructura de GPU.
- Prototipado de demos interactivas de IA local: integrar el modelo en una pagina web con WebGPU para mostrar generacion de texto completamente en el cliente, con verificacion de integridad por SHA-256.
- Auditoria de artefactos y cadena de custodia: utilizar `hosted-pack-artifacts.json` y los digests para reproducir el empaquetado del paquete de geometria y comprobar que los pesos corresponden a la revision fijada de google/gemma-3-1b-pt.
- Investigacion de tecnicas de cuantizacion: comparar el comportamiento del modelo base con su version `q4f32_1` de MLC LLM en tareas de completado cortas (hasta 2.048 tokens) para medir el impacto de la cuantizacion de 4 bits con computo en float32.
- Benchmarking de motores WebGPU: usar el par modelo + melatonin como carga de trabajo reproducible para medir latencia y throughput en distintos navegadores y GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB en disco; con pesos de 4 bits y computo en float32 la huella en memoria es del orden de 1 GB o algo superior, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecutarse via WebGPU en el navegador, por lo que depende del soporte WebGPU del navegador y del sistema.
- GPU de consumo: al tratarse de un modelo de 1.000 millones de parametros en 4 bits, es razonable esperar que quepa en GPUs de consumo con WebGPU, pero no se documentan modelos concretos.
- Opciones de despliegue: motor melatonin (WebGPU) a traves de drowse.ai; el formato es de MLC LLM, por lo que no es un checkpoint directo de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-1b-pt | 1.000 M | 2.048 tokens | q4f32_1 (4 bits) | mixed-artifact-licenses | Artefactos WebGPU via drowse.ai |
| google/gemma-3-1b-pt | 1.000 M | no disponible en esta ficha | Pesos originales | Licencia de Google | Hugging Face (revision fijada) |
| stdlogits/drowse-web-gemma3-1b-pt-instruments | no aplica (lentes y paquete de unidades) | no aplica | no aplica | no disponible | Hugging Face |

La comparativa directa con otras familias de 1.000 millones de parametros no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base original es el empaquetado para WebGPU y el paquete de geometria para interpretabilidad; frente al repositorio de instrumentos, este contiene los pesos, el tokenizador y el paquete de geometria central, mientras aquel contiene las lentes.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde a formatos de chat ni a instrucciones del sistema de forma fiable; su uso previsto es el completado de texto.
- Ventana de contexto limitada a 2.048 tokens, muy inferior a la de otros modelos de la familia Gemma 3.
- No es un checkpoint de Transformers: no puede cargarse con `AutoModelForCausalLM` ni con pipelines estandar; requiere melatonin o una conversion previa.
- La licencia `mixed-artifact-licenses` impone condiciones por componente; hay que revisar `LICENSES.md` antes de cualquier uso comercial. Los pesos derivan de google/gemma-3-1b-pt y estan sujetos, como minimo, a la licencia de Gemma 3.
- Riesgo de alucinacion propio de un modelo de 1.000 millones de parametros en modo completado; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no documentados en el repositorio.
- Popularidad muy baja (8 descargas, 0 likes en el momento de la consulta) y autor individual, lo que limita el soporte y la validacion independiente.
- El uso esta pensado para drowse.ai, que fija revisiones y verifica SHA-256; descargar los ficheros sueltos sin ese mecanismo elimina la garantia de integridad.
- No hay datos publicados de sesgos, latencia ni requisitos de hardware concretos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt
- Repositorio de instrumentos (lentes R, S y unidades): https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt-instruments
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt/tree/fcf18a2a879aab110ca39f8bffbccd5d49d8eb29
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio de drowse.ai: https://github.com/stdlogits/drowse.ai
- Motor melatonin (WebGPU): https://github.com/stdlogits/melatonin
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt/blob/main/LICENSES.md
