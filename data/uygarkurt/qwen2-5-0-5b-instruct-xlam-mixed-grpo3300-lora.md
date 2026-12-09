# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo3300-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-grpo3300-lora es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El objetivo concreto del entrenamiento es especializar al modelo en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. Se trata, por tanto, de un fine-tuning de post-entrenamiento orientado a una tarea acotada, no de un modelo generalista nuevo.

El adaptador se ha entrenado con Group Relative Policy Optimization (GRPO) partiendo directamente del modelo instructivo base, con 3.300 actualizaciones sobre el dataset uygarkurt/xlam-tool-calling-mixed. El resultado es un adaptador de bajo coste computacional (2,4 horas de entrenamiento en el bucle de entrenamiento) que mejora la precisión de llamadas a herramientas respecto al base, manteniendo un tamaño reducido de 0,5 mil millones de parámetros.

Su relevancia reside en demostrar que es posible especializar un modelo pequeño en una habilidad concreta (function calling con abstención) con recursos limitados, un caso de uso habitual en entornos de agentes y automatización donde el coste de inferencia y el despliegue en hardware modesto son críticos. No obstante, el alcance del adaptador es estrecho y su rendimiento en tareas generales se mantiene prácticamente igual al del base, con ligeras variaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. Sobre él se aplica un adaptador LoRA entrenado con PEFT, de modo que los pesos originales permanecen congelados y solo se actualizan las matrices de bajo rango del adaptador. El entrenamiento utiliza GRPO (Group Relative Policy Optimization), un algoritmo de optimización por refuerzo que parte directamente del modelo instructivo base y optimiza recompensas relativas dentro de grupos de muestras.

El entrenamiento se realizó sobre el dataset uygarkurt/xlam-tool-calling-mixed, con 3.300 actualizaciones GRPO y un tiempo de bucle de entrenamiento de 2,4 horas, excluyendo carga de modelo, preparación de datos y evaluación externa. La innovación principal no está en la arquitectura, sino en el procedimiento: especializar un modelo de 0,5B en tool calling estructurado y en abstención ante herramientas irrelevantes mediante RL, partiendo del modelo instructivo sin una fase previa de SFT supervisado. La evaluación se realizó con scripts propios del proyecto Post-Training Lab.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, con mejora respecto al base en exactitud de llamada (xLAM ETC del 63,84% al 69,70%).
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no invocar funciones cuando las herramientas ofrecidas no son pertinentes (xLAM irrelevance del 66,93% al 69,25%).
- Precisión en nombres de función: xLAM FNA del 90,03% al 93,83%.
- Razonamiento y matemáticas básicas: mantiene capacidades del base en MMLU y MATH-500, con ligeras variaciones.
- Seguimiento de instrucciones: capacidad de IFEval prácticamente idéntica al base (26,80% a 26,25%).
- No se ha entrenado ni documentado soporte multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de consultas a APIs: el modelo puede decidir qué función invocar entre un conjunto ofrecido y abstenerse cuando ninguna aplica, lo que lo hace adecuado para capas de enrutamiento en pipelines de agentes con herramientas heterogéneas.
- Asistentes conversacionales con herramientas: integrado en un chatbot que debe llamar a funciones (consultas de estado, búsquedas, cálculos) manteniendo diálogo multi-turno en inglés, con bajo coste de inferencia por su tamaño reducido.
- Despliegue en dispositivos de borde o hardware modesto: al ser un adaptador sobre un modelo de 0,5B, puede ejecutarse en CPU o GPU de consumo, útil para prototipos y entornos con restricciones de VRAM.
- Filtrado de llamadas irrelevantes: la capacidad de abstención entrenada permite usarlo como guardián que evita invocaciones erróneas de herramientas en sistemas de automatización.
- Evaluación y experimentación en post-entrenamiento: sirve como referencia reproducible para estudiar GRPO aplicado a tool calling en modelos pequeños, con métricas publicadas y scripts disponibles.
- Generación de borradores de llamadas a funciones para validación posterior: en pipelines donde un sistema mayor valida la llamada, este modelo puede proponer la estructura de la invocación a bajo coste.
- Prototipado rápido de agentes en inglés: para pruebas de concepto donde el coste de un modelo grande no está justificado y la tarea se limita a function calling.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base) | — | 42,04% | 15,80% | 26,80% | 63,84% | 90,03% | 50,28% | 77,78% | 66,93% | — |
| GRPO (este adaptador) | GRPO 3.300 | 41,94% | 15,00% | 26,25% | 69,70% | 93,83% | 51,81% | 72,22% | 69,25% | 2,4 |

Notas de la evaluación según la model card: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud de nombre de función; estas puntuaciones xLAM usan el holdout de solo llamadas, con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC resume subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance reportan subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 requiere aproximadamente 1 GB de VRAM; en cuantizaciones de 8 bits o 4 bits, menos de 1 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia en lote o prototipado.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales con al menos 2 GB de VRAM; incluso en iGPU y CPU.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador sobre el base; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM y TGI para servir el modelo fusionado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-xlam-mixed-grpo3300-lora | 0,5B + LoRA | no disponible | Especializado (xLAM ETC 69,70%) | no disponible | Hugging Face (adaptador) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | General (xLAM ETC 63,84%) | Apache 2.0 (según el modelo base, no confirmado en esta ficha) | Hugging Face |
| Otros adaptadores de tool calling sobre modelos pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks de alternativas equivalentes en la información proporcionada. El adaptador mejora al base en exactitud de llamada y nombre de función, pero empeora ligeramente en relevancia (77,78% a 72,22%) y en MMLU, MATH-500 e IFEval.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; no se documenta soporte para otros idiomas.
- El alcance es estrecho: especializado en tool calling y abstención; no mejora capacidades generales y puede degradarlas ligeramente (MMLU, MATH-500, IFEval bajan respecto al base).
- La relevancia de herramientas empeora respecto al base (77,78% a 72,22%), lo que puede provocar llamadas a funciones pertinentes en menor medida que el modelo original.
- Riesgo de alucinación inherente a un modelo de 0,5B: la precisión en tareas generales es baja (MMLU 41,94%, MATH-500 15,00%), por lo que no es adecuado para razonamiento complejo ni conocimiento factual.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de producción.
- Requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct junto con el adaptador; no es un modelo autónomo.
- Las métricas son agregados específicos del estudio, no comparables directamente con leaderboards estándar.
- No hay información sobre sesgos, robustez ante entradas adversarias ni comportamiento fuera del dominio de tool calling.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos del adaptador pueden ser muy pequeños o no estar completamente disponibles; verificar antes de usar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo3300-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
