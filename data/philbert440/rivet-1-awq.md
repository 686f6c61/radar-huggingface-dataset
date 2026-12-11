# philbert440/rivet-1-AWQ

## Resumen

`rivet-1-AWQ` es la cuantización W4A16 en formato AWQ del modelo multimodal `philbert440/rivet-1`, un transformer MoE con arquitectura Qwen4-MoE orientado a tareas de memoria de agente y razonamiento multi-paso. Lo desarrolla el usuario philbert440 bajo el paraguas de RivetHub y se publica con licencia Apache 2.0. El modelo base tiene 56.823.261.843 parámetros totales y un peso en repositorio de 47,4 GB en esta versión cuantizada a 4 bits.

La relevancia de esta ficha concreta está en que reduce el coste de despliegue del modelo BF16 original manteniendo una paridad verificada frente al oráculo BF16: KLD media de 0,045242 sobre un corpus fijo de 8.160 tokens, acuerdo Top-1 del 91,924 % y torre de visión bit-exacta en 333/333 tensores. Además, el autor conserva intactos los componentes críticos para el comportamiento de agente (cabezas de atención QSA y GDN, routers, expertos compartidos, hyper-connections, `mtp.*` y la cabeza de decisión JEV), lo que permite usar el modelo en producción con vLLM sin degradar las rutas de decisión.

El modelo está pensado para pipelines de agentes con memoria persistente, tool calling y decisión estructurada (`/v1/decide`), y admite entrada image-text-to-text. La model card solo declara inglés como idioma soportado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tags `qwen4_moe`, `qwen4-moe`) con atención QSA y GDN, hyper-connections y cabezas MTP NextN |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | no disponible (la model card indica 40 capas × 256 expertos enrutados, pero no el número de expertos activos por token) |
| Longitud de contexto | hasta 65.536 tokens en el ejemplo de despliegue (`--max-model-len 65536`); la card menciona KV de 1M en el benchmark local, sin confirmar el máximo oficial |
| Tipos de cuantización | W4A16 AWQ (`4-bit`, `group_size=32`, `zero_point=true`, `version="gemm"`); tabla PLE en FP8-E4M3; componentes protegidos en BF16 nativo |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 47,36 GB de payload tensoril), empaquetado AWQ GEMM; compatible con `awq_marlin` y `awq` en vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo Qwen4-MoE con 40 capas y 256 expertos enrutados por capa (30.720 lineales enrutados en total, según la receta de cuantización). Incorpora mecanismos de atención QSA y GDN, hyper-connections, expertos compartidos, routers con compuerta y cabezas MTP (multi-token prediction, prefijo `mtp.*`) para decodificación especulativa. La parte multimodal se implementa en `model.visual.*` con 333 tensores que en esta cuantización se mantienen bit-exactos respecto al BF16.

En esta versión AWQ, solo los expertos enrutados se cuantizan a INT4 asimétrico con recorte MSE y escalas FP16; el resto de componentes (proyecciones de atención QSA y GDN, routers, expertos compartidos, hyper-connections, `embed_tokens`, `lm_head`, tensores `mtp.*` y torre visual) se preservan a precisión fuente. La tabla PLE (n-gram) se comprime a FP8-E4M3 con un `weight_scale` escalar global de 0,0051269531. El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La cuantización se validó contra el oráculo BF16 en la revisión fijada `a3b6bb302b6428d85c63b0cf55ead5fa82ef5a1f`, con un error de redondeo relativo L2 medio de 0,07999 en los pesos de los expertos. Se incluyen artefactos específicos para la cabeza de decisión JEV (`decision_head.json`, `calibration.json`, `verbalizer.json`).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Procesamiento multimodal image-text-to-text a través de la torre visual preservada en BF16.
- Tool calling y function calling, con soporte de modo "thinking" activable mediante `enable_thinking` en el chat template.
- Memoria de agente: tags `agent-memory`, `memory-worker` y `decision-index`; la card menciona un "Memory Worker" que emite JSON validado.
- Decisión estructurada mediante el endpoint `/v1/decide` con la cabeza JEV y `--max-logprobs 256` (paridad 44/48 en 264 slots).
- Decodificación especulativa mediante cabezas MTP NextN (DFlash2 con `k=7` en el benchmark del autor).
- Compresión de contexto mediante tabla PLE de n-gramas en FP8.
- Soporte de contexto largo (hasta 65.536 tokens en el ejemplo de despliegue; 1M KV mencionado en el benchmark local).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Memoria persistente de agentes: el modelo puede actuar como "memory worker" que resume, indexa y recupera información de conversaciones largas, apoyándose en el contexto extendido y en las cabezas de decisión JEV para emitir JSON estructurado.
- Enrutamiento de decisiones en pipelines de agentes: el endpoint `/v1/decide` con 264 slots permite seleccionar acciones o herramientas de forma determinista, con paridad del 91,67 % respecto al BF16, útil para orquestadores que necesitan una salida categórica fiable.
- Asistentes con entrada de imagen: al conservar la torre visual bit-exacta, se puede usar en tareas de image-text-to-text como descripción de capturas, extracción de datos de documentos escaneados o soporte a agentes que operan sobre interfaces gráficas.
- Generación de código asistida en CI/CD: el modelo soporta tool calling y decodificación especulativa con MTP, lo que permite integrarlo en pipelines que invocan linters, tests o APIs externas y necesitan baja latencia por token.
- Despliegue en hardware antiguo: la card indica compatibilidad con NVIDIA Turing, Ampere, Ada, Hopper, Blackwell y Volta V100 mediante `1Cat-vLLM` SM70, lo que habilita servir el modelo en parques de GPU V100 ya existentes (178,5 tok/s con concurrencia 1 y 302,1 tok/s con concurrencia 4 en 2× V100 según el autor).
- Chat multi-turno con contexto largo: con `--enable-prefix-caching` y ventana de 65.536 tokens, es adecuado para atención al cliente o asistentes internos que manejan hilos largos y documentación adjunta.
- Investigación sobre cuantización: sirve como referencia reproducible de receta AWQ con protección selectiva de componentes críticos y métricas de paridad KLD, útil para estudiar el impacto de la cuantización en modelos MoE multimodales.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando `rivet-1-AWQ` con el oráculo BF16 `philbert440/rivet-1` (revisión `a3b6bb302b`):

| Métrica | rivet-1-AWQ | Notas |
|---|---|---|
| KLD media / mediana / p99 vs BF16 | 0,045242 / 0,014342 / 0,474645 | Corpus fijo de 8.160 tokens (WikiText-2 + Code/Reasoning/RivetHub) |
| Acuerdo Top-1 / Ref-Top-1-in-Top-5 | 91,924 % / 99,571 % | vs oráculo BF16 |
| Paridad `/v1/decide` 264 slots | 44/48 (91,67 %) | Slot KL 0,046969; 53,24 % de masa on-slot |
| Memory Worker JSON / canary | 6/6 JSON válido, 0 fugas | Paridad exacta con BF16 |
| Integridad torre de visión | 333/333 bit-exact | Idéntico al BF16 |
| Serving local 2× V100 (`1Cat-vLLM` SM70) | 178,5 tok/s (C1) · 302,1 tok/s (C4) | KV 1M puro en GPU + DFlash2 `k=7` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload tensoril es de 47,36 GB, por lo que se necesita al menos ~48 GB de VRAM solo para pesos, más la caché KV. Con contexto de 65.536 tokens la huella crece de forma significativa.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, B200 (Blackwell) y GPUs Ada con 48 GB o más (RTX 6000 Ada, L40S). El autor valida también Volta V100 mediante `1Cat-vLLM` SM70, y menciona Turing, Ampere, Ada, Hopper y Blackwell para `awq_marlin` / `awq`.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 32 GB. Para entornos de consumo habría que recurrir a la variante GGUF (`rivet-1-GGUF`) o a MLX en Apple Silicon (`rivet-1-MLX-4bit` / `-6bit`).
- Opciones de despliegue: vLLM con `--quantization awq_marlin` (recomendado en Ampere o superior) o `awq`; `1Cat-vLLM` SM70 para V100; SGLang a través de la variante NVFP4; llama.cpp/Ollama vía la familia GGUF; MLX en Apple Silicon.
- Latencia y throughput: 178,5 tok/s con concurrencia 1 y 302,1 tok/s con concurrencia 4 en 2× V100 con `1Cat-vLLM` y DFlash2 `k=7`, según el autor. No se dispone de cifras para A100/H100 en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `philbert440/rivet-1-AWQ` (este) | 56,8 B (MoE) | hasta 65.536 en despliegue | W4A16 AWQ + FP8 PLE | Apache 2.0 | Hugging Face, vLLM |
| `philbert440/rivet-1` (BF16) | 56,8 B (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| `philbert440/rivet-1-NVFP4` | 56,8 B (MoE) | no disponible | NVFP4 | Apache 2.0 | Hugging Face, SGLang/vLLM en Blackwell |
| `philbert440/rivet-1-GGUF` | 56,8 B (MoE) | no disponible | IQ4_XS–Q8_0 | Apache 2.0 | Hugging Face, llama.cpp |

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado principalmente en inglés, es esperable un sesgo cultural y lingüístico hacia ese idioma.
- Riesgo de alucinación: no cuantificado por el autor; la paridad KLD frente a BF16 no elimina el riesgo inherente del modelo base.
- Limitaciones de idioma: solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas aquí.
- Dependencia de `--trust-remote-code` en vLLM: el ejemplo de despliegue lo requiere, lo que implica ejecutar código del repositorio; conviene auditar los ficheros antes de usarlo en producción.
- Compatibilidad de kernels: `awq_marlin` requiere Ampere o superior; en Volta hay que usar `1Cat-vLLM` SM70, una bifurcación no estándar de vLLM.
- Modo thinking: el ejemplo desactiva `enable_thinking` por defecto; activarlo cambia el perfil de latencia y de tokens generados.
- La paridad de decisión JEV es del 91,67 % (44/48), no del 100 %; enrutamientos críticos deberían incluir validación adicional.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/philbert440/rivet-1-AWQ
- Modelo base BF16: https://huggingface.co/philbert440/rivet-1
- Variante NVFP4: https://huggingface.co/philbert440/rivet-1-NVFP4
- Variante GGUF: https://huggingface.co/philbert440/rivet-1-GGUF
- Variante MLX 4-bit: https://huggingface.co/philbert440/rivet-1-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/philbert440/rivet-1-MLX-6bit
- Embedder complementario: https://huggingface.co/philbert440/rh-embed-1
- Página del proyecto en RivetHub: https://rivethub.ai/rivet-1.html
