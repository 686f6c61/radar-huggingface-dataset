# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-opd2640-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador se ha entrenado específicamente para mejorar la capacidad de tool calling estructurado y la abstención cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. El entrenamiento se realizó mediante destilación on-policy (OPD) usando Qwen2.5-3B-Instruct como profesor congelado, lo que permite al estudiante aprender de las distribuciones de probabilidad del profesor sobre sus propias respuestas generadas.

La relevancia de este adaptador radica en su enfoque práctico: demuestra que es posible especializar un modelo de 0,5 mil millones de parámetros en una tarea concreta (function calling) con solo 1,1 horas de entrenamiento en una GPU de consumo, manteniendo un rendimiento razonable en benchmarks generales como MMLU. El adaptador mejora métricas específicas de tool calling como xLAM ETC (de 62,61% a 65,95%), xLAM FNA (de 86,57% a 90,26%) y BFCL Single-turn FC (de 50,28% a 54,23%), aunque con un coste en la métrica de Irrelevance (de 66,93% a 56,69%).

El modelo está pensado para escenarios de investigación y experimentación con modelos pequeños en entornos con recursos limitados. Al ser un adaptador LoRA, requiere cargarse sobre el modelo base Qwen2.5-0.5B-Instruct original, y hereda las limitaciones de tamaño y capacidades de dicho modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-0.5B-Instruct tiene 0,49 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El método de entrenamiento es destilación on-policy (OPD): el estudiante (Qwen2.5-0.5B-Instruct con el adaptador LoRA) genera respuestas y aprende de las probabilidades token a token que el profesor congelado (Qwen2.5-3B-Instruct) asigna a esas mismas secuencias. Esto difiere de la destilación offline clásica, en la que el estudiante imita respuestas fijas generadas previamente por el profesor.

El entrenamiento se realizó sobre el dataset uygarkurt/xlam-tool-calling-mixed, con 2.640 actualizaciones OPD y un tiempo de entrenamiento de 1,1 horas (excluyendo carga de modelos, preparación de datos y evaluación externa). El dataset está orientado a tool calling estructurado e incluye ejemplos de abstención cuando las herramientas ofrecidas no son relevantes. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: el adaptador está específicamente entrenado para emitir llamadas a funciones con formato estructurado.
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no invocar funciones cuando ninguna de las ofrecidas es adecuada.
- Razonamiento básico y matemáticas: el modelo base conserva capacidades limitadas en MMLU (42,16%) y MATH-500 (14,20%), con un ligero descenso en matemáticas respecto al base.
- Seguimiento de instrucciones: IFEval prompt-level strict accuracy del 28,47%, ligeramente superior al base (26,80%).
- Soporte multilingüe: limitado al inglés según la model card.
- No se mencionan capacidades de visión, audio, modo thinking ni agentes multi-paso en la información disponible.

## Casos de uso

- Experimentación académica con destilación on-policy: el adaptador sirve como caso de estudio reproducible para investigar OPD en modelos pequeños con recursos limitados, dado que el entrenamiento completo cabe en 1,1 horas en una GPU de consumo.
- Prototipado de asistentes con function calling: se puede integrar en un pipeline que reciba definiciones de herramientas y genere llamadas estructuradas, aprovechando la mejora en xLAM ETC (65,95%) y BFCL Single-turn FC (54,23%) respecto al base.
- Filtrado de consultas antes de invocar herramientas: la capacidad de abstención entrenada permite usar el modelo como primera capa para decidir si una consulta requiere una herramienta disponible o debe responderse sin llamada a función.
- Enseñanza y demostraciones de PEFT: al ser un adaptador LoRA pequeño y con métricas documentadas, es útil para talleres y tutoriales sobre fine-tuning eficiente con PEFT y transformers.
- Evaluación comparativa de métodos de post-entrenamiento: sirve como línea base para comparar OPD frente a SFT o DPO en tareas de tool calling con modelos de menos de 1B de parámetros.
- Despliegue en entornos con recursos muy limitados: al requerir solo el modelo base de 0,5B más el adaptador, puede ejecutarse en CPU o GPUs de gama baja para tareas de clasificación de intención y generación de llamadas simples.
- Investigación sobre calibración de abstención: la caída en la métrica de Irrelevance (de 66,93% a 56,69%) ofrece un punto de partida para estudiar el equilibrio entre invocar herramientas y abstenerse.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base) | — | 42,04% | 15,80% | 26,80% | 62,61% | 86,57% | 50,28% | 77,78% | 66,93% | — |
| OPD (este adaptador) | OPD 2.640 | 42,16% | 14,20% | 28,47% | 65,95% | 90,26% | 54,23% | 88,89% | 56,69% | 1,1 |

Notas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de función. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el límite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de function calling de un solo turno. IFEval usa prompt-level strict accuracy. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B-Instruct en FP16 requiere aproximadamente 1 GB de VRAM; en cuantización de 4 bits puede caber en menos de 1 GB. El adaptador LoRA añade una sobrecarga mínima (decenas de MB). No se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes. También puede ejecutarse en CPU para inferencia de baja latencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI (con soporte de adaptadores). No se documentan latencias ni throughput en la información disponible.
- Entrenamiento: 1,1 horas de bucle de entrenamiento en una GPU de consumo según el paper citado, aunque no se especifica el modelo exacto de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-xlam-mixed-opd2640-lora (este) | ~0,49B + LoRA | No disponible | Especializado (xLAM ETC 65,95%, BFCL 54,23%) | No disponible | Hugging Face (44 descargas) |
| Qwen2.5-0.5B-Instruct (base) | ~0,49B | Hasta 32.768 tokens (segun documentacion de Qwen, no confirmado en esta ficha) | Generico (xLAM ETC 62,61%, BFCL 50,28%) | Apache 2.0 (segun Qwen, no confirmado en esta ficha) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | ~3B | Hasta 32.768 tokens (segun documentacion de Qwen) | Generico | Apache 2.0 (segun Qwen, no confirmado en esta ficha) | Hugging Face |
| xLAM-1B (Salesforce) | ~1B | No disponible | Especializado en function calling | No disponible en esta ficha | Hugging Face |

La comparativa con xLAM-1B es pertinente por categoría (modelos pequeños especializados en tool calling), pero no se dispone de métricas comparables en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- El adaptador solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El modelo base tiene solo 0,49B de parámetros, lo que limita su capacidad de razonamiento complejo, matemáticas (MATH-500 del 14,20%) y conocimiento general (MMLU del 42,16%).
- La métrica de Irrelevance empeora respecto al base (de 66,93% a 56,69%), lo que indica una mayor tendencia a invocar herramientas cuando no son relevantes; esto es un riesgo en producción si se usa como filtro de abstención.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en tool calling con esquemas complejos o argumentos que requieren conocimiento factual.
- La licencia no está disponible en la información proporcionada; es imprescindible verificar los términos del modelo base Qwen2.5-0.5B-Instruct y del adaptador antes de un uso comercial.
- El límite de 640 tokens de prompt en la evaluación xLAM provocó la omisión de 743 ejemplos, lo que puede sesgar las métricas reportadas.
- Las métricas BFCL y de relevancia son agregados específicos del estudio, no resultados oficiales del benchmark completo, por lo que no son directamente comparables con otras publicaciones.
- El adaptador requiere cargarse sobre el modelo base original; no es un modelo autónomo y no debe usarse sin el base Qwen2.5-0.5B-Instruct.
- No se documentan sesgos específicos, pero al heredar el modelo base, puede reproducir sesgos presentes en los datos de Qwen2.5.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd2640-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
