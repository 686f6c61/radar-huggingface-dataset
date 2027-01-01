# zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM

## Resumen

ZeroDRAM Qwen3-30B-A3B-Instruct-2507 es una version recompresa y cuantizada del modelo Qwen3-30B-A3B-Instruct-2507 de Qwen (Alibaba), distribuida por el proyecto zerodram dentro del ecosistema ZeroDRAM. Su proposito es ejecutar un modelo MoE de 30.000 millones de parametros totales (3.000 millones activos por token) en un ordenador convencional sin GPU, con un presupuesto de memoria tan bajo como 1 GB, mediante un formato propietario (`.zdram`) de 10,7 GB que sustituye a los 61,1 GB de los pesos originales.

El mecanismo clave es un motor de inferencia que desaloja los pesos a un SSD y lee bajo demanda solo los expertos necesarios para cada token: el modelo contiene 6.144 expertos y cada token activa solo unos pocos, de modo que ZeroDRAM precarga los expertos previsibles y retiene en memoria los mas usados. El modelo conserva la ventana de contexto y las capacidades de chat del original, pero sus pesos no son los originales y solo funcionan con el runtime ZeroDRAM (version 2.1 o superior), no con llama.cpp ni Transformers.

Es relevante para desarrolladores e investigadores que quieran probar un MoE de 30B en portatiles, mini-PCs o equipos sin GPU, o desplegar en entornos con memoria muy limitada, aceptando una penalizacion de velocidad dependiente del limite de memoria y una ligera degradacion de calidad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, 6.144 expertos en total |
| Parametros totales | 30B (base Qwen3-30B-A3B-Instruct-2507) |
| Parametros activos | 3B (aproximado segun el identificador A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propietario ZeroDRAM (`.zdram`), recompresion propia; no compatible con GGUF ni safetensors |
| Idiomas soportados | en, zh, it, fr, de, es, pt, ru, ja, ko, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (un unico archivo de 10,7 GB, SHA-256 d05cc71ca2b3751bdfe7892e8ae6f15c418c1fce281216ea5a2ed061a7a56d92) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen3-30B-A3B-Instruct-2507: 30.000 millones de parametros totales repartidos en 6.144 expertos, de los que cada token activa solo una fraccion (del orden de 3.000 millones de parametros activos). Sobre esa base, el compresor de ZeroDRAM (repositorio `zerodram/large`) redondea y reajusta los pesos originales para producir un unico archivo de 10,7 GB optimizado para lectura secuencial desde SSD. No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo fases de RLHF o DPO; esas caracteristicas proceden del modelo base de Qwen y no se detallan en la model card.

La innovacion tecnica no esta en el entrenamiento sino en el runtime: ZeroDRAM lee del disco solo los expertos necesarios para cada token, predice los expertos del siguiente token y mantiene en memoria los de uso mas frecuente. El parametro `--memory` fija el limite total del proceso (pesos, conversacion y programa) y afecta solo a la velocidad, no a la respuesta; la opcion `--prefer 1` modifica ligeramente las respuestas al preferir expertos ya cargados en memoria. El modelo no ha sido creado ni verificado por el equipo de Qwen.

## Capacidades

- Generacion de texto conversacional multi-turno en modo chat.
- Escritura y asistencia con codigo (la model card indica que "escribe codigo").
- Capacidades multilingues en 11 idiomas: ingles, chino, italiano, frances, aleman, espanol, portugues, ruso, japones, coreano y arabe.
- Despliegue con interfaz compatible con la API de OpenAI mediante el subcomando `serve`.
- Ejecucion sin GPU en macOS (incluidos portatiles Apple Silicon), Windows 10/11 y Linux x86-64 o arm64.
- Ajuste del presupuesto de memoria en tiempo de ejecucion (de 8 GB hasta 1 GB).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Ejecucion local en portatil sin GPU: un MacBook Air M4 de 16 GB puede servir el modelo con un limite de 4 GB a 18-19 tokens por segundo y 1,4 s hasta el primer token, lo que permite tener un asistente de chat de 30B funcionando sin tarjeta grafica.
- Escritorio y entornos con poca RAM: con 2 GB el modelo genera a 6,9 tokens/s (12 tokens/s con `--prefer 1`) y con 1 GB a 2,9 tokens/s, adecuado para equipos antiguos o mini-PCs donde no cabria ninguna otra cuantizacion de 30B.
- Asistente de programacion offline: el modelo escribe codigo y funciona integrado en la interfaz compatible con OpenAI (`serve`), por lo que puede conectarse a editores o scripts que hablen con dicha API sin salir a la nube.
- Atencion al cliente y chat multilingue: al cubrir 11 idiomas y modo chat, sirve para prototipos de atencion en espanol, ingles, chino o arabe en entornos con memoria limitada; la longitud de contexto no esta documentada.
- Procesamiento por lotes en servidores sin GPU: en un servidor con SSD rapido y CPU se puede usar ZeroDRAM como backend de generacion por lotes; con una NVIDIA A100 y la opcion `--gpu` el rendimiento sube a unos 88 tokens/s.
- Investigacion sobre offload a SSD: el proyecto publica mediciones completas en `docs/results.md` de divergencia y velocidad, lo que lo convierte en banco de pruebas para estudiar inferencia MoE con expertos en disco.
- Demostraciones educativas: permite mostrar en un aula o charla un modelo de 30.000 millones de parametros ejecutandose integramente en local, sin conexion y sin acelerador.

## Benchmarks y rendimiento

La model card incluye una comparativa de divergencia de probabilidades respecto al original y acierto en 979 preguntas de MMLU, junto con datos de velocidad en un MacBook Air M4 de 16 GB (ZeroDRAM 3.0).

| Archivo | Tamano | Divergencia | MMLU (979 preguntas) |
|---|---|---|---|
| Original | 61,1 GB | 0 | 78,8 % |
| Q4_K_M (llama.cpp) | 18,6 GB | 0,014 | 78,5 % |
| UD-Q3_K_XL (llama.cpp) | 13,8 GB | 0,035 | 78,5 % |
| Este archivo (ZeroDRAM) | 10,7 GB | 0,054 | 77,9 % |
| UD-IQ2_M (llama.cpp) | 10,8 GB | 0,072 | 76,3 % |
| UD-Q2_K_XL (llama.cpp) | 11,8 GB | 0,073 | 76,7 % |

Rendimiento en MacBook Air (M4, 16 GB, sin ventilador), servidor persistente, 8 preguntas:

| Limite de memoria | Tokens/s | Primer token | Lectura SSD por token |
|---|---|---|---|
| 8 GB | 30-40 | 0,2-0,4 s | 10-19 MB |
| 4 GB | 18-19 | 1,4 s | 104 MB |
| 4 GB con `--prefer 1` | 28 | 1,5 s | 80 MB |
| 2 GB | 6,9 | 1,8 s | 304 MB |
| 2 GB con `--prefer 1` | 12 | 1,7 s | 199 MB |
| 1 GB | 2,9 | 1,9 s | 694 MB |

Con NVIDIA A100 y `--gpu`: aproximadamente 88 tokens/s. No hay datos de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; en modo GPU se ha medido con una NVIDIA A100 y `--gpu`, sin detalle del consumo de memoria de video.
- Memoria del sistema: desde 1 GB (2,9 tokens/s), con 2 GB (6,9-12 tokens/s), 4 GB (18-28 tokens/s) y 8 GB (30-40 tokens/s). El limite incluye pesos, conversacion y programa.
- Almace­namiento: SSD con el archivo `.zdram` de 10,7 GB; el rendimiento depende directamente de la velocidad de lectura del SSD (hasta 694 MB/token con 1 GB de memoria).
- Cabe en GPU de consumo solo a traves del runtime ZeroDRAM con offload a SSD; no se listan compatibilidades concretas con RTX 4090 u otras tarjetas de consumidor.
- Opciones de despliegue: aplicacion de escritorio ZeroDRAM para macOS (M4 probado), Windows 10/11 y Linux x86-64/arm64; linea de comandos `zerodram get qwen3-30b`, `zerodram chat` y `zerodram serve` (API compatible con OpenAI). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 0,2-0,4 s hasta el primer token con 8 GB; 1,4-1,9 s con 4 GB o menos. 30-40 tokens/s en el mejor caso local, 88 tokens/s en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Rendimiento de referencia | Licencia | Runtime |
|---|---|---|---|---|---|---|
| ZeroDRAM Qwen3-30B-A3B-Instruct-2507 | 30B totales, ~3B activos | `.zdram`, 10,7 GB | no disponible | MMLU 77,9 %; 30-40 tok/s en M4 con 8 GB | Apache-2.0 | Solo ZeroDRAM >= 2.1 |
| Qwen3-30B-A3B-Instruct-2507 (original) | 30B totales, ~3B activos | safetensors, 61,1 GB | no disponible | MMLU 78,8 % | Apache-2.0 | Transformers, vLLM, llama.cpp (con conversion) |
| UD-IQ2_M (llama.cpp) | 30B totales, ~3B activos | GGUF, 10,8 GB | no disponible | MMLU 76,3 %, divergencia 0,072 | Apache-2.0 | llama.cpp |
| UD-Q2_K_XL (llama.cpp) | 30B totales, ~3B activos | GGUF, 11,8 GB | no disponible | MMLU 76,7 %, divergencia 0,073 | Apache-2.0 | llama.cpp |
| Q4_K_M (llama.cpp) | 30B totales, ~3B activos | GGUF, 18,6 GB | no disponible | MMLU 78,5 %, divergencia 0,014 | Apache-2.0 | llama.cpp |

## Limitaciones y advertencias

- Los pesos no son los originales de Qwen: el compresor de ZeroDRAM redondea y reajusta los pesos, por lo que las respuestas difieren del modelo base; la divergencia de probabilidades es 0,054.
- Dependencia total del runtime: el archivo solo funciona con ZeroDRAM 2.1 o superior y es incompatible con llama.cpp, Transformers, vLLM, Ollama y TGI, lo que impide su uso en pipelines estandar.
- El modelo no ha sido creado ni verificado por el equipo de Qwen; no hay soporte oficial ni garantias de calidad.
- `--prefer 1` altera ligeramente las respuestas al priorizar expertos ya cargados en memoria.
- La longitud de contexto no esta documentada; no se puede asumir la del modelo base sin verificación.
- El rendimiento cae drasticamente con poca memoria: 2,9 tokens/s con 1 GB y lectura de 694 MB por token exigen un SSD rapido para evitar latencias muy altas.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; son los heredados del modelo base cuantizado.
- Uso comercial permitido por Apache-2.0, pero sujeto a las condiciones de Apache-2.0 y a la ausencia de soporte del proyecto original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente y sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Compresor de ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Mediciones de resultados: https://github.com/zerodram/zerodram/blob/main/docs/results.md
- Instrucciones desde codigo fuente: https://github.com/zerodram/zerodram#start
- Descargas de la aplicacion: https://github.com/zerodram/zerodram/releases/latest
- App macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Programa Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
