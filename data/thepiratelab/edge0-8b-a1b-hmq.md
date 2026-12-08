# thepiratelab/Edge0-8B-A1B-HMQ

## Resumen

Edge0-8B-A1B-HMQ es un checkpoint cuantizado a 4 bits del modelo inclusionAI/Edge0-8B-A1B-preview, empaquetado por thepiratelab en el formato propietario HeavyMetal HMQ v1 (`AFFINE4_G64`) para inferencia nativa en Apple Silicon con Metal 4.1. El modelo base emplea la arquitectura BailingMoeV3, un transformer con mezcla de expertos (MoE) de 24 capas que combina 18 capas de atencion recurrente KDA con 6 capas de atencion latente MLA, y activa aproximadamente 1000 millones de parametros por token sobre un total de 8000 millones. El paquete pesa 4,17 GiB en un unico fichero `weights.hmq` acompanado de sumas de verificacion BLAKE3-256 en `manifest.json`.

La propuesta de este artefacto no es el modelo en si, sino el formato de distribucion: un checkpoint listo para ejecutarse en Macs con Metal 4.1 y al menos 16 GB de memoria unificada, sin necesidad de convertir pesos ni de recurrir a runtimes de terceros. Se orienta a chat local de baja latencia, autocompletado, el endpoint compatible con Claude Code (`/v1/messages`) y un motor de decision denominado System-1 Jev Decision Engine expuesto en `POST /v1/decide`.

Es relevante ahora porque ejemplifica una tendencia concreta: la aparicion de formatos de cuantizacion y runtimes especificos por plataforma que compiten con GGUF y MLX en el segmento de inferencia local en hardware de Apple. La licencia Apache 2.0 del modelo base facilita su adopcion comercial, aunque el ecosistema HeavyMetal y el propio formato HMQ son propietarios y con escasa documentacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3 (MoE; 24 capas: 18 KDA recurrent + 6 MLA latent attention) |
| Parametros totales | 8B (aproximado, segun el nombre del modelo) |
| Parametros activos | 1B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit `AFFINE4_G64` (formato HeavyMetal HMQ v1); cache KV MLA en `Q8_0` paginado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.hmq` (4,17 GiB) + `manifest.json` con checksums BLAKE3-256 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 24 capas que alterna dos mecanismos de atencion: 18 capas de atencion recurrente KDA (Kimi Delta Attention) y 6 capas de atencion latente MLA (Multi-head Latent Attention). Esta combinacion busca reducir el coste de memoria de la cache KV manteniendo capacidad de contexto largo; en este empaquetado la cache MLA se almacena en `Q8_0` paginado con un tamano de 246 KiB por pagina de 64 tokens. El modelo activa aproximadamente 1B de parametros sobre 8B totales, lo que lo situa en la categoria de MoE disperso de baja activacion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. El autor del empaquetado tampoco documenta procesos de calibracion de la cuantizacion mas alla de la mencion al esquema `AFFINE4_G64` (cuantizacion afin de 4 bits con grupo de 64). La innovacion destacable de este artefacto es el propio formato HMQ y su integracion con Metal 4.1, no cambios en el modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado `text-generation` y `conversational`.
- Razonamiento y generacion de codigo: el autor menciona explicitamente el uso con Claude Code a traves del endpoint `/v1/messages`.
- Autocompletado de baja latencia, orientado a edicion en local.
- Motor de decision "System-1" mediante `POST /v1/decide`, pensado para decisiones rapidas de un solo paso.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio esta vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Chat local en Mac: el checkpoint se ejecuta con el daemon de HeavyMetal sobre Metal 4.1 en equipos con 16 GB o mas de memoria unificada, lo que permite tener un asistente conversacional sin conexion y sin depender de APIs externas.
- Autocompletado en el editor: gracias a la activacion de solo 1B de parametros y a la cache KV paginada, el modelo puede responder con latencia baja en peticiones cortas, adecuado para sugerencias inline mientras se escribe codigo o texto.
- Integracion con Claude Code: el endpoint `/v1/messages` permite apuntar herramientas compatibles con la API de Anthropic a una instancia local, util para equipos que quieren mantener el codigo en la maquina.
- Ruta rapida `"model": "auto"`: el runtime puede seleccionar este checkpoint para peticiones que no requieren razonamiento profundo, reduciendo el coste frente a modelos mayores en el mismo equipo.
- Decisiones de un solo paso: el endpoint `/v1/decide` esta pensado para clasificacion o enrutamiento rapido dentro de pipelines locales, por ejemplo elegir que herramienta invocar o si escalar una peticion a un modelo mayor.
- Prototipado y evaluacion de MoE en Apple Silicon: investigadores pueden comparar el comportamiento de un MoE de 8B con 1B activos frente a modelos densos del mismo tamano en hardware de consumo, usando un unico fichero verificado por BLAKE3.
- Distribucion reproducible de pesos: los checksums BLAKE3-256 del `manifest.json` permiten verificar la integridad del checkpoint en entornos donde la cadena de suministro de modelos es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16 GB o mas de RAM unificada, segun el propio autor; el fichero de pesos ocupa 4,17 GiB y hay que sumar la cache KV MLA en `Q8_0` y el overhead del runtime.
- GPU recomendadas: exclusivamente Apple Silicon con soporte de Metal 4.1 (familias M-series). No hay soporte declarado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 16 GB o superior; no aplica a GPUs discretas de consumo.
- Opciones de despliegue: runtime HeavyMetal (`hm pull`, `hm service restart`, `hm run`) con el daemon local; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que el objetivo es baja latencia en local.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Edge0-8B-A1B-HMQ | 8B (aprox.) | 1B (aprox.) | no disponible | HMQ 4-bit / HeavyMetal (Metal 4.1) | Apache 2.0 | Hugging Face, repo de 4,5 GB |
| inclusionAI/Edge0-8B-A1B-preview | 8B (aprox.) | 1B (aprox.) | no disponible | pesos originales (no disponible) | no disponible | Hugging Face |
| Alternativas densas de ~8B en GGUF/MLX | ~8B | 8B | variable | GGUF / MLX | variable | amplia |

La comparacion con modelos de la misma categoria es limitada porque no se dispone de datos de rendimiento ni de contexto del modelo base. La diferencia principal frente a alternativas densas de tamano similar es la activacion dispersa (1B de 8B), que reduce el coste computacional por token, y la dependencia de un runtime y formato propietarios.

## Limitaciones y advertencias

- Dependencia de plataforma: solo funciona en Apple Silicon con Metal 4.1 y el runtime HeavyMetal; no hay soporte para CUDA, ROCm ni CPU generica.
- Formato propietario: HMQ v1 no es un estandar abierto y no se puede cargar con llama.cpp, Ollama, vLLM ni MLX sin conversion, que no esta documentada.
- Sesgos conocidos: no disponible; el autor no publica evaluacion de sesgos.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 8B con 1B activos, es esperable una tasa de error superior a la de modelos mayores, pero no hay datos que lo confirmen.
- Cobertura idiomatica: el campo de idiomas esta vacio, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Contexto maximo: no documentado; la cache KV paginada sugiere soporte de contexto largo, pero se desconoce el limite real.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar por separado la licencia del runtime HeavyMetal, que es un componente distinto del modelo.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Verificacion: se recomienda comprobar los checksums BLAKE3-256 del `manifest.json` antes de desplegar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thepiratelab/Edge0-8B-A1B-HMQ
- Modelo base: https://huggingface.co/inclusionAI/Edge0-8B-A1B-preview
- Runtime HeavyMetal: https://github.com/kacper-daftcode/HeavyMetal
