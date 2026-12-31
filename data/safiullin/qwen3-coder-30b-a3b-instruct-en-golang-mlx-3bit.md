# Safiullin/Qwen3-Coder-30B-A3B-Instruct-En-Golang-MLX-3bit

## Resumen

Qwen3-Coder-30B-A3B-Instruct-En-Golang-MLX-3bit es una variante podada (pruned) del modelo Qwen3-Coder-30B-A3B-Instruct de Qwen, publicada por el usuario Safiullin en formato MLX y cuantizada a 3 bits. El autor elimina fisicamente el 37,5 % de los expertos enrutados del MoE (de 128 a 80 expertos por capa en las 48 capas), sin reentrenamiento ni recuantizacion, con el objetivo de especializar el modelo en codigo en ingles y Go idiomatico y reducir el peso en disco.

La seleccion de expertos se realizo mediante perfilado contrastivo del router junto con la ponderacion REAP sobre la norma de `down_proj`, conservando los expertos orientados a Go e ingles y descartando primero los de otros idiomas (ruso, CJK, arabe, tailandes, hindi, etc.). El resultado ocupa 8,60 GB (8,01 GiB) frente a los 13,36 GB (12,44 GiB) del modelo de 3 bits original de mlx-community, manteniendo la misma longitud de contexto de 262.144 tokens y una licencia Apache 2.0 heredada del modelo base.

Es relevante porque demuestra una via de compresion agresiva de pesos MoE ya cuantizados, util para ejecutar modelos de codigo de 30B totales y 3B activos en Apple Silicon con menos memoria y un sesgo deliberado hacia un stack concreto, a cambio de sacrificar calidad multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3MoeForCausalLM (MoE transformer, 48 capas), podado a 80 expertos enrutados por capa |
| Parametros totales | No disponible (el conteo del repo es sin verificar; el modelo base declara 30B totales) |
| Parametros activos | No disponible (el modelo base declara 3B activos; `top_k` = 8 expertos activos por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits con grupo de 64 (heredada sin recuantizar desde el modelo de 3 bits) |
| Idiomas soportados | Ingles (principal); otros idiomas degradados o eliminados (ruso, CJK, arabe, tailandes, hindi) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Coder-30B-A3B-Instruct, un transformer MoE de 48 capas con 128 expertos enrutados por capa y 8 activos por token. Sobre la version ya cuantizada a 3 bits de mlx-community se aplica un recorte de expertos sin fine-tuning: se eliminan 48 de los 128 expertos por capa en los tensores `switch_mlp.{gate_proj, up_proj, down_proj}` (pesos, escalas y sesgos) y las filas correspondientes del router `mlp.gate`, mediante rebanado en el eje 0 de 576 tensores.

El criterio de poda combina perfilado contrastivo del router con la ponderacion REAP de la norma de `down_proj`, puntuando los expertos en los dominios `go_core`, `go_systems_web`, `go_tooling_sql` y `go_en_debugging`, y penalizando ademas los antidominios `foreign_russian` y `foreign_cjk_other`. Se preservan intactas todas las capas de atencion, embeddings, normas y `lm_head`. No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones adicionales mas alla de la propia poda.

## Capacidades

- Generacion de codigo en Go idiomatico: biblioteca estandar, concurrencia, sistemas, web, tooling SQL y depuracion, segun los dominios usados en la calibracion.
- Generacion de codigo y texto en ingles, idioma recomendado para las instrucciones.
- Razonamiento y conversacion multichurn con generacion de texto.
- Capacidad de seguir plantillas de chat (`apply_chat_template` en `mlx-lm`).
- El modelo base soporta tool calling y uso en agentes, pero la model card de esta variante no lo documenta ni lo verifica tras la poda.
- Capacidades multilingues muy limitadas: los expertos dedicados a otros idiomas fueron eliminados prioritariamente.
- Capacidad de ahorro de memoria por diseno: -4,76 GB (-35,6 %) respecto al 3 bits original.

## Casos de uso

- Asistente de programacion en Go en local sobre Apple Silicon: escribir rate limiters, worker pools y similares con solo la biblioteca estandar mientras el modelo cabe en menos memoria gracias a los 8,60 GB en disco.
- Revision de codigo Go en pipelines internos: generar parches y explicaciones en ingles de codigo existente, aprovechando la conservacion de los expertos de `go_en_debugging`.
- Migracion de codigo a Go en proyectos con contexto amplio: con 262.144 tokens de contexto se pueden pasar varios ficheros y tests en un unico prompt para refactorizacion.
- Auto-completado y generacion de tests unitarios Go en entornos de desarrollo con `mlx_lm.generate` o integrados en scripts propios.
- Prototipado de agentes de codigo en local: el modelo base admite conversation y tool calling, aunque conviene validar el comportamiento agentico tras la poda antes de llevarlo a produccion.
- Generacion de utilidades de tooling y consultas SQL desde el editor o la terminal en entornos sin acceso a la nube.
- Demostracion tecnica de poda de MoE cuantizado: uso en investigacion para medir el impacto de la eliminacion de expertos en modelos de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el repo ocupa 8,60 GB (8,01 GiB); la inferencia en MLX necesita memoria adicional para activaciones y cache KV, mas cuanto mayor sea el contexto hasta 262.144 tokens.
- Hardware objetivo: Apple Silicon (MLX); no es un formato para GPUs NVIDIA/AMD convencionales.
- Caben en consumer hardware de Apple con al menos 12-16 GB de memoria unificada si se usan contextos moderados; con contextos muy largos la cache KV aumenta los requisitos.
- Despliegue: libreria `mlx-lm` (Python y CLI `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI porque los pesos estan en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Expertos enrutados/capa | Contexto | Cuantizacion | Tamano en disco | Idiomas | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct-En-Golang-MLX-3bit | 80 | 262.144 | 3 bits (grupo 64) | 8,60 GB (8,01 GiB) | Ingles + Go (especializado) | Apache 2.0 |
| mlx-community/Qwen3-Coder-30B-A3B-Instruct-3bit | 128 | 262.144 | 3 bits (grupo 64) | 13,36 GB (12,44 GiB) | Multilingue para codigo | Apache 2.0 |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 128 | 262.144 | Original en BF16 | No disponible | Multilingue para codigo | Apache 2.0 |

La variante podada reduce el tamano un 35,6 % respecto al 3 bits de mlx-community, a cambio de una especializacion estricta en ingles y Go y de un conjunto de benchmarks no publicado.

## Limitaciones y advertencias

- La poda reduce calidad en idiomas distintos del ingles: el propio autor advierte de un rendimiento degradado con prompts no ingleses (ruso, CJK, etc.).
- No hay benchmarks publicados: el impacto real de eliminar 48 expertos por capa en tareas de codigo general esta sin verificar de forma independiente.
- Riesgo de alucinacion presente, como en cualquier modelo generativo de codigo; debe validarse el codigo generado antes de usarlo en produccion.
- Las capacidades de tool calling, agentes y razonamiento de multiples pasos del modelo base no estan verificadas tras la poda.
- Restringido a MLX: no se puede desplegar directamente en infraestructura con vLLM, TGI, llama.cpp u Ollama sin conversiones adicionales.
- El conteo de parametros del repo aparece sin verificar en Hugging Face; no deben extrapolarse tamanos de pesos o VRAM a partir de el.
- Uso comercial permitido por la licencia Apache 2.0, que hereda del modelo base; no obstante, el modelo base mantiene sus propios terminos y debe consultarse el `LICENSE` enlazado.
- El modelo lleva creado muy poco tiempo (31 de diciembre de 2026), sin descargas ni validaciones de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Safiullin/Qwen3-Coder-30B-A3B-Instruct-En-Golang-MLX-3bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Modelo de 3 bits de mlx-community: https://huggingface.co/mlx-community/Qwen3-Coder-30B-A3B-Instruct-3bit
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE
- Libreria MLX: no disponible (el modelo no enlaza URL en la informacion proporcionada)
