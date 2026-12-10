# ZZRI/Feihua-n2-2.6B-Preview-1209

## Resumen

Feihua-n2-2.6B-Preview-1209 es un ajuste fino supervisado (SFT) del modelo base LiquidAI/LFM2.5-2.6B, desarrollado por ZZRI. El modelo se presenta como un experimento de "NGI" (nonsense generation instruction, o generacion deliberada de sinsentidos) combinado con razonamiento y tool calling, orientado a producir respuestas claras, con capacidad de razonar y de detenerse a tiempo. Es la segunda iteracion publica de la familia Feihua, tras el preview de septiembre, y corrige los problemas de degradacion por repeticion que sufrieron los checkpoints derivados intermedios.

El modelo tiene 2.697.198.592 parametros totales (2,72B), de los cuales solo 24,5M son entrenables, lo que indica un ajuste mediante LoRA sobre el modelo base. Se distribuye en formato safetensors para transformers, con una version GGUF cuantizada disponible en un repositorio separado. Soporta chino e ingles, y esta disenado especificamente para tool calling y razonamiento con terminacion controlada.

La relevancia de esta release radica en su enfoque metodologico: el autor documenta publicamente el fallo de una ruta de post-entrenamiento con multiples rondas (DPO, GRPO, programmatic loops, weight blending) que degradó el modelo hasta hacerlo inutilizable, y vuelve a un unico SFT con una pipeline de datos reconstruida. Los resultados reportados muestran una mejora drastica en la tasa de finalizacion (del 13,0% al 99,5%) y en el cumplimiento de cero-informacion (del 38,0% al 99,0%), con una reduccion de tokens generados de 2,14M a 0,28M en la evaluacion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2, modelo base LiquidAI/LFM2.5-2.6B) |
| Parametros totales | 2.697.198.592 (2,72B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (ZZRI/Feihua-n2-2.6B-Preview-1209-GGUF); niveles concretos no disponibles |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | lfm1.0 (other); enlace a la licencia del modelo base |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM2 de LiquidAI, un transformer de 2,72B parametros. El ajuste se realizo mediante SFT con LoRA sobre 166 capas con rango 16, con 24,5M parametros entrenables. El entrenamiento consistio en una unica ronda de SFT de 694 pasos, 2 epocas, aproximadamente 130 minutos, sobre el dataset ZZRI/Feihua-dataset-v3 (12.824 ejemplos). La pipeline de datos se reconstruyo con destilacion de profesor en dos etapas con purificacion del razonamiento, sintesis de resultados reales de herramientas en entorno (en lugar de sobres nulos al 91%), aleatorizacion de nombres, descripciones y orden de herramientas, y peticiones en tiempo real sin herramientas.

La innovacion principal documentada es la correccion del rumbo de post-entrenamiento: el autor abandona las rondas apiladas de DPO, GRPO y mezcla de pesos que degradaban el modelo, y vuelve a un SFT unico con datos purificados. Se reporta que el modelo aprende a terminar a tiempo y a no devolver resultados vacios en las llamadas a herramientas. El modelo conserva etiquetas think para el canal de razonamiento, pero se entrena para que ese canal no planifique sinsentidos ni repita estilos. El modelo sigue siendo una Preview: funciona bien en contextos limpios, pero revierte a la voz del modelo base cuando historiales largos estan dominados por un modelo normal.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento con canal de pensamiento (etiquetas think) purificado para no contaminarse con estilo de sinsentido.
- Tool calling / function calling, con soporte para nombres, descripciones y orden de herramientas aleatorizados durante el entrenamiento.
- Terminacion controlada: tasa de finalizacion del 99,5% con presupuesto de tokens generoso (384 tokens de presupuesto).
- Cumplimiento de cero-informacion: 99,0% con presupuesto generoso, es decir, responde adecuadamente cuando no hay informacion disponible.
- Generacion deliberada de sinsentidos ("nonsense literature") como capacidad distintiva de la familia Feihua.
- Capacidades multilingues limitadas a chino e ingles.
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla del tool calling.

## Casos de uso

- Evaluacion de robustez en tool calling: el modelo permite probar pipelines de function calling con herramientas cuyos nombres y descripciones cambian, gracias a la aleatorizacion aplicada durante el entrenamiento, lo que ayuda a detectar sobreajuste a esquemas fijos.
- Investigacion sobre terminacion controlada: util para estudiar como un modelo aprende a detenerse a tiempo y a reducir tokens generados (de 2,14M a 0,28M en la evaluacion completa), con tasas de finalizacion del 99,5%.
- Generacion de respuestas ante ausencia de informacion: con un 99,0% de cumplimiento de cero-informacion, es adecuado para escenarios donde el modelo debe reconocer que no dispone de datos en lugar de inventar.
- Experimentacion con razonamiento purificado: sirve como caso de estudio de como separar el canal de pensamiento de la estilo de generacion, util para investigadores que trabajan en destilacion y purificacion de razonamiento.
- Chat conversacional en chino e ingles: el modelo soporta conversaciones multi-turno en ambos idiomas, aunque con la advertencia de que historiales largos dominados por otro modelo pueden hacerle revertir a la voz base.
- Prototipado de agentes con herramientas en entornos sinteticos: la sintesis de resultados reales de herramientas en entorno permite entrenar y evaluar agentes que reciben respuestas no nulas, adecuado para pruebas de integracion.
- Docencia y divulgacion sobre post-entrenamiento: la model card documenta en detalle los fallos de las rondas apiladas de DPO/GRPO y la degradacion por repeticion, lo que lo convierte en material didactico sobre buenas practicas de SFT.

## Benchmarks y rendimiento

Los datos disponibles en la model card son metricas internas de la evaluacion del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion:

| Metrica | Preview septiembre (base publica) | Esta release (1209) |
|---|---|---|
| Tasa de finalizacion (384 tokens de presupuesto) | 13,0% | 99,5% |
| Cumplimiento de cero-informacion (presupuesto generoso) | 38,0% | 99,0% |
| Tokens generados en evaluacion completa | 2,14M | 0,28M |
| Secuencia de herramientas (384 tokens de presupuesto) | no disponible | 86,4% |
| Tasa de finalizacion con presupuesto de 384 tokens | no disponible | 99,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 2,72B en safetensors (8,3 GB de repo) se requiere al menos el tamano de los pesos en precision original; en cuantizacion GGUF el requisito se reduce, pero no se detallan niveles concretos.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en una P100 segun la model card.
- Cabe en GPU consumer: probablemente si en cuantizacion GGUF, pero no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); GGUF sugiere compatibilidad con llama.cpp/Ollama, pero no se confirma explicitamente. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Feihua-n2-2.6B-Preview-1209 | 2,72B | no disponible | lfm1.0 | zh, en | SFT sobre LFM2.5-2.6B, tool calling, nonsense |
| LiquidAI/LFM2.5-2.6B (base) | 2,72B | no disponible | lfm1.0 | no disponible | Modelo base sin ajuste Feihua |
| Feihua-n2-2.6B-preview (septiembre) | 2,72B | no disponible | lfm1.0 | zh, en | Release anterior, tasa de finalizacion 13,0% |

No se dispone de datos de benchmarks estandar para comparar rendimiento con alternativas de la misma categoria. La comparativa se limita a parametros, licencia e idiomas.

## Limitaciones y advertencias

- Es una Preview: funciona bien en contextos limpios, pero revierte a la voz del modelo base cuando historiales largos estan dominados por un modelo normal.
- Riesgo de repeticion: la ruta de post-entrenamiento con rondas apiladas de DPO/GRPO produjo degradacion por repeticion en checkpoints derivados; aunque esta release vuelve al SFT unico, el riesgo de repeticion en produccion no se descarta.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modelo reporta un 99,0% de cumplimiento de cero-informacion, pero no se detalla el protocolo de evaluacion ni si se midio alucinacion factual.
- Limitaciones de idioma: solo chino e ingles; no se garantiza soporte de otros idiomas.
- Restricciones de licencia: licencia lfm1.0 (other), vinculada a la licencia del modelo base LiquidAI/LFM2.5-2.6B; deben revisarse los terminos para uso comercial en el enlace de licencia.
- La evaluacion se realizo con el mismo conjunto usado para seleccion de modelo en rondas anteriores, segun admite el autor, lo que puede inflar las metricas reportadas.
- No se documentan limitaciones de contexto (longitud de ventana no disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZZRI/Feihua-n2-2.6B-Preview-1209
- Version GGUF: https://huggingface.co/ZZRI/Feihua-n2-2.6B-Preview-1209-GGUF
- Dataset de entrenamiento v3: https://huggingface.co/datasets/ZZRI/Feihua-dataset-v3
- Modelo base LiquidAI/LFM2.5-2.6B: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Release anterior (septiembre): https://huggingface.co/ZZRI/Feihua-n2-2.6B-preview
