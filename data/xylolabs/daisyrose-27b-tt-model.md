# Xylolabs/DaisyRose-27B-tt-model

## Resumen

DaisyRose-27B-tt-model es un paquete de despliegue publicado por Xylolabs que ejecuta el modelo base RadixArk/DaisyRose-27B (27.000 millones de parametros) sobre aceleradores Tenstorrent Blackhole, en concreto sobre una unica chip P150, mediante los componentes tensix-runner y tensix-kernels sobre `ttnn==0.83.0`. El artefacto no es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en formato bfp4-packed (22,45 GB) que expone el modelo a traves de un servidor HTTP compatible con la API de OpenAI.

Su relevancia radica en que demuestra inferencia de un modelo de 27B en hardware no-GPU de arquitectura Tensix, con cuantizacion de 4 bits en bloque (bfp4) y soporte de tool calling y modo de razonamiento opcional. El paquete esta gestionado por `tt-model-manager` y requiere Linux x86_64, TT-KMD >= 2.11 y una Blackhole P150, lo que lo convierte en una alternativa especifica para entornos con QuietBox 2 o aceleradores Blackhole en lugar de GPUs convencionales.

La licencia del bundle es Apache-2.0 y los pesos heredan la licencia Apache-2.0 del modelo base. El proyecto se declara independiente y sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de RadixArk/DaisyRose-27B); el bundle anade kernels Tensix y cuantizacion bfp4 en bloque |
| Parametros totales | 27.000 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits); pesos en 22,45 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | bfp4-packed (`bfp4-packed/`, revision `e54813924349`); bundle gestionado por tt-model-manager |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), P300 (2 chips), P300x2 (4 chips) |
| Runtime | `ttnn==0.83.0`, tensix-runner, tensix-kernels, servidor HTTP OpenAI-compatible |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 |

## Arquitectura y entrenamiento

El modelo subyacente es RadixArk/DaisyRose-27B, un transformer de 27.000 millones de parametros del que esta ficha no dispone de detalles sobre datos de entrenamiento, numero de tokens, composicion del corpus ni tecnicas de alineacion (RLHF, DPO u otras). Lo que aporta el paquete `DaisyRose-27B-tt-model` es la capa de ejecucion: kernels Tensix compilados para `ttnn==0.83.0`, un runner compatible con la API de OpenAI y una cuantizacion bfp4-packed de los pesos que reduce el espacio a 22,45 GB, lo que permite cargar un modelo de 27B en una unica chip Blackhole P150.

La innovacion tecnica destacable es la propia cuantizacion bfp4 en bloques combinada con kernels propietarios de Xylolabs y el gestor `tt-model` de Tenstorrent. El proyecto incluye un modo de razonamiento desactivado por defecto que se activa por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think), y un pipeline de compilacion en caliente de kernels TT-NN por longitud de prompt que se cachea en `.tt-cache` durante el primer arranque. No se documenta decodificacion especulativa, atencion lineal ni otras optimizaciones arquitectonicas del modelo base.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base de 27B.
- Modo de razonamiento opcional (etiquetas think) activable por peticion con `enable_thinking: true`; desactivado por defecto.
- Soporte de tool calling: el changelog del 27 de diciembre de 2026 menciona que los resultados de herramientas se devuelven en el formato propio del modelo, se conservan las etiquetas de herramientas en las respuestas y se emiten errores claros ante peticiones mal formadas. El comando `tt-model check --tools` valida esta ruta.
- Exposicion mediante servidor HTTP compatible con OpenAI, con endpoint de chat.
- Ejecucion en hardware Tenstorrent Blackhole P150, P300 y P300x2 con escalado por numero de chips.
- No se documentan capacidades de vision, audio, embeddings ni multimodalidad.

## Casos de uso

- Asistentes de codigo en entornos sin GPU NVIDIA: el bundle expone un endpoint OpenAI-compatible sobre Blackhole P150, de modo que herramientas de edicion asistida pueden apuntar a `http://localhost:20000` sin cambios en el cliente.
- Automatizacion de agentes con tool calling: gracias a que los resultados de herramientas se devuelven en el formato propio del modelo y a que `tt-model check --tools` valida el flujo, puede integrarse en pipelines donde el modelo encadena llamadas a funciones.
- Despliegue en QuietBox 2: con el perfil p300x2 sobre 4 chips Blackhole p300c (180 W TDP) se obtienen 45,60 tokens/s de generacion y 244,4 ms de TTFT para ISL 512 y OSL 128, lo que permite servir tareas de texto en entornos de bajo consumo energetico.
- Evaluacion comparativa de cuantizacion bfp4: el repositorio de pesos publica metricas de divergencia KL y precision de answer-check en `Xylolabs/DaisyRose-27B-Tenstorrent-Tensix`, util para investigar la perdida de calidad de la cuantizacion de 4 bits en un modelo de 27B.
- Razonamiento multi-paso con activacion bajo demanda: el modo de razonamiento desactivado por defecto permite activar el gasto extra de tokens solo en consultas complejas, controlando el uso de presupuesto de inferencia con las metricas energeticas publicadas (4,431 J/tok en P150).
- Inferencia de contexto medio en servidor unico: con la ventana de 4.224 tokens se cubren conversaciones cortas y medianas con una unica peticion simultanea, apropiada para prototipos y demos internas (no para produccion multiusuario).
- Pruebas de integracion en CI sobre hardware Tenstorrent: el gestor `tt-model` permite `pull`, `serve`, `check` y `stop` de forma scriptable, lo que facilita validar regresiones del modelo y de los kernels en pipelines de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor publica metricas de rendimiento y eficiencia de inferencia por configuracion de chips:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Potencia (W) | Energia (J/tok) | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 526,0 | 973,3 | 18,08 | 83,7 | 4,431 | 1 chip, bfp4-packed (d4096: 17,47 tok/s) |
| p300 | 512 | 128 | 1 | 358,8 | 1.427,2 | 28,51 | 141,9 | 4,761 | 2 chips, bfp4-packed (d4096: 28,07 tok/s) |
| p300x2 | 512 | 128 | 1 | 244,4 | 2.094,7 | 45,60 | 271,0 | 5,596 | 4 chips, bfp4-packed (d4096: 44,95 tok/s) |

Medidas sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP) con `ttnn==0.83.0`. Los valores de calidad (divergencia KL y answer-check) se remiten al repositorio `Xylolabs/DaisyRose-27B-Tenstorrent-Tensix`, no incluidos en esta ficha.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent Blackhole P150 (1 chip) como minimo; P300 (2 chips) y P300x2 (4 chips) para mayor rendimiento. No se ejecuta en GPU NVIDIA, AMD ni CPU.
- Memoria: los pesos bfp4-packed ocupan 22,45 GB y se cargan desde Hugging Face (`bfp4-packed/`, revision `e54813924349`).
- Consumo: 83,7 W en P150, 141,9 W en P300 y 271,0 W en p300x2 con la configuracion medida; TDP de referencia de la plataforma QuietBox 2: 180 W por chip p300c.
- Sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`; `install.sh` instala SFPI 7.96.0 en el entorno virtual del bundle si falta.
- Despliegue: gestionado con `tt-model` (tt-model-manager) mediante `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`. El servidor expone una API HTTP compatible con OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`.
- No es compatible con vLLM estandar, llama.cpp, Ollama ni TGI: el tag `vllm` de la model card no implica soporte del motor estandar, sino la interfaz compatible con OpenAI.
- Latencia y throughput: ver tabla de benchmarks (18,08 tokens/s en P150; 45,60 tokens/s en p300x2 con ISL 512 y OSL 128).
- Compilacion: el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`; hasta completar esa fase el arranque es mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/DaisyRose-27B-tt-model | 27.000 M | 4.224 | bfp4-packed (22,45 GB) | Blackhole P150 / P300 / P300x2 | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| RadixArk/DaisyRose-27B (base) | 27.000 M | No disponible | No disponible | GPU convencional | Apache-2.0 | Hugging Face |
| Xylolabs/DaisyRose-27B-Tenstorrent-Tensix | 27.000 M | No disponible | bfp4-packed | Blackhole | Apache-2.0 (pesos del base) | Hugging Face |

No se dispone de datos de rendimiento de los modelos base ni de pesos Tenstorrent como para comparar metricas de calidad o throughput entre si; la comparativa se limita a parametros, contexto, licencia y disponibilidad. Otras alternativas de 27B no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`): no apto para cargas concurrentes sin encolar peticiones ni para produccion multiusuario directa.
- Ventana de contexto limitada a 4.224 tokens, inferior a la de modelos comparables de 27B con contextos de decenas de miles de tokens.
- Hardware muy especifico: requiere Blackhole P150 o superiores, TT-KMD >= 2.11 y Linux x86_64; no hay ruta de ejecucion en GPU ni CPU.
- Primer arranque lento por compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Idiomas soportados no documentados en la model card; no se puede asumir calidad multilingue.
- Riesgo de alucinacion y sesgos inherentes al modelo base de 27B no evaluados en esta informacion; los benchmarks de calidad se remiten a un repositorio externo.
- Restricciones de licencia: aunque bundle y pesos son Apache-2.0, el proyecto se declara independiente y no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- El tag `vllm` de la model card hace referencia a compatibilidad de interfaz, no a soporte del motor vLLM estandar; conviene no asumir portabilidad del bundle a otros runtimes.
- Revision de pesos fijada (`e54813924349`); cambios de revision o de commits de tensix-runner/tensix-kernels pueden romper la reproducibilidad si no se fijan.
- Historia del repositorio muy reciente (creado el 20 de diciembre de 2026, actualizado el 27 de diciembre de 2026) y sin comunidad (0 descargas, 0 likes): validar en profundidad antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-tt-model
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Gestor tt-model (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Recursos graficos del bundle: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
