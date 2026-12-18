# noshin-nawar/policylens-classifier

## Resumen

PolicyLens classifier es un modelo de clasificación de texto basado en un cross-encoder de 6 capas, derivado de `cross-encoder/nli-MiniLM2-L6-H768` y ajustado por el desarrollador noshin-nawar. Su tarea es evaluar si un requisito de seguridad está cubierto, parcialmente cubierto o ausente (`covered`, `partial`, `gap`) en un fragmento de política de seguridad, tomando como entrada el requisito junto con los dos párrafos más cercanos de la política.

El modelo forma parte de un proyecto de estudiante denominado PolicyLens-GRC, concebido como ayuda de revisión y no como herramienta de auditoría. Con 82,1 millones de parámetros y un tamaño de repositorio de 0,3 GB, está pensado para ejecutarse en CPU y servir como componente ligero en flujos de revisión de cumplimiento normativo.

Su relevancia es limitada pero ilustrativa: demuestra un enfoque de clasificación de cobertura de políticas con datos sintéticos y ofrece métricas publicadas honestas, incluyendo una caída notable de rendimiento en políticas escritas manualmente, lo que lo convierte en un caso útil para estudiar transferencia de dominio en tareas de compliance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (MiniLM, 6 capas) |
| Parametros totales | 82.120.707 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 6 capas derivado de `cross-encoder/nli-MiniLM2-L6-H768`, una arquitectura MiniLM orientada a inferencia natural language inference. El ajuste fino se realizó sobre 457 filas extraídas de 20 políticas generadas automáticamente para requisitos de estilo PCI DSS, con etiquetas asignadas por código antes de redactar el texto. El entrenamiento se ejecutó durante 8 épocas, con tasa de aprendizaje de 3e-5, tamaño de lote de 8, semilla 7 y únicamente en CPU.

No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos híbridos. El modelo no genera texto: produce una clasificación de tres clases sobre el par (requisito, fragmento de política).

## Capacidades

- Clasificación de texto en tres clases: `covered`, `partial` y `gap`.
- Evaluación de cobertura de requisitos de seguridad frente a fragmentos de política.
- Procesamiento de pares de texto (requisito + dos párrafos de política) como entrada de cross-encoder.
- Ejecución en CPU, apta para entornos sin GPU.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de agentes.
- No soporta visión, audio ni modo de razonamiento extendido.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Revisión preliminar de políticas de seguridad: el modelo puede clasificar automáticamente cada requisito de un marco tipo PCI DSS contra los párrafos relevantes de una política interna, señalando candidatos a `gap` para revisión humana posterior.
- Triage en flujos de cumplimiento: integrado en un pipeline que empareja requisitos con fragmentos de política, permite priorizar qué requisitos requieren atención de un analista antes de una auditoría formal.
- Asistencia en la redacción de políticas: al redactar una nueva política, el modelo puede indicar qué requisitos quedan como `partial` o `gap`, orientando la ampliación de secciones.
- Clasificación por lotes en CPU: gracias a su tamaño reducido (82,1 M de parámetros, 0,3 GB), puede ejecutarse en servidores sin GPU para procesar conjuntos de requisitos y políticas de forma masiva.
- Prototipado de sistemas GRC (governance, risk and compliance): sirve como componente base en proyectos de investigación o docencia que exploren la automatización de revisiones de cumplimiento.
- Filtrado previo en herramientas de auditoría asistida: puede actuar como primera capa que descarta requisitos claramente cubiertos y deriva los dudosos a un revisor humano o a un modelo mayor.

## Benchmarks y rendimiento

| Conjunto de prueba | Accuracy | Macro-F1 |
|---|---|---|
| Test sintético (132 filas) | 0,78 | 0,73 |
| Test sintético con abundancia de `partial` (68 filas) | 0,72 | 0,60 |
| Política FinCo escrita a mano (19 filas) | 0,37 | 0,19 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (82,1 M de parámetros, repositorio de 0,3 GB); puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: inferencia directa con `transformers` (pipeline `text-classification`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyLens classifier | 82,1 M | No disponible | Clasificación de cobertura de políticas (3 clases) | MIT | Hugging Face |
| cross-encoder/nli-MiniLM2-L6-H768 (modelo base) | ~82 M | No disponible | NLI genérico | No disponible en la información | Hugging Face |
| Modelos NLI de tipo DeBERTa-v3-small | No disponible en la información | No disponible | NLI genérico | No disponible en la información | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas específicas de clasificación de cumplimiento; no disponible.

## Limitaciones y advertencias

- No generaliza a políticas escritas a mano: en la política FinCo manual predice `gap` para casi todo (accuracy 0,37, Macro-F1 0,19).
- La clase `partial` es la más débil; aproximadamente el 29 % de las etiquetas `partial` muestreadas en entrenamiento se consideraron incorrectas en una pequeña auditoría con IA.
- No validado en OWASP, la guía del Bangladesh Bank ni en textos distintos a requisitos de estilo PCI.
- El autor indica explícitamente que no debe usarse para decisiones de cumplimiento.
- Entrenado con datos sintéticos y etiquetas generadas por código, lo que introduce sesgos de distribución respecto a políticas reales.
- Soporte únicamente en inglés.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas sistemáticas fuera del dominio de entrenamiento.
- Licencia MIT: permite uso comercial, pero las limitaciones de fiabilidad desaconsejan su empleo en producción para decisiones regulatorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noshin-nawar/policylens-classifier
- Repositorio del proyecto: https://github.com/noshin-nawar5/PolicyLens-GRC
- Modelo base: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
