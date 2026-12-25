# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen
Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT, un modelo de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B y entrenado en dos etapas: destilacion desde Qwen3-Coder-30B-A3B-Instruct y ajuste fino supervisado sobre un dataset de inferencia logica. Lo publica el usuario reaperdoesntknow (Reaperdoesntrun, Convergent Intelligence LLC: Research Division) y esta pensado para despliegue local y en dispositivos de borde mediante llama.cpp y runtimes compatibles.

El paquete ofrece cuatro cuantizaciones (F16, Q8_0, Q5_K_M y Q4_K_M) que permiten ejecutar el modelo desde en torno a 1,2 GB de pesos en su version Q4_K_M hasta unos 3,8 GB en F16. Con 2.031.739.904 parametros completos segun los metadatos del Hub, el modelo cubre generacion de texto con razonamiento estructurado en los ambitos de matematicas, fisica, logica y codigo (tipo STEM), aunque la propia model card advierte de que no es un generador de codigo pese al profesor Coder.

Su relevancia actual radica en la combinacion de tres factores: licencia Apache 2.0, formato GGUF listo para llama.cpp/Ollama/LM Studio y un enfoque de entrenamiento orientado a inferencia logica paso a paso, lo que lo situa como una opcion ligera para tareas de razonamiento simbologico en entornos con recursos limitados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3-1.7B; tipo exacto no detallado) |
| Parametros totales | 2.031.739.904 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16 (~3,8 GB), Q8_0 (~2,1 GB), Q5_K_M (~1,4 GB), Q4_K_M (~1,2 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo se construye en dos etapas segun la model card. La primera es una destilacion de profesor Coder: Qwen3-1.7B se destila desde Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM de cadena de pensamiento (CoT), usando entropia cruzada ponderada por token de derivacion (2,5x → 1,5x) junto con divergencia KL a temperatura T=2.0. Segun el autor, el profesor Coder transfiere patrones de descomposicion estructurada (logica secuencial, seguimiento de estado y razonamiento composicional) a traves del paisaje softmax.

La segunda etapa es un ajuste fino supervisado sobre KonstantinDob/logic_inference_dataset, con aproximadamente 54.607 pares de logica proposicional en formato LOGICINFERENCEe, basado en el paper LogicInference de Santiago Ontanon (Google Research). El modelo aprende a realizar la inferencia primero y extraer la conclusion despues. No se menciona en la informacion disponible si hubo RLHF, DPO u otras tecnicas posteriores. La model card hace referencia a fundamentos matematicos (Discrepancy Calculus, Topological Knowledge Distillation) documentados en la ficha del modelo de origen, pero no se aportan detalles tecnicos adicionales.

La cuantizacion GGUF se aplico sobre el modelo fuente reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT; el autor afirma que las fronteras estructurales detectadas durante el entrenamiento quedan codificadas en los pesos y no dependen de la precision numerica, afirmacion no verificable con los datos disponibles.

## Capacidades
- Generacion de texto con razonamiento estructurado tipo cadena de pensamiento (etiquetas think segun la familia Qwen3, aunque la model card no las detalla).
- Razonamiento matematico y fisico mediante derivaciones paso a paso (formato "Proof:").
- Inferencia logica proposicional en formato LOGICINFERENCEe: inferencia primero y conclusion despues.
- Seguimiento de instrucciones simples con formato "### Instruction:" / "### Response:".
- Razonamiento compositional y seguimiento de estado, segun el autor, transferidos desde el profesor Coder.
- Generacion de codigo limitada: la model card advierte explicitamente de que no es un generador de codigo pese al profesor.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingue.
- Idiomas: solo ingles segun la model card y las etiquetas del Hub.

## Casos de uso
- Resolucion de problemas de logica proposicional en local: el modelo esta ajustado sobre ~54.607 pares de inferencia logica, por lo que puede emplearse para validar argumentos o derivar conclusiones a partir de premisas, ejecutandose en CPU o GPU de borde con Q4_K_M.
- Tutoria academica de matematicas y fisica en dispositivos sin GPU: con pesos de ~1,2 GB en Q4_K_M cabe en telefonos, Raspberry Pi y portatiles modestos, permitiendo generar derivaciones paso a paso con el formato "Proof:".
- Motor de razonamiento en asistentes educativos offline: por su licencia Apache 2.0 y tamano reducido, se puede incrustar en aplicaciones de escritorio (LM Studio) o embebidas (llama_cpp Python) para explicar problemas STEM sin conexion.
- Filtro previo de coherencia logica en pipelines de procesamiento: el modelo puede actuar como primer validador que comprueba consistencia de argumentos antes de pasar a un modelo mayor o a un verificador humano, usando temperatura 0.0 para maximizar determinismo.
- Prototipado rapido en entornos de investigacion: al ajustarse a llama.cpp y Ollama, permite crear un Modelfile en pocas lineas (ejemplo "logic-reasoner") y probar hipotesis de razonamiento en local sin depender de APIs externas.
- Demostraciones de razonamiento simbologico en notebooks: la carga en Python via llama_cpp permite integrar el modelo en scripts de experimentacion con prompts "### Instruction:" y evaluar su comportamiento en tareas de inferencia con temperatura 0.
- Despliegue en contenedores o edge computing con recursos de memoria restringidos (por ejemplo, un entorno con 2-4 GB de RAM), usando Q5_K_M (~1,4 GB) como compromiso entre calidad y tamaño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como dato del autor. Por tamaño de archivo, se puede estimar aproximadamente 1,2 GB (Q4_K_M), 1,4 GB (Q5_K_M), 2,1 GB (Q8_0) y 3,8 GB (F16) para los pesos; a eso habria que anadir memoria para el contexto y overhead del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para modelos de ~2B en GGUF, cualquier GPU consumer con al menos ~3-4 GB libres podria ejecutar Q4_K_M o Q5_K_M; no obstante, el autor no indica GPU objetivo especificas.
- Cabe en consumer GPU: si, segun los tamaños de los archivos (la model card orienta Q4_K_M a movil y edge, y Q5_K_M a escritorio), aunque no cita modelos concretos.
- Opciones de despliegue: llama.cpp (CLI y libreria Python llama_cpp), Ollama (mediante Modelfile), LM Studio y runtimes compatibles con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tamano total del repositorio: 9,0 GB (incluye las cuatro cuantizaciones).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF | 2.031.739.904 (pesos completos en metadatos) | no disponible | no publicado | Apache 2.0 | GGUF en HF |
| reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT | no disponible | no disponible | no publicado | no disponible | HF (modelo fuente en precision completa) |
| reaperdoesntknow/Qwen3-1.7B-Coder-Distilled | no disponible | no disponible | no publicado | no disponible | HF (solo etapa 1) |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | no disponible | no disponible | no publicado | no disponible | GGUF en HF (profesor instruct + SFT legal) |

No se dispone de datos de rendimiento ni de otros modelos externos comparables en la informacion proporcionada; en consecuencia, la comparativa se limita a los modelos relacionados listados por el propio autor, sin cifras de benchmarks.

## Limitaciones y advertencias
- Capacidad limitada: el autor avisa de que es un modelo de 1,7B con limites duros de razonamiento; las inferencias complejas con multiples cuantificadores pueden exceder su capacidad.
- No es un generador de codigo: pese a haber sido destilado desde un profesor Coder, la model card indica explicitamente que no debe usarse como tal.
- No es un verificador formal de demostraciones; los resultados criticos deben verificarse manualmente.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados ni evaluacion de factibilidad; la model card recomienda verificar siempre las salidas.
- Sesgos conocidos: no disponibles (no hay evaluacion de sesgos proporcionada). Al entrenarse en ingles, es probable que su rendimiento en otros idiomas sea limitado o nulo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y mantenimiento del aviso de licencia; no se mencionan restricciones adicionales en la model card.
- Contexto: no se especifica la longitud de contexto soportada; los ejemplos usan n_ctx=1024, por lo que no debe asumirse contextos largos sin verificacion.
- Las afirmaciones sobre fundamentos matematicos (Discrepancy Calculus, Topological Knowledge Distillation) y sobre la preservacion de fronteras estructurales tras la cuantizacion proceden solo del autor y no se acompanan de evaluacion reproducible.
- La ficha del modelo fuente en precision completa no incluye datos de licencia ni de benchmarks en la informacion proporcionada, por lo que conviene consultar el repositorio antes de un uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Modelo relacionado: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Coleccion del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor Coder: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
