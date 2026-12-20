# tahamajs/qwen-2.5-0.5b-spectron-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-spectron-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Mohammad Taha Majlesi / Hoosha AI) ha sustituido quirúrgicamente los bloques de atencion de 18 de las 24 capas del decoder por un operador propio llamado `SpectronAttention`, definido en la libreria NeuralOps. El modelo no es un modelo base nuevo: es un experimento de "attention surgery" que reemplaza la atencion cuadratica estandar de Qwen2 por una atencion de bajo rango mas dispersa, consciente de activaciones, manteniendo 6 capas ancla con atencion cuadratica completa en un patron intercalado 3:1.

El checkpoint se ha entrenado con destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion) y publica una perplejidad final de 192,50 en ese conjunto, partiendo de una linea base post-cirugia de 428089,31. Su relevancia es fundamentalmente metodologica: sirve como banco de pruebas reproducible para evaluar si un operador de atencion subcuadratico puede recuperar capacidad predictiva tras una sustitucion agresiva de bloques, y como referencia para desarrolladores que quieran integrar modulos de atencion alternativos en modelos Qwen2.5.

El modelo tiene 0,5 mil millones de parametros (heredados de Qwen2.5-0.5B), un repositorio de 0,1 GB y solo incluye los pesos de atencion (`attention_weights.safetensors`, 64,25 MB), no el modelo completo. La licencia es MIT y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con sustitucion de atencion por `SpectronAttention` en 18/24 capas, patron hibrido 3:1 |
| Parametros totales | 0,5 B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (solo pesos de atencion: `attention_weights.safetensors`, 64,25 MB) |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B`, un transformer causal con `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA 14:2), `head_dim=64` y 24 capas. Sobre esa base se aplica una "cirugia" de atencion mediante `QwenAttentionAdapter`: 18 de las 24 capas se sustituyen por `SpectronAttention`, un operador descrito como "importance-aware low-rank + sparse attention (activation-aware)", mientras que las 6 capas restantes en los indices `[3, 7, 11, 15, 19, 23]` conservan la atencion cuadratica original como anclas. El patron se denomina `hybrid_3_1` y el adaptador gestiona la expansion 7x de cabezas KV cuando es necesario y un contrato de `o_proj` unico.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre `wikitext-2-raw-v1`: una primera fase de alineacion con backbone congelado (90 pasos, 54,3 s, `lm_head` desactivado, MSE y coseno por capa con peso 0,25) y una segunda fase de destilacion de representaciones multicapa (168 pasos, 125,9 s, MSE y coseno por capa con peso 0,50). En total, 258 pasos en 180,6 s con `seq_len=512`, `grad_accum=4` y `topk=64`. La perplejidad causal pasa de 428089,31 antes de la destilacion a 192,50 tras ella, con un pico de VRAM de 17729 MB en FP16 autocast con parametros maestros en FP32.

## Capacidades

- Generacion de texto autoregresiva causal (pipeline `text-generation`), con soporte causal declarado por el modulo `SpectronAttention`.
- Soporte bidireccional y de atencion cruzada a nivel de modulo (`supports_bidirectional`, `supports_cross_attention`), aunque el checkpoint publicado es causal.
- Soporte nativo de GQA (`supports_gqa`) y de RoPE marcado como no aplicable en el perfil del modulo.
- Capacidad conversacional heredada de la etiqueta `conversational` de Qwen2.5-0.5B, si bien el ajuste fino solo se ha realizado sobre WikiText-2.
- Capacidades multilingues limitadas al ingles declarado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint permite reproducir el experimento de sustitucion de bloques de atencion en Qwen2.5-0.5B y medir el impacto en perplejidad sobre WikiText-2 frente a la linea base cuadratica, usando `apply_qwen_attention_surgery` con `attn_key="spectron"` y `pattern="hybrid_3_1"`.
- Evaluacion de tecnicas de destilacion de conocimiento: sirve para comparar estrategias de alineacion con backbone congelado frente a destilacion multicapa, dado que el autor publica telemetria de ambas fases (90 y 168 pasos, con pesos de MSE/coseno 0,25 y 0,50).
- Prototipado de operadores en la libreria NeuralOps: el modelo actua como referencia funcional para validar el contrato `QwenAttentionAdapter` (expansion 14:2 de GQA, `o_proj` unico) antes de aplicar el mismo patron a modelos de mayor tamano.
- Banco de pruebas de despliegue ligero: con 0,5 B de parametros y 64,25 MB de pesos de atencion, permite experimentar con carga de pesos parciales (`load_state_dict(..., strict=False)`) sobre el modelo base en GPUs de consumo.
- Generacion de texto en ingles de baja latencia: al heredar el tamano de Qwen2.5-0.5B, puede usarse para completado de texto o generacion corta en entornos con recursos muy limitados, aceptando la degradacion de calidad que refleja su perplejidad de 192,50.
- Estudio de hibridos cuadratico/subcuadratico: el patron 3:1 con anclas en `[3, 7, 11, 15, 19, 23]` permite analizar el equilibrio entre coste computacional y fidelidad de representacion por capa.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 (`wikitext-2-raw-v1`, validacion) | Perplejidad | 192,50 |
| WikiText-2 (linea base post-cirugia, Stage 0) | Perplejidad | 428089,31 |
| Delta de perplejidad tras destilacion | Perplejidad | -427896,81 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (0,5 B) cabe holgadamente en GPUs de consumo, aunque el autor solo reporta 17729 MB de pico durante el entrenamiento (FP16 autocast con parametros maestros FP32).
- GPU recomendadas: no disponible; el entrenamiento se ejecuto en una GPU con al menos 18 GB de VRAM.
- Cabe en GPU de consumo: si, por tamano del modelo base (0,5 B), aunque no se documentan pruebas concretas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` + `apply_qwen_attention_surgery` + `safetensors`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se reportan tiempos de entrenamiento (180,6 s para 258 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-spectron-wikitext2` | 0,5 B | no disponible | PPL 192,50 en WikiText-2 (declarado) | MIT | Hugging Face, pesos de atencion parciales |
| `Qwen/Qwen2.5-0.5B` | 0,5 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | no disponible | no disponible | no disponible | MIT (segun repo) | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento frente a Qwen2.5-0.5B original ni frente a otras variantes de atencion en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint solo contiene pesos de atencion (`attention_weights.safetensors`); es obligatorio cargar primero `Qwen/Qwen2.5-0.5B` y aplicar la cirugia con `apply_qwen_attention_surgery` antes de cargar los pesos con `strict=False`.
- La perplejidad de 192,50 en WikiText-2 es muy alta para un modelo de 0,5 B, lo que indica una degradacion sustancial de la calidad respecto al modelo base; no es apto para produccion sin una evaluacion adicional.
- El ajuste se ha realizado exclusivamente sobre WikiText-2 en ingles; no hay evidencia de generalizacion a otros dominios ni idiomas.
- No se han publicado benchmarks de razonamiento, codigo, matematicas ni tool calling; las capacidades conversacionales heredadas de Qwen2.5-0.5B pueden haberse degradado tras la cirugia y la destilacion.
- Los resultados del `model-index` estan marcados como no verificados (`verified: false`).
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al heredar el modelo base y degradar su perplejidad, el riesgo de generacion incoherente es elevado.
- La licencia MIT permite uso comercial, pero el modelo depende de la libreria NeuralOps y de scripts externos (`scripts.benchmarks.qwen_zoo_train_mix`) cuya licencia y mantenimiento deben verificarse por separado.
- El modulo `SpectronAttention` declara soporte de RoPE como no aplicable, lo que puede afectar a la gestion de posiciones en contextos largos no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-spectron-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
