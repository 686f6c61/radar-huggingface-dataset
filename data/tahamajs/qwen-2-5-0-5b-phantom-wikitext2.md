# tahamajs/qwen-2.5-0.5b-phantom-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-phantom-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Mohammad Taha Majlesi, vinculado a Hoosha AI) ha sustituido quirúrgicamente los bloques de atencion del decodificador por el operador `phantom` del registro `ATTENTION_REGISTRY` de la libreria NeuralOps. El modelo resultante es un experimento de investigacion sobre atencion subcuadratica: no se redistribuye el modelo completo, sino unicamente los pesos de atencion (`attention_weights.safetensors`, 57,24 MB) que deben cargarse sobre el checkpoint base de Qwen2.5-0.5B tras aplicar la cirugia de atencion.

La sustitucion sigue el patron `hybrid_3_1`: 18 de las 24 capas del decodificador usan `phantom` y 6 capas conservan atencion cuadratica completa como anclas (indices 3, 7, 11, 15, 19 y 23). El checkpoint se ha entrenado con destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), reduciendo la perplejidad de validacion desde 46013,23 (linea base cero-shot tras la cirugia) hasta 150,68.

Su relevancia es fundamentalmente metodologica: demuestra que es posible transplantar operadores de atencion alternativos en un transformer preentrenado y recuperar capacidad de modelado del lenguaje con un presupuesto de entrenamiento muy reducido (454 pasos, 180,2 segundos en GPU). No es un modelo pensado para produccion, sino una pieza de un banco de pruebas comparativo de mecanismos de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas `PHANTOMAttention` (subcuadratica) y 6/24 capas de atencion cuadratica completa |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; `hidden_size=896`, 24 capas, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (FP16/FP32 segun checkpoint) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo pesos de atencion: `attention_weights.safetensors`, 57,24 MB; requiere el modelo base `Qwen/Qwen2.5-0.5B`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con atencion de tipo GQA (14 cabezas de consulta, 2 cabezas KV). Sobre esa base se aplica una "cirugia" de atencion mediante `QwenAttentionAdapter`, que sustituye 18 de las 24 capas por el operador `PHANTOMAttention` (Parameter-Hashed AttentioN with Token-wise Orthogonal Mapping) segun el patron `hybrid_3_1`. El adaptador gestiona la expansion 7x de cabezas KV (14:2) donde es necesario y respeta el contrato de proyeccion unica `o_proj`. Las capas 3, 7, 11, 15, 19 y 23 mantienen atencion cuadratica completa como anclas, de modo que el modelo combina mecanismos subcuadraticos y cuadraticos en la misma pila.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineacion con backbone congelado) ejecuta 138 pasos en 54,3 segundos con `lm_head` desactivado y una perdida de MSE y coseno por capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 316 pasos en 125,6 segundos con peso 0,50. En total, 454 pasos y 180,2 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 14820 MB en autocast FP16 y parametros maestros en FP32. La perplejidad causal pasa de 46013,23 antes de la destilacion a 150,68 tras ella.

## Capacidades

- Generacion de texto autoregresiva en ingles (tarea `text-generation`, soporte causal confirmado por `supports_causal: Yes`).
- El operador `PHANTOMAttention` declara soporte bidireccional y de atencion cruzada a nivel de modulo, aunque el modelo se distribuye para generacion causal.
- Capacidad de modelado del lenguaje medida exclusivamente por perplejidad en WikiText-2; no hay evidencia publicada de rendimiento en tareas de razonamiento, codigo o matematicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Multilingue: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion comparativa de mecanismos de atencion: el checkpoint sirve para medir, con una linea base controlada (Qwen2.5-0.5B), el impacto de sustituir atencion cuadratica por un operador subcuadratico en 18 de 24 capas, usando la perplejidad en WikiText-2 como metrica primaria.
- Reproduccion de experimentos de cirugia de atencion: el codigo de carga (`apply_qwen_attention_surgery` con `attn_key="phantom"` y `pattern="hybrid_3_1"`) permite reproducir exactamente la topologia y comparar con otros operadores del registro `ATTENTION_REGISTRY`.
- Validacion de pipelines de destilacion de conocimiento: las dos etapas documentadas (alineacion con backbone congelado y destilacion multicapa) sirven como plantilla para recuperar modelos tras una sustitucion agresiva de bloques, con telemetria de pasos, tiempo y VRAM.
- Prototipado de inferencia de bajo coste en GPU de consumo: con 0,5B de parametros y pesos de atencion de 57,24 MB, el modelo cabe en tarjetas consumer y permite iterar rapidamente en experimentos de generacion de texto en ingles.
- Banco de pruebas para evaluar el contrato `Single-o_proj` y la expansion de cabezas KV (14:2) en adaptadores de atencion, util para quienes desarrollan adaptadores similares sobre arquitecturas Qwen2.
- Estudio de la degradacion y recuperacion de perplejidad tras cirugia: la caida de 46013,23 a 150,68 con solo 454 pasos es un caso de referencia para calibrar presupuestos de entrenamiento en experimentos de este tipo.

## Benchmarks y rendimiento

| Metrica | Dataset | Valor | Verificado |
|---|---|---|---|
| Perplejidad de validacion | `Salesforce/wikitext` (`wikitext-2-raw-v1`, split validation) | 150,68 | No (`verified: false`, dato declarado por el autor) |
| Perplejidad causal pre-destilacion (etapa 0) | `wikitext-2-raw-v1` | 46013,23 | No (telemetria del autor) |
| Delta de perplejidad | `wikitext-2-raw-v1` | -45862,55 | No (telemetria del autor) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,5B de parametros; en FP16 rondaria 1 GB de pesos mas overhead de activaciones y cache KV, aunque no se proporciona una cifra oficial de inferencia. El pico documentado de 14820 MB corresponde al entrenamiento (autocast FP16 con maestros FP32), no a inferencia.
- GPU recomendadas: no disponibles de forma explicita; por tamano, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, por el tamano de 0,5B; no se especifican modelos concretos.
- Opciones de despliegue: la via documentada es la libreria `neuralops` (`load_surgeried_model`) o la carga manual con `transformers` mas `apply_qwen_attention_surgery`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos (solo atencion, safetensors) no es directamente compatible con runners que esperen un checkpoint completo.
- Latencia y throughput: no disponibles. Si se conoce el coste de entrenamiento (454 pasos en 180,2 segundos con `seq_len=512`), pero no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-phantom-wikitext2` | 0,5B | No disponible | PPL 150,68 en WikiText-2 (no verificado) | MIT | Hugging Face (solo pesos de atencion) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (checkpoint completo) |
| Otros operadores del `ATTENTION_REGISTRY` de NeuralOps | 0,5B | No disponible | No disponible | MIT (libreria) | Repositorio NeuralOps |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- El checkpoint contiene unicamente pesos de atencion (`attention_weights.safetensors`); no es un modelo autocontenido y requiere descargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de cargar el `state_dict` con `strict=False`.
- La perplejidad de 150,68 esta marcada como no verificada (`verified: false`) y procede exclusivamente del autor; no hay evaluacion independiente.
- Entrenado y evaluado solo en WikiText-2 en ingles; no hay evidencia de generalizacion a otros dominios, tareas o idiomas.
- No hay datos publicados sobre sesgos, alucinacion o comportamiento en produccion; al ser un experimento de investigacion, el riesgo de salidas incoherentes fuera del dominio de WikiText-2 es alto.
- El operador `phantom` no soporta GQA nativo (`supports_gqa: No`) y el adaptador fuerza una expansion 7x de cabezas KV, lo que anade complejidad y posibles discrepancias respecto al modelo base.
- La licencia MIT cubre el repositorio, pero el uso comercial del modelo base Qwen2.5-0.5B depende de los terminos de Qwen, no detallados en la informacion proporcionada.
- No se documenta compatibilidad con runners estandar (vLLM, llama.cpp, Ollama, TGI); el despliegue queda ligado a la libreria `neuralops`.
- El repositorio tiene un tamano de 0,1 GB y 78 descargas, lo que refleja un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-phantom-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
