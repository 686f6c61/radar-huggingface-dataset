# raahemnabeel/deepseek-v4-flash-qb2-regen

## Resumen

DeepSeek-V4-Flash-0731 es un modelo de lenguaje causal de tipo Mixture-of-Experts desarrollado por DeepSeek-AI. La ficha que nos ocupa, `raahemnabeel/deepseek-v4-flash-qb2-regen`, no es un modelo nuevo sino un paquete de despliegue cuantizado y adaptado para ejecutarse en hardware Tenstorrent, concretamente en la plataforma QuietBox 2 (topología P300x2, cuatro ASIC Blackhole). El autor, raahemnabeel, mantiene los pesos originales sin modificar y los convierte localmente a su formato propietario `.ttq` en el primer arranque.

El modelo base es un transformer de 43 capas con 256 expertos enrutados (top-6 más un experto compartido por capa MoE), tres capas de entrada con enrutamiento por hash, 64 cabezas de atención, vocabulario de 129.280 tokens y 1.048.576 posiciones de embedding nativas. Su relevancia actual radica en que demuestra que un modelo de este tamaño y con contexto de hasta un millón de tokens puede servirse en hardware de inferencia no convencional (aceleradores Tenstorrent) mediante un binario nativo en C++20 sin dependencias de Python, PyTorch ni Docker en tiempo de servicio.

El paquete ofrece tres perfiles de contexto elástico (default de 4×256K, 1m de 1×1M y wide de 8×128K), lo que permite adaptar la ventana de contexto a la concurrencia exigida. Las métricas declaradas por el autor incluyen 98,0% en GSM8K sobre 50 prompts, 83-85% en MMLU sobre 100 prompts y hasta 94,5 tok/s agregados con ocho usuarios concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts (DeepseekV4ForCausalLM), 43 capas, 256 expertos enrutados con top-6 + 1 experto compartido por capa MoE, 3 capas de entrada con enrutamiento por hash, 64 cabezas de atencion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (solo se indica top-6 de 256 expertos por capa MoE) |
| Longitud de contexto | 262.144 tokens por defecto (perfil default: 4×256K elástico); 1.048.576 tokens en perfil 1m; 131.072 tokens en perfil wide (8×128K) |
| Tipos de cuantizacion | conversion local a formato `.ttq` (formato propietario Tenstorrent); no se detallan niveles de cuantizacion |
| Idiomas soportados | no disponible (el modelo es text-only; no se lista cobertura idiomatica) |
| Licencia | Apache-2.0 para el paquete y el runtime; licencia de los pesos segun el repositorio upstream |
| Formato de pesos | `.ttq` (generado localmente a partir del checkpoint upstream de deepseek-ai/DeepSeek-V4-Flash-0731) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Mixture-of-Experts (`DeepseekV4ForCausalLM`) con 43 capas. En cada capa MoE hay 256 expertos enrutados con seleccion top-6 mas un experto compartido, y las tres primeras capas emplean enrutamiento por hash. Dispone de 64 cabezas de atencion, un vocabulario de 129.280 tokens y 1.048.576 posiciones de embedding nativas, lo que habilita el contexto de un millon de tokens en el perfil `1m`.

El paquete de raahemnabeel no entrena ni modifica el modelo: descarga los pesos upstream (`7872f01b`) y los convierte localmente a `.ttq` en el primer arranque, una operacion que tarda entre 3 y 6 minutos en CPU y se cachea en `~/.cache/tt-model/dsv4-flash-ttq/`. La innovacion tecnica principal esta en el motor de servicio: un binario nativo x86_64 en C++20 (`bin/tt-lab`) con firmware RISC-V Blackhole embebido, sin Python, PyTorch ni tt-metal en tiempo de ejecucion. El servidor usa prefill troceado (`--prefill-chunk 640`), rafagas de decodificacion (`--decode-burst 4`), asignacion elastica de KV en DRAM (16 KiB en RAM de host para la cache de sesion) y residencia dinamica de expertos en dispositivo, con transiciones de unos 196 a 157 expertos residentes por capa segun el tier de contexto. No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 1.048.576 tokens en perfil `1m`).
- Modo de razonamiento o thinking mode, activable o desactivable mediante `"chat_template_kwargs": {"thinking": true}` o `false` (se corresponde con las etiquetas think del chat template).
- Llamada a funciones y herramientas al estilo OpenAI (`tools`, `tool_choice`).
- Programacion y matematicas, segun los resultados declarados (98,0% en GSM8K).
- Recuperacion de informacion en contexto muy largo (needle retrieval declarado al 100% en 2K, 8K, 16K y 30K tokens).
- API HTTP compatible con OpenAI: `GET /v1/models`, `POST /v1/chat/completions` y `POST /v1/completions`, con streaming y sin streaming.
- Modalidad exclusivamente de texto (sin vision ni audio).
- Tres perfiles de concurrencia y contexto elástico: `default` (4 usuarios × 256K), `1m` (1 usuario × 1M) y `wide` (8 usuarios × 128K).

## Casos de uso

- Analisis de repositorios y documentos extensos: con el perfil `1m`, un unico usuario puede cargar hasta 1.048.576 tokens, suficiente para procesar codebases completos o libros tecnicos en una sola pasada sin tecnicas de chunking.
- Atencion al cliente multi-turno: el perfil `default` mantiene cuatro sesiones elásticas de hasta 256K tokens cada una, con tier inicial de 16K y ampliacion dinamica de KV solo cuando la conversacion lo exige.
- Asistentes de programacion con tool calling: el soporte de `tools` y `tool_choice` al estilo OpenAI permite integrar el modelo en agentes que invocan compiladores, linters o APIs internas.
- Procesamiento de lote con alta concurrencia: el perfil `wide` atiende ocho usuarios simultaneos a 128K de contexto, adecuado para pipelines de clasificacion o resumen con trafico sostenido.
- Razonamiento matematico y resolucion de problemas: el modo thinking y la precision declarada en GSM8K (98,0% sobre 50 prompts) lo hacen utilizable para tutoria o generacion de explicaciones paso a paso.
- Despliegue en entornos sin pila Python: al ejecutarse como binario nativo C++20 sobre QuietBox 2, encaja en entornos bare-metal o con requisitos de reproducibilidad estricta, sin contenedores ni dependencias de cuentos de hadas de Python.
- Agente multi-paso con memoria larga: la cache KV de 16 GiB en RAM de host y el contexto elástico permiten mantener trazas de herramientas y observaciones intermedias durante sesiones prolongadas.

## Benchmarks y rendimiento

Resultados de precision declarados por el autor del paquete (la columna de referencia figura como no disponible en la model card):

| Evaluacion | Este paquete | Referencia | Prompts |
|---|---|---|---|
| GSM8K (exact match) | 98,0% (49/50) | — | 50 |
| MMLU | 83,0%-85,0% | — | 100 |
| Needle retrieval (2K / 8K / 16K / 30K tokens) | 100% (4/4) | — | 4 |
| Divergencia KL con prompt de 32K forzado por teacher | 0,00293 (97,66% top-1) | 0,0 | 128 pasos |

Rendimiento de servicio declarado:

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/u) | Total (tok/s) | E2EL (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| default (4×256K) | 126 | 128 | 1 | 1 | 406 | 310,3 | 60,7 | 51,3 | 2 (cifra truncada en la model card) |

Datos adicionales de la model card: decodificacion monousuario de 60,9 tok/s en perfil `1m` y 60,7 tok/s en `default`, con pico de 62,7 tok/s en prompts cortos; TTFT de 51-52 ms sobre aciertos de cache de prefijo de 4K; y 87,9-94,5 tok/s agregados con ocho usuarios concurrentes en perfil `wide`. El resumen tecnico indica asimismo 60 t/s con B=1 y 88-95 t/s con B=8.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent QuietBox 2 con cuatro ASIC Blackhole en topologia P300x2 (2× p300c). El paquete no esta pensado para GPU NVIDIA o AMD.
- CPU anfitriona: Linux x86_64 con AVX2 (nivel x86-64-v3) y driver `tt-kmd >= 2.11.0`.
- Memoria de host: 64 GiB o mas recomendados, para el staging de expertos y la cache KV de sesion de 16 GiB en RAM.
- Almacenamiento: alrededor de 325 GiB libres, de los cuales unos 156 GiB son el checkpoint upstream y unos 165 GiB los ficheros `.ttq` cacheados localmente.
- Tiempo de arranque: la carga de los cuatro chips Blackhole tarda unos 105 s; la conversion `.ttq` inicial, 3-6 minutos en CPU y solo ocurre una vez.
- No cabe en GPU de consumo: el despliegue requiere hardware Tenstorrent y el binario nativo incluido; no se mencionan rutas vLLM, llama.cpp, Ollama ni TGI.
- Opciones de despliegue: CLI `tt` (instalada via `tt-cli`, que incluye `tt-model`) con los comandos `tt serve`, `tt model ps` y `tt model stop`; variables de entorno `TT_DSV4_PROFILE` (`default`, `1m`, `wide`) y `--port`; fichero `SERVING.md` para `--prepare-only` y overrides de checkpoint y pesos.
- Latencia y throughput: segun los datos anteriores, TTFT de unos 406 ms en el escenario medido de 126 tokens de entrada, 60-62,7 tok/s por usuario en decodificacion monousuario y 87,9-94,5 tok/s agregados con ocho usuarios.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a modelos de la misma categoria en la informacion proporcionada. La siguiente tabla recoge unicamente los datos conocidos de este paquete y marca como no disponible cualquier dato de referencia.

| Aspecto | deepseek-v4-flash-qb2-regen | Alternativas comparables |
|---|---|---|
| Modelo base | deepseek-ai/DeepSeek-V4-Flash-0731 | no disponible |
| Parametros totales | no disponible | no disponible |
| Contexto maximo | 1.048.576 tokens (perfil `1m`) | no disponible |
| Hardware objetivo | Tenstorrent QuietBox 2 (4× Blackhole, P300x2) | no disponible |
| Licencia | Apache-2.0 (paquete y runtime); pesos segun upstream | no disponible |
| Rendimiento declarado | 98,0% GSM8K (50 prompts), 83-85% MMLU (100 prompts), 60-94,5 tok/s | no disponible |

## Limitaciones y advertencias

- Modalidad solo texto: no hay soporte de vision, audio ni multimodalidad.
- Los resultados de precision se basan en muestras muy pequenas (50 prompts en GSM8K, 100 en MMLU, 4 en needle retrieval); no deben interpretarse como evaluaciones estandar completas.
- La divergencia KL de 0,00293 frente a la referencia exacta indica que la conversion `.ttq` introduce ligeras diferencias numericas respecto al modelo original; conviene validar tareas sensibles a la precision numerica antes de produccion.
- El paquete esta atado a hardware Tenstorrent QuietBox 2 (P300x2, cuatro Blackhole) y a un binario x86_64 con AVX2; no es portable a GPU NVIDIA/AMD ni a ARM.
- Requiere unos 325 GiB de disco y 64 GiB de RAM de host; en entornos con menos recursos fallara el staging de expertos o la cache KV.
- El repositorio de Hugging Face ocupa 0,0 GB porque los pesos se descargan y convierten en el primer arranque; no es un artefacto autocontenido.
- La licencia del paquete es Apache-2.0, pero la model card remite a la licencia de los pesos del repositorio upstream; hay que verificar esa licencia antes de uso comercial.
- No hay informacion publicada sobre sesgos, cobertura idiomatica ni riesgo de alucinacion especifica de este modelo; los riesgos habituales de los LLM de gran escala aplican.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de comunidad ni de mantenimiento mas alla de la model card.
- El pipeline de servicio depende de la version del CLI `tt` y del driver `tt-kmd >= 2.11.0`; los cambios de version pueden afectar a la carga de los perfiles.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/raahemnabeel/deepseek-v4-flash-qb2-regen
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
