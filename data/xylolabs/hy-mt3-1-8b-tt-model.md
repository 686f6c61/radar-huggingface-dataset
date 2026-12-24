# Xylolabs/Hy-MT3-1.8B-tt-model

## Resumen

Hy-MT3-1.8B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base tencent/Hy-MT3-1.8B (1.800 millones de parametros, orientado a generacion de texto y traduccion automatica) sobre aceleradores Tenstorrent Blackhole, en concreto el chip P150 y configuraciones multi-chip p300/p300x2 de la QuietBox 2. No se trata de un modelo entrenado desde cero, sino de un port con pesos cuantizados a bfp8 (formato de bloque de punto flotante propio de la arquitectura Tensix) y kernels TT-NN compilados para el stack ttnn 0.83.0.

El valor practico del paquete es que expone el modelo como servidor HTTP compatible con la API de OpenAI mediante las herramientas tensix-runner y tensix-kernels, gestionadas con tt-model-manager (comandos `pull`, `serve`, `check`, `stop`). Los pesos se cargan desde el repositorio hermano Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix en un unico fichero bfp8 de 3,59 GB, lo que reduce la huella de memoria frente a los pesos originales en precision completa.

Es relevante ahora porque amplia la disponibilidad de modelos open source fuera del ecosistema NVIDIA: ofrece una alternativa verificada para inferencia local en hardware Tenstorrent con metricas publicadas de TTFT, throughput y energia por token. La licencia es Apache 2.0 tanto para los scripts del bundle como para los pesos derivados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de tencent/Hy-MT3-1.8B; detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.800 millones (segun el identificador del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens configurados en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits, formato nativo de Tenstorrent Tensix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (scripts y manifiesto del bundle; pesos derivados de tencent/Hy-MT3-1.8B, tambien Apache 2.0) |
| Formato de pesos | bfp8 (3,59 GB, directorio `bfp8/`), cargados via tt-model-manager desde Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix (revision `25f3f2b0a1cb`) |

## Arquitectura y entrenamiento

El modelo subyacente es tencent/Hy-MT3-1.8B, un transformer de 1.800 millones de parametros orientado a generacion de texto cuya arquitectura interna detallada (numero de capas, dimensiones de atencion, regimen de entrenamiento y datos utilizados) no se detalla en la informacion proporcionada. El autor del port no ha realizado fine-tuning ni entrenamiento adicional: el repositorio Xylolabs/Hy-MT3-1.8B-tt-model es un paquete de inferencia que ejecuta el modelo base sobre hardware Tenstorrent.

La innovacion tecnica del paquete reside en la pila de ejecucion: los pesos se convierten a bfp8, un formato de bloque de 8 bits que comparte exponente por grupos de valores y que encaja con la unidad de computo Tensix de Blackhole; los kernels se compilan con tensix-kernels y se ejecutan sobre ttnn 0.83.0 mediante tensix-runner, que expone un servidor HTTP compatible con OpenAI. La primera ejecucion compila los kernels TT-NN (aproximadamente 5 minutos en 4 nucleos de un Ryzen 9 9950X), mientras que los arranques posteriores tardan unos 9 segundos gracias a la cache de compilacion. El README apunta a informes de divergencia KL y precision de respuesta en el repositorio de pesos, pero no incluye cifras en esta ficha.

## Capacidades

- Generacion de texto autoregresiva mediante servidor HTTP compatible con la API de OpenAI.
- Traduccion automatica y procesamiento multilingue (capacidad inferida del nombre Hy-MT3, si bien la lista exacta de idiomas no esta disponible).
- Inferencia local en aceleradores Tenstorrent Blackhole P150 (1 chip) y configuraciones multi-chip p300 (2 chips) y p300x2 (4 chips).
- Ejecucion con un unico prompt concurrente (`max_num_seqs = 1`) y ventana configurada de 4.224 tokens.
- Gestion del ciclo de vida del modelo mediante tt-model-manager (`pull`, `serve`, `check`, `stop`), con descarga de pesos opcional (`--with-weights`).
- Cache de kernels TT-NN para reducir el tiempo de arranque tras la primera compilacion.

## Casos de uso

- Traduccion automatica en entornos con hardware Tenstorrent: el modelo base Hy-MT3 esta orientado a traduccion; el paquete permite atender peticiones de traduccion desde un servidor HTTP compatible con OpenAI sobre una QuietBox 2 con 1 a 4 chips.
- Servicio de generacion de texto en laboratorios de investigacion que ya disponen de Blackhole P150 o Wormhole y quieren evaluar modelos de 1,8B sin infraestructura NVIDIA; el paquete reduce la integracion a cuatro comandos de tt-model.
- Prototipado de asistentes conversacionales con prompts de hasta 4.224 tokens en un unico flujo concurrente, adecuado para demos internas y pruebas de concepto.
- Inferencia con presupuesto de energia acotado: las metricas publicadas indican 52,4 W en P150 y 0,630 J/token, lo que permite estimar el coste energetico por peticion en despliegues de borde o con alimentacion limitada.
- Pipelines de evaluacion comparativa de hardware: el mismo modelo base permite medir TTFT y throughput en 1, 2 y 4 chips Blackhole (131,7 / 40,7 / 42,2 ms de TTFT con ISL 512 y OSL 128) para caracterizar escalado.
- Servicio de inferencia aislado en red local: el servidor HTTP de tensix-runner se puede exponer solo en la red interna del laboratorio para tareas de generacion de texto sin salida a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, BLEU, etc.) en la informacion disponible. El README incluye metricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | Energia (J/tok) | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 131,7 | 3.888,0 | 79,18 | 52,4 | 0,630 | 1 chip bfp8 (d4096: 70,46) |
| p300 | 512 | 128 | 1 | 40,7 | 12.592,6 | 74,51 | 89,2 | 1,186 | 2 chips bfp8 (d4096: 67,61) |
| p300x2 | 512 | 128 | 1 | 42,2 | 12.132,8 | 75,08 | 170,4 | 2,205 | 4 chips bfp8 (d4096: 67,06) |

La "d4096" entre parentesis se refiere a una medicion adicional del mismo perfil con esa configuracion, pero el README no detalla su definicion exacta; se reproduce tal cual aparece en el origen. Los resultados de divergencia KL y precision de respuesta se mencionan como disponibles en el repositorio de pesos, sin cifras en esta ficha.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole P150 (1 chip) o configuraciones p300 (2 chips) y p300x2 (4 chips) dentro de QuietBox 2; no se ejecuta en GPU NVIDIA, AMD ni CPU en el paquete descrito.
- Memoria: el fichero de pesos bfp8 ocupa 3,59 GB; no se especifica el requisito adicional de memoria de dispositivo para activaciones y cache KV, pero el servidor esta limitado a `max_num_seqs = 1` y `max_model_len = 4224`.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle si falta).
- Software: tt-model-manager, tensix-runner y tensix-kernels en commits fijados por `install.sh`, sobre ttnn 0.83.0.
- Despliegue: servidor HTTP compatible con OpenAI iniciado con `tt-model serve Xylolabs/Hy-MT3-1.8B-tt-model --port 20000`; no se listan soportes de vLLM, llama.cpp, Ollama o TGI, aunque la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: TTFT de 40,7 a 131,7 ms segun configuracion; generacion de 74,5 a 79,2 tok/s en modelo; tiempo de compilacion inicial de unos 5 minutos en 4 nucleos de Ryzen 9 9950X y 9 segundos en arranques posteriores con cache.
- Consumo: 52,4 W en P150 con 1 usuario, hasta 170,4 W en p300x2.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados con el mismo empaquetado para hardware Tenstorrent en la informacion disponible. Comparativa minima frente al modelo base sin empaquetar:

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia |
|---|---|---:|---|---|---|
| Xylolabs/Hy-MT3-1.8B-tt-model | 1.800 M | 4.224 tokens configurados | bfp8 (3,59 GB) | Tenstorrent Blackhole P150 / p300 / p300x2 | Apache 2.0 |
| tencent/Hy-MT3-1.8B | 1.800 M | No disponible | No disponible (pesos originales) | GPU general | Apache 2.0 |

No se dispone de datos sobre otros ports de Hy-MT3-1.8B a Tenstorrent ni de comparativas de calidad (KL, exactitud) mas alla de la referencia sin cifras al repositorio Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no sirve para cargas con varios usuarios simultaneos sin encolar peticiones.
- Contexto maximo de 4.224 tokens: insuficiente para documentos largos o conversaciones extensas.
- Solo funciona en hardware Tenstorrent Blackhole (P150 y p300); no hay equivalentes en CUDA, ROCm ni CPU en este repositorio.
- El arranque en frio exige compilacion de kernels TT-NN (unos 5 minutos la primera vez); en produccion conviene mantener la cache de compilacion entre despliegues.
- Los pesos estan en bfp8, por lo que la calidad puede diferir de la de los pesos en precision original; el README remite a Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix para la evaluacion de divergencia KL, sin cifras publicadas en el propio README.
- Repositorio de reciente creacion (20-12-2026) y sin descargas ni likes en el momento de la consulta: madurez de comunidad baja, sin garantias de soporte continuado.
- Proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha compania.
- Riesgo de alucinacion propio de un modelo de 1,8B y de su dominio (traduccion/generacion) no mitigado en el empaquetado; no se describen mecanismos de filtrado o postprocesado.
- Restricciones de idioma no documentadas: la lista de idiomas soportados figura como "no disponible", por lo que conviene validar los idiomas objetivo antes de produccion.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar las obligaciones de NOTICE y las licencias de ttnn y de las dependencias (tensix-runner, tensix-kernels) antes de redistribuir.
- El termino "thin" en los tags sugiere un paquete sin pesos incluidos (requiere `--with-weights`), lo que implica descarga adicional del repositorio Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix.

## Enlaces

- Hugging Face, ficha del empaquetado: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-tt-model
- Hugging Face, pesos bfp8: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix
- Hugging Face, modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
