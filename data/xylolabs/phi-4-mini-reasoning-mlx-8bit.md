# Xylolabs/Phi-4-mini-reasoning-MLX-8bit

## Resumen

Phi-4-mini-reasoning-MLX-8bit es una cuantización en 8 bits del modelo microsoft/Phi-4-mini-reasoning, preparada por Xylolabs para su ejecución nativa en Apple Silicon mediante la librería MLX. El modelo base, desarrollado por Microsoft, es un transformer denso de aproximadamente 3.836 millones de parámetros orientado a tareas de razonamiento, con una ventana de contexto de 32K tokens. Esta versión cuantizada reduce el peso de los pesos a 4,08 GB en el repositorio, lo que permite ejecutarlo en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que trabajan en Mac: el formato MLX permite aprovechar la GPU integrada de los chips Apple Silicon sin depender de CUDA ni de GPUs dedicadas. La cuantización utiliza un esquema afín de 8 bits con grupo de tamaño 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precisión.

El modelo base está especializado en razonamiento multi-paso y matemáticas, y esta versión cuantizada mantiene una divergencia KL media de 0,0519 frente a la referencia BF16 en WikiText-2, con una concordancia top-1 del 90,54%, lo que indica una degradación controlada respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4), segun tag `phi3` |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine, grupo de tamano 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini, con aproximadamente 3.836 millones de parámetros. La model card del repositorio no detalla la composición del dataset de entrenamiento original ni el número de tokens utilizados, por lo que esos datos deben consultarse en la ficha oficial de microsoft/Phi-4-mini-reasoning. La arquitectura se etiqueta como `phi3` en los metadatos del repositorio.

La innovación técnica de esta versión concreta reside en el proceso de cuantización: se aplica un esquema afín de 8 bits con tamaño de grupo 64, manteniendo en BF16 las normas, escalas y sesgos. El autor reporta una evaluación de divergencia KL y concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la pérdida de precisión introducida por la cuantización. No se especifica si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado a tareas que requieren cadenas de pensamiento (el modelo base usa etiquetas think).
- Razonamiento matemático y resolución de problemas, según la especialización declarada del modelo base Phi-4-mini-reasoning.
- Generación de código, capacidad heredada del modelo base.
- Conversación multi-turno (pipeline `text-generation` y `conversational`).
- Ejecución nativa en Apple Silicon mediante MLX, con soporte de contexto de 32K tokens.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Asistente de razonamiento local en Mac: el modelo puede ejecutarse en un MacBook Air o Mac mini con 16 GB de memoria unificada y 32K de contexto, lo que permite mantener conversaciones largas con razonamiento encadenado sin conexión a servicios en la nube.
- Resolución de problemas matemáticos y verificación de cálculos: la especialización del modelo base en razonamiento lo hace adecuado para tutoría o validación de pasos intermedios en entornos educativos.
- Generación y revisión de código en el portátil del desarrollador: al ejecutarse con `mlx_lm.generate`, puede integrarse en flujos de trabajo locales de edición y revisión de código sin depender de APIs externas.
- Prototipado de aplicaciones de IA en Apple Silicon: sirve como modelo de referencia para validar pipelines MLX antes de escalar a modelos mayores o a infraestructura con GPU dedicada.
- Análisis de documentos largos: con 32K tokens de contexto, puede procesar informes o transcripciones extensas en una sola pasada en equipos con 24 GB o más de memoria unificada.
- Evaluación comparativa de cuantizaciones: el par 4-bit/8-bit publicado por Xylolabs permite medir el impacto de la cuantización en precisión (KL y top-1) para decidir qué variante desplegar según los recursos disponibles.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K):

| Metrica | WikiText-2 | Prosa reservada |
|---|---|---|
| Divergencia KL media | 0,051924 | 0,052383 |
| Concordancia top-1 | 90,54% | 89,23% |
| Tamano | 4,08 GB | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB (MacBook Air, Mac mini) para ejecutar la variante 8-bit con 32K de contexto.
- Equipos recomendados: MacBook Pro y Mac mini con 24, 36 o 48 GB; Mac Studio con 64, 128 o 256 GB.
- No está pensado para GPUs NVIDIA ni CUDA: el formato es MLX y requiere Apple Silicon.
- Despliegue: `mlx_lm.generate --model Xylolabs/Phi-4-mini-reasoning-MLX-8bit --prompt "..."`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Existe una variante hermana de 4 bits (Xylolabs/Phi-4-mini-reasoning-MLX-4bit) para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | 3,84B | 32K | MLX safetensors 8-bit | MIT | Hugging Face |
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | 3,84B (aprox.) | 32K | MLX safetensors 4-bit | MIT | Hugging Face |
| microsoft/Phi-4-mini-reasoning (BF16) | 3,84B | no disponible en esta ficha | safetensors BF16 | MIT | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: la concordancia top-1 frente a BF16 es del 90,54% en WikiText-2 y del 89,23% en prosa reservada, lo que puede afectar a tareas sensibles a tokens exactos.
- Solo es ejecutable en Apple Silicon con MLX; no es portable a CUDA, ROCm ni a llama.cpp sin conversión adicional.
- No se documentan los idiomas soportados; se desconoce el comportamiento multilingüe real.
- Riesgo de alucinación inherente a los modelos de razonamiento pequeños, especialmente en cadenas de pensamiento largas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar los términos del modelo base de Microsoft antes de desplegarlo en producción.
- El repositorio tiene muy poca tracción (61 descargas, 0 likes), por lo que la comunidad de validación es reducida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
