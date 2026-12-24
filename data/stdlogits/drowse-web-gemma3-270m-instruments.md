# stdlogits/drowse-web-gemma3-270m-instruments

## Resumen
Este repositorio no contiene un modelo en el sentido habitual, sino un conjunto de artefactos de interpretabilidad para el modelo Gemma 3 270M. Lo publica el usuario stdlogits bajo el paraguas del proyecto drowse, una herramienta de análisis de activaciones de redes neuronales, y estos paquetes son los que la edición web de la herramienta (drowse.ai) carga de forma opcional. El objetivo es permitir inspeccionar el comportamiento interno del modelo directamente en el navegador mediante WebGPU, sin ejecutar PyTorch en servidor.

Los paquetes incluyen dos lentes propietarias de drowse ("R lens" y "S lens"), un paquete de unidades (neuronas individuales y cabezas de atención con sus lecturas y contrastes por capa) y una reempaquetado sin cambios del autoencoder disperso de Google DeepMind Gemma Scope 2 para el residual stream tras la capa 12 (configuración `resid_post/layer_12_width_16k_l0_medium`, 16 000 características).

Su relevancia es metodológica y de investigación, no de despliegue de inferencia: interesa a quienes estudian interpretabilidad mecanicista de modelos pequeños y quieren hacerlo en cliente, y a quienes desarrollan visores de activaciones. Todo el análisis se apoya en matrices ajustadas sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`), no en texto del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos de interpretabilidad; el modelo subyacente al que se refieren es Gemma 3 270M) |
| Parametros totales | no disponible (no es un modelo de pesos: el paquete ocupa 0,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other`, identificada como `mixed-artifact-licenses` (por componente; ver LICENSES.md) |
| Formato de pesos | safetensors (matrices ajustadas y estadísticas; no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento
El repositorio no entrena ni distribuye un modelo base: distribuye artefactos derivados de Gemma 3 270M. Por un lado, drowse ajusta dos "lentes" sobre las activaciones del modelo: la R lens mide a qué contenido dispone un vector al modelo a responder, y la S lens indica qué tokens de entrada parecen haber sido leídos. Por otro, el paquete de unidades expone lecturas y contrastes por capa de neuronas y cabezas de atención, vinculados a esas lentes y a las estadísticas neutras del paquete central.

El tercer componente es Gemma Scope 2, el autoencoder disperso de Google DeepMind para Gemma 3 270M en `resid_post/layer_12_width_16k_l0_medium`, con 16 000 características, reempaquetado sin cambios para su ejecución en navegador. El ajuste de las lentes se realizó sobre el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`); cada paquete incluye un `ATTRIBUTION.md` con la atribución del corpus y un manifiesto que registra el corpus exacto y su hash. No se mencionan datos de RLHF, DPO ni otros procesos de alineación en los artefactos.

## Capacidades
- No aporta capacidades generativas propias: es un conjunto de matrices, estadísticas y features para analizar un modelo ya existente.
- Lectura de activaciones: la R lens estima la disposición del modelo respecto a contenido que el vector codifica.
- Atribución de contexto: la S lens señala qué tokens de entrada parecen haber sido leídos.
- Análisis por neurona y por cabeza de atención mediante el paquete de unidades, con contrastes por capa.
- Descomposición en 16 000 características mediante el SAE Gemma Scope 2 en el residual stream tras la capa 12.
- Ejecución en navegador con WebGPU a través de drowse.ai.
- Verificación de integridad: descargas ancladas a revisiones inmutables y comprobación de SHA-256 por archivo.
- No soporta tool calling, agentes, visión, audio ni otras capacidades del modelo base desde estos artefactos.

## Casos de uso
- Inspección local de neuronas: cargar el paquete de unidades en drowse.ai para revisar qué neuronas se activan ante entradas concretas y compararlas entre capas sin infraestructura de servidor.
- Análisis de atribución en entornos docentes: usar la S lens para mostrar en clase qué tokens de un prompt parecen haber sido considerados, con ejecución 100 % en cliente.
- Estudio de features con SAE: descomponer el residual stream tras la capa 12 con el SAE de 16 000 características para localizar direcciones interpretables y contrastarlas con las lentes R y S.
- Auditoría de cabezas de atención: revisar contrastes de cabezas para identificar patrones de copia o de atención a tokens específicos en un modelo pequeño de 270 M de parámetros.
- Desarrollo de visores WebGPU: integrar estos paquetes en prototipos propios de visualización de activaciones aprovechando el formato y los manifiestos con hashes.
- Reproducibilidad de experimentos: fijar la revisión del repositorio y comprobar el SHA-256 de cada archivo para repetir análisis con exactamente los mismos artefactos.
- Evaluación y enseñanza de interpretabilidad sin GPU dedicada: al cargarse en navegador, permite explorar un SAE de 16k características en equipos de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Almacenamiento: 0,5 GB de repositorio completo; los paquetes son descargas parciales gestionadas por drowse.ai.
- Inferencia (VRAM): no disponible; no es un modelo de pesos, por lo que no requieren asignación de VRAM dedicada.
- Cómputo: ejecución en cliente mediante WebGPU; la memoria depende del navegador y de la memoria gráfica del equipo, sin cifras publicadas.
- GPU recomendadas: no hay información publicada sobre modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, en el sentido de que es un artefacto que se carga en el navegador y no exige un servidor GPU.
- Despliegue: solo mediante drowse.ai (y su catálogo empaquetado). No hay constancia de soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo/artefacto | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-270m-instruments | Paquete de interpretabilidad (lentes R y S, unidades, SAE Gemma Scope 2) | 0,5 GB de repo | no disponible | `other` (`mixed-artifact-licenses`) | Hugging Face + drowse.ai |
| google/gemma-scope-2-270m-it | SAEs de Gemma Scope 2 para Gemma 3 270M | no disponible (feature 16k, `l0_medium`, capa 12 referenciada) | no disponible | no disponible en la información | Hugging Face |
| stdlogits/drowse-web-gemma3-270m | Paquete central de drowse para Gemma 3 270M | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 3 270M | Modelo base generativo | 270 M | no disponible | no disponible en la información | no disponible |

## Limitaciones y advertencias
- No es un modelo: no puede usarse para inferencia, generación ni despliegue clásico; intentar cargarlo como checkpoint de Transformers no es el flujo previsto.
- Instalación restringida: el autor indica que se instalan a través de drowse.ai; el catálogo de la aplicación es el que ancla la revisión y verifica los hashes.
- Licencias por componente: la licencia es `mixed-artifact-licenses` (GitHub/Hugging Face) y exige leer LICENSES.md para cada capa del paquete; el reempaquetado del SAE de DeepMind conserva las condiciones de origen.
- Todo el análisis está sesgado por el corpus de ajuste (FineWeb-Edu, `sample-10BT`): las lentes reflejan distribuciones de ese corpus y no necesariamente otros dominios (código, multilingüe, jerga técnica).
- Solo cubre la capa 12 del residual stream en el componente SAE; otras capas no se inspeccionan con esa configuración.
- WebGPU es requisito para la edición web y depende de disponibilidad en el navegador y drivers; no hay datos de rendimiento publicados.
- Repositorio sin descargas ni likes en el momento de la consulta: soporte comunitario y madurez de uso no verificables.
- No hay información sobre sesgos, calidad idiomática ni evaluación cuantitativa del comportamiento de las lentes.

## Enlaces
- Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-270m-instruments
- Licencias (LICENSES.md): https://huggingface.co/stdlogits/drowse-web-gemma3-270m-instruments/blob/main/LICENSES.md
- Paquete central de drowse: https://huggingface.co/stdlogits/drowse-web-gemma3-270m
- Gemma Scope 2 (Google DeepMind), revisión citada: https://huggingface.co/google/gemma-scope-2-270m-it/tree/49801301620db3e196553c903380aa21f42506fa
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Aplicación web: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Código de drowse.ai: https://github.com/stdlogits/drowse.ai
