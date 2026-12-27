# Xylolabs/Qwen3-4B-tt-model

## Resumen

`Xylolabs/Qwen3-4B-tt-model` es un paquete de despliegue ("single-chip bundle") publicado por Xylolabs para ejecutar `Qwen/Qwen3-4B` sobre aceleradores Tenstorrent Blackhole (P150 / QuietBox 2). No es un modelo nuevo: agrupa el checkpoint cuantizado `bfp8-packed` procedente de `Xylolabs/Qwen3-4B-Tenstorrent-Tensix` junto con la configuración y el flujo de arranque que necesita el gestor `tt-model`.

Su relevancia es de infraestructura: permite servir un transformer de 4.000 millones de parámetros en un chip Blackhole con TT-NN 0.83.0 y SFPI 7.96.0, mediante `tt-model pull` y `tt-model serve`, exponiendo un endpoint compatible con `/v1/chat/completions`. Es la alternativa a las pilas CUDA/ROCm para quienes despliegan inferencia en hardware Tenstorrent.

El bundle se creó el 20 de diciembre de 2026, se actualizó el 27 de diciembre de 2026, tiene licencia Apache-2.0 y cero descargas y likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (modelo base `Qwen/Qwen3-4B`), cuantizado en bfp8 |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | BFP8 (formato `bfp8-packed` empaquetado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Checkpoint `bfp8-packed` especifico de Tenstorrent / tensix |
| Hardware objetivo | Tenstorrent Blackhole, chips P150 y QuietBox 2 |
| Runtime | TT-NN 0.83.0, SFPI 7.96.0, `tt-model-manager`, `tensix-runner`, `tensix-kernels` |
| Plataforma | Linux x86-64 |
| System prompt | No |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen3-4B`, un transformer decoder-only de la familia Qwen3 con aproximadamente 4.000 millones de parámetros. Este repositorio no aporta entrenamiento propio: es un "finetune"-marcado en los metadatos de Hugging Face únicamente en el sentido de que deriva del base model; la model card no describe ningún proceso de ajuste adicional ni datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO.

La innovación técnica relevante está en el empaquetado y el runtime: los pesos se almacenan en formato `bfp8-packed` (bloques de coma flotante de 8 bits, formato nativo de los Tensix de Tenstorrent) y se ejecutan con kernels propios a través de `tensix-runner` y `tensix-kernels`, con commits fijados en `install.sh`. El servidor procesa una generación cada vez y reutiliza una caché de kernels en disco entre lanzamientos. El modo de razonamiento ("thinking") está desactivado por defecto y se activa por petición con `"chat_template_kwargs": {"enable_thinking": true}`; la model card menciona que las etiquetas think se conservan en las respuestas.

## Capacidades

- Generación de texto en formato chat multi-turno vía `/v1/chat/completions`, con mensajes de sistema y usuario.
- Modo de razonamiento opcional (thinking) activable por petición.
- Razonamiento y matemáticas básicas (el quickstart incluye la comprobación `What is 17 * 24?`).
- Compatibilidad con el ecosistema `tt-model` (pull, serve, check) y su caché de kernels.
- Manejo de errores explícito para peticiones mal formadas (mejora del 27-12-2026).
- Tool calling: la model card menciona la bandera `--no-tools` en `tt-model check` y que "tool tags in answers kept", lo que indica algún nivel de soporte de etiquetas de herramientas, aunque el alcance no está detallado.
- Multilingüe y visión: no confirmado en la información proporcionada (dependen del modelo base Qwen3-4B, que no se detalla aquí).

## Casos de uso

- Prototipado de inferencia en hardware Tenstorrent: desplegar un LLM de 4B en un chip Blackhole P150 para validar pipelines antes de pasar a producción, usando `tt-model pull` y `tt-model serve` en dos comandos.
- Sustitución de endpoints OpenAI en entornos internos: el servidor expone `/v1/chat/completions`, por lo que clientes que hablan la API de OpenAI pueden apuntar a `http://localhost:20000` sin cambios en el código.
- Asistentes de código locales sin GPU: un agente de programación puede lanzar el bundle siguiendo el prompt de la model card ("Run ... in tt-model") y consumir generaciones para autocompletado o resolución de dudas, evitando dependencias CUDA.
- Razonamiento matemático y de lógica en modo thinking: activar `enable_thinking` para tareas de varios pasos (cálculos, planificación) cuando la latencia no es crítica, dado que el servidor atiende una generación a la vez.
- Evaluación comparativa de cuantización bfp8: medir calidad y throughput del checkpoint `bfp8-packed` frente al modelo original para decidir si el trade-off de cuantización es aceptable.
- Servicios de bajo throughput en hardware de borde: un QuietBox 2 con un único chip sirviendo a un equipo pequeño, aprovechando la caché de kernels persistente para reducir el tiempo de arranque tras reinicios.
- Validación de tool calling en agentes: usar la respuesta con etiquetas de herramienta preservadas para integrar el modelo en un agente que orquesta llamadas a APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni mediciones de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole, en concreto P150 y QuietBox 2 (no utiliza VRAM de GPU convencional).
- Host: Linux x86-64, con `install.sh` que instala TT-NN 0.83.0 y SFPI 7.96.0.
- No cabe en GPU consumer (RTX, etc.): el bundle depende de kernels Tensix y no está pensado para CUDA ni ROCm.
- Despliegue: `tt-model pull Xylolabs/Qwen3-4B-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3-4B-tt-model --port 20000`; el runtime llama a `tensix-runner` y `tensix-kernels`.
- Concurrencia: el servidor procesa una generación cada vez; no hay batching concurrente documentado.
- Latencia y throughput: no disponibles. La caché de kernels en disco mitiga el coste de compilación entre lanzamientos.
- No se documentan requisitos de vLLM, llama.cpp, Ollama ni TGI; el soporte es exclusivamente a través de `tt-model`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-tt-model | 4B | No disponible | Apache-2.0 | Tenstorrent Blackhole, `tt-model` | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B (base) | 4B | No disponible | Apache-2.0 | GPU/CPU genéricas (safetensors/GGUF) | Hugging Face |
| Versiones GGUF de Qwen3-4B | 4B | No disponible | Apache-2.0 | llama.cpp, Ollama | Comunidad |

No se dispone de datos de rendimiento ni de mediciones comparativas en la información proporcionada; la única diferencia verificable es el backend de ejecución (Tensix frente a CUDA/CPU) y el formato de pesos (`bfp8-packed`).

## Limitaciones y advertencias

- Proyecto comunitario e independiente: la propia model card aclara que no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Sin métricas publicadas de calidad: no hay evidencia de la degradación introducida por la cuantización bfp8 frente al modelo en precisión completa.
- Servidor de un solo flujo: atiende una generación a la vez, lo que limita su uso en escenarios de alta concurrencia.
- Hardware restringido: solo funciona en Blackhole (P150/QuietBox 2) con TT-NN 0.83.0 y SFPI 7.96.0; no es portable a GPU ni CPU.
- Sin información sobre idiomas, sesgos o contexto máximo; cualquier decisión de producción depende de consultar la card de `Qwen/Qwen3-4B`.
- Riesgo de alucinación inherente al modelo base; el modo thinking está apagado por defecto y debe activarse explícitamente.
- Licencia Apache-2.0 en código y pesos, pero con la advertencia de marcas registradas de Tenstorrent sobre los términos utilizados.
- Repositorio recién creado (20-12-2026) y con cero descargas: madurez y soporte comunitario sin validar.
- La dependencia de `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh` implica actualizaciones manuales para corregir errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint origen (bfp8-packed): https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix/tree/021c5b8b357854f29c16801de88cc08b7dcb3f25/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos gráficos y cuantización): https://github.com/XylolabsInc/tensix-bfp-gptq
