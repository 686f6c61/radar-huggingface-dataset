# sdivyanshu90/effectledger-gemma-whitecircle-grpo

## Resumen

EffectLedger Gemma White Circle GRPO es un adaptador LoRA experimental de 368.640 parámetros construido sobre el modelo base google/gemma-3-270m-it, un transformer decoder-only de 270 millones de parámetros de Google. El adaptador parte del checkpoint supervisado sdivyanshu90/effectledger-gemma-270m (revisión 0ca2cfb092cb2408303a71d767d85b70608b28b2) y se continúa con un entrenamiento offline de GRPO (Group Relative Policy Optimization) durante 12 pasos, usando recompensas White Circle sobre decisiones de recuperación muestreadas. Lo publica el usuario sdivyanshu90 como artefacto de experimentación, no como modelo de producción.

El modelo aborda un problema muy acotado: la toma de decisiones de recuperación y escalado en un flujo de agente (recovery decisions, retries, lookups, escalations) evaluado contra un contrato ejecutable. La model card reporta que el ajuste con GRPO degradó el rendimiento respecto al adaptador supervisado original: las decisiones de recuperación exactas cayeron de 92/108 a 38/108, aunque los reintentos incorrectos en casos de escalado bajaron de 12 a cero. El autor indica explícitamente que el checkpoint principal de competición sigue siendo el adaptador supervisado original, no este.

Su relevancia es metodológica más que práctica: documenta un caso de GRPO offline con recompensas sintéticas que empeora la precisión global mientras elimina un tipo concreto de error, y sirve como referencia para quienes investigan alineamiento de agentes con recompensas dispersas. No hay datos de benchmarks estándar, idiomas soportados ni pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | 368.640 (solo adaptador LoRA); base google/gemma-3-270m-it con 270M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Gemma 3 270M; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 368.640 parámetros que se carga sobre el modelo base congelado google/gemma-3-270m-it. El proceso de entrenamiento tiene dos fases: primero un ajuste supervisado (SFT) que produce el adaptador EffectLedger inicial, y después una continuación con un entrenador GRPO offline propio del autor ("Halo's offline GRPO trainer") durante 12 pasos. Las recompensas provienen de "White Circle", un esquema de puntuación sobre decisiones de recuperación muestreadas en un entorno sintético. El adaptador publicado incluye la inicialización supervisada, de modo que se carga directamente sobre el base fijado.

La innovación técnica declarada es el uso de GRPO offline con recompensas de contrato sobre un modelo muy pequeño (270M), en lugar de RLHF con preferencias humanas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni detalles de la función de recompensa más allá de la mención a "White Circle rewards" y a un "executable contract rule" en el control emparejado. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto y razonamiento de alcance limitado, heredados del base Gemma 3 270M.
- Toma de decisiones estructuradas de recuperación en flujos de agente: reintentos, lookups, escalados y recuperaciones, según el contrato de EffectLedger.
- Soporte de tool calling / function calling: no disponible en la model card; depende del base y del prompt.
- Soporte de agentes y razonamiento multi-paso: orientado específicamente a decisiones de recuperación dentro de un pipeline de agente, no a razonamiento general.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo thinking explícito).

## Casos de uso

- Investigación en alineamiento con GRPO: reproducir el experimento y comparar el adaptador supervisado con el ajustado por GRPO para estudiar cómo una recompensa sintética estrecha puede degradar la precisión global (92/108 a 38/108) mientras elimina errores de un subtipo (12 a 0 en reintentos de escalado).
- Estudio de recompensas de contrato ejecutable: usar el control emparejado mencionado en la model card (70/108) como línea base para diseñar funciones de recompensa verificables en lugar de heurísticas.
- Evaluación de LoRA de muy bajo rango en modelos pequeños: el adaptador de 368.640 parámetros sobre un base de 270M sirve para medir cuánto conocimiento de tarea se puede inyectar con un presupuesto mínimo de parámetros.
- Pruebas de regresión de agentes: integrar el adaptador en un harness de evaluación de decisiones de recuperación y detectar si un cambio de política introduce reintentos incorrectos en casos de escalado.
- Docencia y divulgación: ejemplo reproducible de un pipeline SFT + GRPO offline con métricas por categoría (recovery, lookup, retry, escalation) y un conjunto de paráfrasis frescas (48 casos, puntuaciones 4/3/4).
- Prototipado de bajo coste en local: al ser un adaptador sobre un base de 270M, cabe en GPUs de consumo y permite iterar rápidamente sobre prompts y contratos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas internas del autor sobre decisiones sintéticas offline, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin interpretación adicional:

| Metrica | Adaptador supervisado | Este adaptador (GRPO) | Control con contrato ejecutable |
|---|---|---|---|
| Decisiones de recuperación exactas | 92/108 | 38/108 | 70/108 |
| Reintentos incorrectos en casos de escalado | 12 | 0 | no disponible |
| Casos de lookup correctos | no disponible | 2/54 | no disponible |
| Casos de reintento correctos | no disponible | 0/18 | no disponible |
| Paráfrasis frescas (48 casos) | 4 | 3 | 4 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Gemma 3 270M ocupa aproximadamente 0,5 GB en fp16 y en torno a 0,2-0,3 GB en cuantización de 4 bits; el adaptador LoRA añade unos pocos MB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el base en fp16; el autor menciona una H100 para el entrenamiento, no para inferencia.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU con llama.cpp u Ollama para el base, aunque el adaptador PEFT requiere cargarlo con la librería peft.
- Opciones de despliegue: peft + transformers (ruta natural para el adaptador), vLLM y TGI para el base con adaptadores si se soporta; llama.cpp y Ollama solo para el base sin el adaptador, salvo conversión manual.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EffectLedger Gemma White Circle GRPO (este) | 368.640 (adaptador) + 270M base | no disponible | 38/108 en recuperación exacta (métrica interna) | gemma | Hugging Face, 0 descargas |
| EffectLedger Gemma supervisado (sdivyanshu90/effectledger-gemma-270m) | adaptador sobre 270M | no disponible | 92/108 en recuperación exacta (métrica interna) | gemma | Hugging Face |
| google/gemma-3-270m-it | 270M | no disponible en esta ficha | benchmarks oficiales de Google, no comparables a las métricas internas | gemma | Hugging Face |

La comparación con modelos de propósito general de 270M-1B (Qwen3-0.6B, Llama 3.2 1B) no es significativa porque las métricas reportadas son específicas del contrato de EffectLedger y no benchmarks públicos. No disponible una comparativa de rendimiento estándar.

## Limitaciones y advertencias

- Degradación medida: el ajuste GRPO reduce las decisiones de recuperación exactas de 92/108 a 38/108 respecto al adaptador supervisado; el autor recomienda usar el checkpoint supervisado original como principal.
- Colapso por categoría: solo 2/54 casos de lookup y 0/18 de reintento permanecen correctos, lo que indica sobreajuste a la recompensa de escalado.
- Datos sintéticos offline: todas las métricas provienen de decisiones sintéticas; no hay validación en entornos reales ni en tráfico de producción.
- Sin datos de sesgos, alucinación ni idiomas: la model card no documenta sesgos conocidos, tasas de alucinación ni cobertura lingüística.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones de redistribución y obligaciones de atribución; revisar antes de desplegar.
- Contexto y cuantización no declarados: no se especifican la ventana de contexto efectiva ni los formatos de cuantización soportados para el adaptador.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de experimentación, no un modelo validado para producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sdivyanshu90/effectledger-gemma-whitecircle-grpo
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Adaptador supervisado de partida: https://huggingface.co/sdivyanshu90/effectledger-gemma-270m
- Espacio de experimento y reproducción: https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo
