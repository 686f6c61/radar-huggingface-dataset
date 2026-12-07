# ruisv/rcdl-qwen3.5

## Resumen

rcdl-qwen3.5 es una conversión del modelo Qwen3.5-0.8B de Alibaba Qwen, publicada por el desarrollador ruisv, específicamente empaquetada para ejecutarse en la NPU de las placas Rockchip RK3588 y RK3588S. No se trata de un fine-tune de pesos ni de una variante entrenada de nuevo, sino de un artefacto de despliegue: los pesos del checkpoint original se reorganizan, cuantizan a int8 y compilan para el stack RCDL, una biblioteca C++17/Python que accede directamente al driver del kernel rknpu sin necesidad de librknnrt, rkllm ni rknn-toolkit2. El resultado es un paquete listo para cargar con `rcdl.llm.load()`, sin pasos de conversión en la máquina del usuario.

El modelo base es un híbrido de capas Gated DeltaNet y atención con compuertas, con un codificador de visión añadido, lo que le permite procesar tanto texto como imágenes en una tarea image-text-to-text. Con 0,8B parámetros y un contexto que la model card no explicita pero que el autor describe como amplio (el razonamiento puede extenderse miles de tokens), está pensado para inferencia en el borde: placas de bajo consumo con NPU de 6 TOPS. La licencia Apache-2.0 del checkpoint original se mantiene.

Su relevancia actual radica en que demuestra que un modelo multimodal de la familia Qwen puede ejecutarse en hardware de borde con una degradación de perplejidad de solo +0,13 % frente a float32 y velocidades de 38,2 tokens/s en modo especulativo, superando a la alternativa propietaria de Rockchip (rkllm 1.3.1) tanto en velocidad como en calidad. Es, por tanto, una pieza útil para quien quiera desplegar un VLM pequeño en placas RK3588 sin depender del toolchain oficial de Rockchip.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención con compuertas, con codificador de visión |
| Parámetros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona razonamientos de miles de tokens, sin cifra exacta) |
| Tipos de cuantización | int8 (pesos por canal, activaciones por token) en capas lineales; float32 en recurrencias, atención y normas; float16 en el codificador de visión |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout propio del motor RCDL), más `vision_576.rnpu` para el codificador visual |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B combina capas Gated DeltaNet (un mecanismo de estado recurrente con compuertas) con capas de atención con compuertas, una arquitectura híbrida que busca reducir el coste computacional del contexto largo manteniendo capacidad de atención selectiva. Sobre esta columna vertebral se añade un codificador de visión que procesa imágenes en parches de 16×16 píxeles (576 parches por imagen en esta build), preservando la relación de aspecto original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; la model card de ruisv no los detalla y remite al checkpoint original de Qwen.

La innovación técnica de esta conversión concreta es doble. Por un lado, la cuantización selectiva: solo las capas lineales van en int8, mientras que las recurrencias, la atención y las normas se mantienen en float32 en CPU, lo que explica la mínima pérdida de perplejidad (+0,13 %). Por otro, el uso de la capa de predicción multi-token del propio modelo como draft para decodificación especulativa: en cada paso se propone un segundo token que el modelo verifica, acelerando la generación de 28,6 a 38,2 tokens/s sin alterar la salida. El codificador de visión se compila a float16 sobre la NPU y se resamplea la tabla de posiciones por tamaño de imagen en CPU.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y razonamiento sobre una o varias imágenes por mensaje.
- Razonamiento explícito en modo thinking (`enable_thinking=True`), con la cadena de razonamiento devuelta en `reasoning_content`.
- Tool calling / function calling con formato OpenAI: las llamadas se devuelven ya parseadas en `tool_calls`.
- Streaming de tokens mediante `stream_chat`.
- Decodificación especulativa integrada (activa por defecto) para acelerar la respuesta.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `presence_penalty`, `min_p`, `frequency_penalty`, `repetition_penalty`, `logit_bias` y `seed`.
- Procesamiento de imágenes con relación de aspecto preservada y soporte de rutas, objetos PIL o arrays RGB.

## Casos de uso

- Asistente conversacional en placa de borde: un dispositivo RK3588 puede mantener diálogos multi-turno en chino o inglés con 38,2 tokens/s, suficiente para interacción por voz o chat en tiempo real sin conexión a la nube.
- Descripción de imágenes en cámara industrial: con 277 ms de codificación visual en NPU, el modelo puede etiquetar o describir fotogramas de una cámara conectada a la placa, útil en inspección o accesibilidad.
- Automatización con herramientas: el soporte de tool calling permite que el modelo invoque APIs locales (clima, sensores, bases de datos) en un asistente domótico o de planta, devolviendo las llamadas ya parseadas.
- Razonamiento paso a paso en el borde: el modo thinking permite resolver problemas de lógica o matemáticas sencillas en local, con la cadena de razonamiento accesible para auditoría.
- Prototipado de VLM en robótica de bajo coste: integrado en un robot con RK3588, el modelo puede interpretar imágenes de su entorno y responder en lenguaje natural a comandos.
- Servidor de inferencia local para kioscos o terminales: RCDL expone una API de servidor, de modo que varias aplicaciones pueden compartir el modelo en una sola placa.
- Evaluación comparativa de stacks: útil para medir el rendimiento de RCDL frente a rkllm en la misma placa, dado que el autor publica métricas reproducibles.

## Benchmarks y rendimiento

| Métrica | rcdl-qwen3.5 (int8) | float32 (referencia) | rkllm 1.3.1 (W8A8) |
|---|---|---|---|
| Velocidad de respuesta, especulativa | 38,2 tok/s (35,6 con governor por defecto) | no disponible | 23,4 tok/s |
| Velocidad de respuesta, token a token | 28,6 tok/s | no disponible | no disponible |
| Velocidad de prompt (512 tokens) | 322 tok/s | no disponible | no disponible |
| Perplejidad WikiText-2 | 15,248 (+0,13 %) | 15,228 | +2,94 % |
| MMLU (500 preguntas, 0-shot) | 45,0 % | 43,4 % | 39,0 % |
| C-Eval (500 preguntas, 0-shot) | 51,2 % | 51,6 % | 47,6 % |
| Coincidencia next-token | 97,7 % | — | no disponible |
| Codificación de imagen | 277 ms NPU / ~25 ms CPU | — | no disponible |
| Similitud coseno del codificador visual | 0,9995–0,9997 | — | no disponible |

Medido en RK3588S (kernel BSP 6.1.118, driver NPU 0.9.8, NPU a 1 GHz, governor `performance`); RK3588 (kernel 6.1.141) da los mismos resultados bit a bit. Perplejidad sobre 32 ventanas de 512 tokens (8160 objetivos).

## Requisitos de hardware

- Placa Rockchip RK3588 o RK3588S con kernel BSP y driver NPU RKNPU 0.9.x.
- Usuario en los grupos `video` y `render`.
- Aproximadamente 2,5 GB de memoria libre.
- Almacenamiento: ~1,0 GB para el repositorio completo (741,1 MB de pesos, 197,9 MB del codificador visual, 12,2 MB de tokenizer y ficheros auxiliares).
- No requiere GPU dedicada ni librknnrt, rkllm ni rknn-toolkit2; el motor RCDL habla directamente con el driver rknpu.
- Despliegue mediante la librería RCDL 0.4.0 o superior (paquete conda en `mirrors.ruis.ai/conda`), junto con `tokenizers`, `huggingface_hub` y `pillow`.
- Tiempo de carga del modelo: ~7 s.
- No cabe en GPU de consumo convencional porque está compilado para la NPU Rockchip; no se distribuyen pesos GGUF ni safetensors estándar para llama.cpp, vLLM u Ollama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en RK3588 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcdl-qwen3.5 (esta ficha) | 0,8B | no disponible | 38,2 tok/s, MMLU 45,0 %, C-Eval 51,2 % | Apache-2.0 | Hugging Face, vía RCDL |
| Qwen3.5-0.8B (original) | 0,8B | no disponible | no ejecutable en NPU sin conversión | Apache-2.0 | Hugging Face |
| rkllm 1.3.1 (W8A8, Rockchip) | según modelo | no disponible | 23,4 tok/s, MMLU 39,0 %, C-Eval 47,6 % | propietaria de Rockchip | toolchain oficial |

No se dispone de datos de otros VLM de 0,8B comparables en el mismo hardware en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no hay evidencia de capacidades en castellano.
- Modelo de 0,8B parámetros: propenso a errores en razonamiento complejo, matemáticas avanzadas y conocimiento factual extenso; el MMLU de 45,0 % lo sitúa en rango bajo.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en preguntas abiertas y descripciones de imágenes ambiguas.
- La cuantización int8 en capas lineales introduce una degradación mínima pero medible (+0,13 % de perplejidad); no es idéntico al modelo en float32.
- Dependencia estricta del hardware: requiere placa RK3588/RK3588S con driver RKNPU 0.9.x y RCDL ≥ 0.4.0; no es portable a otras plataformas sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el artefacto convertido; conviene validar el comportamiento en el caso de uso concreto.
- El modo thinking consume miles de tokens de razonamiento, lo que reduce el throughput efectivo y requiere configurar `max_new_tokens` amplio.
- La model card no detalla sesgos del checkpoint base ni la composición del dataset de entrenamiento; no se puede evaluar su alineación con precisión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Guía de modelos de lenguaje: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md
