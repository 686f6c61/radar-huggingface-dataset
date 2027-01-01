# Xylolabs/gemma-4-12B-it-tt-model

## Resumen

`Xylolabs/gemma-4-12B-it-tt-model` es un paquete de despliegue y cuantizacion para ejecutar `google/gemma-4-12B-it` en hardware Tenstorrent Blackhole (chip `P150` o configuracion de dos chips `P300`/TT-QuietBox 2). Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y combina scripts de instalacion, servidor HTTP compatible con la API de OpenAI y pesos cuantizados a bfp4 alojados en el repositorio `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix`.

El modelo base es un transformer denso de 12B parametros afinado para instrucciones (`-it`) y orientado a generacion de texto: entrada de texto, salida de texto. El paquete resuelve el problema de llevar un modelo de ese tamano a aceleradores Tenstorrent mediante `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, con soporte declarado de tool calling (`tt-model check --tools`).

Es relevante ahora porque amplia el ecosistema de inferencia mas alla de GPU (NVIDIA/AMD) con una ruta funcional sobre silicio Blackhole, con metricas de rendimiento publicadas para batch 1 y una interfaz compatible con OpenAI que permite integrarlo en stacks existentes sin reescribir el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de `google/gemma-4-12B-it`) |
| Parametros totales | 12B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.352 tokens por defecto en el servidor de servicio (`max_num_seqs: 1`) |
| Tipos de cuantizacion | bfp4 (bfp4-packed) sobre Tensix; cuantizacion GPTQ mencionada en el nombre del repo `tensix-bfp-gptq` |
| Idiomas soportados | no disponible en la model card |
| Licencia | Apache-2.0 (scripts/servidor y pesos, que mantienen la licencia upstream) |
| Formato de pesos | Pesos Tenstorrent Tensix (repositorio `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix`, commit `64fc328c87c6`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: cuantiza y empaqueta `google/gemma-4-12B-it`, un transformer denso de 12B parametros. La ruta de ejecucion usa `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con compilacion de kernels TT-NN en cache del bundle en el primer arranque; cada longitud de prompt nueva se compila una vez y queda cacheada.

La cuantizacion aplicada es bfp4 (formato de bloque de bajo precision propio de Tenstorrent) en modo `bfp4-packed`. El servidor usa decodificacion greedy por defecto en dispositivo, decodificacion trazada simple (MTP desactivado) y `max_num_seqs: 1` (servicio mono-usuario). No hay datos en la informacion disponible sobre el dataset de entrenamiento del modelo base, ni sobre fases de RLHF/DPO, ni sobre innovaciones adicionales.

## Capacidades

- Generacion de texto en modo chat/instrucciones (modelo `-it`).
- Tool calling / function calling: validado con `tt-model check --tools`; el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de argumento.
- Streaming de respuestas: el changelog menciona que los streams conservan listas y ocultan cadenas de parada (`stop strings`).
- Servidor HTTP compatible con la API de OpenAI, lo que facilita integrarlo en clientes y frameworks existentes.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada (la model card declara explicitamente "text in, text out").
- Multilingue: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local sobre Tenstorrent: el servidor expone una API OpenAI-compatible con 4.352 tokens de contexto, adecuada para chats multi-turno de longitud moderada en entornos de laboratorio o demo.
- Prototipado de agentes con tool calling: `tt-model check --tools` y la conservacion de tipos de argumento permiten conectar el modelo a herramientas externas (busqueda, calculo, APIs internas) en flujos de varios pasos.
- Banchmarking de silicio alternativo: las metricas publicadas (TTFT, pp, tg, vatios, J/tok) sirven para evaluar Blackhole `P150`/`P300` frente a GPU en un modelo de 12B conocido.
- Investigacion en cuantizacion bfp4: el paquete permite estudiar el impacto de bfp4-packed en calidad de salida y en eficiencia energetica (1,605 J/tok en `P150`; 2,050 J/tok en `P300`).
- Evaluacion de escalado multi-chip: el comando `tt-model serve ... -- --chips 2` ejecuta tensor parallel TP2 en `P300`, util para medir ganancias de throughput (57,71 tg frente a 44,48 en un chip).
- Integracion en pipelines que ya hablan API OpenAI: cualquier orquestador (LangChain, LlamaIndex, clientes propios) puede apuntar a `--port 20000` sin cambios de codigo.
- Despliegue en entornos con restricciones de GPU: al no requerir NVIDIA/AMD, encaja en equipos con TT-QuietBox 2 de 125 W TDP por chip.

## Benchmarks y rendimiento

Datos de rendimiento de dispositivo publicados en la model card:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 206,7 | 2.476,6 | 44,48 | 73,3 | 1,605 | 1 chip, bfp4-packed (tg512: 45,70; d4096: 43,36) |
| p300 | 512 | 128 | 1 | 162,4 | 3.155,7 | 57,71 | 121,0 | 2,050 | 2 chips TP2, bfp4-packed (tg512: 59,03; d4096: 55,32) |

Condiciones: Blackhole `p300c` (TT-QuietBox 2, 125 W TDP/chip), batch 1, decodificacion trazada sin MTP, `ttnn 0.83.0`, muestreo de hwmon a 4 Hz. Adicionalmente, el quickstart cita 59,03 tokens/s de decodificacion estable en TP2.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; solo hay metricas de rendimiento de infraestructura.

## Requisitos de hardware

- Requisitos minimos: Linux x86_64, al menos un chip Tenstorrent Blackhole (`P150`), `TT-KMD >= 2.11` y `tt-model` (tt-model-manager). SFPI 7.96.0 se provisiona automaticamente en el venv del bundle si hace falta.
- VRAM/capacidad: el modelo se ejecuta en memoria Tensix (no en VRAM de GPU). La model card no detalla huella de memoria en GB; no disponible.
- GPUs soportadas: no aplica; el paquete esta orientado a Blackhole `P150` (1 chip) y `P300`/TT-QuietBox 2 (2 chips, TP2). No se soporta en RTX 4090, A100 ni H100 con este bundle.
- Opciones de despliegue: `tt-model pull --with-weights` + `tt-model serve --port 20000` (servidor HTTP OpenAI-compatible); tambien se usa `vllm` como tag pero la ruta documentada es `tensix-runner`. No se menciona soporte de llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 206,7 ms en `P150` y 162,4 ms en `P300` para ISL 512 / OSL 128 con un usuario.
- Restriccion operativa: `max_num_seqs: 1`, por lo que no hay concurrencia real; contexto por defecto de 4.352 tokens.
- Tiempo de arranque: compilacion inicial de kernels TT-NN (y recompilacion por cada longitud de prompt nueva hasta que queda en cache).

## Comparativa con modelos similares

El modelo base `google/gemma-4-12B-it` no tiene ficha de especificaciones completas en la informacion disponible, por lo que parte de las celdas quedan como no disponible.

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-it-tt-model` | 12B denso | 4.352 tokens (servidor) | bfp4-packed | Blackhole `P150`/`P300` | Apache-2.0 | Hugging Face (231 descargas, 1 like) |
| `google/gemma-4-12B-it` (base) | 12B denso | no disponible | pesos originales | GPU generica | Apache-2.0 (segun este bundle) | Hugging Face |
| `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix` | 12B denso | no disponible | bfp4 Tensix | Blackhole | Apache-2.0 | Hugging Face |

Nota: la model card indica que los pesos de este bundle mantienen la licencia upstream `apache-2.0` del modelo base `google/gemma-4-12B-it`.

## Limitaciones y advertencias

- Mono-usuario y no concurrente (`max_num_seqs: 1`): no es adecuado para cargas de produccion multi-cliente sin orquestacion adicional.
- Contexto reducido por defecto (4.352 tokens) frente a lo que puede soportar el modelo base; no se documenta como ampliarlo.
- Solo texto: no hay soporte documentado de vision, audio ni multimodalidad en este bundle.
- Idiomas cubiertos no documentados; no se puede asumir un buen rendimiento fuera del ingles sin evaluacion propia.
- Riesgo de alucinacion: inherente a un modelo de 12B con decodificacion greedy por defecto; no hay benchmarks de calidad publicados en la ficha.
- Restriccion de plataforma: requiere Linux x86_64, Blackhole y `TT-KMD >= 2.11`; no funciona en GPU ni en Windows/macOS.
- Primera ejecucion costosa por compilacion de kernels TT-NN; cada nueva longitud de prompt se recompila una vez.
- Cuantizacion bfp4: al ser de 4 bits en bloque, previsible perdida de precision frente a los pesos originales; no se publican evaluaciones de calidad que la cuantifiquen.
- Licencias y marcas: Apache-2.0 para scripts y pesos; proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc. (Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.).
- Dependencias fijadas a commits concretos (`install.sh`) y a `ttnn==0.83.0`; la compatibilidad futura con nuevas versiones del stack no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
