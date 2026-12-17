# ramithuh/idpfold2-webgpu

## Resumen

IDPFold2 WebGPU es un paquete de pesos cuantizados a INT8 del modelo IDPFold2, desarrollado por Junjie Zhu y colaboradores (con publicacion en Nature en 2026) y empaquetado para navegador por el usuario de Hugging Face `ramithuh`. El modelo resuelve la generacion de ensamblados conformacionales de proteinas intrinsecamente desordenadas (IDP), proteinas multidominio y complejos proteicos, prediciendo las coordenadas Cα de multiples conformaciones mediante un trunk de flow-matching con arquitectura MoE de 10 capas y sesgo de pares.

El repositorio contiene exclusivamente los pesos en formato INT8 divididos en 21 shards de hasta 16,3 MiB (317,9 MiB en total), pensados para ejecutarse en el navegador mediante WebGPU. El codificador ESM-2 650M necesario como entrada se aloja por separado en `ramithuh/esm2-650m-webgpu`. Su relevancia actual radica en que permite ejecutar inferencia de un modelo de plegamiento proteico de investigacion directamente en el cliente, sin servidor, con paridad numerica verificada frente a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Trunk de flow-matching con sesgo de pares, 10 capas, Mixture of Experts (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada dependiente de la longitud de la secuencia Cα; se han verificado L=40, L=80 y L=228) |
| Tipos de cuantizacion | INT8 simetrico por fila en matrices lineales 2D grandes; FP32 para normas, sesgos, router y registros |
| Idiomas soportados | no disponible (modelo de plegamiento proteico, no linguistico) |
| Licencia | CC BY 4.0 (pesos); MIT (codigo) |
| Formato de pesos | Shards INT8 con `manifest.json` (794/794 tensores exportados); checkpoint fuente `.pth` en Zenodo |

## Arquitectura y entrenamiento

IDPFold2 emplea un trunk de flow-matching de 10 capas con arquitectura Mixture of Experts y sesgo de pares, disenado para generar ensamblados conformacionales de proteinas mediante integracion iterativa (hasta 200 pasos reportados). La entrada proviene de un codificador ESM-2 650M alojado por separado, lo que permite cachear el codificador en el navegador entre distintas ejecuciones del modelo de plegamiento.

El checkpoint fuente es `IDPFold2_ema_0.999_260114.pth` (EMA con decaimiento 0,999), publicado en Zenodo con DOI `10.5281/zenodo.18239595` y SHA-256 `97d158a069336f26c774e2e814d9becdfedbad5c2de33a819881eadfedb856ce`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la exportacion a INT8 con cuantizacion simetrica por fila en las matrices lineales grandes, manteniendo FP32 en normas, sesgos, router y registros, lo que permite ejecutar el modelo en WebGPU con paridad numerica frente a PyTorch.

## Capacidades

- Generacion de ensamblados conformacionales de proteinas intrinsecamente desordenadas (IDP), proteinas multidominio y complejos proteicos.
- Prediccion de coordenadas Cα mediante flow-matching iterativo (configurable en numero de pasos, hasta 200 reportados).
- Ejecucion en navegador mediante WebGPU, sin servidor backend.
- Inferencia verificada en monomeros (Aβ40, L=40), multimeros (homodimero L=80) y complejos (4mvl, L=228).
- Cuantizacion INT8 con paridad numerica frente a PyTorch INT8 y FP32 (relRMS en el rango 5,6e-7 a 3,0e-6 en un paso).
- No es un modelo linguistico: no soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de ensamblados conformacionales de IDP en el navegador: un investigador puede cargar los shards INT8 y ejecutar la generacion de conformaciones de Aβ40 (L=40) en unos 3,66 s en un GB10 con Chromium/Vulkan, sin instalar dependencias locales.
- Analisis de complejos proteicos en clientes ligeros: para complejos como 4mvl (L=228) la inferencia completa de 200 pasos tarda unos 16,98 s en WebGPU, lo que permite explorar conformaciones desde un portatil con GPU integrada compatible con WebGPU.
- Integracion en aplicaciones web de divulgacion cientifica: al no requerir backend, el modelo puede incrustarse en demos interactivas que muestren ensembles conformacionales en tiempo real para proteinas pequenas.
- Validacion reproducible de resultados: la paridad numerica documentada (relRMS ~1e-6 en 1 paso, RMSD Cα ~1e-4 Å en 200 pasos frente a PyTorch INT8) permite usar el paquete como referencia de despliegue en WebGPU.
- Prototipado de pipelines de plegamiento en edge computing: util para escenarios donde no se puede enviar secuencias de proteinas a un servidor externo por motivos de confidencialidad.
- Cacheo compartido del codificador ESM-2: al alojar ESM-2 650M en un repositorio separado, multiples modelos pueden reutilizar el mismo codificador cacheado en el navegador, reduciendo el coste de carga en aplicaciones con varios modelos de plegamiento.

## Benchmarks y rendimiento

Paridad verificada en GB10 con Chromium Vulkan (INT8 WebGPU frente a PyTorch INT8 / FP32):

| Objetivo | relRMS 1 paso (INT8 / FP32) | RMSD Cα 200 pasos (INT8 / FP32) | Latencia WebGPU GB10 |
|---|---|---|---|
| Aβ40 (L=40, monomero) | 3,0e-6 / 7,4e-3 | 1,3e-5 Å / 0,040 Å | 3,66 s (18,3 ms/paso) |
| Homodimero (L=80, multimero) | 5,6e-7 / 1,8e-3 | 4,0e-4 Å / 0,252 Å | 5,72 s (28,6 ms/paso) |
| 4mvl (L=228, multimero) | 6,2e-7 / 3,3e-3 | 1,8e-4 Å / 0,126 Å | 16,98 s (84,9 ms/paso) |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos de plegamiento (por ejemplo, AlphaFold, ESMFold o IDPFold original) en metricas como TM-score, lDDT o RMSD frente a estructuras experimentales.

## Requisitos de hardware

- VRAM estimada: los shards INT8 suman 317,9 MiB, por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de memoria dedicada o compartida, asumiendo que el codificador ESM-2 650M se carga aparte.
- GPU recomendadas: el autor ha verificado ejecucion en GB10 con Chromium/Vulkan. Cualquier GPU compatible con WebGPU (integrada o dedicada) deberia poder ejecutar el modelo, aunque no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: si, dado el tamano reducido de los pesos en INT8 (317,9 MiB), aunque no se dispone de mediciones en tarjetas concretas como RTX 4090 o similares.
- Opciones de despliegue: WebGPU en navegador (Chromium/Vulkan verificado); el codigo fuente del port esta en `ramithuh/denovo-webgpu-models`. No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 18,3 ms/paso para L=40, 28,6 ms/paso para L=80 y 84,9 ms/paso para L=228 en GB10 con WebGPU (200 pasos en 3,66 s, 5,72 s y 16,98 s respectivamente).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos frente a otros modelos de plegamiento proteico (IDPFold original, AlphaFold, ESMFold, Boltz u otros). La unica comparativa disponible es la paridad numerica frente a la implementacion PyTorch del propio IDPFold2, ya recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El repositorio contiene solo pesos cuantizados a INT8; no incluye codigo de inferencia, tokenizador ni el codificador ESM-2 650M, que debe obtenerse por separado en `ramithuh/esm2-650m-webgpu`.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues.
- La paridad numerica solo se ha verificado en GB10 con Chromium/Vulkan; el comportamiento en otras GPU o navegadores no esta documentado.
- La cuantizacion INT8 introduce pequenas desviaciones frente a FP32 (relRMS de hasta 7,4e-3 en un paso y RMSD Cα de hasta 0,252 Å en 200 pasos para el homodimero), que deben tenerse en cuenta en aplicaciones sensibles a la precision estructural.
- La licencia CC BY 4.0 de los pesos permite uso comercial con atribucion, pero exige citar la publicacion original (Zhu et al., Nature 2026). El codigo asociado tiene licencia MIT.
- No se dispone de informacion sobre sesgos, dominios de aplicacion no cubiertos ni limitaciones de longitud de secuencia maxima.
- El modelo esta orientado a investigacion en plegamiento proteico; su uso en contextos clinicos o de diseno de farmacos requeriria validacion adicional no documentada.

## Enlaces

- Hugging Face (pesos INT8 WebGPU): https://huggingface.co/ramithuh/idpfold2-webgpu
- Codificador ESM-2 650M WebGPU: https://huggingface.co/ramithuh/esm2-650m-webgpu
- Checkpoint fuente en Zenodo: https://doi.org/10.5281/zenodo.18239595
- Codigo original IDPFold2: https://github.com/Junjie-Zhu/IDPFold2
- Port WebGPU: https://github.com/ramithuh/denovo-webgpu-models
- Publicacion: Zhu, J., von Bülow, S., Liu, H., Lindorff-Larsen, K. & Chen, H.-F. *Conformational ensemble prediction for multidomain proteins and complexes.* Nature (2026). https://doi.org/10.1038/s41586-026-11440-4
