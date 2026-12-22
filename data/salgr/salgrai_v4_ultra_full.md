# salgr/SalgrAI_v4_Ultra_Full

## Resumen

SalgrAI v4 Ultra Full es un modelo de generacion de texto de 1.720.574.976 parametros (1,72B) desarrollado por Salgr, afinado a partir de Qwen/Qwen3-1.7B. Esta orientado a conversacion, conocimiento, matematicas y codigo en ruso e ingles, con una ventana de contexto completa de 40.960 tokens. La arquitectura subyacente es un decoder-only de Qwen3 (Qwen3ForCausalLM) con 28 capas, dimension oculta de 2.048, 16 cabezas de consulta y 8 cabezas KV, FFN de 6.144 y embeddings atados con vocabulario de 151.936 tokens.

El ajuste se realizo mediante LoRA de alto rango (r=128, alpha=256, 139,5M parametros) con anclaje KL Top-64, regularizacion First-Token Anti-Empty-EOS y fusion posterior con adaptadores DPO verificados (receta de "model soup": 1.00 * SFT + 0.35 * SurgicalDPO + 0.35 * UnifiedDPO). El autor reporta una mejora de +31 puntos (+10,3%) sobre Qwen3-1.7B base en su benchmark propio SBKCB V2.0 (211/300, 70,3%) y de +19 puntos en SBKCB V1.0 (122/150, 81,3%).

Su relevancia actual radica en que ofrece un modelo pequeno (1,72B) con contexto largo (40.960 tokens), plantilla de chat con etiquetas think desactivadas de forma incondicional (modo no_think), soporte nativo de tool calling de Qwen3 y cuantizaciones GGUF listas para llama.cpp y Ollama, lo que facilita su despliegue en hardware modesto. La licencia es Apache-2.0 y la model card declara explicitamente cero filas de rechazo sintetico de seguridad ("zero safety-refusal rows").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 decoder-only (Qwen3ForCausalLM): 28 capas, hidden 2.048, 16 query heads / 8 KV heads (head_dim=128, QK-RMSNorm), FFN 6.144, atencion completa |
| Parametros totales | 1.720.574.976 (1,72B), embeddings atados, vocab_size 151.936 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 3,28 GB), GGUF (Q8_0 1,75 GB; Q4_K_M 1,06 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only con atencion completa (no lineal ni hibrida), normalizacion QK-RMSNorm y embeddings atados. Sobre esa base se aplico un ajuste supervisado (SFT) con LoRA de rango alto (r=128, alpha=256), que anade 139,5M parametros entrenables, con anclaje KL Top-64 para limitar la deriva respecto al modelo base y una regularizacion First-Token Anti-Empty-EOS para evitar respuestas vacias. La model card indica que el curriculum SFT es "zero-leak" en ruso y que no se incluyeron filas de rechazo sintetico de seguridad.

Tras el SFT se fusionaron adaptadores DPO verificados mediante una receta de mezcla ponderada: 1.00 * CleanV4_r128 + 0.35 * SurgicalDPO + 0.35 * UnifiedDPO. La plantilla Jinja (chat_template.jinja) fuerza el modo no_think de forma incondicional, de modo que el modelo responde sin etiquetas think en transformers y en llama-server --jinja, sin fugas de razonamiento ni secuestro de reasoning_content. Se conserva la plantilla nativa de tool_call de Qwen3, compatible con Ollama y OpenCode CLI. No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con tono directo en ruso ("ты") y sin relleno corporativo segun la model card.
- Conocimiento enciclopedico: el autor reporta 64/100 en la seccion de conocimiento de SBKCB V2.0.
- Matematicas y logica: 64/80 en SBKCB V2.0 (math_multi 22/24, math_adv 19/20, logic 14/20).
- Generacion de codigo: 42/70 en SBKCB V2.0 y 19/20 en la seccion de codigo de SBKCB V1.0.
- Instrucciones, memoria de contexto y limites: 41/50 en SBKCB V2.0 (ifeval_ru 16/20, context_mem 13/15).
- Soporte de tool calling / function calling mediante la plantilla nativa tool_call de Qwen3.
- Modo no_think forzado por plantilla: respuestas instantaneas sin etiquetas think, compatible con transformers y llama-server --jinja.
- Capacidades multilingues limitadas a ruso e ingles.
- No se declaran capacidades de vision, audio ni agentes multi-paso autonomos mas alla del tool calling.

## Casos de uso

- Asistente conversacional en ruso: el modelo esta afinado para conversacion natural en ruso con tono directo y sin relleno corporativo, con 40.960 tokens de contexto que permiten mantener conversaciones multi-turno largas. Es adecuado por su puntuacion de 34/40 en la seccion de conversacion de SBKCB V1.0.
- Atencion al cliente automatizada en ruso e ingles: la ventana de 40.960 tokens permite incluir historial extenso, politicas y documentacion en el prompt; la plantilla no_think reduce la latencia al eliminar el razonamiento intermedio.
- Generacion de codigo integrada en pipelines: soporta tool calling nativo de Qwen3 y puede conectarse a herramientas de ejecucion o linters; su puntuacion de 19/20 en codigo de SBKCB V1.0 respalda tareas de generacion y correccion de fragmentos.
- Resolucion de problemas matematicos y logicos: con 64/80 en SBKCB V2.0 (math_adv 19/20), es util para tutoria o generacion de ejercicios resueltos en ruso.
- Asistente de conocimiento enciclopedico en ruso: 64/100 en la seccion de conocimiento de SBKCB V2.0, adecuado para consultas factuales y resumenes de documentacion.
- Despliegue local en hardware modesto: las cuantizaciones GGUF Q8_0 (1,75 GB) y Q4_K_M (1,06 GB) permiten ejecutar el modelo en llama.cpp u Ollama en equipos sin GPU dedicada o con GPU de consumo.
- Agente de CLI con tool calling: la plantilla tool_call compatible con Ollama y OpenCode CLI permite usarlo como backend de agentes de linea de comandos que invocan herramientas externas.
- Evaluacion de instrucciones y memoria de contexto: 41/50 en la seccion de instrucciones y memoria de SBKCB V2.0 (ifeval_ru 16/20, context_mem 13/15), util para tareas de seguimiento de instrucciones en ruso.

## Benchmarks y rendimiento

Resultados reportados por el autor en su benchmark propio SBKCB V2.0 (300 tareas no vistas, verificador determinista, sin juez LLM, bf16, temp=0, max_new=1024):

| Modelo | Parametros | Total /300 | % | Conocimiento /100 | Matematicas y logica /80 | Codigo /70 | Instr. y memoria /50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemma 4 E2B (no_think) | ~2,3B ef. | 221 | 73,7% | 72 | 62 | 42 | 45 |
| SalgrAI v4 Ultra Full | 1,72B | 211 | 70,3% | 64 | 64 | 42 | 41 |
| Qwen3-1.7B (base, no_think) | 1,72B | 180 | 60,0% | 46 | 63 | 40 | 31 |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 150 | 50,0% | 30 | 44 | 40 | 36 |
| Gemma 3 1B IT | 1,00B | 147 | 49,0% | 42 | 38 | 33 | 34 |
| AgentSalgrAI v1 Tiny | 0,77B | 133 | 44,3% | 41 | 41 | 20 | 31 |
| Qwen3-0.6B (no_think) | 0,60B | 120 | 40,0% | 30 | 50 | 17 | 23 |

Resultados en SBKCB V1.0 (150 tareas, bf16, temp=0, max_new=200):

| Modelo | Total /150 | % | Conocimiento /90 | Codigo /20 | Conversacion /40 |
|---|---:|---:|---:|---:|---:|
| SalgrAI v4 Ultra Full (bf16) | 122 | 81,3% | 69 (77%) | 19 (95%) | 34 (85%) |
| AgentSalgrAI v1 Tiny (bf16) | 103 | 68,7% | 57 (63%) | 10 (50%) | 36 (90%) |
| Qwen3-1.7B (base, no_think) | 103 | 68,7% | 52 (58%) | 17 (85%) | 34 (85%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Todos los datos anteriores proceden del benchmark propio del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,4 GB solo para pesos (3,28 GB de safetensors) mas la cache KV para 40.960 tokens, que con 28 capas y 8 cabezas KV supone varios GB adicionales segun el lote.
- VRAM estimada con GGUF Q8_0: aproximadamente 1,75 GB de pesos mas cache KV.
- VRAM estimada con GGUF Q4_K_M: aproximadamente 1,06 GB de pesos mas cache KV.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M o Q8_0 con contexto reducido; para el contexto completo de 40.960 tokens se recomienda una GPU con 8-16 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) o superior (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas usando Q4_K_M y contexto moderado; el ejemplo de la model card usa llama-server con -c 32768.
- Opciones de despliegue: llama.cpp (llama-server --jinja), Ollama (Modelfile incluido con Q8_0, num_ctx 32768 y plantilla de herramientas Qwen3), transformers (chat_example.py), text-generation-inference (tag text-generation-inference) y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SBKCB V2.0 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SalgrAI v4 Ultra Full | 1,72B | 40.960 | 211/300 (70,3%) | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3-1.7B (base) | 1,72B | 40.960 | 180/300 (60,0%) | Apache-2.0 | Hugging Face |
| Gemma 4 E2B (no_think) | ~2,3B ef. | no disponible | 221/300 (73,7%) | no disponible | no disponible |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | no disponible | 150/300 (50,0%) | no disponible | Hugging Face |
| Gemma 3 1B IT | 1,00B | no disponible | 147/300 (49,0%) | no disponible | Hugging Face |

Frente a Qwen3-1.7B base, SalgrAI v4 Ultra Full mejora en las cuatro secciones de SBKCB V2.0 (+18 en conocimiento, +1 en matematicas y logica, +2 en codigo, +10 en instrucciones y memoria). Frente a Gemma 4 E2B, queda 10 puntos por debajo en el total pero supera a Gemma en matematicas y logica (64 frente a 62) y empata en codigo (42). No se dispone de comparativas independientes con otros modelos.

## Limitaciones y advertencias

- Los benchmarks SBKCB V1.0 y V2.0 son propios del autor, con verificador determinista y sin juez LLM; no han sido verificados de forma independiente y no equivalen a benchmarks estandar como MMLU o HumanEval.
- Idiomas limitados a ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- La model card declara "zero safety-refusal censorship" y ausencia de filas de rechazo sintetico de seguridad; esto implica que el modelo puede no rechazar solicitudes daninas y requiere filtros externos en produccion.
- Riesgo de alucinacion en conocimiento enciclopedico: la puntuacion de 64/100 en la seccion de conocimiento de SBKCB V2.0 indica margen de error considerable en tareas factuales.
- El modelo es un ajuste LoRA de un modelo base de 1,72B; su capacidad de razonamiento y codigo esta acotada por el tamano del modelo base.
- La plantilla fuerza el modo no_think de forma incondicional, por lo que no se dispone de modo de razonamiento extendido con etiquetas think.
- En clientes compatibles con OpenAI via Ollama (por ejemplo OpenCode) la model card advierte de que hay que pasar "reasoning_effort": "none" para desactivar el parser think por defecto de Qwen3 en Ollama.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tambien es Apache-2.0; no se documentan restricciones adicionales.
- El repositorio tiene 0 likes y 893 descargas en el momento de la consulta; se trata de un modelo con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/salgr/SalgrAI_v4_Ultra_Full
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version en ruso de la model card: README_RU.md dentro del repositorio de Hugging Face
- Archivos incluidos en el repositorio: model.safetensors, SalgrAI-v4-Ultra-Full-Q8_0.gguf, SalgrAI-v4-Ultra-Full-Q4_K_M.gguf, Modelfile, chat_template.jinja, chat_example.py, SHA256SUMS.txt y la carpeta eval/ con los informes JSON de benchmarks.
