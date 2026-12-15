# VersorC/granite-3.1-3b-a800m-instruct-VRC

## Resumen

VersorC/granite-3.1-3b-a800m-instruct-VRC es una cuantizacion en contenedor propio (`.vrc v6`, codec Clifford4-Sym-DP4A) del modelo IBM `granite-3.1-3b-a800m-instruct`, publicada por el usuario VersorC. No es un modelo entrenado desde cero, sino una conversion del checkpoint original a un formato propietario de 1.8 GB pensado para el motor de inferencia `versorc-moe`, escrito en Rust y basado en Vulkan 1.3. El modelo base es un Mixture-of-Experts de 3.3B parametros totales con 800M activos y 40 expertos enrutados (top-8).

La relevancia de esta publicacion es de infraestructura mas que de modelado: propone una alternativa a GGUF con un contenedor alineado a paginas de 4096 bytes que embebe tokenizer BPE, plantilla de chat y comprobaciones de integridad CRC32, y que segun el autor permite residencia completa en 1.53 GB de VRAM en una GPU consumer. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria declarada (`versorc-moe`) no es una de las librerias estandar del ecosistema de Hugging Face.

Conviene tratarlo como una ficha de nicho: util si ya se usa el motor versorc-moe, y de interes limitado para quien dependa de vLLM, llama.cpp, Transformers o TGI, ya que el formato no es interoperable con esos runners.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Granite 3.1); L=32, d_model=1536, 24 cabezas de atencion (8 KV), head_dim=64, E=40 expertos, top_k=8 |
| Parametros totales | 3.3B |
| Parametros activos | 800M |
| Longitud de contexto | 4096 tokens en la medicion publicada (con `--ctx-size 4096`); el limite nativo del modelo base no se indica en la informacion disponible |
| Tipos de cuantizacion | Codec propietario Clifford4-Sym-DP4A a 4.25 bits por peso (bpw); no se ofrecen variantes GGUF, AWQ, GPTQ ni FP8 |
| Idiomas soportados | No disponible en la model card; el modelo base Granite 3.1 declara soporte multilingue, pero esta conversion no lo detalla |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vrc v6` (contenedor propietario de 1.8 GB, alineado a 4096 B, con tokenizer BPE, plantilla de chat y CRC32 embebidos); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Granite 3.1 3B-A800M Instruct de IBM: un transformer decoder-only con capas de mezcla de expertos, 32 capas, dimension de modelo 1536, 24 cabezas de atencion con 8 cabezas KV (GQA) y dimension por cabeza de 64. El bloque MoE reparte entre 40 expertos enrutados con top-8, lo que da 3.3B parametros totales y 800M activos por token. Esta ficha no aporta datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o SFT posterior. Esos datos corresponden al modelo original de IBM, no documentados aqui.

La innovacion que introduce esta publicacion es exclusivamente de compresion y runtime. El codec Clifford4-Sym-DP4A combina una transformada de Walsh-Hadamard diadica con instrucciones DP4A de Vulkan para acelerar el calculo de punto fijo en GPU, y empaqueta los pesos a 4.25 bpw. El contenedor `.vrc v6` es autocontenido: incluye tokenizer BPE, plantilla de chat y verificacion CRC32, y no requiere compilacion previa a GGUF. El autor afirma que no se ha podado ninguna capa, experto ni cabeza de atencion respecto al checkpoint original, aunque no se publica una comparacion numerica de perplejidad o evaluacion que permita verificar la perdida por cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en modo instruct, con plantilla de chat embebida en el contenedor.
- Soporte nativo de tool calling mediante las etiquetas `<|tool_call|>` de la familia Granite; el autor reporta una llamada a herramienta en JSON valido en 169.0 ms.
- Razonamiento multi-paso y uso en agentes, limitado por la ventana de contexto efectiva de 4096 tokens en la configuracion medida.
- Capacidades multilingues heredadas del modelo base Granite 3.1, no verificadas ni detalladas en esta model card.
- Reutilizacion de prefijo KV: el autor mide un 99.7% de reutilizacion de prefijo (6.20x) en su telemetria, lo que favorece conversaciones con system prompt largo y repetido.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada en local: con 4096 tokens de contexto y reutilizacion de prefijo KV del 99.7%, el modelo mantiene system prompts largos y conversaciones multi-turno sin recalcular el prefijo, lo que reduce latencia en el primer token de cada turno.
- Agentes con tool calling en entornos con GPU consumer: el soporte nativo de `<|tool_call|>` permite emitir llamadas a funciones en JSON valido, adecuado para asistentes que consultan APIs internas en portatiles con 6 GB de VRAM.
- Generacion de codigo asistida en IDE: un MoE de 800M activos con decodificacion a 164-171 tok/s en una RTX 4050 Laptop es suficiente para autocompletado y explicacion de fragmentos en local, sin envio de codigo a la nube.
- Procesamiento de documentos por lotes en portatiles: el modelo cabe en 1.53 GB de VRAM, por lo que puede convivir con otras aplicaciones graficas y ejecutar resumenes o extraccion de campos sobre ficheros de hasta 4096 tokens.
- Prototipado de pipelines de inferencia con Vulkan: util para desarrolladores que evaluen el motor `versorc-moe` o el codec Clifford4-DP4A como alternativa a llama.cpp, con servidor HTTP compatible OpenAI/Anthropic/Ollama en el puerto 11434.
- Despliegue en equipos sin CUDA: al depender de Vulkan 1.3, puede ejecutarse sobre iGPU AMD (el autor cita una Radeon 680M) o GPUs de otros fabricantes, escenario donde las pilas basadas en CUDA no estan disponibles.
- Investigacion sobre cuantizacion a 4.25 bpw: sirve como banco de pruebas para medir degradacion de calidad frente al checkpoint en safetensors, aunque esta ficha no aporta esas metricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son mediciones de rendimiento del motor, tomadas en una NVIDIA GeForce RTX 4050 Laptop 6 GB GDDR6 con iGPU AMD Radeon 680M y 16 GB DDR5, Ubuntu Linux, Vulkan 1.3, `--kv-cache q8 --ctx-size 4096`:

| Metrica | Valor medido |
|---|---|
| Throughput de prefill | 777.5 tok/s |
| Throughput de decode | 164.2-171.6 tok/s |
| Residencia en VRAM | 100% en VRAM, single-submit (1280/1280 expertos en 1.53 GB) |
| Llamada a herramienta JSON | 169.0 ms |
| Reutilizacion de prefijo KV | 99.7% (6.20x) |
| Fallos de pagina mayores | 0 (`majflt=0`) |

No hay comparacion con el modelo base sin cuantizar ni con otras cuantizaciones del mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.53 GB en el contenedor `.vrc` de 1.8 GB segun la medicion del autor; anadir el coste de la cache KV, configurada a q8 y 4096 tokens en la prueba.
- GPU recomendadas: cualquier GPU con Vulkan 1.3. El autor valida en NVIDIA GeForce RTX 4050 Laptop (6 GB); por tamano, cabe tambien en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU consumer: si, con margen amplio en tarjetas de 4 GB o mas; en 2 GB es ajustado pero el autor afirma que cabe en menos de 2 GB.
- Opciones de despliegue: exclusivamente `versorc-moe` (CLI, TUI y servidor HTTP compatible con OpenAI, Anthropic y Ollama en `--serve --port 11434`). No hay soporte para vLLM, llama.cpp, Ollama nativo ni TGI, porque el formato `.vrc` no es GGUF ni safetensors.
- Latencia y throughput: prefill 777.5 tok/s y decode 164.2-171.6 tok/s en RTX 4050 Laptop; 169.0 ms para una llamada a herramienta en JSON valido. No hay datos de latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VersorC/granite-3.1-3b-a800m-instruct-VRC | 3.3B totales / 800M activos | 4096 en la medicion publicada | `.vrc v6`, solo versorc-moe (Vulkan) | Apache-2.0 | 0 descargas, 0 likes |
| ibm-granite/granite-3.1-3b-a800m-instruct | 3.3B totales / 800M activos | No disponible en esta ficha | safetensors, Transformers / vLLM / llama.cpp (via conversion) | Apache-2.0 | Modelo oficial de IBM, ampliamente descargado |
| Qwen2.5-3B-Instruct | 3.1B densos | 32K (segun documentacion del modelo) | safetensors, GGUF, multiples runtimes | Apache-2.0 (salvo excepciones por tamano) | Muy extendido |
| Llama-3.2-3B-Instruct | 3.2B densos | 128K (segun documentacion del modelo) | safetensors, GGUF, multiples runtimes | Llama 3.2 Community License | Muy extendido |

La comparativa relevante es contra el propio checkpoint de IBM: esta version pesa 1.8 GB frente a los aproximadamente 6.6 GB en BF16 del original, a costa de perder interoperabilidad con todo el ecosistema salvo versorc-moe. Frente a densos de tamano similar (Qwen2.5-3B, Llama-3.2-3B), la ventaja teorica es el coste por token (800M activos), pero no hay benchmarks de calidad publicados que permitan sostenerla.

## Limitaciones y advertencias

- Ausencia total de evaluaciones de calidad: no hay MMLU, HumanEval, GSM8K ni perplejidad, por lo que no se puede cuantificar la degradacion introducida por el codec a 4.25 bpw.
- Dependencia de un runtime de nicho: el formato `.vrc v6` solo lo lee `versorc-moe`, un proyecto pequeno en Rust; no hay soporte en vLLM, llama.cpp, Ollama, TGI ni Transformers. El riesgo de abandono del proyecto es alto.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-15), sin historial de mantenimiento ni issues.
- Contexto efectivo de 4096 tokens en la configuracion medida, insuficiente para tareas de contexto largo; el limite nativo del modelo base no se documenta aqui.
- Idiomas no declarados en la model card; el soporte multilingue es una herencia no verificada del modelo base.
- Las cifras de rendimiento provienen de una unica configuracion de hardware (RTX 4050 Laptop, cache KV q8, 4096 tokens) y de una herramienta de auditoria del propio autor, sin replicacion independiente.
- Riesgo de alucinacion y sesgos: no hay documentacion especifica para esta conversion; aplican los del modelo base Granite 3.1, no evaluados aqui.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones del modelo base de IBM y la estabilidad del formato antes de llevarlo a produccion.
- La libreria `versorc-moe` no es estandar en Hugging Face, por lo que las herramientas habituales de la plataforma (inferencia gestionada, visores de tensores) no funcionaran con este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VersorC/granite-3.1-3b-a800m-instruct-VRC
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-3b-a800m-instruct
- Motor de inferencia versorc-moe: https://github.com/versorc/versorc-moe
- Nucleo matematico versorc-math: https://github.com/versorc/versorc-math
