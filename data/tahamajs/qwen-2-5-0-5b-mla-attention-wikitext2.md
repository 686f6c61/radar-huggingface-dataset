# tahamajs/qwen-2.5-0.5b-mla-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-mla-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Mohammad Taha Majlesi (Hoosha AI) dentro del proyecto NeuralOps "Attention Zoo". El modelo parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atencion de 18 de sus 24 capas por un operador de Multi-Head Latent Attention (MLA) de estilo DeepSeek-V2, manteniendo 6 capas con atencion cuadratica completa como anclas.

El interes no reside en la calidad final del modelo, sino en la metodologia: demuestra que es posible transplantar un mecanismo de atencion subcuadratico en un transformer preentrenado y recuperar el colapso de perplejidad inicial (de 449.229,72 a 295,32 en WikiText-2) mediante destilacion de conocimiento en dos etapas de solo 394 pasos y 180 segundos de entrenamiento. Es, por tanto, una pieza de investigacion sobre cirugia de atencion y destilacion, no un modelo listo para produccion.

Con 0,5 mil millones de parametros, licencia MIT, un unico idioma declarado (ingles) y un pipeline de generacion de texto, el checkpoint esta pensado para reproducir experimentos de atencion eficiente en GPUs de consumo, no para tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: MLA en 18/24 capas + atencion cuadratica en 6/24 (patron `hybrid_3_1`) |
| Parametros totales | Aproximadamente 0,5 mil millones (heredados de Qwen2.5-0.5B; no se declara recuento exacto tras la cirugia) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`; el contexto nativo de Qwen2.5-0.5B no se declara en la ficha) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en FP16/safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 940,50 MB; `attention_weights.safetensors` 82,29 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2.5-0.5B: un transformer causal denso con 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA) y `head_dim=64`. Sobre esa base, el autor aplica una "cirugia" que reemplaza la atencion en 18 de las 24 capas por `MLAAttention`, un operador de Multi-Head Latent Attention al estilo DeepSeek-V2 que comprime las proyecciones KV en un espacio latente de baja dimension. Las capas 3, 7, 11, 15, 19 y 23 conservan atencion cuadratica completa, dando lugar a un patron intercalado 3:1 (`hybrid_3_1`). El adaptador `QwenAttentionAdapter` gestiona la expansion 7x de cabezas KV cuando es necesaria y respeta el contrato de proyeccion de salida unica (`o_proj`).

Tras la cirugia, la perplejidad causal en `wikitext-2-raw-v1` (split de validacion) se dispara a 449.229,72 en zero-shot. El autor la recupera con destilacion de conocimiento en dos etapas: una etapa 1 de alineacion con backbone congelado (120 pasos, 54,5 s, con `lm_head` puenteado y perdida de MSE y coseno por capa, peso 0,25) y una etapa 2 de destilacion de representaciones multicapa (274 pasos, 125,5 s, peso 0,50). En total, 394 pasos y 180,2 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de 17.652 MB de VRAM en FP16 con parametros maestros en FP32. El resultado final es una perplejidad de 295,32, una delta de -448.934,40 respecto al punto de partida.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada de Qwen2.5-0.5B.
- El modulo `mla_attention` declara soporte causal, bidireccional y de atencion cruzada, ademas de GQA nativo.
- Capacidad de continuacion de texto y modelado de lenguaje; es la tarea para la que fue destilado (WikiText-2).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo ingles declarado.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como banco de pruebas reproducible para medir el impacto de sustituir atencion cuadratica por MLA en un transformer preentrenado de 0,5B, comparando perplejidad antes y despues de la destilacion.
- Estudio de tecnicas de destilacion de conocimiento: los 394 pasos y las dos etapas documentadas permiten replicar experimentos de alineacion de representaciones (MSE + coseno por capa) en GPUs de consumo con 17,6 GB de VRAM.
- Validacion de adaptadores de atencion (`QwenAttentionAdapter`): util para desarrolladores que quieran integrar nuevos operadores del `ATTENTION_REGISTRY` de NeuralOps en modelos Qwen2 existentes.
- Prototipado de inferencia eficiente: al reducir el coste de atencion en 18 de 24 capas, permite experimentar con latencia y memoria en entornos limitados, aunque sin garantias de calidad para produccion.
- Educacion y divulgacion: ejemplo practico de cirugia de arquitectura y recuperacion de perplejidad tras un transplante agresivo de modulos.
- Benchmarking interno de la libreria NeuralOps: el modelo forma parte del conjunto `Hooshaai/neuralops-results`, util para comparar variantes de atencion dentro del mismo zoo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Perplejidad (validacion) | Salesforce/wikitext, `wikitext-2-raw-v1`, validation | 295,32 |
| Perplejidad pre-destilacion (stage 0) | `wikitext-2-raw-v1` | 449.229,72 |
| Delta de perplejidad | `wikitext-2-raw-v1` | -448.934,40 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La unica metrica reportada es la perplejidad en WikiText-2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP16 para un modelo de 0,5B (los pesos suman 940,50 MB en `model.safetensors` mas 82,29 MB en `attention_weights.safetensors`).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, e incluso en CPU con cuantizacion (aunque no se distribuyen pesos cuantizados).
- Opciones de despliegue: la model card documenta carga via `neuralops.hub.load_surgeried_model` y via `transformers` + `apply_qwen_attention_surgery`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al requerir el adaptador de atencion de NeuralOps, el despliegue con esos motores no esta garantizado.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento requirio 17.652 MB de VRAM pico en FP16 con parametros maestros en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-mla-attention-wikitext2` | ~0,5B | No disponible | 295,32 (validacion) | MIT | Hugging Face (54 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en esta ficha | No disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otros modelos del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (segun el repo) | Hugging Face / GitHub |

No se dispone de datos de perplejidad del modelo base Qwen2.5-0.5B en la informacion proporcionada, por lo que no es posible cuantificar la degradacion respecto al original. La comparativa con alternativas de atencion subcuadratica (por ejemplo, variantes con atencion lineal o SSM) no esta disponible en los datos.

## Limitaciones y advertencias

- El modelo es un experimento de investigacion, no un modelo listo para produccion: la perplejidad de 295,32 en WikiText-2 es muy alta para un modelo de 0,5B y sugiere una calidad de generacion degradada respecto al Qwen2.5-0.5B original.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento; asumir que no las tiene.
- La carga requiere el adaptador `QwenAttentionAdapter` y la libreria NeuralOps; no es un checkpoint `transformers` estandar y puede no funcionar con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- El checkpoint fue destilado exclusivamente sobre WikiText-2 con `seq_len=512`; el rendimiento fuera de ese dominio y con contextos mas largos no esta validado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al ser un modelo pequeno y destilado en un corpus enciclopedico, es probable que presente alucinaciones y sesgos heredados del modelo base.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun el modelo base); conviene verificar la compatibilidad antes de uso comercial.
- Los benchmarks declarados no estan verificados (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-mla-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
