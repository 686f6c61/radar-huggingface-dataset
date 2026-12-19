# notnotnotnoone/lynxhorizon-1

## Resumen

lynxhorizon-1 es una familia de checkpoints RWKV-7 ajustados con LoRA y fusionados, desarrollada por el usuario notnotnotnoone para el proyecto agent-eta. Su proposito no es la generacion de texto general, sino predecir el trabajo restante en sesiones activas de agentes de programacion (Claude Code, Codex CLI, OpenCode, Antigravity): recibe un resumen comprimido de la sesion y devuelve JSON estructurado con tokens de salida y pasos de herramienta pendientes. Una capa de runtime convierte esa estimacion en segundos, una banda de incertidumbre y coste.

La familia incluye dos variantes: flash, basada en RWKV-7 0.4B con contexto nativo de 8192 tokens, y pro, basada en RWKV-7 1.5B con contexto nativo de 65536 tokens. Ambas se entrenaron con RWKV-PEFT LoRA (r=16, alpha=64, dropout=0.05) y los adaptadores se fusionaron en checkpoints `.pth` autonomos de aproximadamente 0.9 GB y 3.1 GB respectivamente.

Es relevante como ejemplo de modelo especializado de prediccion de coste/latencia para agentes, y tambien como caso documentado de resultado negativo: los checkpoints RWKV no superan al baseline ligero XGBoost + BGE-small en el split completo, y el 88% de los ejemplos de entrenamiento provienen de registros privados del autor, por lo que las metricas miden personalizacion a esas sesiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente lineal, no transformer) |
| Parametros totales | 0.4B (flash) / 1.5B (pro) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (flash) / 65536 tokens (pro) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch, checkpoints fusionados; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La base son checkpoints RWKV-7 de BlinkDL: `rwkv7-g1d-0.4b-20260210-ctx8192` para flash y `rwkv7-g1n-1.5b-20261212-ctx65536` para pro. RWKV-7 es una arquitectura recurrente con atencion lineal, que evita el coste cuadratico de la atencion estandar y permite inferencia con estado recurrente en lugar de cache KV completa; en este caso el contexto nativo llega a 65536 tokens en la variante pro.

El ajuste se realizo con RWKV-PEFT LoRA (`r=16`, `lora_alpha=64`, `lora_dropout=0.05`) sobre el wrapper de instrucciones SFT de RWKV-PEFT, y los adaptadores se fusionaron en los `.pth` finales. El modelo emite JSON con la forma `{"status": "working", "reason": "...", "tokens": 2088, "steps": 6}`. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

El corpus de entrenamiento combina tres datasets publicos de trazas de Hugging Face con registros privados de agentes de programacion del autor: aproximadamente el 88% de los ejemplos de entrenamiento y el 77% de los de test proceden de esos logs privados, que no se publican. La evaluacion se hizo sobre un split retenido de 5104 ejemplos de 111 sesiones, dividido por sesion.

## Capacidades

- Prediccion de trabajo restante: estima tokens de salida y numero de pasos de herramienta pendientes en una sesion de agente de programacion.
- Salida estructurada en JSON con campos `status`, `reason`, `tokens` y `steps`.
- Entrada basada en un resumen comprimido de la sesion, no en el historial completo.
- Procesamiento de contexto largo en la variante pro (hasta 65536 tokens nativos) para sesiones extensas.
- Uso como componente de un runtime de estimacion de ETA y coste (conversion de tokens y pasos a segundos, banda de incertidumbre y coste).
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision, tool calling nativo, agentes multi-paso ni modo de razonamiento con etiquetas think.

## Casos de uso

- Estimacion de tiempo restante en sesiones de Claude Code o Codex CLI: el modelo lee el resumen de la sesion y devuelve tokens y pasos pendientes, que el runtime de agent-eta traduce a segundos y banda de incertidumbre para mostrar al desarrollador.
- Control de coste en pipelines de agentes: al estimar tokens restantes antes de continuar una tarea, permite decidir si conviene abortar, cambiar de modelo o pedir confirmacion al usuario.
- Planificacion de presupuesto en entornos de CI con agentes: la estimacion de pasos y tokens alimenta un limite de gasto por ejecucion antes de lanzar el agente.
- Monitorizacion de progreso en interfaces de agentes: el campo `status` y `reason` permiten mostrar al usuario si la tarea sigue en curso o esta bloqueada.
- Investigacion sobre prediccion de coste en agentes: los checkpoints sirven como referencia reproducible (con el codigo de `rwkv_eta/`) para comparar modelos recurrentes frente a baselines tabulares como XGBoost.
- Evaluacion de arquitecturas RWKV-7 en tareas de regresion estructurada: el caso documenta el rendimiento de RWKV-7 0.4B y 1.5B frente a un baseline ligero en un problema de prediccion numerica con salida JSON.
- Despliegue local en estaciones de desarrollo: al ser modelos de 0.9 GB y 3.1 GB en `.pth`, pueden ejecutarse en local junto al agente sin depender de una API externa.

## Benchmarks y rendimiento

Split retenido de 5104 ejemplos de 111 sesiones, dividido por sesion:

| Modelo | Token MAE | Step MAE | ETA MAE (s) | ETA mediana (s) |
|---|---|---|---|---|
| lynxhorizon-1 lite (XGBoost + BGE-small) | 4027.7 | 5.74 | 93.1 | 23.8 |
| lynxhorizon-1 flash (RWKV-7 0.4B) | 4512.7 | 8.15 | 107.9 | 25.0 |
| lynxhorizon-1 pro (RWKV-7 1.5B) | 4072.6 | 6.57 | 96.7 | 27.4 |

Los propios autores califican estos checkpoints como resultados negativos medidos: los modelos RWKV mas grandes no superan al baseline XGBoost en el split completo. La variante pro es la mejor en turnos de etapa `early` (6454 frente a 6999.9 de token MAE para lite). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.9 GB de pesos para flash y 3.1 GB para pro en precision de checkpoint; el consumo real depende de la precision de ejecucion y del estado recurrente, no disponible en la informacion.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 4-6 GB de VRAM deberia poder cargar flash, y una GPU con 8 GB o mas deberia poder cargar pro.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: el paquete `rwkv` de Python con PyTorch, mediante el script `predict.py` del repositorio agent-eta (`--mode rwkv-0.4b` o `--mode rwkv-1.5b`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Token MAE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lynxhorizon-1 flash (RWKV-7 0.4B) | 0.4B | 8192 | 4512.7 | MIT | pesos `.pth` en Hugging Face |
| lynxhorizon-1 pro (RWKV-7 1.5B) | 1.5B | 65536 | 4072.6 | MIT | pesos `.pth` en Hugging Face |
| lynxhorizon-1 lite (XGBoost + BGE-small) | no disponible | no disponible | 4027.7 | MIT (repositorio agent-eta) | codigo en el repositorio agent-eta |
| RWKV-7 `rwkv7-g1n-1.5b-20261212-ctx65536` (base) | 1.5B | 65536 | no evaluado en esta tarea | no disponible en la informacion | BlinkDL/rwkv7-g1 |

No se dispone de comparativas con otros modelos de prediccion de trabajo restante en agentes.

## Limitaciones y advertencias

- Las metricas estan dominadas por sesiones de un unico desarrollador: el 77% de los ejemplos de test y el 88% de los de entrenamiento provienen de logs privados no publicados, por lo que los numeros miden personalizacion y no pueden reproducirse con datos publicos.
- Solo se distribuyen pesos: no se publica el corpus de entrenamiento ni los datos de evaluacion.
- Los modelos RWKV no superan al baseline XGBoost + BGE-small en el split completo; la variante pro solo gana en turnos de etapa `early`.
- El modelo esta especializado en una unica tarea de prediccion con salida JSON; no es un modelo de proposito general.
- Idioma: solo ingles.
- La salida depende del wrapper de instrucciones SFT de RWKV-PEFT; usarlo con otro formato de prompt puede degradar los resultados.
- No hay informacion sobre cuantizacion, sesgos, riesgo de alucinacion en el campo `reason` ni sobre latencia en produccion.
- Licencia MIT: permite uso comercial, pero el proyecto no ofrece garantias sobre la precision de las estimaciones de tiempo o coste.

## Enlaces

- Hugging Face: https://huggingface.co/notnotnotnoone/lynxhorizon-1
- Repositorio agent-eta: https://github.com/notnotnotnoone/agent-eta
- Codigo de entrenamiento y scoring: https://github.com/notnotnotnoone/agent-eta/tree/main/rwkv_eta
- Informe tecnico: https://github.com/notnotnotnoone/agent-eta/blob/main/docs/whitepaper.md
- Guia de instalacion: https://github.com/notnotnotnoone/agent-eta/blob/main/GUIDE.md
- Cargador y wrapper de prompt: https://github.com/notnotnotnoone/agent-eta/blob/main/rwkv_eta/model.py
- RWKV-PEFT: https://github.com/JL-er/RWKV-PEFT
- Checkpoints base RWKV-7: https://huggingface.co/BlinkDL/rwkv7-g1
