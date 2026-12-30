# Xylolabs/gemma-4-E4B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-4-E4B-it`, un modelo multimodal de Google DeepMind de la familia Gemma 4 en su variante E4B (instruida). El repositorio, publicado por Xylolabs el 11 de diciembre de 2026, contiene pesos ya convertidos y cuantizados con una precision por capas agresiva (entre 3 y 8 bits segun el grupo de tensores) pensada para ejecucion en memoria muy limitada sobre Apple Silicon mediante la libreria `mlx-lm`.

El modelo base pertenece a la gama pequena de Gemma 4, disenada para ejecucion en dispositivo (portatiles y moviles), con soporte nativo de texto, imagen y audio, ventana de contexto de 128K tokens en los modelos pequenos y modos de razonamiento configurables. Esta cuantizacion reduce el repositorio a 3,7 GB, lo que la hace adecuada para portatiles con memoria unificada modesta, a costa de una perdida medible de fidelidad frente al modelo en BF16.

Su relevancia actual radica en que permite ejecutar localmente un modelo multimodal instruido de la familia Gemma 4 en hardware Apple sin GPU dedicada, con una degradacion acotada y documentada (KL de 0,29 en WikiText-2 y 77,42% de coincidencia top-1 frente a la referencia BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base `google/gemma-4-E4B-it` (familia Gemma 4; la model card del modelo base menciona variantes Dense y MoE, sin especificar cual corresponde a E4B) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens segun la documentacion de la familia Gemma 4 para modelos pequenos (el modelo base E4B es de gama pequena) |
| Tipos de cuantizacion | 3-bit affine con grupos de 128 y precision mixta por capas (3, 4, 6 y 8 bits); `mlx-lm` |
| Idiomas soportados | no disponible en la model card de esta cuantizacion; el modelo base declara soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 3,7 GB) |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento nuevo. Los pesos proceden de `google/gemma-4-E4B-it` (commit `4ecc2ba63bca`) y se han convertido a MLX y cuantizado mediante un esquema OBS/GPTQ con asignacion manual de precision por grupo de capas: los embeddings y el `lm_head` atados se mantienen a 6 bits (grupo 128, con recorte L2-MSE y ALS); los `embed_tokens_per_layer` a 3 bits (con una reduccion de MSE declarada del 29,6%); las proyecciones `per_layer_model_projection`, `per_layer_input_gate` y `per_layer_projection` a 8 bits (grupo 64); las proyecciones de atencion `q`, `k`, `v` y `o` a 6 bits (grupo 64); `mlp.down_proj` a 4 bits (grupo 128); `mlp.gate_proj` y `mlp.up_proj` a 3 bits (grupo 128); y los pesos de normalizacion RMSNorm y `layer_scalar` en BF16.

La model card del modelo base describe Gemma 4 como una familia de modelos de Google DeepMind disponible en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con arquitecturas Dense y MoE, razonamiento con modos de pensamiento configurables (etiquetas think), multimodalidad nativa (texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio en E2B, E4B y 12B), soporte nativo de system prompt y capacidades mejoradas de codigo y agentes con function calling nativo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion de un turno y multi-turno, con soporte nativo del rol `system`.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Multimodalidad heredada del modelo base: entrada de imagen (con relacion de aspecto y resolucion variable) y audio nativo en las variantes E2B, E4B y 12B; salida de texto.
- Codigo y capacidades agenticas mejoradas segun la documentacion de la familia Gemma 4.
- Function calling y tool calling nativos, orientados a agentes autonomos.
- Capacidades multilingues del modelo base (mas de 140 idiomas); la model card de la cuantizacion no detalla degradaciones por idioma.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente conversacional local en un MacBook: con 3,7 GB de pesos y el runtime `mlx-lm`, el modelo se carga en memoria unificada sin GPU dedicada, adecuado para prototipos y uso personal sin conexion.
- Analisis de imagen y audio en dispositivo: al conservar la cabecera multimodal del modelo base. E4B, puede procesar capturas de pantalla, documentos escaneados o grabaciones cortas localmente sin enviar datos a la nube.
- Codificacion asistida con contexto largo: la ventana de 128K tokens del modelo base permite pegar varios ficheros o un historial de compilacion extenso en el prompt para tareas de refactorizacion o explicacion de codigo.
- Agentes autonomos con function calling: el soporte nativo de tool calling del modelo base permite construir agentes que invoquen APIs locales o scripts del sistema; la cuantizacion reduce el coste de mantener el agente residente en memoria.
- Procesamiento por lotes en entornos con RAM limitada: para tareas de clasificacion, resumen o extraccion sobre corpus propios, la variante de 3 bits permite cargar el modelo en equipos donde la variante de 8 bits (7,9 GB) no cabria.
- Evaluacion y desarrollo de pipelines MLX: util como alternativa de bajo consumo para probar arquitecturas de agentes o cadenas de prompts antes de migrar a cuantizaciones mayores (4 u 8 bits) en produccion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 en `mlx-lm` (`bos=2`) sobre WikiText-2 (80x512 tokens), chat en texto plano (38x512) y prosa reservada (40x512). No son benchmarks de capacidades (MMLU, HumanEval, GSM8K), sino medidas de divergencia con el modelo original.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 WikiText-2 | Chat KL | Top-1 chat | Prosa reservada KL | Top-1 prosa |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,715 | 0,290100 | 77,42% | 0,225526 | 83,02% | 0,255459 | 81,05% |
| Xylolabs MLX 4-bit | 5,282 | 0,041469 | 91,37% | 0,026450 | 94,22% | 0,034664 | 93,12% |
| Xylolabs MLX 8-bit | 7,930 | 0,007639 | 96,38% | 0,004035 | 97,72% | 0,007378 | 97,13% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Repositorio de 3,7 GB; se recomienda al menos 6-8 GB de memoria unificada libre para cargar los pesos y mantener la cache KV de contexto.
- Pensado para Apple Silicon con `mlx-lm` (obligatorio; el modelo usa el formato MLX y no es directamente compatible con llama.cpp, vLLM o Ollama).
- Encaja en Mac con 8 GB de memoria unificada para prompts cortos; para contexto largo (hasta 128K) se necesita mas RAM por la cache KV.
- No se han publicado datos de latencia ni throughput en la informacion disponible.
- Despliegue unicamente mediante `mlx-lm` (el autor enlaza tambien a su Model Zoo); no hay soporte documentado para TGI, vLLM ni llama.cpp.

## Comparativa con modelos similares

| Modelo | Tamano (GB) | Bits | KL WikiText-2 | Top-1 | Licencia | Runtime |
|---|---:|---:|---:|---:|---|---|
| Xylolabs gemma-4-E4B-it-MLX-3bit | 3,715 | 3 | 0,290100 | 77,42% | Apache 2.0 | mlx-lm |
| Xylolabs gemma-4-E4B-it-MLX-4bit | 5,282 | 4 | 0,041469 | 91,37% | Apache 2.0 | mlx-lm |
| Xylolabs gemma-4-E4B-it-MLX-8bit | 7,930 | 8 | 0,007639 | 96,38% | Apache 2.0 | mlx-lm |
| google/gemma-4-E4B-it (BF16) | no disponible | 16 | referencia | referencia | Apache 2.0 | MLX, PyTorch, otros |

## Limitaciones y advertencias

- La cuantizacion de 3 bits produce la mayor degradacion de fidelidad del conjunto: KL de 0,29 y 77% de top-1 en WikiText-2 frente a 0,04 y 91% en la variante de 4 bits. No es recomendable para tareas sensibles a precision (matematicas con decimales, codigo de produccion o extraccion estructurada) sin validar antes.
- Los sesgos del modelo base (Google DeepMind) no se documentan aqui; aplican las mismas consideraciones que al modelo `google/gemma-4-E4B-it`.
- Riesgo de alucinacion propio de los modelos de 3 bits: la reduccion de precision en `mlp.gate_proj`, `mlp.up_proj` y `embed_tokens_per_layer` puede amplificar derivas factuales.
- Compatibilidad restringida a Apple Silicon y `mlx-lm`; no hay formatos GGUF ni safetensors genericos en el repo que permitan usar llama.cpp o vLLM.
- La model card no documenta el rendimiento multilingue tras la cuantizacion; los mas de 140 idiomas declarados se refieren al modelo base, no a esta variante.
- Licencia Apache 2.0 permisiva, sin restricciones comerciales, segun la model card.
- El recuento de parametros del repositorio no esta verificado por Hugging Face; no debe usarse para estimar VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-3bit/
- Runtime mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- GitHub de la familia Gemma: https://github.com/google-gemma
