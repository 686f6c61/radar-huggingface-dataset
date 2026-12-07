# Xylolabs/Phi-4-reasoning-MLX-8bit

## Resumen

Phi-4-reasoning-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs para su ejecución nativa en Apple Silicon. El modelo base es un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) especializado en razonamiento multi-paso, y esta versión lo empaqueta con cuantización afín de 8 bits y grupo de 64, manteniendo normas, escalas y sesgos en BF16 para preservar la fidelidad numérica.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de casi 15B parámetros en equipos Mac con memoria unificada, algo imposible con los pesos BF16 originales (que ocuparían unos 29 GB). Con un tamaño de repositorio de 15,6 GB, el modelo cabe en MacBook Pro de 24 GB con contexto de 8K y en configuraciones de 36 GB o superiores con contexto completo de 32K, según la tabla de hardware del autor.

El modelo está pensado para desarrolladores que trabajan en el ecosistema Apple y necesitan un modelo de razonamiento local, sin depender de la nube, con una licencia MIT permisiva. La cuantización reporta una divergencia KL media de 0,000518 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 98,29%, lo que indica una degradación muy baja respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4), pesos en formato MLX |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (8K en configuraciones de 24 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits afín con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo microsoft/Phi-4-reasoning, un transformer denso de aproximadamente 14,7 mil millones de parámetros perteneciente a la familia Phi-3/Phi-4, según la etiqueta `phi3` del repositorio. Esta versión concreta no reentrena el modelo: aplica una cuantización de 8 bits en formato MLX sobre los pesos BF16 del modelo base (commit `1de18ec9`). La cuantización es afín con grupo de 64 y mantiene las normas, escalas y sesgos en BF16, una decisión técnica que reduce la pérdida de precisión en capas sensibles.

El autor no documenta en esta ficha los datos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO o técnicas de razonamiento). Tampoco se detalla si el modelo emplea modos de pensamiento explícitos más allá de lo que hereda de Phi-4-reasoning. La innovación técnica destacable de esta publicación es el proceso de calibración y evaluación: el autor reporta divergencia KL y concordancia top-1 frente a la referencia BF16, y menciona una calibración OBS con información de Hessiana para la variante de 4 bits, lo que sugiere un pipeline de cuantización cuidado. No se dispone de información sobre decodificación especulativa ni atención lineal en esta versión.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredado de Phi-4-reasoning.
- Razonamiento matemático y resolución de problemas, presumiblemente con cadenas de pensamiento (no confirmado en la model card).
- Generación y comprensión de código, si el modelo base lo soporta (no verificado en esta ficha).
- Conversación multi-turno (pipeline `text-generation` con tag `conversational`).
- Ejecución local en Apple Silicon mediante la librería MLX.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión, audio o modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento local en Mac para prototipado: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 36 GB y obtener respuestas de razonamiento sin enviar datos a la nube, útil para pruebas de concepto y experimentación con privacidad.
- Asistente de código en el IDE sobre Apple Silicon: al ser un modelo de 14,7B con licencia MIT, puede integrarse en extensiones de editor que corran inferencia local en Mac, evitando costes de API y manteniendo el código del usuario en su máquina.
- Análisis de documentos largos en local: con contexto de 32K en configuraciones de 36 GB o más, el modelo puede resumir o razonar sobre contratos, informes o documentación técnica sin salir del equipo.
- Educación y tutoría offline: el modelo puede desplegarse en aulas o entornos con conectividad limitada para generar explicaciones paso a paso, aprovechando su orientación al razonamiento.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar esta versión de 8 bits como referencia de alta fidelidad (KL de 0,000518 frente a BF16) para comparar con la variante de 4 bits del mismo autor y medir el impacto de la cuantización en tareas de razonamiento.
- Desarrollo de pipelines de generación de texto en macOS: con MLX como backend, se puede integrar en scripts de automatización, generación de contenido o procesamiento por lotes en estaciones de trabajo Mac Studio.
- Investigación sobre cuantización: el repositorio incluye métricas de KL y top-1, lo que lo convierte en un caso de estudio útil para quienes investigan técnicas de cuantización afín y calibración OBS.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval). Se comparan la versión de 8 bits y la de 4 bits frente a la referencia BF16:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 15,58 GB | 8,57 GB |
| WikiText-2 KL | 0,000518 | 0,01670865820737359 |
| WikiText-2 top-1 | 98,29% | 93,69607843137256% |
| Held-out KL | 0,000409 | 0,009729436298331883 |
| Held-out top-1 | 98,58% | 95,20588235294117% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 15,6 GB; se necesita al menos 24 GB de memoria unificada para contexto de 8K y 36 GB o más para contexto de 32K.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada. La tabla del autor cubre MacBook Pro y Mac mini de 24 GB, MacBook Pro de 36 GB, MacBook Pro/Mac mini de 48 GB, MacBook Pro/Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 24 GB o más de memoria unificada; no está pensado para GPUs NVIDIA/AMD convencionales por el formato MLX.
- Opciones de despliegue: librería MLX (`mlx_lm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-8bit | 14,66B | 32K | MLX 8-bit | MIT | Hugging Face (61 descargas) |
| Xylolabs/Phi-4-reasoning-MLX-4bit | 14,66B (cuantizado) | 32K | MLX 4-bit (OBS) | MIT | Hugging Face |
| microsoft/Phi-4-reasoning | 14,66B | 32K (heredado) | Safetensors BF16 | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento en tareas que permitan contrastar con modelos de otros autores. La diferencia clave entre las tres es el equilibrio entre tamaño y fidelidad: la versión de 8 bits ocupa 15,58 GB con KL de 0,000518, mientras que la de 4 bits ocupa 8,57 GB con KL de 0,0167.

## Limitaciones y advertencias

- Solo es ejecutable en Apple Silicon mediante MLX; no es compatible directamente con CUDA, vLLM, llama.cpp ni Ollama.
- La cuantización de 8 bits introduce una degradación pequeña pero no nula (KL de 0,000518, top-1 del 98,29% en WikiText-2); para aplicaciones que exijan fidelidad BF16 exacta, conviene usar el modelo base.
- El contexto se reduce a 8K en equipos de 24 GB de memoria unificada, frente a los 32K en configuraciones superiores.
- No se documentan los idiomas soportados; se desconoce el comportamiento en castellano y otras lenguas.
- No hay información sobre sesgos, alucinación ni restricciones de uso comercial más allá de la licencia MIT del modelo base.
- El modelo base es Phi-4-reasoning, del que no se detallan en esta ficha los datos de entrenamiento ni las evaluaciones de seguridad.
- El número de descargas (61) y de likes (0) indica una adopción muy baja; no hay evidencia comunitaria de uso en producción.
- La fecha de creación (2026-12-03) y actualización (2026-12-06) son las reportadas por el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Variante de 4 bits: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit/blob/main/BENCHMARKS.md
