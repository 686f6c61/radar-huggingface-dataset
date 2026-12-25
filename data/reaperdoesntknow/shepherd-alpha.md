# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un modelo de razonamiento táctico obtenido mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division) y publicado en el Hub por el usuario reaperdoesntknow. Resuelve un problema muy concreto: dada una situación táctica, genera un análisis estructurado en doble perspectiva, con razonamiento de ataque (cómo la explotaría un adversario) y razonamiento de defensa (cómo contrarrestarla y sobrevivir), encadenando ambos mediante razonamiento paso a paso.

Su relevancia radica en dos aspectos. Por un lado, es el primer modelo de "defense AI" publicado en Hugging Face con entrenamiento específico en escenarios militares tácticos, lo que permite evaluar la viabilidad de modelos pequeños (1.720 millones de parámetros) en dominios de alto riesgo. Por otro lado, introduce la metodología BiCell Depth Dispersal, un esquema de congelado asimétrico de capas por zonas de profundidad (capas 0-13 y 14-27) que busca forzar especialización real entre representación y razonamiento.

El modelo tiene 1.720.040.448 parámetros, arquitectura Qwen3 con 28 capas y atención completa, licencia Apache 2.0, soporte únicamente en inglés y 2.966 descargas desde su publicación en abril de 2026. Se trata de un checkpoint de investigación en fase alfa, no de un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 de 28 capas, atención completa (no MoE) |
| Parametros totales | 1.720.040.448 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el repositorio publica pesos en safetensors (bfloat16 en entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 28 capas con atención completa, y se ajusta con la metodología BiCell Depth Dispersal: las 28 capas se dividen en Zone Lo (capas 0-13) y Zone Hi (capas 14-27) y se entrenan de forma asimétrica en tres fases. En la fase 1 se congelan las capas superiores y se entrenan las inferiores; en la fase 2, al contrario; en la fase 3 se entrena todo el modelo conjuntamente. Los tres pasos de retropropagación acumulan gradientes antes de una única actualización del optimizador, de modo que cada zona desarrolla su especialización antes de integrarse.

El dataset de entrenamiento es ZennyKenny/tactical-military-reasoning-v.1.0, con 150 escenarios tácticos de doble perspectiva que incluyen cadenas de razonamiento de ataque y defensa, con licencia MIT. El ajuste se realizó con 3 épocas, batch size 2, tasa de aprendizaje 2e-5 con AdamW y weight decay 0.01, precisión bfloat16 y sobre NVIDIA A100. Se aplicó label masking para calcular la pérdida únicamente sobre los tokens del asistente (el razonamiento) y no sobre el prompt del escenario. Según el autor, durante el ajuste las capas inferiores produjeron una magnitud de gradiente aproximadamente 1,7 veces mayor que las superiores, lo que sugiere que en SFT de dominio el cuello de botella está en las capas de representación y no en las de razonamiento. No se documenta uso de RLHF ni de DPO.

## Capacidades

- Generación de texto orientada a razonamiento táctico en formato estructurado de doble perspectiva (ataque y defensa).
- Razonamiento paso a paso encadenado sobre escenarios militares descritos en texto.
- Análisis de contramedidas y mitigación derivado de la perspectiva de ataque generada.
- Capacidades de generación de texto general heredadas de Qwen3-1.7B (no evaluadas de forma específica por el autor).
- Soporte de formato conversacional mediante plantilla de chat de Qwen3.
- Ajuste del modo de pensamiento mediante el parámetro enable_thinking; el autor recomienda desactivarlo para obtener una salida más limpia y respetar el formato estructurado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades.

## Casos de uso

- Análisis de escenarios tácticos con doble perspectiva: dado un escenario en texto, el modelo produce por un lado el razonamiento de un atacante y por otro las contramedidas defensivas, útil para entrenamiento y estudio de casos en academias o simulaciones.
- Apoyo a la redacción de informes de evaluación de riesgo en entornos simulados: el formato de doble perspectiva se adapta a ejercicios de red team frente a blue team documentados para formación.
- Generación de material docente para cursos de análisis táctico: los 150 escenarios del dataset proporcionan un estilo y estructura consistentes que el modelo replica y puede variar con nuevos escenarios de entrada.
- Estudio metodológico de SFT: investigadores interesados en técnicas de congelado por zonas de profundidad pueden reproducir y comparar el esquema BiCell Depth Dispersal en dominios no militares con su propio dataset.
- Prototipado de asistentes conversacionales en inglés de dominio específico: al basarse en Qwen3-1.7B, el modelo se despliega con la pila estándar de transformers y TGI para experimentos rápidos en una única GPU.
- Evaluación comparativa de modelos pequeños en tareas de razonamiento estructurado: sirve como referencia para medir si un ajuste fino con 150 escenarios y 3 épocas mejora la coherencia de salida respecto al modelo base.
- Base para ajustes posteriores en otros dominios de análisis de amenazas (seguridad, logística), aprovechando la estructura dual de ataque/defensa que el modelo ya reconoce y reproduce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor no reporta métricas cuantitativas (MMLU, HumanEval, GSM8K ni evaluaciones específicas de dominio) en la model card ni en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,4 GB para los pesos más overhead de activaciones y contexto; cabe en GPU de consumo.
- GPU de consumo compatibles: RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con holgura; con cuantización de 8 bits o 4 bits (no oficial en el repo, pero viable con herramientas externas) cabe en GPU de 4-6 GB.
- GPU de datacenter: A100 o H100 sobredimensionadas para este tamaño; el propio entrenamiento se realizó en NVIDIA A100.
- Opciones de despliegue: transformers (método documentado por el autor), text-generation-inference (etiqueta text-generation-inference presente en el modelo), endpoints compatibles según etiquetas del Hub. No se menciona soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1,72 B | No disponible | Razonamiento táctico dual (ataque/defensa) | Apache 2.0 | Hugging Face (repo público) |
| Qwen/Qwen3-1.7B (modelo base) | 1,72 B | No disponible en la información | Propósito general y razonamiento | Apache 2.0 | Hugging Face |
| No disponible | — | — | — | — | — |

No se han identificado en la información proporcionada otros modelos comparables de razonamiento táctico militar de tamaño similar; el único punto de comparación claro es su modelo base Qwen3-1.7B.

## Limitaciones y advertencias

- Checkpoint de investigación en fase alfa; el autor declara explícitamente que no es un sistema de producción.
- Dataset de entrenamiento muy reducido (150 escenarios): aporta formato y base de dominio, pero la profundidad táctica es limitada.
- Solo inglés: no hay soporte multilingüe documentado.
- El patrón de generación de etiquetas think de Qwen3 puede sobrescribir el formato estructurado; el autor recomienda usar enable_thinking=False.
- Riesgo de alucinación no cuantificado: al ser un modelo pequeño con SFT sobre 150 escenarios, la generalización a situaciones fuera de distribución es incierta.
- Sesgos y errores de dominio no documentados; no hay evaluaciones externas de calidad ni de seguridad.
- Licencia Apache 2.0 permite uso comercial con condiciones estándar; además, el dataset de entrenamiento es MIT, pero no se documenta análisis de sesgos ni de uso responsable.
- El autor aclara que el modelo no controla, apunta ni acciona nada: es un modelo de análisis, no un sistema de armas.
- Al ser un modelo publicado por un tercero (usuario reaperdoesntknow) sobre la base de Convergent Intelligence LLC, conviene verificar la autoría y el respaldo institucional antes de cualquier uso sensible.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset de entrenamiento: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del desarrollador: https://convergentintel.com
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/5165
- Paper "DualMind Methodology": https://doi.org/10.57967/hf/5184
- Paper "Discrepancy Calculus": https://doi.org/10.57967/hf/5194
- Cita recomendada por el autor: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha (clave bibtex shepherd-alpha-2026)
