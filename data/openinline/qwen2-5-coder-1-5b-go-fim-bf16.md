# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16

## Resumen

OpenInline Go FIM 1.5B BF16 es un ajuste fino del modelo base Qwen2.5-Coder-1.5B, desarrollado por OpenInline, especializado en generacion de codigo Go mediante la tarea de fill-in-the-middle (FIM). El modelo predice una insercion corta de codigo a partir del texto que rodea al cursor, lo que lo hace adecuado para autocompletado inline en editores como VS Code a traves de la extension OpenInline.

Se distribuye como checkpoint BF16 fusionado (3,09 GB de pesos) que incluye los pesos del adaptador Go, y forma parte de una familia de artefactos derivados del mismo ajuste: LoRA, MLX-8bit, MLX-4bit y GGUF. La version documentada es la v0.4.0, con 1.543.714.304 parametros y licencia Apache 2.0. Su relevancia radica en ofrecer completado de codigo Go de forma local y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, Qwen2ForCausalLM) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint distribuido); variantes MLX-8bit, MLX-4bit y GGUF en repositorios separados |
| Idiomas soportados | no disponible (orientado a codigo Go) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 3,09 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del base Qwen2.5-Coder-1.5B, un transformer decoder-only con atencion causal, y se ha ajustado mediante fine-tuning supervisado sobre dos conjuntos de datos: OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. El objetivo del ajuste es la tarea fill-in-the-middle, en la que el prompt se construye con las etiquetas especiales `fim_prefix`, `fim_suffix` y `fim_middle`, y el modelo genera unicamente el fragmento intermedio.

El checkpoint BF16 es el artefacto sin cuantizar y sirve como fuente para las conversiones a MLX y GGUF. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion publicada por el autor compara las versiones v0.3.0 y v0.4.0 con decodificacion greedy y un limite de 128 tokens sobre 600 prompts, mostrando mejoras en inserciones exactas y en identificadores.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: inserta una expresion o sentencia corta a partir del prefijo y el sufijo que rodean al cursor.
- Autocompletado inline orientado a editor: disenado para el flujo de la extension OpenInline en VS Code.
- Reparacion de codigo Go: el dataset sumpterc/go-fix-sft indica entrenamiento en correccion de fragmentos.
- Generacion de texto conversacional segun los tags del repositorio, aunque el uso principal es FIM.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en VS Code: el modelo se sirve en un endpoint local compatible con `/v1/completions` y la extension OpenInline lo consulta al escribir codigo Go, manteniendo las peticiones en la maquina del desarrollador.
- Relleno de expresiones en funciones Go: dado un prefijo como `return a +` y un sufijo de cierre, el modelo inserta el operando que falta, como ilustra el ejemplo de la model card.
- Asistentes de edicion locales sin nube: al ejecutarse en local con MLX o GGUF, permite completado de codigo sin suscripcion ni envio de codigo a terceros.
- Integracion en pipelines de revision de codigo Go: puede emplearse para proponer correcciones sobre fragmentos marcados, apoyandose en el ajuste con datos de reparacion.
- Prototipado de herramientas FIM: sirve como modelo de referencia para validar prompts con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle` antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: con 1,5B parametros y variantes cuantizadas, es viable en portatiles y estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

La model card publica una comparacion interna entre v0.3.0 y v0.4.0 sobre 600 prompts con decodificacion greedy y limite de 128 tokens, medida con MLX en Apple silicon:

| Check | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 219 / 507 | 226 / 507 | +7 |
| Identificadores | 71 / 96 | 74 / 96 | +3 |
| Hechos soportados | 21 / 144 | 25 / 144 | +4 |
| Errores de parseo (menor es mejor) | 2 / 244 | 2 / 244 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo de pesos, mas memoria para el contexto y el estado de la cache KV; en la practica, alrededor de 4-6 GB segun la longitud de contexto.
- Variantes cuantizadas: MLX-8bit, MLX-4bit y GGUF reducen el requisito de memoria por debajo de los 3 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; en datacenter, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer y en Apple silicon mediante MLX.
- Opciones de despliegue: Transformers con `Qwen2ForCausalLM`, servidores locales compatibles con `/v1/completions` (segun la documentacion de OpenInline), y formatos GGUF/MLX para llama.cpp y oMLX respectivamente. La model card indica desactivar el formateo de chat y aceptar prompts FIM en bruto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B BF16 | 1,5B | no disponible | FIM en Go | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B (base) | 1,5B | no disponible | Codigo general | apache-2.0 | Hugging Face |
| OpenInline Go FIM 7B | no disponible | no disponible | FIM en Go | no disponible | Hugging Face (coleccion OpenInline) |

El modelo base Qwen2.5-Coder-1.5B es la alternativa directa sin ajuste especifico de Go; el 7B de la misma familia ofrece mayor capacidad pero la model card indica que permanece en v0.3.0. No se dispone de datos comparativos de rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo: la model card advierte de que la version MLX 8-bit ofrecio texto en los 432 casos en que faltaba informacion requerida; conviene verificar nombres y condiciones contra el codigo circundante.
- Puede repetir expresiones o insertar codigo en sentencias ya correctas.
- En un prompt de OpenID Connect, tanto v0.4.0 como su predecesor anadieron `SkipClientIDCheck: true` sin solicitarlo; deben revisarse los ajustes de seguridad generados.
- Se han observado errores de parseo por argumentos extra en llamadas a funciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia.
- El modelo esta orientado a Go y a tareas FIM; no se documenta soporte multilingue ni de otros lenguajes.
- La longitud de contexto no esta documentada en la informacion disponible.
- El uso previsto requiere prompts FIM en bruto y desactivar el formateo de chat.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.4.0
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/tree/v0.4.0
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/tree/v0.4.0
- GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.4.0
- Coleccion 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Documentacion: https://docs.openinline.dev/
- Contrato de API compatible: https://docs.openinline.dev/providers/compatible/#api-contract
- Guia de inicio: https://docs.openinline.dev/getting-started/
- GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de evaluacion OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/blob/main/SHA256SUMS
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
