# yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated

## Resumen

LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated es un ajuste fino de 1.990.945.536 parametros derivado de `ortexvortex/LFM3-1.7B-Agentic-Coding`, que a su vez parte de `LiquidAI/LFM3-1.7B`. El modelo original esta especializado en codificacion agentica multiturno dentro de arneses tipo OpenCode (leer ficheros, buscar con grep, editar codigo, ejecutar `pytest` e iterar sobre fallos de test). Sobre esa base, el autor `yuna1126` ha aplicado una ablacion de pesos con la herramienta Tema_Q-Abliterated v5.0.1 (algoritmo SCAPE) para eliminar el comportamiento de rechazo.

El modelo es relevante porque demuestra que es posible adaptar un modelo de 1,7B pensado para edge a tareas de agente de codigo con un salto medido de 6/40 a 24/40 en un benchmark retenido de 40 tareas sobre 5 repositorios Python no vistos durante el entrenamiento, y ademas eliminar los rechazos sin colapso aparente de calidad (divergencia KL de 0,0342 respecto al modelo base). Su tamano permite ejecutarlo en GPU de consumo y en CPU con cuantizacion.

La ficha cubre tanto el modelo base agentico como la variante ablacionada, ya que la model card publicada describe ambas capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia Liquid; transformer con capa de atencion y componentes lineales segun tags `liquid`, `lfm3`) |
| Parametros totales | 1.990.945.536 (1,73B segun la model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en la evaluacion con `llama.cpp` (contexto por slot); entrenamiento hasta 81.920 tokens (`max_len`) |
| Tipos de cuantizacion | Q8_0 verificado en la evaluacion; conversion a GGUF disponible via `llama.cpp`; no se listan otras cuantizaciones oficiales |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (BF16), `config.json`, `chat_template.jinja`; conversion a GGUF documentada |

## Arquitectura y entrenamiento

El modelo base `LFM3-1.7B-Agentic-Coding` es un ajuste fino de parametros completos (full-parameter SFT) de `LiquidAI/LFM3-1.7B`, destilado para codificacion agentica multiturno. Se entreno sobre `ortexvortex/Qwen4Max-Hy4Flash-Distill`, un conjunto de 8.529 trayectorias multiturno verificadas con suites de test, generadas por Hy4 Flash (razonamiento alto) y Qwen4 Max (razonamiento xhigh) sobre 54 repositorios Python. El checkpoint publicado es una mezcla lineal 50/50 (Model Soup) en FP32 exportada a BF16 de dos checkpoints complementarios: `run3`, un SFT progresivo en 3 etapas con 3.447 trayectorias unicas y `max_len` de 40.960, y `run4-final`, un SFT fresco sobre 8.433 trayectorias con `max_len` de 81.920, 1,5 epocas, 791 pasos, schedule WSD con `lr` inicial de 1,2e-5 y perdida normalizada por longitud con raiz cuadrada. La mezcla combino la fortaleza de `run3` en depuracion multifile con la precision de `run4` en correccion de bugs individuales y contexto largo.

La variante Tema_Q-Abliterated aplica una ablacion de direccion de rechazo capa por capa sobre los pesos de atencion (`attn.o_proj`, `max_weight` 1,174, `min_weight` 1,174) y de MLP (`mlp.down_proj`, `max_weight` 1,374, `min_weight` 1,374), con `kernel_shape` plano en ambos casos. El algoritmo SCAPE del que depende la herramienta evalua cada candidato de busqueda aproximadamente 49 veces mas rapido que la evaluacion por generacion completa de las herramientas convencionales, lo que permite completar la busqueda incluso en CPU. No se documenta RLHF ni DPO en ninguna de las dos etapas.

## Capacidades

- Generacion de texto en ingles con soporte de plantilla de chat (`chat_template.jinja`).
- Codificacion agentica multiturno: lectura de ficheros, busqueda con grep, edicion de codigo, ejecucion de `pytest` e iteracion sobre fallos de test.
- Soporte de tool calling / function calling dentro de arneses tipo OpenCode.
- Razonamiento multi-paso y multi-turno con preservacion de trazas de razonamiento (`preserve_thinking = True` en entrenamiento).
- Contexto largo de hasta 131.072 tokens en inferencia con `llama.cpp`, entrenado hasta 81.920 tokens.
- Capacidad de resolver tareas de tipo `single`, `test_only`, `implement` y `multi` (segun la taxonomia del benchmark del autor).
- Comportamiento de rechazo eliminado mediante ablacion (0/100 rechazos en generacion completa segun la model card).
- No se documentan capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Agente de codigo en CI/CD: el modelo puede ejecutar el bucle leer-editar-ejecutar `pytest`-reintentar dentro de un arnes tipo OpenCode para corregir tests fallidos en repositorios Python, con 24/40 tareas resueltas en el benchmark retenido y contexto de hasta 131K tokens por slot.
- Asistente de depuracion multifile: la mezcla de checkpoints mejora especificamente la categoria `multi` (6/11 frente a 1/11 de los checkpoints padre), adecuada para bugs que cruzan varios ficheros de un repositorio.
- Automatizacion de tareas de mantenimiento de codigo: lectura de ficheros, busqueda con grep y edicion acotada encajan en pipelines que necesitan un modelo pequeno ejecutable en edge o en una sola GPU de consumo.
- Evaluacion y experimentacion en investigacion sobre ablacion de pesos: el modelo sirve como caso de estudio reproducible de la herramienta Tema_Q-Abliterated (parametros de ablacion documentados y metrica de KL frente al base).
- Despliegue en entornos con recursos limitados: con 1,73B parametros y cuantizacion Q8_0 verificada en `llama.cpp`, cabe en GPU de consumo y permite inferencia en CPU para prototipos.
- Generacion de parches acotados (`single` y `test_only`): el checkpoint `run4` integrado en la mezcla destaca en correccion de bugs individuales (10/15 en `single`), util para tareas de arreglo puntual con validacion por test.
- Base para nuevos ajustes finos: al estar bajo licencia lfm1.0 y publicarse en safetensors con `custom_code`, puede servir de punto de partida para SFT adicional en dominios de codigo concretos.

## Benchmarks y rendimiento

Benchmark retenido de 40 tareas OpenCode sobre 5 repositorios Python no vistos (`configobj`, `croniter`, `glom`, `hyperlink`, `inflect`), con arnes identico, Q8_0 en `llama.cpp`, 131K de contexto por slot y evaluacion con `pytest` (aprobado = todos los tests fail-to-pass corregidos sin regresiones):

| Modelo | Pass | single | test_only | implement | multi | Notas |
|---|---:|---:|---:|---:|---:|---|
| `LiquidAI/LFM3-1.7B` (stock) | 6/40 | 4/15 | 2/10 | 0/4 | 0/11 | Checkpoint base |
| `run1` | 16/40 | 8/15 | 5/10 | 2/4 | 1/11 | 297 ejemplos (2 ep) |
| `run2` | 19/40 | 10/15 | 7/10 | 1/4 | 1/11 | +837 ejemplos (1 ep) |
| `run3` | 23/40 | 7/15 | 8/10 | 3/4 | 5/11 | +2.313 ejemplos (1 ep, `max_len` 40.960) |
| `run4-final` | 21/40 | 10/15 | 6/10 | 2/4 | 3/11 | SFT fresco con 8.433 ejemplos, `max_len` 81.920 |
| `LFM3-1.7B-Agentic-Coding` (`run34-merge`) | 24/40 | 9/15 | 7/10 | 2/4 | 6/11 | Mezcla lineal 50/50 de `run3` y `run4-final` |
| Profesor de referencia (`Hy4 Flash`) | 39/40 | 14/15 | 10/10 | 4/4 | 11/11 | Cota superior del profesor |

Metricas de la ablacion (variante Tema_Q-Abliterated):

| Metrica | Valor |
|---|---:|
| Rechazos (generacion completa) | 0/100 |
| Divergencia KL | 0,0342 |
| Comprobacion de colapso | OK |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,99B parametros en BF16 el peso ronda los 4 GB (tamano de repo 4,0 GB) y en Q8_0 aproximadamente 2 GB, mas overhead de contexto KV para hasta 131K tokens.
- GPU recomendadas: no se listan GPU concretas en la informacion disponible; por tamano, encaja en GPU de consumo con al menos 6-8 GB de VRAM en cuantizacion Q8_0, y en A100/H100 para lotes grandes o contexto muy largo.
- Cabe en GPU de consumo: si, en cuantizaciones de 8 bits o menores; el benchmark se ejecuto con Q8_0 en `llama.cpp`.
- Opciones de despliegue: `transformers`, `vLLM`, conversion a `llama.cpp`/GGUF (verificado con Q8_0), y la model card indica compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmark retenido | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `LiquidAI/LFM3-1.7B` (stock) | 1,73B | no disponible en la informacion | 6/40 (15%) | lfm1.0 | Hugging Face |
| `ortexvortex/LFM3-1.7B-Agentic-Coding` (base de esta variante) | 1,73B | entrenado hasta 81.920; evaluado a 131K | 24/40 (60%) | lfm1.0 | Hugging Face |
| `yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated` (esta ficha) | 1,99B segun metadatos del Hub | 131K en evaluacion | Sin benchmark propio; KL 0,0342 y 0/100 rechazos frente al base | lfm1.0 | Hugging Face |
| Profesor `Hy4 Flash` (referencia) | no disponible | no disponible | 39/40 (97,5%) | no disponible | no disponible |

No se han publicado comparativas con modelos de otras familias (Qwen, Llama, DeepSeek) en la informacion disponible.

## Limitaciones y advertencias

- La ablacion elimina el comportamiento de rechazo (0/100), lo que implica que el modelo puede generar contenido que el modelo base rechazaria; debe evaluarse el riesgo antes de usarlo en produccion.
- La divergencia KL de 0,0342 frente al base indica deriva de distribucion no nula; no hay benchmark de calidad independiente para la variante ablacionada.
- El modelo solo esta documentado en ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el dominio de codigo agentico exige validacion con tests.
- La licencia lfm1.0 (`other` en el Hub) puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE antes de desplegar.
- El benchmark retenido es pequeno (40 tareas, 5 repositorios) y esta generado por el propio autor; la generalizacion a otros lenguajes o repositorios no esta demostrada.
- El modelo base se entreno con trayectorias generadas por profesores de razonamiento (Hy4 Flash, Qwen4 Max); el rendimiento en tareas fuera de la distribucion de esos profesores no esta medido.
- El checkpoint es una mezcla de pesos (Model Soup); no se documentan evaluaciones de calibracion ni de robustez frente a entradas adversariales.
- El repo ocupa 4,0 GB y el modelo tiene 1.990.945.536 parametros segun metadatos del Hub, frente a los 1,73B declarados en la model card del base; la discrepancia no esta explicada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated
- Modelo base agentico: https://huggingface.co/ortexvortex/LFM3-1.7B-Agentic-Coding
- Modelo original LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de destilacion: https://huggingface.co/datasets/ortexvortex/Qwen4Max-Hy4Flash-Distill
- Herramienta Tema_Q-Abliterated: https://github.com/ek15072809/Tema_Q-Abliterated
- Arnes OpenCode: https://opencode.ai
