# Xylolabs/Falcon3-3B-Instruct-DEEPX

## Resumen

Falcon3-3B-Instruct-DEEPX es una conversión cuantizada a 8 bits (W8) del modelo Falcon3-3B-Instruct de TII, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime abierto `dx-open-runtime` de Xylolabs. No es un modelo entrenado desde cero, sino un artefacto de despliegue: los 39 grafos que componen el modelo permanecen residentes en 2,65 GiB de DRAM de la NPU, lo que permite inferencia local de bajo consumo sobre hardware de borde.

El modelo base es un transformer causal decoder-only de 3B parámetros con 22 bloques, atención de consulta agrupada (GQA) con 12 cabezas de consulta y 4 de clave-valor, dimensión de cabeza 256, SwiGLU, RMSNorm y contexto de hasta 32K tokens. Está podado y "curado" a partir de Falcon3-7B-Base y postentrenado sobre 1,2 millones de muestras de STEM, conversación, código, seguridad y llamadas a función.

Su relevancia radica en que demuestra la viabilidad de ejecutar un LLM de 3B en una NPU de borde con precisión de pesos de 8 bits y una degradación de calidad mínima frente a FP32 (KL de 0,0024 y coseno de 0,99997 en 8 prompts), con una velocidad de decodificación de unos 12,4 tokens por segundo en una tarjeta DX-M1 M.2 sobre PCIe 3.0 x4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (22 bloques, GQA 12Q/4KV, dim. cabeza 256, SwiGLU, RMSNorm, RoPE 1000042) |
| Parametros totales | 3B (modelo base Falcon3-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (modelo base); en la demo de benchmark se usa contexto de 512 y prompt de 128 tokens |
| Tipos de cuantizacion | W8 (pesos de 8 bits) en grafos DXNN; KV cache FP32 o int8 opcional |
| Idiomas soportados | Ingles, frances, espanol y portugues (segun el modelo base; no soporta coreano) |
| Licencia | TII Falcon-LLM License 2.0 (con Acceptable Use Policy) |
| Formato de pesos | Grafos DXNN (formato propietario de DEEPX) + paquete de runtime; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Falcon3-3B-Instruct emplea una arquitectura transformer causal decoder-only con 22 bloques, atención de consulta agrupada (GQA) para reducir el coste de inferencia (12 cabezas de consulta y 4 de clave-valor), una dimensión de cabeza amplia de 256, RoPE con valor alto (1000042) para soportar contexto largo de hasta 32K tokens, SwiGLU y RMSNorm, con un vocabulario de 131K tokens. Fue podado y "curado" a partir de Falcon3-7B-Base sobre 100 gigatokens de datos de web, código, STEM, alta calidad y multilingües, usando 1024 GPU H100.

El postentrenamiento se realizó sobre 1,2 millones de muestras de STEM, conversacionales, código, seguridad y llamadas a función. La variante DEEPX no modifica el entrenamiento: es una cuantización W8 del modelo base convertida a grafos DXNN para la NPU DX-M1. El artefacto incluye 39 grafos que se cargan en 1,90-2,03 s y ocupan 2,65 GiB de DRAM de la NPU, con la opción de usar KV cache en FP32 o int8 (esta última solo mantiene los primeros 72 de 128 tokens idénticos a FP32 KV).

## Capacidades

- Generación de texto en inglés, francés, español y portugués.
- Razonamiento, comprensión del lenguaje e instrucciones de seguimiento según el modelo base.
- Generación de código y resolución de problemas matemáticos.
- Soporte de llamadas a función (function calling), incluido en los datos de postentrenamiento.
- Conversación multi-turno mediante plantilla de chat.
- Capacidad de contexto largo de hasta 32K tokens (limitada en la demo a ctx 512).
- Ejecución en NPU de borde con pesos de 8 bits y KV cache opcional en int8.
- No dispone de visión, audio ni modo de razonamiento extendido ("thinking") documentados.

## Casos de uso

- Asistente local en dispositivos de borde: el modelo cabe en 2,65 GiB de DRAM de NPU y decodifica a ~12,4 tok/s, adecuado para asistentes embebidos sin GPU ni conexión a la nube.
- Atención al cliente multilingüe: soporta inglés, francés, español y portugués, con contexto de hasta 32K tokens para conversaciones largas en entornos con recursos limitados.
- Generación de código en herramientas de desarrollo integradas: el modelo base está entrenado en código y llamadas a función, y puede ejecutarse localmente en un PC con tarjeta DX-M1.
- Automatización de flujos con tool calling: la capacidad de function calling permite integrar el modelo en agentes sencillos que invocan APIs locales.
- Procesamiento de documentos en el borde: resúmenes y extracción de información sobre textos de hasta 32K tokens en dispositivos con NPU de bajo consumo.
- Prototipado de aplicaciones de IA en hardware DEEPX: el paquete DXNN y el runtime abierto permiten validar pipelines de inferencia en NPU antes de escalar a producción.
- Educación e investigación en IA de borde: referencia reproducible para estudiar cuantización W8 y su impacto en calidad (KL 0,0024 frente a FP32).

## Benchmarks y rendimiento

Datos medidos por el autor en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, `dxm1-open 3.2.2` y `dx_open_llm` `d4af7ab3`, prompt de 128 tokens de WikiText-2 y 128 tokens greedy (mediana de 3 ejecuciones en frío a 57-69 °C). La precisión se mide frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 12,37 tok/s (80,8 ms/tok) |
| Decode (`--async-reap`, mismos tokens que KV FP32) | 12,49 tok/s (80,1 ms/tok) |
| Decode (`--kv-dtype int8`, primeros 72/128 tokens coinciden con KV FP32) | 12,63 tok/s (79,2 ms/tok) |
| Huella en NPU | 2,65 GiB (39 grafos, carga de 1,90-2,03 s) |
| KL / coseno / top-1 en 8 prompts | 0,0024 / 0,99997 / 8/8 |
| Answer check (17 EN / 33 EN+KO) | 14/17 EN (FP32: 14/17), 15/33 total (FP32: 17/33) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la model card del modelo base los menciona pero el contenido está truncado.

## Requisitos de hardware

- Inferencia en NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4): 2,65 GiB de DRAM de la NPU para los 39 grafos.
- Host de referencia: Ryzen 5 9600X con Linux; se requiere `dxm1-open` y compilar `dx_open_llm` desde `dx-open-runtime` (commit `d4af7ab3`).
- No cabe en GPU consumer convencional en este formato: los pesos están en grafos DXNN, no en safetensors ni GGUF, por lo que no es ejecutable con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: exclusivamente mediante `dx_open_llm` del runtime abierto de Xylolabs sobre driver `dxm1-open`.
- Latencia y throughput: ~80 ms por token (12,4-12,6 tok/s) en DX-M1; carga de grafos de 1,90-2,03 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon3-3B-Instruct-DEEPX | 3B | 32K (base) | Grafos DXNN para NPU DX-M1 | TII Falcon-LLM 2.0 | Hugging Face (Xylolabs) |
| Falcon3-3B-Instruct (base) | 3B | 32K | Safetensors, GPU/CPU | TII Falcon-LLM 2.0 | Hugging Face (tiiuae) |
| Falcon3-7B-Instruct | 7B | 32K | Safetensors, GPU/CPU | TII Falcon-LLM 2.0 | Hugging Face (tiiuae) |

La comparativa se limita a la familia Falcon3 porque no se dispone de datos de rendimiento de otros modelos en el mismo hardware de borde en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está atado al hardware DEEPX DX-M1 y al runtime `dx-open-runtime`; no es portable a GPU o CPU sin reconversión.
- La cuantización W8 introduce pequeñas diferencias frente a FP32: en el answer check se pierden 2 de 33 respuestas correctas (ambas en coreano, idioma no soportado por el modelo base).
- El modelo base no soporta coreano; los idiomas documentados son inglés, francés, español y portugués.
- La KV cache en int8 solo mantiene los primeros 72 de 128 tokens idénticos a FP32, por lo que puede degradar la coherencia en secuencias largas.
- Riesgo de alucinación inherente a un modelo de 3B; no se han publicado evaluaciones de seguridad específicas para esta variante.
- La licencia TII Falcon-LLM 2.0 impone restricciones de uso comercial y una Acceptable Use Policy que deben revisarse antes de producción.
- Proyecto comunitario independiente: no está afiliado ni respaldado por DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Falcon3-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/tiiuae/Falcon3-3B-Instruct
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver NPU: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos de licencia: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Política de uso aceptable: https://falconllm.tii.ae/falcon-acceptable-use-policy.html
- Organización TII: https://www.tii.ae
