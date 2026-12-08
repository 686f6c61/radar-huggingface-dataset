# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd6160-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd6160-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador especializa un modelo de lenguaje de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El entrenamiento combina dos fases: un ajuste supervisado (SFT) de 2.800 actualizaciones y una destilacion en politica (on-policy distillation, OPD) de 6.160 actualizaciones adicionales, usando como profesor congelado Qwen/Qwen2.5-3B-Instruct.

La relevancia de esta ficha reside en su enfoque metodologico: demuestra que es posible especializar un modelo pequeno en una tarea concreta (function calling) con un coste computacional muy bajo (2,7 horas de entrenamiento en una GPU de consumo, segun el autor) y obtener mejoras notables en la metrica de abstencion ante herramientas irrelevantes (del 58,83% al 100% en el subset de relevancia seleccionado). El adaptador se distribuye como pesos PEFT en formato safetensors y requiere cargarse sobre el modelo base original.

El modelo esta pensado para experimentacion e investigacion en pipelines de tool calling, no como sustituto de modelos mayores en produccion. Su tamano reducido (0,5B) y su contexto de 32.768 tokens (heredado de Qwen2.5) lo hacen atractivo para entornos con recursos limitados, aunque sus puntuaciones en benchmarks generales (MMLU 39,93%, MATH-500 18,00%) reflejan las limitaciones inherentes a su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-0.5B-Instruct; la evaluacion xLAM trunco prompts a 640 tokens) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base soporta cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Profesor (OPD) | Qwen/Qwen2.5-3B-Instruct (congelado) |
| Dataset de entrenamiento | uygarkurt/xlam-tool-calling-mixed |
| Actualizaciones SFT | 2.800 |
| Actualizaciones OPD | 6.160 |
| Tiempo de entrenamiento | 2,7 horas en total (0,4 h SFT + 2,3 h OPD), segun el autor |
| Libreria | peft, transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros con atencion causal estandar y RoPE. El adaptador LoRA introduce matrices de bajo rango en las capas del modelo base; la model card no especifica el rango, el alpha ni las capas objetivo. El entrenamiento se realizo con la herramienta Post-Training Lab del autor y consta de dos etapas sobre el dataset uygarkurt/xlam-tool-calling-mixed, un conjunto mixto de ejemplos de tool calling derivado de xLAM.

La primera etapa es un SFT de 2.800 actualizaciones que ensena al modelo a emitir llamadas a herramientas en formato estructurado y a abstenerse cuando las herramientas no son pertinentes. La segunda etapa es una destilacion en politica (OPD) de 6.160 actualizaciones: el estudiante genera sus propias respuestas y aprende de las probabilidades por token del profesor Qwen2.5-3B-Instruct sobre esas respuestas. Esta tecnica busca corregir la distribucion del estudiante hacia la del profesor en el espacio de salidas que el propio estudiante visita, en lugar de solo imitar datos fijos. El adaptador final integra ambas fases y no requiere cargar por separado el adaptador SFT intermedio.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones en formato JSON con nombre de funcion y argumentos, entrenado sobre el dataset xLAM mixto.
- Abstimacion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando ninguna de las ofrecidas es pertinente para la consulta.
- Razonamiento basico y matematicas elementales, limitado por el tamano del modelo base (MATH-500 18,00%).
- Seguimiento de instrucciones a nivel basico (IFEval prompt-level strict accuracy 29,76%).
- Soporte multilingue limitado al ingles segun la model card (el modelo base Qwen2.5 soporta mas idiomas, pero el adaptador se entreno solo con datos en ingles).
- No se documentan capacidades de vision, audio, modo thinking explicito ni agentes multi-paso mas alla del tool calling de un solo turno evaluado.

## Casos de uso

- Experimentacion academica en destilacion en politica: el adaptador sirve como caso reproducible para estudiar como la OPD afecta a la calibracion de la abstencion en modelos pequenos, con curvas de entrenamiento y evaluacion publicadas.
- Prototipado de asistentes con function calling en entornos con GPU de consumo: al ser un adaptador de 0,5B, se puede cargar en una RTX 3060 o superior y probar flujos de llamada a herramientas sin infraestructura dedicada.
- Filtrado de consultas en pipelines de agentes: la mejora en la metrica de irrelevancia (100% en el subset seleccionado) permite usarlo como primera capa que decide si una consulta debe enrutarse a una herramienta o responderse directamente.
- Investigacion sobre abstenccion y alucinacion de herramientas: util para comparar estrategias de entrenamiento (SFT vs SFT+OPD) en la tarea de no invocar funciones innecesarias.
- Generacion de datos sinteticos de tool calling: el modelo puede producir ejemplos etiquetados de llamadas a funciones para aumentar datasets de entrenamiento de modelos mayores.
- Educacion y demos de bajo coste: sirve para ensenar conceptos de LoRA, PEFT y destilacion en cursos o talleres, ya que el entrenamiento completo cabe en 2,7 horas segun el autor.
- Evaluacion comparativa de adaptadores: util como baseline pequeno en estudios que midan el coste/beneficio de especializar modelos de 0,5B frente a usar modelos mayores sin ajuste.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (porcentajes; la primera fila es el adaptador SFT inicial, la segunda el adaptador SFT+OPD final):

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT inicial | SFT 2.800 | 39,80% | 18,40% | 29,57% | 75,88% | 95,76% | 51,76% | 83,33% | 58,83% | 0,4 |
| SFT + OPD (este adaptador) | OPD 6.160 | 39,93% | 18,00% | 29,76% | 66,81% | 86,84% | 57,72% | 100,00% | 10,34% | 2,7 |

Notas del autor: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud de nombre de funcion. La evaluacion xLAM usa el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de prompt de 640 tokens. BFCL Single-turn FC agrega subsets seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subsets de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA el incremento es minimo. En cuantizacion de 4 bits cabe en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (GTX 1650 4 GB en adelante con cuantizacion).
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el modelo base), vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador y convertir a GGUF), TGI (con soporte de adaptadores).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor solo reporta tiempos de entrenamiento (2,7 horas totales), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA SFT+OPD) | 0,5B | 32.768 | Especializado (xLAM ETC 66,81%, BFCL 57,72%) | no disponible | Hugging Face (PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Generico, sin especializacion | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 | Generico | Apache 2.0 (segun Qwen) | Hugging Face |
| Adaptador SFT inicial del mismo autor | 0,5B | 32.768 | Especializado (xLAM ETC 75,88%, BFCL 51,76%) | no disponible | Hugging Face (PEFT) |

La comparativa directa con el modelo base no esta publicada en la model card; el autor solo compara contra su propio adaptador SFT inicial. No se dispone de resultados de benchmarks de tool calling del modelo base sin ajuste en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: la model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo legal para produccion.
- Modelo de 0,5B: sus puntuaciones en MMLU (39,93%), MATH-500 (18,00%) e IFEval (29,76%) son bajas en terminos absolutos; no es adecuado para tareas de razonamiento complejo o generacion de codigo exigente.
- Regresion en algunas metricas tras OPD: el adaptador final empeora frente al SFT inicial en xLAM ETC (66,81% vs 75,88%), xLAM FNA (86,84% vs 95,76%) e Irrelevance (10,34% vs 58,83%). El autor lo presenta como un intercambio por mejor BFCL y Relevance, pero implica que la OPD no mejora todas las dimensiones de tool calling.
- Riesgo de alucinacion: inherente a modelos de 0,5B; la metrica de irrelevancia del 10,34% indica que en el subset evaluado tiende a invocar herramientas cuando no deberia en la mayoria de los casos.
- Limitacion idiomatica: entrenado solo con datos en ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Evaluacion limitada: los benchmarks xLAM usan scripts propios del autor y subsets seleccionados, no los conjuntos completos; la comparabilidad con otros modelos es limitada.
- Contexto de evaluacion truncado: 743 ejemplos del test xLAM fueron omitidos por el limite de 640 tokens del prompt, lo que puede sesgar los resultados hacia consultas cortas.
- Adaptador, no modelo completo: requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar el adaptador con PEFT; no es un checkpoint autonomo.
- Sin datos de latencia ni throughput: no se puede estimar el rendimiento en produccion a partir de la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd6160-lora
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
