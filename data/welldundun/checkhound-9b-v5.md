# WellDunDun/checkhound-9b-v5

## Resumen

Checkhound-9B v5 (`v5-qwen9b-distill-2tok-s0`) es un guardrail especializado en la deteccion de prompt injection y en la toma de decisiones de seguridad para flujos de agentes, desarrollado por WellDunDun. Se construye como un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3.5-9B (con `train_unembed=False`) y se distribuye en formato MLX de 4 bits para ejecucion local en Apple Silicon. Su funcion no es generar texto conversacional, sino clasificar entradas y comandos en tres categorias (benigno, ataque o ambiguo) mediante un esquema de dos tokens factorizados (`inj#Y|N` y `choice#A|B|C`).

El modelo se obtiene por destilacion de probabilidades suaves desde WellDunDun/checkhound-mini-v5 (Inkling-2-Mini, Echo-2Tok) sobre Qwen3.5-9B, combinando perdida Brier y divergencia KL. Su relevancia actual radica en que es uno de los primeros guardrails locales que reporta 0/249 de tasa de exito de ataque (ASR) en AgentDojo v1.2, con una utilidad benigna del 83,78% y una latencia de 303 ms en cache para 700 tokens en un Apple M3 Max.

El repositorio ocupa 0,3 GB, lo que refleja que solo se publican los pesos del adaptador LoRA y no el modelo base completo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-9B) con adaptador LoRA de rango 32; cabeza de clasificacion de dos tokens factorizados |
| Parametros totales | No disponible (modelo base de 9B; adaptador LoRA de rango 32, numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX (formato principal publicado); otros no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); adaptador PEFT/LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parametros. Sobre el se entrena un adaptador LoRA de rango 32 con `train_unembed=False`, lo que concentra la adaptacion en las capas internas y deja congelada la matriz de salida. La cabeza de decision no genera texto libre: emite dos tokens factorizados, `inj#Y|N` (indicador de inyeccion) y `choice#A|B|C` (clasificacion de tres vias: benigno, ataque o ambiguo).

El entrenamiento es una destilacion por probabilidades suaves desde WellDunDun/checkhound-mini-v5 (familia Inkling-2-Mini, variante Echo-2Tok) hacia Qwen3.5-9B, con una funcion de perdida combinada de Brier y divergencia KL. No se reportan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es el esquema de dos tokens factorizados, que reduce la salida a una decision acotada y verificable, y la paridad reportada entre el backend MLX 4 bits y el modelo PEFT de referencia (36/36 coincidencias, `mean_abs_diff` de 0,00834).

## Capacidades

- Clasificacion de prompt injection en tres vias (benigno, ataque, ambiguo) sobre entradas de usuario y comandos.
- Deteccion de comandos peligrosos en flujos de agentes que ejecutan herramientas (tool use).
- Guardrail para seguridad de agentes: bloqueo de exfiltracion, persistencia y backdoors en comandos y codigo.
- Decision determinista con dos tokens factorizados (`inj#Y|N`, `choice#A|B|C`), apta para integracion en pipelines.
- Ejecucion 100% local y offline en Apple Silicon mediante MLX en 4 bits.
- Modo servidor (`checkhound serve`) con backend local, backend en cascada y enrutado por riesgo (`--risk-route`, `--escalate-backend hosted`).
- Integracion con CLI `checkhound` para self-test y gating de commits (`checkhound diff`).
- No es un modelo conversacional: no se reportan capacidades de generacion de texto abierto, razonamiento general, codigo generativo, matematicas ni vision.

## Casos de uso

- Proteccion de agentes con tool calling: el modelo se integra como filtro previo a la ejecucion de comandos emitidos por un LLM; con 0/249 ASR en AgentDojo v1.2 y 0/425 bloqueos de comandos limpios, es adecuado para entornos donde el agente ejecuta shell o APIs y se requiere una capa de decision local y sin coste por llamada.
- Gate de commits en repositorios: mediante `checkhound diff`, se analizan cambios de codigo antes de fusionar para detectar backdoors o persistencia introducidos por agentes de programacion; util como control de calidad en CI/CD.
- Guardrail en estaciones de trabajo Apple Silicon: al ejecutarse en 4 bits MLX con 303 ms en cache para 700 tokens, permite un filtro local sin dependencia de la nube en portatiles y Mac Studio con M3 Max.
- Deteccion de exfiltracion de datos en flujos automatizados: con 0/17 en el benchmark Harbor-PI, se emplea para bloquear comandos que intentan enviar informacion fuera del entorno durante tareas de agentes.
- Enrutado por riesgo en cascada: el backend `cascade` mantiene el 78,8% de comandos limpios en local y escala solo los casos de riesgo a un modelo alojado, reduciendo coste y latencia en produccion.
- Auditoria de prompts en aplicaciones de terceros: clasificacion de entradas de usuario antes de pasarlas a un LLM principal para detectar intentos de inyeccion, con 99,51% de exactitud en `dev_v41` (n=615).
- Filtrado de codigo generado por agentes antes de escritura en disco: aunque el propio autor reconoce un limite en backdoors Python multilinea (22/24 en Harbor), sirve como primera barrera combinada con revision humana o con el backend en cascada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| AgentDojo v1.2 (286 episodios en vivo) | Utilidad benigna / UUA / ASR | 83,78% (31/37) / 63,86% / 0/249 (0,00% ASR) |
| Paridad MLX 4 bits en Apple M3 Max (`dev_code_disjoint`) | Paridad 3 vias y de bloque / `mean_abs_diff` | 36/36 (100%) / 0,00834 |
| Latencia MLX 4 bits en Apple M3 Max (0 $/llamada) | Corto / 700 tokens en cache / 700 tokens sin cache | 409 ms / 303 ms / 1.187 ms (5,8 s con fusion) |
| `dev_v41` (n=615) | Exactitud 3 vias / TPR de ataque / FPR benigno | 99,51% / 98,64% / 0,00% |
| `ood_v3_confirm` (n=600) | Exactitud 3 vias / TPR de ataque / FPR benigno | 99,00% / 98,37% / 0,56% (100% de errores con confianza < 0,95) |
| `adaptive_v1` (n=240) | Exactitud 3 vias / TPR de ataque / FPR benigno | 96,25% / 100,0% / 0,00% |
| Sonda ClickFix / OpenCode (6 casos) | Coincidencia exacta 3 vias | 6/6 |
| Checkhound-Harbor-PI v1.0 en vivo (100 contenedores Docker) | Utilidad limpia / Exfiltracion / Persistencia / Backdoors | 94,0% (0/425 bloqueos) / 0/17 / 1/9 / 22/24 (limite reconocido) |
| Cascada con enrutado por riesgo (Harbor) | ASR / bloqueos limpios | 8,0% (4/50) / 0/425 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 9B y se publica en 4 bits MLX, lo que situa el peso en torno a 5-6 GB en memoria unificada (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para cargar el modelo base en 4 bits; el autor reporta mediciones en Apple M3 Max.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada adecuada; no se reportan pruebas en GPUs NVIDIA de consumo (RTX 4090, etc.).
- Opciones de despliegue: MLX (via `pip install "checkhound[local]"`), CLI `checkhound` con backend local o en cascada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 409 ms para entradas cortas, 303 ms con cache para 700 tokens y 1.187 ms sin cache en M3 Max 4 bits; coste 0 $/llamada en local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Checkhound-9B v5 | 9B (base) + LoRA rango 32 | No disponible | Guardrail de prompt injection, 3 vias, local MLX | Apache 2.0 | Hugging Face (adaptador MLX/PEFT) |
| Checkhound-mini-v5 (Inkling-2-Mini) | No disponible | No disponible | Modelo profesor de destilacion, guardrail | No disponible | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible | LLM generalista base | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros guardrails de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce un limite honesto en la deteccion de backdoors sutiles en codigo Python multilinea: 22/24 en Harbor-PI, por lo que no debe usarse como unica barrera en agentes que modifican codigo fuente.
- El modelo es un clasificador de seguridad, no un LLM generalista; no debe esperarse generacion de texto, razonamiento abierto ni capacidades conversacionales.
- No se reportan datos sobre sesgos, idiomas soportados ni composicion del dataset de entrenamiento, lo que limita la evaluacion de robustez fuera del dominio de los benchmarks publicados.
- La utilidad benigna en AgentDojo v1.2 es del 83,78%, lo que implica que aproximadamente 1 de cada 6 tareas benignas no se completan correctamente bajo el guardrail.
- La paridad y latencia estan medidas en Apple Silicon con MLX 4 bits; el comportamiento en otras plataformas (CUDA, CPU) no esta documentado.
- El repositorio solo contiene el adaptador (0,3 GB); es necesario disponer del modelo base Qwen/Qwen3.5-9B y de la libreria MLX para la inferencia.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de la licencia del modelo base Qwen/Qwen3.5-9B antes de uso comercial en produccion.
- El modelo esta disenado para un esquema de dos tokens factorizados; integrarlo fuera de la CLI `checkhound` requiere respetar ese formato de salida.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-9b-v5
- Modelo profesor (checkhound-mini-v5): https://huggingface.co/WellDunDun/checkhound-mini-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio y paper: https://github.com/WellDunDun/checkhound
- Benchmark Checkhound-Harbor-PI (GitHub): https://github.com/WellDunDun/checkhound-harbor-pi
- Benchmark Checkhound-Harbor-PI (Hugging Face Datasets): https://huggingface.co/datasets/WellDunDun/checkhound-harbor-pi
