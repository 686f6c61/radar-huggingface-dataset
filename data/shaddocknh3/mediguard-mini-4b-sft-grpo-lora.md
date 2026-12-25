# ShaddockNH3/mediguard-mini-4b-sft-grpo-lora

## Resumen

MediGuard-Mini 4B (SFT + GRPO LoRA) es un adaptador LoRA publicado por el usuario ShaddockNH3 sobre el modelo base Qwen/Qwen3.5-4B, orientado a tareas de triaje medico en chino. El repositorio se presenta explicitamente como un archivo de ablacion cientifica: un adaptador entrenado con SFT seguido de GRPO sobre una distribucion de recompensa sesgada (ratio real GREEN:RED de 4,9:1 y una reduccion neta de falsos negativos de -2,5).

El modelo resuelve un problema concreto: clasificar casos clinicos en niveles de triaje (con especial atencion a la clase RED, casos criticos), asignar departamento hospitalario y producir una salida conforme a un esquema estructurado. Su relevancia ahora es metodologica mas que de producto: el propio autor recomienda usar la variante corregida `mediguard-mini-4b-grpo` en lugar de este adaptador, que queda como referencia de reproducibilidad para estudiar el efecto del sesgo de distribucion en el entrenamiento con GRPO.

Arquitectura transformer heredada de Qwen3.5-4B (4B parametros), con adaptador LoRA de ~0,1 GB en el repositorio. El contexto no esta especificado en la model card; se heredaria del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); adaptador LoRA de ~0,1 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependera del merge con el base) |
| Idiomas soportados | Zh (chino) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-4B, un transformer de 4B parametros. El procedimiento descrito es SFT seguido de GRPO (Group Relative Policy Optimization, RL con recompensas por grupo) aplicado como LoRA sobre los pesos fusionados del SFT. El autor etiqueta el entrenamiento como "偏斜池 GRPO" (GRPO sobre pool sesgado), con un ratio real GREEN:RED de 4,9:1 y un efecto neto de -2,5 en falsos negativos, lo que sugiere una distribucion de recompensas desequilibrada hacia la clase GREEN.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni detalles de RLHF/DPO. La model card reporta metricas en tres conjuntos: `guard_gold_180` (RED=42) con schema 100,0 %, recall 85,7 % (36/42, con 4/10 reales), falsos positivos 0,0 %, departamento 96,1 % y F1 de "departamento erroneo" 97,4 %; `holdout_blind` (120) con falsos positivos 0,9 %, departamento 95,8 % y F1 de departamento erroneo 93,8 %; y `val_170` (RED=22) con falsos positivos 0,0 %, departamento 92,3 % y reward 2,1824.

## Capacidades

- Clasificacion de triaje medico con niveles tipo GREEN/RED sobre casos clinicos en chino.
- Salida conforme a un esquema estructurado (schema 100,0 % en `guard_gold_180`).
- Asignacion de departamento hospitalario (96,1 % en el conjunto gold).
- Deteccion de casos criticos (clase RED) con recall del 85,7 % en gold y 4/10 reales, con falsos positivos 0,0 %-0,9 %.
- Procesamiento de texto en chino exclusivamente.
- Capacidad de reasoning heredada del modelo base Qwen3.5-4B (no detallada en la model card).
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Reproduccion de ablaciones de RL: usar este adaptador como punto de comparacion frente a `mediguard-mini-4b-grpo` para medir el impacto del sesgo de distribucion GREEN:RED en el entrenamiento con GRPO.
- Estudio de falsos negativos en triaje: el archivo documenta el ratio real 4/10 en clase RED, util para investigar como el desequilibrio de recompensa degrada la sensibilidad en casos criticos.
- Validacion de esquemas estructurados: el 100,0 % de schema compliance en `guard_gold_180` permite usarlo como baseline para evaluar parsers o restricciones de salida en pipelines clinicos.
- Investigacion academica sobre safety en modelos medicos: sirve como ejemplo negativo/control de un modelo con recall insuficiente en casos RED (85,7 % en gold, 4/10 reales), ilustrando riesgos de produccion.
- Experimentos de LoRA sobre modelos 4B: el adaptador de 0,1 GB permite probar tecnicas de fusion y cuantizacion sobre Qwen3.5-4B en entornos con VRAM limitada.
- Benchmark interno de clasificacion departamental: sus metricas de departamento (92,3 %-96,1 %) y F1 de "departamento erroneo" (93,8 %-97,4 %) pueden usarse como referencia en evaluaciones de triaje en chino.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| `guard_gold_180` (RED=42) | Schema compliance | 100,0 % |
| `guard_gold_180` | Recall clase RED | 85,7 % (36/42); 4/10 reales |
| `guard_gold_180` | Falsos positivos | 0,0 % |
| `guard_gold_180` | Precision de departamento | 96,1 % |
| `guard_gold_180` | F1 de departamento erroneo | 97,4 % |
| `holdout_blind` (120) | Falsos positivos | 0,9 % |
| `holdout_blind` | Precision de departamento | 95,8 % |
| `holdout_blind` | F1 de departamento erroneo | 93,8 % |
| `val_170` (RED=22) | Falsos positivos | 0,0 % |
| `val_170` | Precision de departamento | 92,3 % |
| `val_170` | Reward | 2,1824 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son metricas propias del autor en conjuntos internos de triaje.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa ~0,1 GB; el modelo base Qwen3.5-4B en precision completa requiere ~8-9 GB en fp16, y en cuantizacion 4 bits (GGUF Q4) se reduce a ~2,5-3 GB. Estos calculos son estimaciones basadas en el tamano de parametros, no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, el base 4B encaja en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) en fp16 o cuantizado; para insercion en produccion se usarian A10G/L4 (24 GB) o superiores.
- Compatibilidad con consumer GPU: si, con el base en cuantizacion 4/8 bits; el adaptador debe fusionarse antes de cuantizar.
- Opciones de despliegue: no documentadas. Por formato (LoRA safetensors sobre Qwen3.5-4B) se usarian vLLM, llama.cpp u Ollama tras fusionar el adaptador; TGI no esta confirmado para el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShaddockNH3/mediguard-mini-4b-sft-grpo-lora (este) | Base 4B + LoRA | No disponible | RED recall 85,7 % (gold), falsos positivos 0,0 %, schema 100 % | MIT | Hugging Face, 0 descargas |
| ShaddockNH3/mediguard-mini-4b-grpo (recomendado por el autor) | Base 4B + LoRA | No disponible | RED 9/10, departamento 99,4 % | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

El autor recomienda explicitamente la variante `mediguard-mini-4b-grpo` frente a este adaptador por las mejores metricas en clase RED (9/10 frente a 4/10 en casos reales) y en precision de departamento (99,4 % frente a 92,3 %-96,1 %). No se dispone de datos de otros modelos de triaje medico comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de distribucion conocido: GRPO entrenado sobre un pool con ratio GREEN:RED de 4,9:1, lo que produce un recall real de solo 4/10 en la clase critica RED; el propio autor califica el adaptador como archivo de ablacion.
- El autor recomienda no usar este adaptador en produccion y emplear `mediguard-mini-4b-grpo` en su lugar.
- Sesgos no evaluados: la model card no reporta analisis de sesgos demograficos, de genero, de edad ni geograficos en los casos clinicos.
- Riesgo de alucinacion: no cuantificado; el único control reportado es el schema compliance (100 % en gold), que asegura formato, no correccion.
- Idioma: solo chino (zh); no hay soporte documentado de castellano ni de otros idiomas.
- Licencia MIT en el repositorio del adaptador; la licencia del modelo base Qwen3.5-4B no esta detallada en esta ficha y debe verificarse antes de uso comercial.
- El repositorio es de 0,1 GB con 0 descargas y 0 likes, creado el 25 de diciembre de 2026, sin senales de mantenimiento ni de adopcion externa.
- Ambito clinico: es un experimento de investigacion; no sustituye a un sistema de triaje homologado y no cuenta con validacion regulatoria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ShaddockNH3/mediguard-mini-4b-sft-grpo-lora
- Modelo recomendado por el autor: https://huggingface.co/ShaddockNH3/mediguard-mini-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
