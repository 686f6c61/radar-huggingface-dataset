# ShaddockNH3/mediguard-mini-2b-sft-grpo-lora

## Resumen

MediGuard-Mini es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario ShaddockNH3. Está orientado al triaje médico en chino (zh) y se presenta como un archivo de ablación de investigación: un adapter entrenado con SFT seguido de GRPO sobre una piscina sesgada, pensado para reproducir experimentos más que para uso en producción. El repositorio es de reducido tamaño (0,1 GB) y contiene únicamente los pesos del adapter en formato safetensors.

El modelo resuelve la tarea de clasificar y priorizar casos médicos (nivel de urgencia y departamento clínico) a partir de texto en chino. Su valor actual está en documentar una configuración concreta de entrenamiento con GRPO y en ofrecer métricas de referencia (esquema, recall, falsos positivos y F1 por departamento) que sirven como línea base para comparar con variantes de mayor tamaño. No es un modelo listo para despliegue clínico ni tiene pipeline declarado.

La relevancia es metodológica: el autor recomienda explícitamente usar alternativas como mediguard-mini-4b-grpo o Qwen/Qwen3.5-4B para producción, reservando esta variante de 2B para reproducción y contraste de experimentos. La licencia MIT permite su inspección y reutilización con fines de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adapter LoRA sobre transformer Qwen/Qwen3.5-2B |
| Parámetros totales | No disponible para el adapter; base de 2B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter LoRA) |

## Arquitectura y entrenamiento

Es un adaptador de bajo rango (LoRA) acoplado a Qwen/Qwen3.5-2B, cuyo detalle completo de arquitectura interna corresponde al modelo base y no se detalla en la info disponible. El entrenamiento se describe en dos fases: un SFT previo sobre pesos fusionados base y, a continuación, un ajuste con GRPO (Group Relative Policy Optimization) sobre una "piscina sesgada" (偏斜池), es decir, un conjunto de datos con distribución no balanceada diseñado para la ablación.

El autor reporta que el SFT parte de un modelo de 2B y que el adapter se entrena para tareas de triaje con un esquema de salida controlado (SCHEMA) y clasificación por departamento. El dataset se denomina `guard_gold_180` (con 42 casos RED) y se evalúa también sobre un conjunto `holdout_blind` de 120 ejemplos. No se indica número de tokens entrenados, composición detallada del dataset ni uso de RLHF/DPO. El tamaño del repo (0,1 GB) es consistente con un adapter LoRA y no con pesos completos.

## Capacidades

- Clasificación de triajes médicos con un esquema de salida fijo (SCHEMA), con un 100,0 % de cumplimiento según el autor.
- Predicción de nivel de urgencia, incluida la categoría RED.
- Asignación de departamento clínico ("科室") con F1 reportado.
- Detección de casos con baja tasa de falsos positivos (1,5 % en `guard_gold_180` y 1,7 % en `holdout_blind`).
- Procesamiento de texto en chino, con adherencia a etiquetas estructurales del esquema.
- No se reportan capacidades de tool calling, agentes, visión ni audio.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de GRPO: el modelo permite comparar el efecto de un ajuste GRPO sobre un SFT de 2B frente a otros adaptadores, ya que las métricas de esquema, recall y F1 están documentadas.
- Línea base para investigación de triaje: sirve como referencia de ablación para medir si un modelo mayor (4B) mejora la tasa de falsos positivos y el F1 por departamento.
- Evaluación de robustez a datos sesgados: útil para estudiar cómo el GRPO sobre una piscina desbalanceada (42 casos RED frente a la mayoría) afecta la sensibilidad y la especificidad.
- Validación de esquemas de salida: su 100 % de adherencia al SCHEMA lo hace apropiado para probar parsers y validadores de salida estructurada en investigación.
- Análisis de casos límite clínicos: el conjunto `holdout_blind` de 120 ejemplos puede usarse para auditar fallos de clasificación departamental.
- Comparativa de adaptadores: sirve para experimentos controlados de sensibilidad a hiperparámetros LoRA/GRPO en entornos con poca VRAM.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| guard_gold_180 | Cumplimiento de SCHEMA | 100,0 % |
| guard_gold_180 | Recall (RED) | 78,6 % (33/42) |
| guard_gold_180 | Falsos positivos | 1,5 % |
| guard_gold_180 | Exactitud departamento | 92,8 % |
| guard_gold_180 | F1 por departamento | 92,3 % |
| holdout_blind (120) | Falsos positivos | 1,7 % |
| holdout_blind (120) | Exactitud departamento | 96,7 % |
| holdout_blind (120) | F1 por departamento | 95,1 % |

Nota: el autor indica además "真实 2/10", que sugiere que en una submuestra real el recall de RED sería 2/10; no se especifica el conjunto exacto al que corresponde. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM: depende del modelo base Qwen3.5-2B más el adapter LoRA; no se publican cifras exactas. Como orientación, un modelo de 2B en fp16 requiere del orden de 4-6 GB para pesos e inferencia mínima, y menos en cuantización de 4 bits, aunque esto no está confirmado en la info disponible.
- GPU recomendadas: no disponibles. Un modelo de 2B suele caber en GPU de consumo como RTX 3060/4090 según cuantización, pero no se documenta.
- Opciones de despliegue: no especificadas; al ser un adapter LoRA, requiere cargar el modelo base correspondiente y fusionar o aplicar el adapter. No hay pipeline declarado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Uso previsto / notas |
|---|---|---|---|---|
| ShaddockNH3/mediguard-mini-2b-sft-grpo-lora | Adapter LoRA sobre 2B | No disponible | MIT | Ablación de investigación |
| ShaddockNH3/mediguard-mini-4b-grpo | Base 4B (según recomendación del autor) | No disponible | No disponible | Recomendado por el autor para producción |
| Qwen/Qwen3.5-4B | Base 4B | No disponible | No disponible | Modelo base recomendado |

No se dispone de datos comparativos de benchmarks entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un archivo de ablación de investigación, no un modelo destinado a producción; el propio autor recomienda usar mediguard-mini-4b-grpo o Qwen/Qwen3.5-4B.
- Solo soporta chino; no hay evidencia de multilingüismo.
- El recall de RED es limitado (78,6 %, 33/42) y en submuestra real se reporta 2/10, por lo que puede fallar en detección de casos críticos.
- Entrenado sobre una "piscina sesgada" (datos desbalanceados), lo que puede introducir sesgos en la priorización de urgencias.
- No se documenta longitud de contexto, cuantizaciones soportadas ni latencia.
- Riesgo de alucinación inherente a modelos de 2B; no hay validación clínica publicada.
- Requiere cargar el modelo base Qwen3.5-2B para funcionar, por lo que no es un checkpoint autónomo.
- Riesgo de uso indebido en decisiones médicas reales: no debe usarse sin supervisión clínica.
- Licencia MIT permite uso comercial, pero la ausencia de validación clínica desaconseja ese uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShaddockNH3/mediguard-mini-2b-sft-grpo-lora
- Modelo alternativo recomendado: https://huggingface.co/ShaddockNH3/mediguard-mini-4b-grpo
- Modelo base recomendado: https://huggingface.co/Qwen/Qwen3.5-4B
