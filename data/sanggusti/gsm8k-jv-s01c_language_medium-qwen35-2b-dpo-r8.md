# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8` es un ajuste fino por DPO (Direct Preference Optimization) publicado por el usuario sanggusti sobre una base Qwen 3.5 de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors). El identificador del repositorio sugiere que el entrenamiento se ha orientado a tareas de razonamiento matematico en javanes, partiendo del conjunto GSM8K y de una variante etiquetada como "language_medium", aunque la model card no confirma ninguno de estos extremos.

La relevancia del modelo es limitada y muy circunscrita: se trata de un experimento de ajuste con DPO sobre una base pequena, con cero descargas y cero likes en el momento de la consulta, y con una model card generada automaticamente que no aporta informacion sobre datos, hiperparametros ni evaluacion. No obstante, resulta interesante como ejemplo de adaptacion de un modelo Qwen 3.5 de 2B a un dominio linguistico de bajos recursos mediante preferencias, y como caso de estudio de las limitaciones de documentacion en publicaciones del Hub.

Al estar construido sobre `qwen3_5_text`, hereda la familia arquitectonica de Qwen 3.5 en su variante de texto, aunque el autor no detalla ni la longitud de contexto efectiva tras el ajuste ni los idiomas soportados. Cualquier uso en produccion requeriria una evaluacion propia, dado que no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text`, segun el tag del Hub) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el identificador sugiere javanes, sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura `qwen3_5_text`, es decir, un transformer decoder-only de la familia Qwen 3.5 en su variante exclusivamente de texto. Con 1,88 mil millones de parametros, se situa en el rango de modelos pequenos orientados a despliegue en una sola GPU consumer. El tag `qwen3_5_text` en el Hub confirma la base, pero no se especifica si se ha aplicado alguna modificacion estructural, destilacion o cambio en la cabeza de salida.

El entrenamiento reportado es un ajuste por DPO (Direct Preference Optimization) usando la libreria TRL, segun los tags `trl` y `dpo`. No se documentan ni el numero de pasos, ni el dataset de preferencias, ni la composicion del corpus, ni si hubo una fase previa de SFT. El nombre del repositorio menciona GSM8K y "language_medium", lo que sugiere un entrenamiento sobre pares de preferencias derivados de problemas matematicos en un idioma de recursos medios (probablemente javanes), pero esta interpretacion no esta respaldada por la model card. No se han publicado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento) mas alla de las que herede de la base Qwen 3.5.

## Capacidades

- Generacion de texto conversacional en formato chat (`conversational` en los tags).
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, presumiblemente reforzado por el ajuste DPO, aunque sin evaluacion publicada.
- Ajuste por preferencias: el modelo ha sido optimizado para alinear respuestas con pares elegidos/rechazados, lo que en teoria mejora la calidad percibida de las respuestas.
- Compatibilidad con `transformers` y con endpoints compatibles (`endpoints_compatible` en los tags), lo que facilita su despliegue en infraestructuras tipo TGI o vLLM.
- Capacidades multilingues: no confirmadas; el identificador apunta a javanes, pero no hay documentacion.
- Tool calling / function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision o audio: no soportado (variante `_text`).

## Casos de uso

- Investigacion sobre DPO en modelos pequenos: util como punto de partida reproducible para estudiar como afecta el ajuste por preferencias a un modelo de 2B en tareas de matematicas, comparando con la base Qwen 3.5 sin ajustar.
- Experimentos de adaptacion linguistica: si se confirma la orientacion a javanes, sirve para probar tecnicas de alineacion en idiomas de recursos medios con presupuesto computacional reducido.
- Prototipado de tutores de matematicas: el modelo puede integrarse en un cuaderno o chatbot educativo para resolver problemas aritmeticos paso a paso, siempre con validacion humana dada la ausencia de benchmarks.
- Evaluacion de robustez de DPO: util para medir regresiones en capacidad general (perplejidad, coherencia) tras el ajuste por preferencias en un modelo pequeno.
- Despliegue en entornos con GPU consumer: con 1,88B de parametros, cabe en tarjetas de 8-12 GB en cuantizacion de 8 o 4 bits, lo que permite probarlo en estaciones de trabajo sin cluster.
- Generacion de datos sinteticos de preferencias: el modelo puede emplearse como generador de respuestas candidatas en pipelines de DPO para otros modelos, filtrando posteriormente con un juez mas grande.
- Baseline en competiciones o benchmarks internos de razonamiento matematico en idiomas no ingleses, sirviendo como referencia frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos, 3-4 GB con overhead.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1 GB para pesos, 2-3 GB con overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4, A10); para cuantizacion 4 bits basta con 4-6 GB (GTX 1660 Super, RTX 3050).
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 8 GB o mas en FP16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: `transformers` (nativo), vLLM, TGI, llama.cpp (previa conversion a GGUF, no publicada), Ollama (previa conversion), SGLang.
- Latencia y throughput: no disponibles; al ser un modelo de 2B, en una RTX 4090 se puede esperar un throughput del orden de cientos a miles de tokens por segundo en batch, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8 | 1,88B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste DPO sobre Qwen 3.5 2B, sin benchmarks |
| Qwen 3.5 2B (base) | ~2B | no disponible en esta ficha | depende de la version de Qwen | Hugging Face | Base del modelo; capacidades documentadas por el autor original |
| Qwen 2.5 1.5B Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama, vLLM | Alternativa pequena con contexto largo y licencia permisiva |
| SmolLM2 1.7B Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa de Hugging Face con documentacion completa |

La comparativa es orientativa: no hay datos de rendimiento del modelo evaluado, y las cifras de los competidores corresponden a sus model cards publicas. La principal diferencia practica es la ausencia de licencia y de evaluacion en el modelo de sanggusti, frente a la documentacion exhaustiva de las alternativas.

## Limitaciones y advertencias

- Model card generada automaticamente: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto.
- Licencia no especificada: no se puede garantizar el uso comercial; hay que contactar con el autor o asumir que no esta permitido.
- Riesgo elevado de alucinacion y de regresion en capacidades generales tras el DPO, especialmente en un modelo de 2B sin evaluacion.
- Idiomas soportados no confirmados: el identificador sugiere javanes, pero el modelo podria degradarse en castellano u otros idiomas respecto a la base.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue eficiente requiere conversion manual.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Posible sobreajuste al conjunto GSM8K en javanes: el modelo podria resolver problemas aritmeticos de ese estilo pero fallar en dominios generales.
- Fecha de creacion futura (2026-12-10) en los metadatos del Hub: conviene verificar la integridad del repositorio antes de confiar en el.
- No se debe usar en produccion sin una evaluacion propia en el dominio objetivo y sin claridad sobre la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8
- Paper de DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- Paper de TRL: https://arxiv.org/abs/2404.00250
- Paper de Qwen 2.5 (referencia de la familia): https://arxiv.org/abs/2412.15115
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
