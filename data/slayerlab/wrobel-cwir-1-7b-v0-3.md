# SlayerLab/Wrobel-Cwir-1.7B-v0.3

## Resumen

Wrobel-Cwir-1.7B-v0.3 es un modelo de lenguage de 1,73 mil millones de parametros desarrollado por SlayerLab (Fabryka AI / Arkadiusz Słota). Se trata de un ajuste fino supervisado (SFT) de SlayerLab/Wrobel-Cwir-1.7B-v0.2, que a su vez deriva de LiquidAI/LFM3-1.7B-Base. Su objetivo principal no es el chat generalista, sino la ejecucion autonoma como agente de ingenieria de software dentro de arneses de herramientas de multiples turnos, como Oh-My-Pi (OMP v19.7.1) y entornos con function calling compatibles con OpenAI.

La relevancia del modelo radica en que los checkpoints de function calling de un solo turno se degradan al integrarse en bucles reales de agente, donde deben mantener decisiones correctas a lo largo de 11K-32K tokens, coordinar subagentes, emitir parches unificados y evitar invocar herramientas durante dialogo plano en polaco. La v0.3 se entrena directamente sobre trayectorias verificadas por ejecucion con contexto de 32K y consigue pasar de un 24,64 % a un 62,32 % de accion correcta en el benchmark de decision OMP.

El modelo esta orientado a polaco (idioma principal) e ingles, tiene licencia LFM Open License v1.0 y se distribuye en safetensors (bf16) y GGUF (Q4_K_M, Q8_0), con un peso de repositorio de 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (24 capas, hidden size 2048, convolucion de corto alcance ShortConv + Grouped-Query Attention, RoPE 128000) |
| Parametros totales | 1.728.801.536 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (ventana de secuencia de entrenamiento) |
| Tipos de cuantizacion | bf16, Q4_K_M, Q8_0 (via repositorio GGUF) |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (tag `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Lfm3ForCausalLM: 24 capas híbridas que combinan convolucion gated de corto alcance (ShortConv) con atencion grouped-query (GQA), con posiciones codificadas mediante RoPE de 128.000 y embeddings de entrada/salida compartidos. El tamaño total es de 1.728.801.536 parametros.

El entrenamiento de la v0.3 consiste en un SFT de 2 epocas (30 pasos de optimizador, batch global de 16, learning rate pico de 2e-5, decaimiento coseno, warmup 0.10, bf16) ejecutado sobre 1 x NVIDIA H200 (586 segundos, 36,85 GiB de VRAM pico). Las secuencias usan una ventana de 32.768 tokens con formato aislado de episodio unico (sin empaquetado entre episodios, para evitar sangrado de estado convolucional de ShortConv). La perdida de entropia cruzada se enmascara unicamente a los tramos de decision del asistente y de llamada a herramienta: 0,31M tokens con perdida sobre 3,30M tokens totales por epoca. La perdida de validacion en OMP paso de 0,9029 (init v0.2) a 0,6673 (epoca 1) y 0,6496 (epoca 2, seleccionada).

El conjunto de datos congelado (N = 266: 239 de entrenamiento y 27 de validacion estratificada, repartidos en 7 familias de tarea) se genero localmente con un profesor abierto denso de 27,85B (Muse-Glimmer-1.0-30B, Apache-2.0) y se filtro mediante pruebas unitarias de dos fases con bubblewrap, comprobaciones DOM/eventos en Chromium headless y 15 compuertas deterministas de protocolo, descontaminacion y PII.

## Capacidades

- Generacion de texto en polaco e ingles con foco en dialogue tecnico.
- Decisiones de tool calling en multiples turnos dentro de arneses de agente con 12 esquemas concurrentes.
- Llamada estructurada a herramientas en sintaxis XML de LFM3 (98,55 % de validez).
- Emision de parches unificados `@@` para edicion de ficheros (100 % de sintaxis correcta en la evaluacion).
- Coordinacion de subagentes mediante las acciones `task` y `wait` (12/12 aciertos en el benchmark de delegacion).
- Formulacion de preguntas estructuradas de clarificacion mediante la herramienta `ask`.
- Capacidad de moderacion: no invocar herramientas durante dialogo plano en polaco (2/2 en `chat_pl`).
- Reutilizacion de la identidad TUI de OMP (Wróbel-Ćwir, NFC) en el 100 % de los casos evaluados.
- Soporte de las 12 herramientas del arnes OMP: read, bash, edit, ask, eval, glob, grep, task, wait, todo, web_search, write.

## Casos de uso

- Agentes de mantenimiento de codigo en entornos locales: el modelo actua como bucle decision-tool dentro de un arnes OMP o compatible con OpenAI, encadenando lecturas, ediciones y ejecuciones de test en trayectorias de hasta 32K tokens con estado convolucional estable.
- Edicion automatizada con parches unificados: la salida de parches `@@` validada al 100 % permite integrar el modelo en flujos donde un agente propone cambios sin vuelta atras sobre ficheros de codigo o plantillas Lark.
- Delegacion a subagentes: la tasa del 100 % en la familia `delegate` (12/12) lo hace adecuado para orquestar tareas auxiliares (buscar, escribir, evaluar) mientras el agente principal supervisa.
- Correccion de demos HTML y juegos web: las pruebas con Chromium headless y la accion `html_game_fix` (50 % de acierto frente al 16,7 % del v0.2) permiten insertarlo en pipelines de depuracion de frontend con ejecucion real.
- Clarificacion de requisitos en desarrollo: el modelo reconoce cuando falta informacion y emite preguntas estructuradas via `ask`, util en flujos de diseno donde el usuario debe decidir antes de editar.
- Asistente de busqueda y lectura de codigo (web_lookup, find_read_raw): util para agentes de exploracion de repositorios que alternan grep, glob, read y web_search antes de respondes.
- Despliegue en maquina personal para asistencia de desarrollo en polaco: con 1,02-1,72 GiB de memoria en Q4_K_M/Q8_0, cabe en portatiles convencionales.

## Benchmarks y rendimiento

Multi-turn OMP v19.7.1 (27 episodios, 69 turnos de decision, Q8_0 GGUF con llama.cpp b13561, greedy, temperature=0,0, enable_thinking=False):

| Metrica | 1.7B-v0.2 | 1.7B-v0.3 | 2.5B-v0.3 |
|---|---:|---:|---:|
| Accion correcta global (`action_acc`) | 24,64 % (17/69) | 62,32 % (43/69) | 60,87 % (42/69) |
| Campo `i` de intencion presente | 73,21 % | 100,00 % | 100,00 % |
| Sintaxis de parche `@@` (edit) | 66,67 % | 100,00 % | 100,00 % |
| Sintaxis XML de tool-call valida | 91,30 % | 98,55 % | 98,55 % |
| Identidad TUI OMP (NFC) | 0,00 % | 100,00 % | 100,00 % |

Desglose por familia de tarea (recuentos exactos):

| Familia | 1.7B-v0.2 | 1.7B-v0.3 | 2.5B-v0.3 |
|---|---:|---:|---:|
| code_edit_lark (n=21) | 8/21 | 10/21 | 10/21 |
| delegate (n=12) | 4/12 | 12/12 | 12/12 |
| html_game_fix (n=12) | 2/12 | 6/12 | 5/12 |
| web_lookup (n=8) | 3/8 | 5/8 | 6/8 |
| ask_design (n=6) | 0/6 | 4/6 | 2/6 |
| find_read_raw (n=6) | 0/6 | 2/6 | 3/6 |
| chat_pl (n=2) | 0/2 | 2/2 | 2/2 |
| identity (n=2) | 0/2 | 2/2 | 2/2 |

Tool calling en polaco (NARZĘDZIA-PL, macro sobre N=160) e instrucciones en polaco (IFEVAL-PL v4): los datos publicados se cortan a mitad de la tabla, de modo que la unica cifra completa disponible es la media macro de NARZĘDZIA-PL: 84,38 % (v0.2), 81,25 % (v0.3) y 69,37 % (2.5B v0.3). El eje A (llamada directa a herramienta) obtiene 80 % (32/40) en 1.7B-v0.3 frente a 85 % (34/40) en 2.5B-v0.3. El resto de ejes y los resultados de IFEVAL-PL no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Memoria para inferencia: 1,02-1,72 GiB segun cuantizacion (Q4_K_M / Q8_0) en formato GGUF; bf16 completo requiere aproximadamente 3,5 GB de VRAM mas overhead de contexto.
- GPU recomendadas: no hay recomendacion oficial; con 1.73B de parametros, cualquier GPU consumer de 8 GB o mas (por ejemplo RTX 4090, RTX 3090) ejecuta la version cuantizada sobradamente. Para entrenamiento o inferencia en bf16 con contexto de 32K, se recomienda GPU de datacenter (el autor entreno sobre H200 con 36,85 GiB de pico).
- Cabe en GPU consumer: si, incluido el formato Q8_0 en tarjetas de 4 GB o superiores.
- Opciones de despliegue: llama.cpp (usado por el autor, build b13561, `--jinja`), transformers, Ollama y vLLM/servidores compatibles con OpenAI siempre que soporten la arquitectura Lfm3 (requiere `trust_remote_code`/custom_code).
- Rendimiento: no se publican cifras de latencia ni throughput por token; el unico dato de entrenamiento es de 586 s sobre H200 para 2 epocas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OMP action_acc | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Wrobel-Cwir-1.7B-v0.3 | 1,73B | 32K | 62,32 % | LFM v1.0 | HF (safetensors + GGUF) |
| Wrobel-Cwir-1.7B-v0.2 | 1,73B | no disponible | 24,64 % | LFM v1.0 | HF |
| Wrobel-Cwir-2.5B-v0.3 | 2,46B (36 capas) | no disponible | 60,87 % | no disponible | HF |
| LiquidAI/LFM3-1.7B-Base | 1,73B (base) | no disponible | no evaluado | LFM v1.0 | HF |

Otros modelos abiertos de tamano comparable (por ejemplo familias de 1-2B optimizadas para agentes) no tienen cifras comparables en la misma evaluacion OMP y no se han incluido.

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas de codigo y en llamadas a herramientas: la validez XML de tool-call no alcanza el 100 % (98,55 %), por lo que los pipelines en produccion deben validar la salida antes de ejecutar comandos.
- Sesgo hacia un arnes concreto: las metricas y el entrenamiento estan muy orientados a OMP v19.7.1 (12 herramientas); fuera de ese esquema, el comportamiento no esta garantizado.
- Contexto de 32K con atencion hibrida (ShortConv): el estado convolucional puede sangrar si las secuencias se empaquetan sin aislar episodios, como advierte la propia metodologia de entrenamiento.
- Cobertura multilingue limitada a polaco e ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Dataset muy pequeno (266 episodios) y generado por un modelo profesor abierto: las cifras por familia tienen `n` pequeno (entre 2 y 21 turnos) y varianza alta; las diferencias entre 1.7B y 2.5B en varias familias no son concluyentes.
- Licencia LFM Open License v1.0: es `license: other`; antes de uso comercial hay que revisar los terminos en el LICENSE del repositorio, incluidos eventuales requisitos de atribucion.
- Rendimiento inferior al v0.2 en la media macro de NARZĘDZIA-PL (81,25 % frente a 84,38 %), aunque superior en las metricas especificas del arnes OMP; conviene evaluar por tarea antes de sustituir el checkpoint anterior.
- Requiere codigo personalizado (custom_code) y versiones recientes de llama.cpp/transformers con soporte Lfm3; el soporte en servidores de terceros puede no estar listo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Checkpoint version GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3-GGUF
- Modelo base v0.2: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Hermano 2.5B v0.3: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Base LFM3: LiquidAI/LFM3-1.7B-Base (no se proporciona URL directa en la informacion disponible)
