# xThr45hx/LFM2.5-8B-A1B-Tensor_G6

## Resumen
LFM2.5-8B-A1B-Tensor_G6 es un paquete GGUF del modelo base LiquidAI/LFM2.5-8B-A1B, una arquitectura Mixture-of-Experts (MoE) de 8.467.856.832 parametros totales y 1B activos (denominacion A1B), adaptado por xThr45hx para ejecutarse en la NPU del Google Tensor G6 de dispositivos Pixel 11. El modelo resuelve la inferencia local de un LLM de 8B en un movil, descargando en la NPU las matmul de pesos (expertos MoE, capas densas, cabeza de vocabulario de 128k y atencion) mientras el KV cache, normas, conv corta y router permanecen en CPU.

La relevancia radica en que el paquete incluye kernels y programas NPU (`Tensor_G6_kernels/`) que, segun el autor, permiten alcanzar 30.8-33.6 tok/s en decodificacion con contexto corto y sostener 128k de contexto en Pixel 11 Pro XL, frente a 0.6 tok/s en CPU llama.cpp en pruebas de needle-in-a-haystack. Es un artefacto especializado: los expertos estan rotados (Hadamard + GPTQ, int4 per-channel), por lo que llama.cpp estandar en CPU produce salidas incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; base LiquidAI/LFM2.5-8B-A1B |
| Parametros totales | 8.467.856.832 |
| Parametros activos | 1B (A1B) |
| Longitud de contexto | 128k (gestionado como segmentos de 4.096 celdas en el motor one-call) |
| Tipos de cuantizacion | Expertos int4 per-channel (Q4_0, Hadamard-rotated + GPTQ); resto de pesos y embeddings en BF16 (cuantizados a int8 per-channel en carga); KV cache int8 K + uint4 V con `turbo3` |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (LiquidAI) |
| Formato de pesos | GGUF (5.8 GB) + programas NPU en `Tensor_G6_kernels/` (22 MB) |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts de LiquidAI con 8.467.856.832 parametros totales y 1B activos, disenado para inferencia eficiente. La variante Tensor_G6 conserva la arquitectura pero reorganiza los pesos: los expertos MoE se almacenan como tensores Q4_0 tras rotacion Hadamard y GPTQ int4 per-channel, y el resto de matmul y el embedding de tokens en BF16, que el runtime convierte a int8 per-channel al cargar. El runtime `ggml-g6npu` de llama.cpp ejecuta en la NPU del Tensor G6 todas las matmul de pesos, incluida la atencion (desde 2026-12-09) para prompts de 1.024 tokens en adelante; KV cache, normas, conv corta, router y atencion de contexto corto quedan en CPU.

El paquete incluye programas NPU por op, forma y bucket de filas, con un bucle DIVE (`exprot_m16_loop`) que ejecuta los 4 expertos de un token en una sola llamada (de 88 a 22 llamadas por token), y programas de atencion en chunks (`C1_B*`, `C64_B*`, `L1_B1024`, `L1_B2048`). Los programas incorporan los ajustes de pesos del interruptor de think de la build desplegada (capas 6, 9 y 23). No se dispone de datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y modo think mediante etiquetas think, con pesos ajustados en las capas 6, 9 y 23 de la build desplegada.
- Contexto largo de hasta 128k tokens, con atencion segmentada en bloques de 4.096 celdas fusionados en la NPU.
- Ejecucion de agentes y tool calling: el autor reporta 14 de 18 pruebas de herramientas de agente superadas.
- Inferencia on-device en NPU de movil compatible con llama.cpp (`ggml-g6npu`) y con el motor one-call (`lfm_serve`, servidor compatible con OpenAI).
- Capacidades multilingues: no disponible.

## Casos de uso
- Asistentes conversacionales on-device en Pixel 11: el modelo mantiene conversaciones multi-turno con contexto de hasta 128k tokens sin salir del dispositivo, con 30.8-33.6 tok/s en contexto corto y 13.8 tok/s a 104k tokens.
- Agentes locales con tool calling: las pruebas del autor muestran 14 de 18 tareas de herramientas resueltas, adecuado para automatizaciones personales en el movil sin conexion a la nube.
- Analisis de documentos largos en el dispositivo: con 449 tok/s de prefill a 16.384 tokens y busqueda needle correcta a 17k y 65k, sirve para consultar contratos, informes o correos extensos localmente.
- Privacidad y cumplimiento: al ejecutarse en NPU local con licencia LFM Open v1.0, permite procesar datos sensibles sin enviarlos a servidores externos.
- Prototipado de inferencia en hardware movil: util para investigadores que evaluan el backend `ggml-g6npu` y comparan llama.cpp frente al motor one-call (739 tok/s de prefill a 897 tokens).
- Servidor local compatible con OpenAI: `lfm_serve` expone el modelo mediante API compatible con OpenAI en el propio telefono, integrable en aplicaciones de escritorio o scripts de automatizacion.
- Razonamiento con modo think: las ediciones de pesos en las capas 6, 9 y 23 habilitan el interruptor de think para tareas que requieren cadena de razonamiento antes de responder.

## Benchmarks y rendimiento
Resultados publicados por el autor en Pixel 11 Pro XL (2026-12-12 a 2026-12-17), mismo GGUF:

| Metrica | Motor one-call | llama.cpp + ggml-g6npu |
|---|---|---|
| Decodificacion, contexto corto | 30.8-33.6 tok/s (26-31 en tareas de agente) | 11.5-11.6 tok/s (11-12 en las mismas tareas) |
| Prompt de 897 tokens | 739 tok/s (808 con `--pf-fused`) | 268 tok/s |
| Prompt de 3.000 / 16.384 tokens | 748 / 449 tok/s | no disponible |
| Primer prompt de 33.9k tokens | 88.9 s | 232 s |
| Decodificacion a 34k / 66k / 104k de contexto | 21.8 / 17.3 / 13.8 tok/s | 7-9 / 6.2 / 4.3 tok/s |
| Suite de comportamiento (22 prompts) | 15-16 de 22 | 15 de 22 |
| Pruebas de herramientas de agente | 14 de 18 | 14 de 18 |

Otras mediciones del autor: `llama-bench` como app uid sin privilegios con SELinux enforcing: pp512 259.8 t/s, tg32 17.35 t/s. Needle-in-a-haystack de 4.136 tokens: NPU 211.5 t/s de prompt y 13.7 t/s de generacion frente a 83.8 / 0.6 t/s en CPU llama.cpp. Atencion en NPU con prompt de 16k: prefill 87 s frente a 232 s con atencion en CPU (2.65x), decodificacion 66 frente a 90 ms/token, cosine 0.991 en la peor fila. Atencion frente a atencion float sobre el mismo cache int8: cosine >= 0.99986 entre 8k y 122k tokens. Bucle de expertos: de 88 a 22 llamadas NPU por token, -13 a -16 % en decodificacion y -13 a -36 % en prefill. Needles encontrados a 17k (profundidad 10 % y 90 %) y 65k; en un prompt de 122k se encuentra uno a ~12k pero se pierden los de ~61k y ~91k por limitacion del modelo, no de la numerica.

## Requisitos de hardware
- Hardware objetivo: NPU del Google Tensor G6 en dispositivos Pixel 11 (probado en Pixel 11 Pro XL); no es ejecutable en GPU convencionales.
- VRAM: no disponible; el GGUF ocupa 5.8 GB en almacenamiento y los programas NPU 22 MB.
- Acceso al dispositivo: root, o un app uid incluido en la allowlist de EdgeTPU (sin root en tiempo de ejecucion).
- Despliegue: llama.cpp con backend `ggml-g6npu` (`-DGGML_G6NPU=ON`, script `llama/wire_g6npu.sh`) o el motor one-call `lfm_serve` incluido en el repositorio GitHub del autor.
- Rendimiento: 30.8-33.6 tok/s en decodificacion y 739 tok/s de prefill con el motor one-call; 11.5-11.6 tok/s y 268 tok/s con llama.cpp + `ggml-g6npu`.
- Consumo: con `-t 1` y suelo de frecuencia uclamp.min 850, 15.3-18.2 t/s con mediana de 0.45 W de CPU; con `-t 4`, 14-15 t/s a 1.4-2.1 W (desde frio arranca cerca de 19 t/s y luego hace throttling).
- No cabe en GPU de consumo: el formato rotado de expertos impide su uso en llama.cpp CPU estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Tensor_G6 | 8.47B totales, 1B activos | 128k | 30.8-33.6 tok/s en Pixel 11 Pro XL (motor one-call) | LFM Open v1.0 | GGUF + kernels NPU en Hugging Face |
| LiquidAI/LFM2.5-8B-A1B-GGUF | 8.47B totales, 1B activos | no disponible | no disponible | LFM Open v1.0 | GGUF para CPU en Hugging Face |
| LiquidAI/LFM2.5-8B-A1B | 8.47B totales, 1B activos | no disponible | no disponible | LFM Open v1.0 | Pesos originales en Hugging Face |

## Limitaciones y advertencias
- Este GGUF es exclusivo del backend NPU: los expertos estan rotados y llama.cpp CPU estandar produce salida incorrecta; para CPU debe usarse LiquidAI/LFM2.5-8B-A1B-GGUF.
- Requiere hardware Tensor G6 (Pixel 11) y acceso root o app uid en la allowlist de EdgeTPU.
- La atencion en NPU necesita los parches de llama.cpp que aplica `wire_g6npu.sh` (`sched-fa-offload`, `cpu-split-thread-cap`).
- En prompts de 122k tokens el modelo pierde needles situados a ~61k y ~91k de distancia: es una limitacion del modelo, no de la numerica.
- Licencia LFM Open v1.0 con restricciones comerciales segun sus terminos; revisar el archivo LICENSE antes de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en tareas de agente supera 14 de 18 pruebas, por lo que requiere validacion en flujos criticos.
- Idiomas soportados no disponibles.
- El rendimiento depende del estado termico del dispositivo: desde frio el modo `-t 4` arranca cerca de 19 t/s y luego hace throttling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF para CPU de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Runtime NPU y motor one-call: https://github.com/xThr45hx-npu/pixel-tensor-npu
