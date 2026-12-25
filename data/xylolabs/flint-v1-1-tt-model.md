# Xylolabs/flint-v1.1-tt-model

## Resumen

Xylolabs/flint-v1.1-tt-model es un paquete de despliegue, no un modelo nuevo: empaqueta el modelo base RecursiveSI/flint-v1.1 en un formato ejecutable sobre el acelerador Blackhole P150 de Tenstorrent (un solo chip). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se apoya en su runtime tensix-runner sobre ttnn 0.83.0, que expone un servidor HTTP compatible con la API de OpenAI para text-generation.

Su relevancia es de infraestructura: permite ejecutar un modelo de gran tamano (los pesos empaquetados ocupan 23,33 GB en formato bfp4-packed) directamente sobre hardware Tenstorrent sin GPU NVIDIA, a traves de tt-model-manager, y con integracion declarada en vLLM. El bundle incluye manifiesto, scripts de instalacion (Apache-2.0) que aprovisionan SFPI 7.96.0 en un entorno virtual, y referencias a la cache, catalogo y gestor de modelos de Tenstorrent.

La model card no publica la arquitectura, el numero de parametros, la longitud de contexto nativa ni los idiomas del modelo base; la informacion disponible se centra en el empaquetado, el procedimiento de arranque y dos limitaciones operativas concretas del servidor. Los benchmarks y los informes de precision se remiten a la ficha del repositorio de pesos Tenstorrent-Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (depende del modelo base RecursiveSI/flint-v1.1; la card del bundle no la describe) |
| Parametros totales | no disponible (pesos empaquetados: 23,33 GB en bfp4-packed) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens en el servidor HTTP incluido (`max_model_len = 4224`); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | bfp4 (bfp4-packed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle: Apache-2.0, copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc.; pesos sujetos a la licencia de RecursiveSI/flint-v1.1, Apache-2.0) |
| Formato de pesos | bfp4-packed (carga desde Xylolabs/flint-v1.1-Tenstorrent-Tensix, revision `026ef7f01e34`); no se indican safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base RecursiveSI/flint-v1.1 ni su proceso de entrenamiento: no se detallan tipo de transformer, numero de capas, dimensiones, datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

Lo que si se especifica es la arquitectura de despliegue del bundle. Los pesos de RecursiveSI/flint-v1.1 se cargan preempaquetados desde Xylolabs/flint-v1.1-Tenstorrent-Tensix en cuantizacion bfp4-packed (23,33 GB) y se ejecutan mediante tensix-runner sobre `ttnn==0.83.0`, apuntando a un unico chip Blackhole P150. El servidor expone una API HTTP compatible con OpenAI para generacion de texto. Las etiquetas del repositorio mencionan vLLM, asi como las herramientas de gestion tt-model-cache, tt-model-catalog y tt-model-manager, pero la card no detalla como se articula cada componente en la pila de inferencia.

El unico dato de rendimiento operativo publicado es el coste de compilacion: el primer arranque tardo 12 minutos tras la descarga en 4 nucleos de un Ryzen 9 9950X porque compila los kernels de TT-NN; el arranque siguiente tardo 3 minutos.

## Capacidades

- Generacion de texto autoregresiva mediante un servidor HTTP compatible con OpenAI (pipeline `text-generation`).
- Soporte de tool calling verificado por el propio bundle: la card incluye la orden `tt-model check --tools`.
- Gestion del ciclo de vida del despliegue con tt-model-manager: `pull`, `serve`, `check` y `stop`.
- Ejecucion sobre un unico chip Blackhole P150 con pesos precuantizados a bfp4, sin GPU NVIDIA.
- Carga de pesos desde un repositorio de Hugging Face fijado por revision (`026ef7f01e34`).
- Capacidades concretas del modelo base (razonamiento, codigo, matematicas, vision, agentes, multilingue, modo de razonamiento): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado en hardware Tenstorrent: validar flujos de generacion de texto en un Blackhole P150 antes de invertir en un cluster, usando `tt-model serve` y el endpoint OpenAI-compatible contra el que ya apuntan clientes existentes.
- Integracion con agentes de programacion: la card documenta un prompt para que un agente de codigo ejecute el bundle en tt-model, pensado para automatizar la puesta en marcha en entornos de desarrollo con Blackhole.
- Inferencia de baja concurrencia y una sola peticion: con `max_num_seqs = 1` el bundle es adecuado para pruebas unitarias, evaluaciones offline y servicios internos secuenciales, no para cargas concurrentes.
- Verificacion de tool calling: `tt-model check --tools` permite comprobar que la pila conjunto runtime-pesos soporta function calling antes de construir un pipeline de herramientas encima.
- Evaluacion de cuantizacion bfp4: al estar los pesos ya empaquetados en bfp4-packed con la revision fijada, sirve como punto de referencia reproducible para medir el impacto de la cuantizacion frente al modelo base en bf16 u otros formatos.
- Despliegue aislado por red: al exponerse como servidor HTTP compatible con OpenAI, puede colocarse detras de un gateway interno para entornos con requisitos de soberania de hardware, siempre que el contexto requerido no supere los 4224 tokens efectivos del servidor.
- Pruebas de integracion continua del propio toolchain: el bundle fija tt-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0, por lo que resulta util como caso de prueba de versiones en laboratorios Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite las mediciones de benchmark y los informes de precision a la ficha de Xylolabs/flint-v1.1-Tenstorrent-Tensix, cuyos datos no estan recogidos en este documento.

El unico dato de rendimiento explicito es el tiempo de arranque: 12 minutos en el primer lanzamiento tras la descarga (compilacion de kernels TT-NN) y 3 minutos en lanzamientos posteriores, medido en 4 nucleos de un Ryzen 9 9950X.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 (requisito obligatorio; el bundle no soporta GPU NVIDIA ni CPU).
- Software de host: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, tt-model-manager y SFPI 7.96.0 (el `install.sh` lo aprovisiona en el entorno virtual del bundle si falta).
- Almacenamiento: los pesos bfp4-packed ocupan 23,33 GB; hay que sumar el espacio del entorno virtual y de los kernels compilados.
- Memoria del acelerador: no se especifica en la card; el contenido debe caber en la memoria del P150 en formato bfp4.
- Opciones de despliegue documentadas: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`, con servidor HTTP compatible con OpenAI.
- Concurrencia: servidor de una sola peticion simultanea (`max_num_seqs = 1`); no se publica throughput ni latencia por token.
- Coste de puesta en marcha: compilacion de kernels en el primer arranque (12 minutos en el equipo de referencia, 3 minutos a partir del segundo).

## Comparativa con modelos similares

| Criterio | Xylolabs/flint-v1.1-tt-model | RecursiveSI/flint-v1.1 | Xylolabs/flint-v1.1-Tenstorrent-Tensix |
|---|---|---|---|
| Que es | Bundle de despliegue ejecutable en Blackhole P150 | Modelo base | Repositorio de pesos preempaquetados para Tenstorrent |
| Parametros | no disponible | no disponible | no disponible (23,33 GB en bfp4-packed) |
| Contexto | 4224 tokens en el servidor incluido | no disponible | no disponible |
| Formato | Manifiesto y scripts + carga remota de pesos | no disponible | bfp4-packed |
| Licencia | Apache-2.0 (bundle) | Apache-2.0 | no disponible de forma explicita en la informacion proporcionada |
| Hardware destino | 1 chip Blackhole P150 | no disponible | 1 chip Blackhole P150 |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion suministrada.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`) y ventana maxima de 4224 tokens: no sirve para cargas concurrentes ni para documentos o conversaciones largas.
- Exige hardware Tenstorrent Blackhole P150 concreto y Linux x86_64; no es portable a GPU NVIDIA, AMD ni CPU.
- La compilacion inicial de kernels TT-NN añade 12 minutos al primer arranque; el segundo arranque ya fueron 3 minutos en el equipo de referencia.
- La informacion del modelo base (parametros, arquitectura, idiomas, contexto nativo, entrenamiento) no esta publicada en esta ficha, lo que impide evaluar sesgos, riesgo de alucinacion o calidad por idioma sin consultar otras fichas.
- No se detalla la licencia ni la trazabilidad de los pesos empaquetados en el repositorio Tenstorrent-Tensix mas alla de la referencia al modelo base; conviene revisar ambos repositorios antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas mencionadas pertenecen a su titular.
- El bundle fija versiones concretas (tt-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0) y una revision de pesos (`026ef7f01e34`); actualizaciones del toolchain pueden romper la compatibilidad.
- Repositorio recien publicado (creado el 22 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia comunitaria de calidad ni de estabilidad.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/flint-v1.1-tt-model
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/flint-v1.1-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq (recursos graficos enlazados en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
