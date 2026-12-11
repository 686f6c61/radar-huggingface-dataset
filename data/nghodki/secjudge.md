# nghodki/SecJudge

## Resumen

SecJudge es un modelo de clasificación de texto especializado en seguridad, desarrollado por el usuario nghodki y publicado en Hugging Face bajo licencia Apache 2.0. Se construye mediante un ajuste fino de ModernBERT-large (answerdotai), una arquitectura encoder-only moderna de 395.836.421 parámetros que sustituye a los transformers clásicos de tipo BERT con mejoras en eficiencia de atención y longitud de contexto.

El modelo aborda un problema concreto: la evaluación de riesgo en entornos de agentes y herramientas (tool calls), incluyendo detección de prompt injection, clasificación de riesgo y detección de PII. Su propuesta técnica se apoya en aprendizaje contrastivo y calibración isotónica para producir decisiones calibradas, con un enfoque de control de falsos positivos mediante el criterio de Neyman-Pearson (operar a un FPR objetivo del 0,5 % o 1 %). Esto lo hace relevante para despliegues de seguridad donde el coste de un falso positivo es alto.

El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face. El modelo solo declara soporte para inglés y su corpus de evaluación principal es el DefenseClaw Security Suite, un conjunto de datos propio del autor. Los resultados declarados en dominios cruzados son notablemente inferiores, lo que conviene tener presente antes de evaluar su adopción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder-only, transformer) |
| Parámetros totales | 395.836.421 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (ModernBERT soporta contextos largos, pero no se confirma el valor exacto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | answerdotai/ModernBERT-large |
| Tamaño del repositorio | 1,6 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

SecJudge es un ajuste fino (finetune) de answerdotai/ModernBERT-large, un encoder transformer de tipo BERT modernizado. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, por lo que esos datos deben considerarse no disponibles. Sí se declaran en las etiquetas del repositorio varias técnicas de entrenamiento: aprendizaje contrastivo (contrastive learning), calibración isotónica (isotonic calibration) y un criterio de decisión basado en Neyman-Pearson para fijar umbrales a un FPR objetivo. El acrónimo RLCD aparece también entre las etiquetas, aunque no se desarrolla su significado en la información disponible.

La innovación destacable no está en la arquitectura base, sino en el post-procesado de las probabilidades: la calibración isotónica permite que la puntuación de salida se interprete como una probabilidad de riesgo, y el marco de Neyman-Pearson permite seleccionar umbrales que garanticen una tasa de falsos positivos acotada. Esto es relevante en pipelines de seguridad donde se prefiere un clasificador conservador a uno con alta exhaustividad pero ruidoso. No se mencionan datos sobre RLHF, DPO ni decodificación especulativa, que no aplican a un modelo encoder de clasificación.

## Capacidades

- Clasificación de texto orientada a seguridad: etiquetado de riesgo sobre entradas de texto.
- Detección de prompt injection en prompts y mensajes de usuario.
- Clasificación de riesgo en tool calls (llamadas a herramientas de agentes).
- Detección de PII (información personal identificable).
- Decisiones calibradas con umbrales ajustables a un FPR objetivo (0,5 % y 1 % declarados).
- Soporte de un único idioma: inglés.
- No se declaran capacidades de generación de texto, razonamiento generativo, código, matemáticas, visión, audio ni tool calling como funcionalidad del modelo (es un clasificador, no un generador).
- No se declara soporte de agentes multi-paso más allá del uso como componente de filtrado dentro de un pipeline.

## Casos de uso

- Filtrado de prompt injection en pasarelas de LLM: el modelo se sitúa delante de un modelo generativo para clasificar cada mensaje entrante y bloquear o marcar los intentos de inyección antes de que lleguen al modelo principal, aprovechando su recall declarado del 92 % a 0,5 % de FPR en el corpus DefenseClaw.
- Moderación de tool calls en agentes: en un agente que ejecuta funciones externas, SecJudge clasifica cada llamada propuesta y permite aplicar una política de denegación por defecto cuando la puntuación de riesgo supera el umbral calibrado.
- Detección de PII en flujos de datos: como etapa de preprocesado en pipelines de registro o analítica, marcando textos que contienen datos personales antes de almacenarlos o enviarlos a terceros.
- Enrutado de riesgo en atención al cliente: clasificar tickets o mensajes para derivar los de mayor riesgo a revisión humana, usando el umbral de FPR como parámetro de capacidad del equipo de revisión.
- Auditoría de registros de conversación: procesar por lotes logs de interacciones con LLM para identificar episodios de manipulación o fuga de datos y alimentar informes de cumplimiento.
- Componente de defensa en plataformas de agentes (DefenseClaw): integrarse como clasificador de segunda opinión junto a otras capas de defensa, dado que su rendimiento declarado es específico de ese ecosistema.
- Evaluación de riesgo en pipelines de CI/CD de prompts: ejecutar el clasificador sobre un conjunto de prompts de prueba para detectar regresiones de seguridad antes de desplegar cambios en un sistema de agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Clasificación de texto | DefenseClaw Security Suite | Recall @ 0,5 % FPR | 0,92 |
| Clasificación de texto | DefenseClaw Security Suite | Recall @ 1 % FPR | 0,92 |
| Clasificación de texto | rogue-security/coding-agent-security-benchmark | Recall @ 0,5 % FPR | 0,40 |
| Clasificación de texto | gravitee-io/pii-detection-dataset | Recall @ 0,5 % FPR | 0,46 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no son aplicables a un clasificador encoder-only.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo de pesos (395,8 M de parámetros × 4 bytes), más overhead de activaciones y del runtime; en la práctica, entre 2 y 3 GB.
- En fp16/bf16: alrededor de 0,8 GB de pesos; entre 1,5 y 2 GB con overhead.
- En cuantización de 8 bits: aproximadamente 0,4 GB de pesos; no se confirman formatos de cuantización soportados en la información disponible.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes con latencia aceptable.
- GPU recomendadas para alto throughput: A100, H100 o L40S para servir muchos lotes concurrentes; para desarrollo y pruebas, cualquier GPU consumer con 4 GB o más.
- Opciones de despliegue: al ser un modelo de clasificación basado en transformers, es compatible con Hugging Face Transformers, Text Embeddings Inference (TEI) y ONNX Runtime. No se confirma soporte de vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| SecJudge | 395,8 M | no disponible | Clasificación de seguridad (prompt injection, PII, tool calls) | Apache 2.0 | Restringido (gated) |
| answerdotai/ModernBERT-large | 395,8 M (aprox.) | contexto largo (valor no confirmado) | Encoder base, sin ajuste de seguridad | Apache 2.0 | Abierto |
| Modelos de detección de PII genéricos (p. ej. basados en BERT) | variable | variable | Detección de PII | variable | Abierto |
| Clasificadores de prompt injection basados en LLM juez | miles de millones | variable | Detección de inyección | variable | variable |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada. La diferencia principal frente a ModernBERT-large es el ajuste específico de seguridad y la capa de calibración; frente a clasificadores genéricos de PII, SecJudge declara un recall del 46 % a 0,5 % de FPR en el dataset de Gravitee, lo que sugiere que no es competitivo en ese dominio fuera de su corpus de entrenamiento.

## Limitaciones y advertencias

- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear automatizaciones y despliegues desatendidos.
- Solo soporta inglés; su uso con textos en castellano u otros idiomas no está validado.
- Los benchmarks declarados no están verificados (`verified: false`) y proceden del propio autor.
- El rendimiento cae de forma acusada fuera del dominio de entrenamiento: recall del 40 % en tool calls de dominio cruzado y del 46 % en PII de dominio cruzado, frente al 92 % en DefenseClaw. No debe asumirse generalización.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea (falsos negativos) en entradas fuera de distribución.
- No se documentan sesgos demográficos ni lingüísticos en la información disponible; al ser un clasificador de seguridad, un sesgo en los datos de entrenamiento puede traducirse en tasas de bloqueo desiguales.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que conviene revisar antes de integrarlo en producción.
- Al ser un clasificador de una sola etiqueta de riesgo, no sustituye a una revisión humana en decisiones de alto impacto; debe usarse como capa de filtrado con umbral calibrado.
- El repositorio tiene muy poca tracción (1 descarga, 0 likes) y fue creado en septiembre de 2026; no hay evidencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nghodki/SecJudge
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset de evaluación de tool calls: https://huggingface.co/datasets/rogue-security/coding-agent-security-benchmark
- Dataset de evaluación de PII: https://huggingface.co/datasets/gravitee-io/pii-detection-dataset
