# ShiWarai/qwen3.5-2b-rkllm-rk3588-w4a8

## Resumen

ShiWarai/qwen3.5-2b-rkllm-rk3588-w4a8 es una conversión cuantizada del modelo Qwen3.5-2B de Qwen Team, preparada para ejecutarse en la NPU del SoC Rockchip RK3588 mediante el runtime RKLLM. Incluye la torre de lenguaje en formato `.rkllm` (cuantización W4A8 con ajuste fino GRQ y precisión mixta) y un codificador de visión `.rknn` procedente del equipo Firefly, lo que habilita el pipeline multimodal imagen-texto en placas como la Orange Pi 5.

El modelo resuelve el problema de desplegar un modelo multimodal de 2 mil millones de parámetros en hardware de borde sin GPU dedicada. Frente a la versión anterior en W4A8 sin precisión mixta (2,24 GB), que colapsaba en bucles de repetición en la NPU del RK3588, esta reconstrucción mantiene las capas sensibles en W8A8 y reduce la perplejidad a 17,54 en wikitext-2-raw-1-test. Es relevante ahora porque demuestra que la inferencia multimodal nativa sobre NPU es viable en hardware de bajo coste con el runtime RKLLM 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Qwen3_5ForCausalLM con Gated DeltaNet y mRoPE; codificador de vision RKNN independiente) |
| Parametros totales | No disponible (modelo base Qwen3.5-2B, ~2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor de ejecucion en el ejemplo oficial `-c 4096`) |
| Tipos de cuantizacion | W4A8 con GRQ y precision mixta `hybrid_rate=0.5`; capas sensibles en W8A8_G512; `lm_head` en W8A8 |
| Idiomas soportados | No disponibles (la calibracion usa mezcla CN/EN/RU) |
| Licencia | Apache-2.0 |
| Formato de pesos | RKLLM (`.rkllm`) para la torre de lenguaje; RKNN (`.rknn`) para el codificador de vision |

## Arquitectura y entrenamiento

La torre de lenguaje se exporta desde el submodulo `Qwen3_5ForConditionalGeneration` de Qwen3.5-2B como `Qwen3_5ForCausalLM`, la torre correcta para un pipeline de vision-lenguaje. El grafo completo, incluidos Gated DeltaNet y mRoPE, permanece en la NPU en lugar de repartirse entre NPU y CPU, lo que explica la mejora de rendimiento frente al backend `rkllama`/llama.cpp. La cuantizacion se realizo con RKLLM-Toolkit 2.0.0, `optimization_level=1` (orientado a precision) y 35 prompts de calibracion (mezcla general CN/EN/RU, objetivos autogenerados, `temperature=0.6`, `top_k=1`, `repetition_penalty=1.1`, `calib_batch_size=4`).

El codificador de vision, `qwen3.5-2b_vision_rk3588.rknn` (700 MB), procede del export del equipo Firefly para el mismo modelo base Qwen3.5-2B y no se ve afectado por la cuantizacion de la torre de lenguaje. El ajuste fino GRQ con precision mixta en las capas sensibles corrige la degradacion observada en la version previa (2,24 GB, `hybrid_rate=0`), que colapsaba en repeticiones incluso con `temperature=0`.

## Capacidades

- Generacion de texto conversacional en castellano, ingles y ruso (verificado en ruso con prompts como «привет» y un cuento de Kolobok).
- Comprension imagen-texto: reconoce objetos, colores, marcas y contexto en fotografias (verificado con una foto de un VW Beetle verde menta).
- Razonamiento multimodal a partir de embeddings de vision generados por el codificador RKNN.
- Compatibilidad con plantilla de chat ChatML y tokens de vision.
- API compatible con el servidor `rkllm_server_demo` con peticiones estilo OpenAI (`image_url` en base64 y contenido de texto).
- Modo de solo texto con contexto de hasta 4096 tokens.

## Casos de uso

- Asistente conversacional en placa Orange Pi 5 o similar: el modelo cabe en la NPU del RK3588 con ~1,58 GB de memoria residente durante la inferencia de texto, adecuado para dispositivos autonomos sin conexion.
- Analisis de imagenes en borde: con una carga de camara y el codificador de vision `.rknn`, se puede describir o clasificar lo que capta un sensor en un robot o dispositivo IoT.
- Atencion al cliente embebida: conversaciones multi-turno en ruso o ingles con 4096 tokens de contexto, apropiadas para terminales de bajo coste.
- Kiosko accesible: descripcion de escenas para usuarios con discapacidad visual, ejecutada localmente en hardware de bajo consumo.
- Prototipado de agentes de vision-lenguaje: la API estilo OpenAI del demo facilita integrar el modelo en pipelines existentes sin dependencias de nube.
- Validacion de cuantizacion en NPU: util para ingenieros que comparan W4A8 GRQ frente a W8A8 en RK3588 (la model card reporta 2,8x prefill y 2,2x decode frente a `rkllama`/llama.cpp).
- Despliegue offline en entornos industriales: inspeccion de defectos o lectura de etiquetas sin envio de datos a servidores externos.

## Benchmarks y rendimiento

Rendimiento de la torre de lenguaje medido en Orange Pi 5 (3 nucleos NPU del RK3588, governor `performance`, loopback). Son datos de la version W4A8 anterior; la version GRQ actual deberia ser equivalente o superior.

| Prompt (tokens) | TTFT (s) | Prefill (tok/s) | Decode (tok/s) |
|---:|---:|---:|---:|
| 91 | 0.30 | 341 | 20.0 |
| 533 | 1.24 | 403 | 19.9 |
| 1573 | 3.65 | 428 | 19.1 |
| 3133 | 7.57 | 412 | 19.0 |

Pico de memoria residente durante inferencia de texto: ~1,58 GB. Comparativa de la model card frente al backend `rkllama`/llama.cpp en la misma placa con W8A8: prefill ~150 tok/s, decode ~9 tok/s, TTFT(128) ~2,2 s. El runtime RKLLM 2.0 nativo con W4A8 multiplica por ~2,8 el prefill y por ~2,2 el decode.

Perplejidad: 17,54 en wikitext-2-raw-1-test (primeros 10 documentos: 21,17), medida por `eval_accuracy` del toolkit sobre el modelo construido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: SoC Rockchip RK3588 (3 nucleos NPU); probado en Orange Pi 5.
- Memoria residente durante la inferencia de texto: ~1,58 GB; las peticiones de imagen anaden el pase del codificador de vision (`qwen3.5-2b_vision_rk3588.rknn`, 700 MB).
- GPU dedicada convencional: no aplica; el modelo está preparado para NPU RK3588, no para NVIDIA/AMD.
- Runtime: `librkllmrt.so >= 2.0.0` obligatorio (incompatible con 1.3.x). El `.rknn` requiere un runtime NPU RK3588 compatible con su build de RKNN-Toolkit2.
- Despliegue: demo oficial `rkllm_server_demo` con `LD_LIBRARY_PATH=./lib`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: ~400 tok/s de prefill y ~19-20 tok/s de decode en RK3588.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| ShiWarai/qwen3.5-2b-rkllm-rk3588-w4a8 | ~2B (no disponible exacto) | 4096 | RKLLM/RKNN | RK3588 NPU | Apache-2.0 |
| ShiWarai W4A8 anterior (2,24 GB, `hybrid_rate=0`) | ~2B | 4096 | RKLLM | RK3588 NPU | Apache-2.0 |
| t-firefly/qwen3.5-2b-rkllm-rk3588 | ~2B | No disponible | RKLLM/RKNN | RK3588 NPU | Apache-2.0 (segun base) |
| Qwen/Qwen3.5-2B (base original) | ~2B | No disponible | Safetensors | GPU o CPU | Apache-2.0 |

## Limitaciones y advertencias

- Riesgo de alucinacion presente, como en cualquier modelo de 2B; no se han publicado evaluaciones formales de fidelidad.
- Idiomas oficialmente listados como no disponibles; solo se verifica calidad practica en ruso e ingles en la model card.
- La version previa (W4A8 `hybrid_rate=0`) degradaba en bucles de repeticion; esta reconstruccion lo corrige, pero los benchmarks del repositorio son de la version previa.
- Incompatibilidad estricta de runtime: el `.rkllm` solo se carga con `librkllmrt.so` >= 2.0.0; no funciona con 1.3.x ni con backends alternativos.
- Requiere el codificador de vision `.rknn` de Firefly para tareas multimodales; sin el solo hay texto.
- Latencia de 19-20 tok/s de decode puede ser insuficiente para aplicaciones interactivas exigentes.
- Aunque la licencia es Apache-2.0, los derechos del modelo base Qwen3.5-2B pertenecen al Qwen Team y estan sujetos a su licencia original.

## Enlaces

- Hugging Face: https://huggingface.co/ShiWarai/qwen3.5-2b-rkllm-rk3588-w4a8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen3.5-2B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Referencia del codificador de vision (Firefly): t-firefly/qwen3.5-2b-rkllm-rk3588 (no se proporciona URL directa)
