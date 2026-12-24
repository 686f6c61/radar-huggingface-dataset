# Xylolabs/Spark-X2.6-4B-Base-tt-model

## Resumen

Spark-X2.6-4B-Base-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de texto XHToken/Spark-X2.6-4B-Base (4.000 millones de parametros, base preentrenada sin plantilla de chat) sobre un acelerador Tenstorrent Blackhole P150 de un solo chip. No se trata de un modelo nuevo, sino de una adaptacion de inferencia: los pesos se distribuyen en formato bfp8 (8,91 GB) y se cargan mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI gestionado por tt-model-manager.

La relevancia practica es la portabilidad de un LLM de 4B a hardware no NVIDIA con una pila reproducible: instalador con commits fijados, empaquetado de pesos separado (Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix) y comandos `tt-model pull/serve/check/stop`. El repositorio se publico el 21 de diciembre de 2026 y, a fecha de 24 de diciembre de 2026, registra 0 descargas y 0 likes, por lo que se trata de un artefacto recien liberado y con muy poca validacion comunitaria.

Las cifras publicadas por el autor son modestas pero concretas: con ISL 512 y OSL 128, un usuario y un chip Blackhole en bfp8, se miden 129,2 ms de TTFT, 3.963,7 tokens/s de prefill (pp), 45,42 tokens/s de generacion (tg) y 58,2 W de consumo, sobre una QuietBox 2 con cuatro Blackhole p300c de 180 W TDP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base XHToken/Spark-X2.6-4B-Base; detalles de capas y atencion no disponibles) |
| Parametros totales | 4B (segun nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens en el servidor incluido (`max_model_len = 4224`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits), formato nativo del bundle publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos y scripts del bundle; los pesos siguen la licencia de XHToken/Spark-X2.6-4B-Base, tambien Apache-2.0) |
| Formato de pesos | Pesos Tenstorrent en `bfp8/` (8,91 GB) alojados en Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix; no se indica GGUF ni safetensors en esta ficha |

## Arquitectura y entrenamiento

El modelo subyacente es XHToken/Spark-X2.6-4B-Base, un modelo base de 4.000 millones de parametros orientado a generacion de texto. La model card de este repositorio no documenta arquitectura interna (numero de capas, cabezas, tipo de atencion ni uso de atencion lineal), numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponderian al repositorio del modelo base.

La aportacion de Xylolabs es la capa de ejecucion: pesos empaquetados en bfp8 para Tensix, kernels compilados por longitud de prompt en `.tt-cache` y un entorno fijado a ttnn 0.83.0 con commits concretos de tensix-runner y tensix-kernels en `install.sh`. El servidor es compatible con la API de OpenAI, pero limitado a una sola secuencia simultanea (`max_num_seqs = 1`) y 4.224 tokens de contexto. El instalador provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Capacidades

- Generacion de texto autoregresiva sin plantilla de chat: el modelo es base, por lo que se usa como continuacion directa (`/v1/completions`) en lugar de conversacion.
- Salida compatible con la API de OpenAI (endpoint de completions) a traves del servidor HTTP incluido.
- Despliegue gestionado por tt-model-manager (`pull`, `serve`, `check`, `stop`) sobre hardware Tenstorrent Blackhole.
- Inferencia en un unico chip Blackhole P150 con pesos bfp8 de 8,91 GB.
- Carga de pesos desde un repositorio separado con revision fijada (`b58a1ec74275`).
- Capacidades multilingues: no disponibles (los idiomas del modelo no estan documentados en la informacion proporcionada).
- No se documentan tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento en este repositorio.

## Casos de uso

- Inferencia local en hardware Tenstorrent: uso de un LLM de 4B sobre un chip Blackhole en entornos donde no se quiere depender de GPU NVIDIA, con un flujo reproducible (`tt-model pull` + `tt-model serve`).
- Generacion de texto por continuacion: para tareas de completado de parrafos, resumenes continuados o transformacion de texto sin dialogo, usando `/v1/completions` con prompts de hasta 4.224 tokens.
- Evaluacion de hardware y rendimiento: el perfil publicado (ISL 512, OSL 128, un usuario) permite comparar throughput de prefill (3.963,7 tok/s) y de generacion (45,42 tok/s) con 58,2 W frente a otras plataformas.
- Demostraciones y prototipos de API compatible con OpenAI: al exponer un endpoint HTTP en el puerto indicado (por ejemplo 20000), se puede conectar a clientes existentes que esperen la API de OpenAI para pruebas internas.
- Integracion en pipelines de datos por lotes con requisitos de baja potencia: 58,2 W medidos en la configuracion de prueba lo hacen adecuado para generacion masiva de texto donde la latencia por peticion no es critica.
- Validacion de cadena de herramientas Tenstorrent: comprobar compilacion de kernels TT-NN por longitud de prompt (`.tt-cache`) y compatibilidad de ttnn 0.83.0 en entornos de desarrollo propios.
- Casos que requieren concurrencia o chat multi-turno no son adecuados: el servidor limita a `max_num_seqs = 1` y el modelo no trae plantilla de chat.

## Benchmarks y rendimiento

No se publican benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite al repositorio Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix para datos de divergencia KL y exactitud en answer-check, que no se detallan aqui.

Mediciones de inferencia publicadas en la model card:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 129,2 | 3.963,7 | 45,42 | 58,2 | 1,206 | 1 chip, bfp8 (d4096: 43,73) |

Las medidas se realizaron sobre QuietBox 2 (4 x Blackhole p300c, 180 W TDP, ttnn 0.83.0).

## Requisitos de hardware

- Hardware obligatorio: Blackhole P150, un chip por instancia segun la model card; se requiere Linux x86_64 y TT-KMD >= 2.11.
- Pesos: 8,91 GB en bfp8 para el formato publicado, mas el espacio de `.tt-cache` para kernels compilados por longitud de prompt.
- Consumo medido: 58,2 W en el perfil p150 con ISL 512 y OSL 128; el entorno de prueba declara 180 W TDP por dispositivo p300c.
- No cabe en GPU de consumo tipo RTX 4090: el bundle esta construido para Tensor cores de Tenstorrent y no se documenta ejecucion en CUDA, Metal ni ROCm.
- No se documentan despliegues alternativos (vLLM en GPU, llama.cpp, Ollama, TGI); la pila soportada es tensix-runner + tensix-kernels + ttnn 0.83.0 con tt-model-manager.
- Rendimiento: 3.963,7 tok/s de prefill, 45,42 tok/s de generacion, TTFT de 129,2 ms y 1,206 J/tok con un unico usuario y OSL 128; no hay mediciones con concurrencia porque el servidor usa `max_num_seqs = 1`.
- Instalacion: `tt-model pull Xylolabs/Spark-X2.6-4B-Base-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check` y `tt-model stop`. El instalador provisiona SFPI 7.96.0 en el venv del bundle si falta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-tt-model (este) | 4B | 4.224 en el servidor | 1 x Blackhole P150 | Apache-2.0 | Bundle recien publicado (0 descargas) |
| XHToken/Spark-X2.6-4B-Base | 4B | No disponible | GPU (no documentado aqui) | Apache-2.0 | Modelo base en Hugging Face |
| Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix | 4B | No disponible | Tenstorrent Tensix | Apache-2.0 | Repositorio de pesos bfp8 (8,91 GB) |

La unica comparativa documentada en la informacion proporcionada es entre el paquete de ejecucion (esta ficha) y los repositorios de origen (modelo base y pesos empaquetados). No se han encontrado datos de rendimiento ni de calidad que permitan comparar con otros modelos de 4B de la misma categoradia; se indica como "no disponible".

## Limitaciones y advertencias

- Las respuestas pueden incluir un token de control suelto (por ejemplo, el token literal de inicio de sentencia de `<｜start▁of▁sentence｜>`) hasta la siguiente compilacion del bundle; puede ser necesario filtrarlo en postprocesado.
- Servidor HTTP para una sola peticion simultanea (`max_num_seqs = 1`) y limite de 4.224 tokens de contexto: no adecuado para cargas con concurrencia ni conversaciones largas.
- Modelo base sin plantilla de chat: usar `/v1/completions` para continuacion en bruto; no es un asistente conversacional de serie.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia de arranque variable segun los prompts.
- Idiomas soportados no documentados; no hay garantia de calidad en castellano ni en otros idiomas distintos del entrenado por el modelo base.
- No se publican benchmarks de calidad propios en esta ficha; la evaluacion de sesgo y tasa de alucinacion queda a cargo de terceros y no hay datos disponibles.
- Licencia Apache-2.0 tanto para scripts y manifiesto como para los pesos del modelo base; el proyecto es independiente y no esta afiliado ni patrocinado por Tenstorrent Inc., cuyas marcas (Tenstorrent, Tensix, Blackhole, Wormhole) no deben usarse como aval.
- Al tratarse de un paquete con 0 descargas y menos de tres dias de antiguedad, el soporte y la validacion comunitaria son minimos.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-tt-model
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (recursos del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
