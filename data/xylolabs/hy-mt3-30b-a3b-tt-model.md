# Xylolabs/Hy-MT3-30B-A3B-tt-model

## Resumen

Hy-MT3-30B-A3B-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo base tencent/Hy-MT3-30B-A3B (un transformer MoE de 30.000 millones de parametros totales y 3.000 millones activos) sobre un chip Tenstorrent Blackhole P150. No es un modelo nuevo: es un paquete de scripts, manifiesto y pesos cuantizados en formato bfp4 (`bfp4m-packed/`, 24,39 GB) orientado a hardware de Tenstorrent, con servidor HTTP compatible con la API de OpenAI.

Su relevancia radica en que abre la inferencia de un MoE de 30B en un acelerador especializado no-GPU mediante el stack tt-model-manager, tensix-runner y tensix-kernels sobre ttnn 0.83.0. El bundle tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 30.000 millones (segun nomenclatura 30B del modelo base) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 4224 tokens en el servidor incluido (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4 (bloques `bfp4m-packed/`); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y manifiesto del bundle; pesos bajo licencia del modelo base, apache-2.0) |
| Formato de pesos | Pesos empaquetados bfp4 (`bfp4m-packed/`, 24,39 GB) cargados desde Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El bundle no documenta el entrenamiento del modelo base. La informacion disponible indica que ejecuta tencent/Hy-MT3-30B-A3B sobre una sola chip Blackhole P150 mediante tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre ttnn 0.83.0. El despliegue usa pesos cuantizados a bfp4 (formato de bloque de punto flotante de Tenstorrent), con un artefacto de 24,39 GB.

La parte tecnica propia del bundle es el runtime: repackaging de expertos (segun la propia model card: "repacks the experts") y compilacion de kernels TT-NN en el primer arranque; el segundo arranque tardo 99 segundos en 4 nucleos de un Ryzen 9 9950X. El servidor HTTP expone un unico request concurrente (`max_num_seqs = 1`) y trunca el contexto a 4224 tokens. No se aportan datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones del modelo base.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con OpenAI.
- Tool calling / function calling: el changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de argumento.
- Streaming: mantiene listas y oculta las cadenas de parada, segun el mismo changelog.
- Razonamiento, codigo, matematicas, vision, audio o modo de pensamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Inferencia en un unico hilo de secuencia (`max_num_seqs = 1`), por lo que no soporta batching concurrente en este bundle.

## Casos de uso

- Prototipado en hardware Tenstorrent: validar inferencia de un MoE de 30B en una P150 sin depender de GPU NVIDIA o AMD, usando `tt-model pull` y `tt-model serve`.
- Evaluacion de cuantizacion bfp4: comparar la calidad del modelo base frente a los pesos empaquetados en `bfp4m-packed/` y los informes de precision publicados en el repositorio de pesos.
- Integracion via API compatible con OpenAI: conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) al servidor en el puerto 20000 sin adaptar la aplicacion.
- Automatizacion de pipelines de agentes con tool calling: el soporte de llamadas a herramientas con tipos de argumento permite encadenar funciones en flujos controlados, limitado a una peticion simultanea.
- Servicio de generacion de texto de baja concurrencia: entornos de desarrollo, demos o pruebas internas donde 4224 tokens de contexto y una secuencia por vez son suficientes.
- Reproduccion de entornos aislados: el bundle fija commits, version de ttnn (0.83.0) y SFPI (7.96.0), lo que facilita entornos reproducibles para investigacion en aceleradores de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix para mediciones de rendimiento e informes de precision.

Rendimiento de arranque documentado: segundo lanzamiento en 99 segundos sobre 4 nucleos de un Ryzen 9 9950X; el primer lanzamiento incluye reempaquetado de expertos y compilacion de kernels TT-NN, sin tiempo publicado.

## Requisitos de hardware

- Acelerador requerido: 1 chip Tenstorrent Blackhole P150.
- Sistema operativo y controlador: Linux x86_64, TT-KMD >= 2.11.
- Espacio en disco para pesos: 24,39 GB (`bfp4m-packed/`).
- Software: tt-model-manager (tt-model), SFPI 7.96.0 (se instala en el venv del bundle si falta), ttnn 0.83.0.
- GPU consumer: no aplica; el bundle no esta pensado para GPU.
- Opciones de despliegue: tt-model-manager (`tt-model pull/serve/check/stop`), con servidor HTTP compatible con OpenAI en el puerto 20000; vLLM aparece como etiqueta, pero no se detalla su uso.
- Concurrencia y contexto: `max_num_seqs = 1`, `max_model_len = 4224`.
- Latencia y throughput: no disponibles (solo el tiempo de arranque indicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-tt-model | 30B totales / 3B activos (modelo base) | 4224 tokens en el servidor | apache-2.0 | Blackhole P150 | Hugging Face (bundle), 0 descargas |
| tencent/Hy-MT3-30B-A3B | 30B totales / 3B activos | no disponible | apache-2.0 | no disponible | Hugging Face (modelo base) |
| Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | apache-2.0 (pesos del modelo base) | Tenstorrent Tensix | Hugging Face (pesos y benchmarks) |

No se dispone de datos comparativos de rendimiento con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base de terceros: el bundle no documenta sesgos, riesgo de alucinacion ni datos de entrenamiento; deben consultarse en la model card de tencent/Hy-MT3-30B-A3B.
- Contexto efectivo limitado a 4224 tokens en el servidor incluido, muy por debajo de ventanas habituales en modelos de este tamano.
- Solo una secuencia concurrente (`max_num_seqs = 1`): no es apto para cargas de produccion con batching.
- Hardware muy especifico: requiere Blackhole P150, Linux x86_64 y TT-KMD >= 2.11; no es desplegable en GPU convencionales con este bundle.
- Primer arranque lento por reempaquetado de expertos y compilacion de kernels TT-NN.
- La cuantizacion bfp4 puede degradar la precision frente a los pesos originales; los informes de precision no estan incluidos en esta ficha.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Proyecto comunitario independiente: no afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus propietarios.
- Licencia: scripts y manifiesto bajo Apache-2.0 (copyright de Jiyong Youn y Xylolabs Inc.); los pesos siguen la licencia del modelo base (apache-2.0), que debe verificarse antes de uso comercial.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-tt-model
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Pesos y benchmarks de precision: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos e imagenes): https://github.com/XylolabsInc/tensix-bfp-gptq
