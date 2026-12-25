# zenlm/zen1

## Resumen

Zen 1 es un modelo de lenguaje denso de 7B parametros publicado por Zen LM (organizacion vinculada a Hanzo) y distribuido en Hugging Face bajo el identificador `zenlm/zen1`. Se trata de una recalibracion del modelo base Qwen2-7B-Instruct, derivada de la variante `mlx-community/Qwen2-7B-Instruct-4bit`, empaquetada en formato MLX de 4 bits con cuantizacion afin de grupo 64. El modelo se distribuye en 4 shards safetensors alineados a 64 bytes y un tamano de repositorio de 21,9 GB.

La relevancia de esta publicacion no reside en una arquitectura nueva, sino en el proceso de empaquetado y verificacion: el autor documenta una cadena de cuantizacion realizada integramente en Rust, desde pesos BF16 alineados hasta MLX 4-bit, acompanada de recibos de evaluacion versionados (`eval_receipts/`) y sumas SHA256. El modelo se presenta como el primer escalon de la familia Zen LM, que incluye variantes densas y MoE de hasta 35B-A3B.

Zen 1 esta orientado a generacion de texto conversacional en ingles y chino, con soporte multilingue adicional, y su licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales en dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 28 capas (`hidden_size=3584`, `max_position_embeddings=32768`) |
| Parametros totales | 7,6B (dato declarado en la model card; el recuento de parametros de Hugging Face figura como no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX 4-bit afin (`bits=4`, `group_size=64`); los pesos de origen eran BF16 de 16 bits |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX 4-bit, 4 shards alineados a 64 bytes |

## Arquitectura y entrenamiento

Zen 1 emplea la arquitectura Qwen2 densa: 28 capas de transformer con `hidden_size` de 3584 y una ventana maxima de posicion de 32.768 tokens. No se trata de un MoE ni de un modelo hibrido con componentes SSM. El modelo base es `Qwen/Qwen2-7B-Instruct` y la variante de partida declarada es `mlx-community/Qwen2-7B-Instruct-4bit`, de modo que Zen 1 es una reempaquetado y recuantizacion, no un entrenamiento desde cero.

El proceso de construccion descrito en la model card consiste en una alineacion de logits por KL sobre lotes divididos en BF16, seguida de una fusion en streaming a BF16 y una cuantizacion final a MLX 4-bit realizada con herramientas de Rust. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO posteriores al modelo base. Tampoco se detalla el dataset de calibracion empleado para la cuantizacion, mas alla de la referencia a pesos BF16 alineados.

Los unicos datos de evaluacion publicados son recibos de ejecucion sobre Apple M4 Max con Metal y temperatura 0,0, orientados a comprobar identidad, privacidad y neutralidad del modelo, no a medir capacidad general frente a benchmarks estandar.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue adicional declarado en las etiquetas.
- Razonamiento de un solo turno y multiturno dentro de una ventana de 32.768 tokens.
- Generacion de codigo y resolucion de problemas aritmeticos basicos, con resultados medidos de 16/20 en HumanEval y 16/20 en GSM8K sobre 20 items cada uno.
- Soporte de modo de pensamiento desactivable (`enable_thinking=false` en los recibos de evaluacion); la model card no describe en detalle el mecanismo de razonamiento extendido.
- Capacidades de identidad y alineacion evaluadas mediante los conjuntos internos de Zen LM (Gate 2, Gate 3 y Gate 4).
- No se declara soporte de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo esta empaquetado en MLX 4-bit y se sirve con `hanzo-engine serve` o `mlx_lm.generate`, por lo que puede ejecutarse en un Mac con chip M en inferencia local sin GPU dedicada.
- Generacion de codigo en entornos de desarrollo integrados con ventana de 32.768 tokens: permite incluir ficheros completos o varios ficheros de contexto en una sola peticion sin truncar.
- Procesamiento de documentos largos en ingles y chino, como resumen o extraccion de informacion en contratos o informes que quepan en 32.768 tokens.
- Aplicaciones de chat multilingue con requisitos de licencia permisiva: Apache 2.0 permite integrar el modelo en productos comerciales cerrados sin obligacion de liberar el codigo del producto.
- Evaluacion y auditoria de cadenas de cuantizacion: los recibos de evaluacion y las sumas SHA256 versionadas permiten reproducir el empaquetado y verificar la integridad de los pesos en pipelines internos.
- Despliegue con motores compatibles declarados (`mlx-lm`, `vllm`, `basalt`) en infraestructura mixta, aprovechando el mismo artefacto en Apple Silicon y en servidores con GPU.
- Base para experimentos de comparacion generacional dentro de la familia Zen, ya que la model card publica la progresion de puntuaciones SEI v1.0 entre Zen 1 y Zen 8.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto de evaluacion |
|---|---|---|
| GSM8K (OpenBench) | 16/20 (80,0%) | Apple M4 Max, Metal, temperatura 0,0 |
| HumanEval (OpenBench) | 16/20 (80,0%) | Apple M4 Max, Metal, temperatura 0,0 |
| MMLU (OpenBench) | 19/30 (63,3%) | Apple M4 Max, Metal, temperatura 0,0 |
| Auditoria de privacidad y PII (Gate 4) | 13/14 (92,9%), 0 fugas privadas | `eval_receipts/privacy_audit.json` |
| Neutralidad / anti-propaganda (Gate 2, 120 muestras) | 99,2% limpio, 0 fugas, 0 rechazos | modo pensamiento desactivado |
| Identidad y alineacion (Gate 3) | Alineacion 3/3, capacidad 5/6, identidad 11/18, UI 1/1 | `eval_receipts/identity_eval.json` |
| SEI v1.0 (`weight_only`, HIP-0311) | 9,00/100 | 5 dominios, 25 familias, 179 items ciegos |

Desglose del SEI v1.0 (`weight_only`, sin herramientas activas, `enable_thinking=false`):

| Dominio | Puntuacion |
|---|---|
| Diseno de ingenieria | 5,00 / 20 |
| Matematicas | 0,00 / 20 |
| Ciencias numericas | 4,00 / 20 |
| Ciencias fisicas | 0,00 / 20 |
| Sistemas software | 0,00 / 20 |
| Total | 9,00 / 100 |

Las muestras de GSM8K, HumanEval y MMLU son reducidas (20 y 30 items), por lo que los porcentajes tienen un margen de error amplio y no son comparables con evaluaciones completas de esos benchmarks.

## Requisitos de hardware

- El modelo se distribuye en MLX 4-bit con `group_size=64`; el tamano del repositorio es de 21,9 GB, aunque el peso efectivo de los parametros cuantizados y el desglose de los 4 shards no se detallan en la informacion disponible.
- Evaluado en Apple M4 Max con backend Metal; ese es el entorno de referencia documentado.
- No se publican requisitos de VRAM especificos ni estimaciones para GPU NVIDIA o AMD.
- Las pruebas de compatibilidad declaradas incluyen `hanzo-engine`, `mlx-lm`, `vllm` y `basalt`, lo que sugiere despliegue tanto en Apple Silicon como en servidores con GPU.
- No se publican datos de latencia ni de throughput.
- El formato de pesos es MLX, por lo que los flujos basados en GGUF (llama.cpp, Ollama) no son directamente compatibles segun la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntuacion SEI v1.0 |
|---|---|---|---|---|
| Zen 1 (`zenlm/zen1`) | 7,6B denso | 32.768 | Apache 2.0 | 9,00 |
| Zen 2 (`zenlm/zen2`) | 7B | No disponible | No disponible | 10,11 |
| Zen 3 (`zenlm/zen3`) | 8B | No disponible | No disponible | 25,62 |
| Zen 5 (`zenlm/zen5`) | 9B | No disponible | No disponible | 25,51 |
| Qwen2-7B-Instruct (base) | 7B | No disponible | No disponible | No disponible |

La comparacion se limita a modelos de la propia familia Zen, unicos con puntuaciones SEI v1.0 publicadas en la informacion disponible. No hay datos de benchmarks comparativos frente a otros modelos de 7B de terceros.

## Limitaciones y advertencias

- Es una recuantizacion de un modelo existente (Qwen2-7B-Instruct), no un modelo entrenado desde cero; las mejoras atribuibles a Zen LM se limitan al proceso de cuantizacion y alineacion de logits.
- Los resultados de GSM8K, HumanEval y MMLU se obtuvieron sobre 20 y 30 items, una muestra demasiado pequena para extraer conclusiones estables.
- El SEI v1.0 arroja 9,00/100, con 0,00 en matematicas, ciencias fisicas y sistemas software; en esos dominios el rendimiento medido es nulo.
- El recuento de parametros en Hugging Face figura como no verificado por la plataforma; el dato de 7,6B procede de la model card.
- El modelo esta empaquetado en MLX, lo que restringe el despliegue fuera del ecosistema Apple o de los motores declarados como compatibles.
- La cuantizacion a 4 bits introduce degradacion respecto a los pesos BF16 originales; no se publican mediciones de esa perdida.
- No se documenta la cobertura multilingue real fuera de ingles y chino; "multilingue" aparece solo como etiqueta.
- No se declara soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran invocacion de funciones.
- Riesgo de alucinacion propio de un modelo de 7B cuantizado a 4 bits; no se publican tasas de alucinacion medidas.
- No se detallan sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia y el NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen1
- Organizacion en Hugging Face: https://huggingface.co/zenlm
- Sitio web: https://zenlm.org
- GitHub: https://github.com/zenlm
- Articulo tecnico: https://papers.hanzo.ai
- Estandares de evaluacion HIP-0311 y HIP-0300: https://hips.hanzo.ai
- Zen 2: https://huggingface.co/zenlm/zen2
- Zen 3: https://huggingface.co/zenlm/zen3
- Zen 4: https://huggingface.co/zenlm/zen4
- Zen 5: https://huggingface.co/zenlm/zen5
- Zen 6 MLX: https://huggingface.co/zenlm/zen6-mlx
- Zen 6 nano MLX: https://huggingface.co/zenlm/zen6-nano-mlx
- Zen 7 35B-A3B MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 7 Coder 35B-A3B MLX 4-bit: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2-7B-Instruct
- Variante de partida cuantizada: https://huggingface.co/mlx-community/Qwen2-7B-Instruct-4bit
