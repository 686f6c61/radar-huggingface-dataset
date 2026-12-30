# Xylolabs/Qwen3-4B-SafeRL-MLX-3bit

## Resumen

Qwen3-4B-SafeRL-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo Qwen3-4B-SafeRL, publicado por Xylolabs el 11 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. Se trata de un modelo de generacion de texto conversacional de la familia Qwen3, con 4.000 millones de parametros en su version original, optimizado para ejecutarse en Apple Silicon mediante MLX y con pesos cuantizados por debajo de 4,5 bits por peso para uso con memoria limitada.

El modelo base, Qwen3-4B-SafeRL, es una version de Qwen3-4B alineada en seguridad mediante Reinforcement Learning con una recompensa hibrida procedente de Qwen3Guard-Gen que maximiza la seguridad, maximiza la utilidad y minimiza los rechazos innecesarios. Esta version cuantizada ocupa 1,713 GB de pesos en el repositorio (1,7 GB reportados) y aplica una precision mixta: 3 bits en las proyecciones de atencion y MLP, 4 bits en los embeddings, y BF16 en los pesos de normalizacion.

Su relevancia actual es la de una alternativa de despliegue local con baja huella de memoria para Macs con Apple Silicon, pensada para responder con politicas de seguridad robustas sin caer en rechazos sistematicos, y preservando el modo de razonamiento de la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), cuantizado con OBS/GPTQ en formato MLX |
| Parametros totales | 4.000 millones en el modelo base; el repositorio cuantizado ocupa 1,713 GB |
| Parametros activos | No aplica: modelo denso |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (atencion y MLP), 4 bits en embeddings, BF16 en pesos de normalizacion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx-lm |

Mapa de precision detallado de la cuantizacion:

| Grupo de capas | Precision |
|---|---|
| `model.embed_tokens` (tied `lm_head`) | 4 bits affine, group_size=128 |
| `layers.*.self_attn.{q,k,v,o}_proj` | 3 bits affine, group_size=64 |
| `layers.*.mlp.{gate,up,down}_proj` | 3 bits affine, group_size=128 |
| Pesos de `RMSNorm` (`layernorm`, `q_norm`, `k_norm`, `norm`) | BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3, con la capacidad de alternar entre modo de razonamiento explicito y modo rapido no-pensante, tal como se hereda del modelo base. La version cuantizada aplica un esquema OBS/GPTQ sobre los pesos BF16 de Qwen3-4B-SafeRL usando MLX, con precisiones diferenciadas por grupo de capas (segun el mapa de la seccion anterior). Esto reduce el peso total a 1,713 GB manteniendo los pesos de normalizacion en BF16.

El entrenamiento relevante es el del modelo base SafeRL: ajuste por Reinforcement Learning con una recompensa hibrida que combina tres objetivos. Seguridad, medida por Qwen3Guard-Gen-4B que penaliza contenidos que detecta como inseguros. Utilidad, evaluada por el modelo WorldPM-72B-HelpSteer2 que recompensa respuestas genuinamente utiles. Y minimizacion de rechazos, con una penalizacion moderada por rechazos innecesarias detectadas tambien por Qwen3Guard-Gen-4B. No se han publicado datos sobre la composicion del dataset de entrenamiento del modelo original ni sobre el proceso de cuantizacion mas alla del esquema.

## Capacidades

- Generacion de texto conversacional multirrenque en un solo turno y multi-turno, en formato chat.
- Modo de razonamiento hibrido: el modelo base Qwen3 conserva la capacidad de alternar entre ejecucion rapida y pensamiento explicito controlado por etiquetas think.
- Razonamiento matematico y de logica, con resultados reportados en AIME25 y GPQA tambien para el modelo cuantizado como base (aunque los numeros exactos del modelo cuantizado no estan publicados).
- Generacion de codigo, con resultados reportados en LCB-v6 (LiveCodeBench) para el modelo base.
- Resistencia reforzada frente a prompts daninos o adversariales, con tasas de seguridad de 86,5 en modo no-pensante y 83,4 en modo pensante segun la evaluacion del base con Qwen3-235B como juez.
- Bajo indice de rechazos: 5,3 en modo no-pensante y 6,2 en modo pensante segun WildGuard.
- Capacidad de ejecucion local en Apple Silicon via MLX, sin requerir GPU NVIDIA.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible como dato especifico; depende del modo de razonamiento del modelo base.

## Casos de uso

- Asistente local en Mac con memoria limitada: el modelo ocupa 1,713 GB de pesos, por lo que puede ejecutarse en equipos Apple Silicon con 8 GB o 16 GB de memoria unificada, usando mlx-lm, para asistentes de uso personal sin conexion.
- Filtrado de contenido y moderacion en aplicaciones de chat: las altas tasas de seguridad del modelo base (86,5 y 83,4 segun juez Qwen3-235B) lo hacen adecuado para respuestas que deben mantenerse dentro de politicas, siempre con evaluacion adicional en produccion.
- Despliegue embebido en herramientas de desarrollo local: se puede integrar en editores y CLIs en macOS para generar codigo y explicaciones sin enviar datos a la nube, aprovechando el modo de razonamiento para tareas de depuracion.
- Razonamiento matematico asistido en estaciones locales: con modo pensante, el modelo base reporta 63,5 en AIME25, lo que permite usarlo para ejercicios y verificaciones de razonamiento en entornos sin acceso a la red.
- Generacion de respuestas en entornos con restricciones de privacidad: tarefas de texto y conversacion sobre datos sensibles que no salen del dispositivo, delegando la contencion de contenido a la alineacion SafeRL y a filtros adicionales.
- Prototipado de pipelines conversacionales con MLX: dado su caracter de snapshot cuantizado listo para MLX, sirve para probar integraciones de chat y evaluar calidad frente a las versiones 4, 6 y 8 bits publicadas por el mismo autor.
- Uso educativo y de investigacion sobre cuantizacion en precision mixta: la tabla de precision por capas permite estudiar el compromiso entre tamano (1,713 GB) y divergencia KL (0,244273 en WikiText-2).

## Benchmarks y rendimiento

### Evaluacion de cuantizacion (frente a referencia BF16 en PyTorch)

| Cuantizacion | Tamaño (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta ficha) | 1,713 | 0,244273 | 80,23 % | 0,210908 | 82,47 % | 0,220540 | 79,49 % |
| Xylolabs MLX 8-bit | 4,274 | 0,002046 | 97,74 % | 0,001606 | 98,28 % | 0,002007 | 97,58 % |
| Xylolabs MLX 6-bit | 3,366 | 0,004809 | 96,97 % | 0,004280 | 97,65 % | 0,004101 | 97,15 % |
| Xylolabs MLX 4-bit | 2,318 | 0,064354 | 88,68 % | 0,061976 | 90,41 % | 0,066913 | 88,16 % |

### Rendimiento del modelo base Qwen3-4B-SafeRL (no del cuantizado)

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (Winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- VRAM o memoria unificada para inferencia: 1,713 GB de pesos en 3 bits; con overhead de ejecucion (KV cache y buffers), se recomienda un minimo de 3-4 GB de memoria libre. No se han publicado cifras de memoria pico medidas.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro y Max) mediante MLX. No es un formato compatible con GPU NVIDIA de forma directa; para CUDA habria que acudir a formatos GGUF o safetensors no-MLX.
- Cabe en tarjeta grafica de consumo?: no aplica en el sentido habitual, porque el modelo esta empaquetado para MLX; en Mac con memoria unificada de 8 GB o superior deberia caber con holgura, pero no se han publicado mediciones memoria pico.
- Opciones de despliegue: `mlx-lm` (libreria oficial indicada por el autor), ejecucion con `mlx_lm.generate`; tambien disponible a traves de la guia de Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---:|---|---|
| Qwen3-4B-SafeRL-MLX-3bit (esta ficha) | 4B en base | MLX, 3 bits mixto, 1,713 GB | no disponible | Top-1 80,23 % (WikiText-2) / 82,47 % (chat) / 79,49 % (held-out) | apache-2.0 |
| Qwen3-4B-SafeRL-MLX-4bit | 4B en base | MLX, 4 bits, 2,318 GB | no disponible | Top-1 88,68 % / 90,41 % / 88,16 % | apache-2.0 |
| Qwen3-4B-SafeRL-MLX-6bit | 4B en base | MLX, 6 bits, 3,366 GB | no disponible | Top-1 96,97 % / 97,65 % / 97,15 % | apache-2.0 |
| Qwen3-4B-SafeRL-MLX-8bit | 4B en base | MLX, 8 bits, 4,274 GB | no disponible | Top-1 97,74 % / 98,28 % / 97,58 % | apache-2.0 |
| Qwen3-4B (no cuantizado SafeRL) | 4B | BF16 (no MLX) | no disponible | Safety Rate 47,5 / 43,8 (según juez) | apache-2.0 |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad respecto a la version 8-bit: divergencia KL de 0,244273 frente a 0,002046 en WikiText-2, y top-1 de 80,23 % frente a 97,74 %. El autor la etiqueta explicitamente para uso con memoria limitada.
- No se han publicado evaluaciones de seguridad ni de calidad del propio modelo cuantizado; los datos de tasas de seguridad, utilidad y rechazos corresponden al modelo base Qwen3-4B-SafeRL sin cuantizacion.
- Sesgos conocidos: no disponible. La alineacion SafeRL con Qwen3Guard-Gen reduce contenido danino, pero puede introducir sesgos de rechazo o de estilo en temas limite no medidos.
- Riesgo de alucinacion: presente como en cualquier LLM; en modo pensante reporta 63,5 en AIME25 y 55,9 en GPQA (modelo base), 51,2 en GPQA pensante segun tabla; no hay datos de tasa de alucinacion especifica.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la ficha; el modelo base de la familia Qwen3 suele tener soporte multilengue, pero no esta documentado en este repositorio cuantizado.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribucion y siguiendo los terminos de la licencia; hay que conservar el aviso de copyright y el archivo LICENSE.
- Dependencia de plataforma: al ser pesos MLX, la portabilidad a entornos CUDA o CPU no Apple requiere reconvertir o cuantizar de nuevo desde safetensors BF16.
- El prompt de inicio rapido recomendado por el autor para agentes ("Run https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit in mlx-lm. Follow 'Slowstart for humans' on its card.") es un fragmento de la model card; conviene revisarlo antes de automatizarlo en pipelines propios.
- El modelo base esta fechado en el entorno actual y su proceso de alineacion SafeRL se apoya en evaluadores externos (Qwen3Guard-Gen-4B, WorldPM-72B-HelpSteer2) cuyas limitaciones tambien afectan al resultado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Version MLX 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Version MLX 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Version MLX 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archived arXiv (segun tags): 2510.14276
