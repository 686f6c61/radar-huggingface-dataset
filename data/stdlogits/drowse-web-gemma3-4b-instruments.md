# stdlogits/drowse-web-gemma3-4b-instruments

## Resumen
drowse-web-gemma3-4b-instruments es un repositorio de artefactos para navegador, desarrollado por stdlogits, que complementa la carga principal de drowse para Gemma 3 4B (stdlogits/drowse-web-gemma3-4b). No es un modelo entrenado nuevo ni un checkpoint de Transformers, sino un paquete de instrumentos de interpretabilidad (lentes R y S, unidades de neuronas y cabezas de atencion, y caracteristicas de Gemma Scope 2) empaquetado para ejecutarse en WebGPU.

El objetivo es facilitar el analisis de las activaciones internas de Gemma 3 4B desde el navegador: las lentes R y S leen, respectivamente, lo que un vector dispone al modelo a decir y que tokens de entrada parece haber leido; las unidades recogen lecturas y contrastes por capa para neuronas y cabezas de atencion; las caracteristicas de Gemma Scope 2 proceden del autoencoder disperso de Google DeepMind para el residual stream tras la capa 17 (16k caracteristicas).

Es relevante porque permite investigar interpretabilidad de un LLM de 4B directamente en WebGPU sin necesidad de infraestructura de servidor, aunque requiere instalarlo a traves de drowse.ai y no funciona como modelo autonomo en pipelines estandar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: artefactos de interpretabilidad (lentes y unidades) sobre Gemma 3 4B; incluye caracteristicas de un SAE Gemma Scope 2 |
| Parametros totales | No disponible (el modelo base subyacente es Gemma 3 4B; el repositorio pesa 4,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mixed-artifact-licenses (licencias por componente; ver LICENSES.md) |
| Formato de pesos | Safetensors (artefactos para navegador, no checkpoint de Transformers) |

## Arquitectura y entrenamiento
El repositorio contiene artefactos derivados de Gemma 3 4B orientados a interpretabilidad. Las lentes R y S son ajustes propios de drowse sobre las activaciones del modelo; las unidades recogen lecturas y contrastes por capa para neuronas y cabezas de atencion, ligadas a esas lentes y a las estadisticas neutras del paquete principal. Ademas, se repaquetea sin cambios el autoencoder disperso Gemma Scope 2 de Google DeepMind correspondiente a `resid_post/layer_17_width_16k_l0_medium` (16k caracteristicas).

Las lentes se ajustaron sobre el corpus FineWeb-Edu (`sample-10BT` en la revision `87f09149`). Cada paquete de lentes y unidades incluye un `ATTRIBUTION.md` que acredita el corpus y un manifiesto con el corpus exacto y su hash. Los paquetes contienen matrices ajustadas y estadisticas, no texto del corpus. No se especifican detalles de RLHF, DPO ni de entrenamiento del modelo base en la informacion disponible.

## Capacidades
- Lectura de lentes R: identificar que un vector de activacion dispone al modelo a decir.
- Lectura de lentes S: identificar que tokens de entrada parece haber leido el modelo.
- Analisis de unidades: lecturas y contrastes por capa de neuronas y cabezas de atencion.
- Exploracion de caracteristicas del SAE Gemma Scope 2 (16k caracteristicas) en el residual stream tras la capa 17.
- Ejecucion en navegador mediante WebGPU a traves de la aplicacion drowse.ai.
- Verificacion de integridad: descargas fijadas a una revision inmutable del repositorio con comprobacion del digest SHA-256 de cada fichero.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues por si mismo: es un paquete de instrumentos para el modelo base subyacente.

## Casos de uso
- Analisis de interpretabilidad en navegador: un investigador carga los paquetes en drowse.ai para inspeccionar activaciones de Gemma 3 4B sin levantar servidores GPU, gracias a ejecucion WebGPU y a las lentes preajustadas.
- Exploracion de neuronas y cabezas de atencion: las unidades permiten comparar lecturas y contrastes por capa para localizar componentes asociados a conductas concretas del modelo.
- Visualizacion de caracteristicas del SAE: el paquete Gemma Scope 2 (16k caracteristicas, capa 17) permite inspeccionar que caracteristicas del residual stream se activan en una entrada dada.
- Revision de hipotesis sobre tokens leidos: la lente S permite contrastar que tokens de entrada "ve" el modelo en un contexto determinado, util en depuracion de prompts y evaluacion de atencion.
- Docencia y demostraciones: instalacion desde el catalogo de drowse.ai con verificacion SHA-256 para ensenar interpretabilidad en un navegador de forma reproducible.
- Auditaria de reproducibilidad: los manifiestos registran el corpus FineWeb-Edu exacto (revision `87f09149`) y su hash, lo que permite replicar los ajustes o auditar procedencia de los artefactos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No es un modelo ejecutable en pipelines estandar; requiere drowse.ai (navegador con soporte WebGPU).
- VRAM estimada: no disponible. El repositorio ocupa 4,6 GB en disco; el consumo en GPU depende del backend WebGPU y del modelo base Gemma 3 4B cargado junto con el paquete principal, no del paquete de instrumentos.
- GPU recomendadas: no disponible. Al ejecutarse en navegador, la compatibilidad depende del soporte WebGPU del navegador y del driver; no se especifican modelos concretos de GPU.
- Cabe en GPU consumer: no disponible como dato explicito; el requisito real es WebGPU en navegador.
- Opciones de despliegue: drowse.ai (instalacion desde su catalogo con verificacion SHA-256). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-gemma3-4b-instruments (este) | Paquete de instrumentos de interpretabilidad sobre Gemma 3 4B | No aplica (4,6 GB de artefactos) | No disponible | mixed-artifact-licenses | Hugging Face; instalacion via drowse.ai |
| drowse-web-gemma3-4b | Paquete principal para Gemma 3 4B en drowse | No disponible | No disponible | No disponible | Hugging Face |
| Gemma Scope 2 (google/gemma-scope-2-4b-it) | SAE de interpretabilidad para Gemma 3 4B | 16k caracteristicas (capa 17, resid_post) | No disponible | No disponible | Hugging Face; este repo repaquetea una de sus capas sin cambios |
| Gemma 3 4B | LLM base | 4B | No disponible | No disponible en esta informacion | Hugging Face / Google |

## Limitaciones y advertencias
- No es un checkpoint de Transformers ni un modelo generativo: no puede usarse con pipelines estandar de texto, tool calling ni agentes.
- Solo funciona a traves de drowse.ai; las descargas estan fijadas a una revision inmutable y se verifican con SHA-256.
- Las licencias se aplican por componente (mixed-artifact-licenses): el uso comercial depende de revisar LICENSES.md, incluida la licencia del SAE de Google DeepMind repaqueteado.
- Los datos de idiomas, contexto, cuantizacion y benchmarks no estan disponibles; cualquier uso en produccion requiere verificar esos datos en el paquete principal y en Gemma 3 4B.
- Las lentes se ajustaron exclusivamente sobre FineWeb-Edu (`sample-10BT`, revision `87f09149`); su comportamiento fuera de esa distribucion no esta documentado.
- Los paquetes contienen matrices ajustadas y estadisticas, no texto del corpus; no deben interpretarse como un corpus ni como un modelo autonomo.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; las lecturas de lentes e instrumentos son aproximaciones estadisticas, no verdades sobre el comportamiento del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-4b-instruments
- Licencias: https://huggingface.co/stdlogits/drowse-web-gemma3-4b-instruments/blob/main/LICENSES.md
- Paquete principal de drowse para Gemma 3 4B: https://huggingface.co/stdlogits/drowse-web-gemma3-4b
- drowse.ai: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Gemma Scope 2 (Google DeepMind): https://huggingface.co/google/gemma-scope-2-4b-it/tree/3e94b68be95290aada5b7525cf431d3040f81bb1
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
