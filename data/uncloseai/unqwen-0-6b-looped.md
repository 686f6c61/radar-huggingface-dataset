# uncloseai/unQwen-0.6B-Looped

## Resumen

unQwen-0.6B-Looped es una adaptacion de profundidad recurrente de Qwen/Qwen3-0.6B-Base, publicada por uncloseai bajo licencia Apache 2.0. Se trata de un transformer denso de 596 millones de parametros totales (440,5 millones sin embeddings, 28 capas fisicas, dimension oculta d=1024 y embeddings atados) adaptado para reutilizar sus cuatro capas centrales (L12-L15) en una segunda pasada de refinamiento amortiguado, sin anadir un solo parametro nuevo al modelo base.

La propuesta tecnica es interesante porque separa dos modos de ejecucion: un modo nativo K=1 de 28 capas, totalmente compatible con cualquier cargador estandar de Qwen3 (transformers, vLLM, llama.cpp), y un modo recurrente K=2 de 32 capas efectivas que repeti las capas L12-L15 con actualizaciones residuales amortiguadas (alfa=0,5) y reentrada de ancla (beta=0,25), con un incremento del 14% en visitas de capa.

El modelo esta orientado a investigacion sobre test-time compute y profundidad recurrente en modelos pequenos. El autor reporta una mejora de 4,69 puntos porcentuales en cuatro tareas (ARC-Easy, ARC-Challenge, PIQA, HellaSwag) frente al base, con una retencion del 95,6% de los aciertos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 con adaptacion de profundidad recurrente (looped transformer / depth-recurrent) en capas L12-L15 |
| Parametros totales | 596.049.920 (596M), de los cuales 440,5M sin embeddings |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo distribuye safetensors; el modo K=1 es compatible con cuantizacion estandar de Qwen3 via llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,2 GB de tamano de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base con 28 capas fisicas. Sin modificar el numero de parametros, el autor adapta las capas centrales L12-L15 para operar en un regimen recurrente: en la pasada K=2 estas cuatro capas se recorren dos veces, aplicando una actualizacion residual amortiguada con alfa=0,5 y una reentrada de ancla con beta=0,25. El resultado son 32 capas efectivas (14% mas de visitas de capa) con el mismo estado de pesos.

El proceso de entrenamiento combina adaptacion de las capas recurrentes y post-entrenamiento (SFT mas ajuste de preferencias). El autor compara contra un control nativo entrenado con un 25% mas de tokens y SFT, lo que sugiere que parte del efecto proviene de datos adicionales y no solo de la recurrencia. La evaluacion se hizo sobre 1.600 preguntas retenidas (400 por tarea de ARC-Easy, ARC-Challenge, PIQA y HellaSwag, con offset 200..600) y con una metrica de bits-per-byte sobre prosa limpia como control de degradacion. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto en ingles con contrato de tokenizer nativo de Qwen3 (add_bos_token=false, bos_token=null).
- Razonamiento y respuesta a preguntas de conocimiento comun y sentido comun (evaluado en ARC-Easy, ARC-Challenge, HellaSwag).
- Inferencia con presupuesto variable de computo: K=1 para uso estandar y K=2 para mayor profundidad efectiva.
- Compatibilidad drop-in con el ecosistema Qwen3 en modo K=1 (transformers, vLLM, llama.cpp).
- Modo recurrente K=2 mediante el script incluido unqwen_looped.py.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre profundidad recurrente y test-time compute: el modelo permite comparar en igualdad de parametros una pasada nativa de 28 capas frente a una de 32 capas efectivas, util como banco de pruebas academico para tecnicas de looped transformers.
- Evaluacion de tecnicas de inferencia sin reentrenamiento: permite medir cuanto rendimiento se obtiene aplicando la pasada amortiguada K=2 directamente sobre un Qwen3-0.6B sin adaptar (el autor reporta +27 respuestas crudas frente al base).
- Generacion de texto ligera en entornos con recursos muy limitados: con 596M de parametros y safetensors de 1,2 GB, puede ejecutarse en GPU de consumo o CPU para tareas de respuesta a preguntas en ingles.
- Experimentos de destilacion o punto de partida para fine-tuning: ser un modelo base adaptado (no instruct) lo hace adecuado como checkpoint de partida en pipelines de investigacion sobre modelos pequenos.
- Comparativas de eficiencia energy/computo en despliegue: al ofrecer dos regimenes de inferencia con el mismo modelo, sirve para cuantificar el coste marginal de una capa adicional efectiva en latencia y throughput.
- Evaluacion de robustez ante cambio de regimen de inferencia: el autor documenta una retencion del 95,6% de aciertos con 112 aciertos nuevos al pasar de K=1 a K=2, lo que permite estudiar degradacion y ganancia por profundidad en modelos pequenos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1.600 preguntas retenidas (4 tareas, 400 items cada una), con BPB de prosa limpia como control:

| Modelo | Politica | Profundidad efectiva | 4 tareas crudo (n=1.600) | 4 tareas normalizado | Delta BPB | Retencion vs base |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3-0.6B-Base | K=1 | 28L | 53,06% (849) | 53,75% (860) | +0,00% | baseline |
| Qwen/Qwen3-0.6B-Base (solo inferencia amortiguada) | K=2 | 32L | 54,75% (876) | 55,69% (891) | +0,66% | 96,5% |
| Control nativo emparejado (+25% tokens + SFT) | K=1 | 28L | 56,69% (907) | 57,81% (925) | +0,04% | 96,0% |
| unQwen-0.6B-Looped | K=1 (nativo) | 28L | 56,94% (911) | 58,56% (937) | +0,69% | 95,5% |
| unQwen-0.6B-Looped | K=2 (por defecto) | 32L | 57,75% (924, +4,69%) | 59,12% (946, +5,37%) | +0,61% | 95,6% |

Descomposicion del autor: frente al base, K=2 obtiene +75 respuestas netas (+4,69% crudo, p=5,79e-10). De esas, +62 ya aparecen en K=1 por adaptacion y post-entrenamiento, y la pasada K=2 anade +13 respuestas crudas (+0,81%). Frente al control nativo con +25% de tokens y SFT, la ganancia es de +4 respuestas en K=1 y +17 en K=2 (41W/24L, p=0,046), con la salvedad de que unQwen-0.6B-Looped recibio ajuste de preferencias adicional tras el SFT y el control no.

## Requisitos de hardware

- VRAM estimada: en bfloat16, entorno a 1,2-1,5 GB de pesos mas cache KV; en cuantizacion 8 bits aproximadamente 0,6-0,8 GB. Para el modo K=2 la memoria de activaciones aumenta ligeramente al recorrer L12-L15 dos veces.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, con holgura en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4080 o RTX 4090; tambien en GPU integradas con 8 GB compartidos.
- Opciones de despliegue: transformers (soporte nativo para K=1 y el script unqwen_looped.py para K=2), vLLM y llama.cpp en modo K=1 (compatibilidad Qwen3). Para K=2 se requiere el wrapper unqwen_looped.py, no disponible en vLLM ni llama.cpp segun la informacion proporcionada.
- Latencia y throughput: no disponibles de forma explicita; el autor indica un +14% de visitas de capa en K=2, lo que se traduce en un coste de inferencia mayor proporcional a esa profundidad adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Comentario |
|---|---|---|---|---|---|
| unQwen-0.6B-Looped | 596M | No disponible | Apache 2.0 | en | Adaptacion recurrente de Qwen3-0.6B; dos regimenes de profundidad |
| Qwen/Qwen3-0.6B-Base | 596M | No disponible en la informacion proporcionada | Apache 2.0 | en (y otros, segun Qwen3) | Modelo base; referencia directa, 53,06% crudo en las 4 tareas |
| Qwen/Qwen3-0.6B | 596M | No disponible en la informacion proporcionada | Apache 2.0 | en (y otros) | Version instruct de la misma familia, no evaluada en esta ficha |
| Matched native SFT control | 596M | No disponible | No disponible | en | Control del autor con +25% de tokens y SFT; 56,69% crudo |

No se dispone de otros modelos comparables de profundidad recurrente en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base adaptado, no instruct: no dispone de plantilla de chat ni de alineacion conversacional; su uso en produccion requeriria fine-tuning adicional.
- Entrenado y evaluado exclusivamente en ingles; no hay datos sobre soporte multilingue.
- El modo K=2 no es compatible con cargadores estandar: requiere el script unqwen_looped.py, lo que limita su integracion en infraestructura de produccion basada en vLLM, llama.cpp o TGI.
- Riesgo de alucinacion: al ser un modelo pequeno de 0,6B sin RLHF completo documentado, la fiabilidad factual en conocimiento abierto es limitada.
- La ganancia reportada frente al control nativo (+17 respuestas crudas, p=0,046) no es concluyente y esta sesgada por la diferencia de procedimiento (ajuste de preferencias adicional en unQwen).
- Ligero aumento de BPB en prosa limpia (+0,61% en K=2) indica una pequena degradacion de probabilidad asignada a texto general, asumida por el autor como compromiso aceptable.
- No se especifica la longitud de contexto soportada en la informacion disponible; no asumir valores por heredar de Qwen3.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncloseai/unQwen-0.6B-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
