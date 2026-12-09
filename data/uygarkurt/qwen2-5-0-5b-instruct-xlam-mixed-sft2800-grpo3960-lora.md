# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo3960-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo3960-lora` es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El entrenamiento combina una fase de supervised fine-tuning (SFT) de 2.800 actualizaciones con una fase posterior de Group Relative Policy Optimization (GRPO) de 3.960 actualizaciones, ambas sobre el dataset mixto `uygarkurt/xlam-tool-calling-mixed`. El resultado es un adaptador que se carga sobre el modelo base original, sin necesidad de mantener el adaptador SFT intermedio.

La relevancia del modelo reside en su enfoque: demostrar que un modelo de apenas 0,5 mil millones de parámetros puede especializarse en function calling con un coste de entrenamiento muy bajo (2,6 horas en una GPU de consumo, según el paper asociado). El adaptador mejora la precisión de tool-call exacta (xLAM ETC) del 73,72% al 77,35% y la precisión de nombre de función (xLAM FNA) del 95,89% al 96,33%, a costa de una ligera caída en benchmarks de conocimiento general como MMLU o MATH-500.

Es un artefacto de investigación orientado a estudiar el post-entrenamiento eficiente en modelos pequeños, no un modelo de propósito general. Su licencia no está declarada en la información disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA anade un numero reducido de parametros entrenables no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT/transformers) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El entrenamiento se realizo en dos etapas sobre el dataset `uygarkurt/xlam-tool-calling-mixed`: primero 2.800 actualizaciones de SFT (0,4 horas) y despues 3.960 actualizaciones de GRPO (2,2 horas), continuando desde el adaptador SFT. El objetivo declarado es entrenar tool calling estructurado y abstencion ante herramientas irrelevantes. El tiempo total de entrenamiento reportado es de 2,6 horas, sin contar carga de modelo, preparacion de datos ni evaluacion externa. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo otras tecnicas de alineacion adicionales. El pipeline de entrenamiento esta disponible en el repositorio Post-Training Lab del autor.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, con una precision de nombre de funcion del 96,33% en el holdout xLAM.
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando las ofrecidas no encajan con la consulta.
- Razonamiento multi-turno limitado, heredado del modelo base instruct.
- Capacidades basicas de matematicas e instrucciones (MATH-500 16,80%, IFEval 31,79%), inferiores a las del adaptador SFT previo.
- No se documentan capacidades de vision, audio, ni modo thinking explicito.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Clasificacion y enrutado de consultas a funciones: el adaptador puede decidir si una consulta debe invocar una herramienta concreta o abstenerse, util en sistemas de enrutado de bajo coste donde el modelo corre en CPU o GPU modesta.
- Prototipado rapido de agentes con tool calling: sirve como banco de pruebas para validar pipelines de function calling antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.
- Filtrado de falsos positivos en llamadas a API: la capacidad de abstencion reduce invocaciones innecesarias cuando las herramientas disponibles no son relevantes.
- Educacion e investigacion sobre post-entrenamiento: el adaptador y su pipeline permiten reproducir experimentos de SFT + GRPO en una GPU de consumo.
- Asistentes de dominio acotado en ingles: con un conjunto pequeno de funciones bien definidas, puede gestionar interacciones simples de soporte o consulta.
- Evaluacion comparativa de tecnicas de alineacion: util como linea base para medir el efecto de GRPO frente a SFT puro en modelos de 0,5B.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Adaptador SFT inicial | SFT 2.800 | 39,80% | 18,40% | 29,57% | 73,72% | 95,89% | 51,76% | 83,33% | 58,83% | 0,4 |
| SFT + GRPO (este adaptador) | GRPO 3.960 | 39,60% | 16,80% | 31,79% | 77,35% | 96,33% | 56,40% | 83,33% | 55,79% | 2,6 |

Notas de la model card: xLAM ETC es exactitud exacta de tool-call y xLAM FNA es exactitud de nombre de funcion, evaluados sobre el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno. Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo base (0,5B); en fp16 el modelo base ocupa aproximadamente 1 GB, y el adaptador LoRA anade una cantidad marginal. No se dispone de cifras oficiales del autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM en fp16.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el modelo base), llama.cpp/Ollama si se fusiona y convierte el adaptador, vLLM con soporte LoRA. No se documentan configuraciones oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible | Especializado (xLAM ETC 77,35%) | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Generico, no especializado | Apache 2.0 (segun el modelo base, no confirmado en esta ficha) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible | SFT (xLAM ETC 73,72%) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Modelo de 0,5B: rendimiento bajo en conocimiento general (MMLU 39,60%) y matematicas (MATH-500 16,80%), con caida respecto al adaptador SFT en ambas metricas.
- La fase GRPO mejoro tool calling pero redujo la metrica de Irrelevance del 58,83% al 55,79%, lo que sugiere un compromiso en la deteccion de herramientas irrelevantes.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion en tool calls y en texto generado, inherente a modelos de este tamano.
- Las metricas BFCL, Relevance e Irrelevance son agregados propios del estudio, no directamente comparables con resultados publicos estandarizados.
- No se documentan sesgos especificos; al heredar el modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- No apto para produccion sin evaluacion adicional en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo3960-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
