# Thamizhselvan06/adaption_venturemind_v11_dataset_draf

## Resumen

`adaption_venturemind_v11_dataset_draf` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario Thamizhselvan06 y ha sido generado con AutoScientist, la plataforma de entrenamiento automático de Adaption Labs, mediante optimización directa de preferencias (DPO). No es un modelo completo: es un conjunto de pesos de bajo rango que debe cargarse junto al modelo base para funcionar.

El adaptador está especializado en dominios empresariales y de negocio. El dataset de entrenamiento, denominado VentureMind_V11_dataset_draft, contiene 12.154 filas con un fuerte sesgo hacia el dominio corporate-business (88%), seguido de finanzas personales (4%) y, con pesos menores, gobernanza, análisis de mercado, matemáticas, análisis de datos, noticias, legal, historia, geografía, tecnología y carrera profesional.

Su relevancia es limitada por su naturaleza experimental: el nombre incluye "draf" (borrador), el repositorio tiene 0 descargas y 0 likes, y la model card es mínima. La única métrica de evaluación publicada es una tasa de victoria del 52% frente al modelo base en el dominio corporate-business, lo que indica una mejora marginal. Es útil como ejemplo de flujo DPO con LoRA sobre Qwen3.5-4B, pero no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; entrenamiento DPO |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantización | Adaptador guardado en FP32; entrenado en BF16 con pesos maestros FP32 |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con DPO (Direct Preference Optimization) sobre datos en formato de preferencias, usando LoRA con rango r=16, alpha=32, dropout=0 y módulos entrenables q_proj, k_proj, v_proj, o_proj, up_proj, down_proj y gate_proj. Los hiperparámetros incluyen beta DPO de 0,1, rpo_alpha de 0,1, simpo_gamma de 0, una sola época, learning rate de 5e-5 con scheduler coseno, warmup_ratio de 0,1, weight_decay de 0,01 y max_grad_norm de 1. El entrenamiento se realizó en precisión mixta BF16 con pesos maestros FP32, y el adaptador se guarda directamente desde esos pesos maestros en FP32 sin cuantización.

El modelo base es Qwen3.5-4B, un transformer de 4.000 millones de parámetros de la familia Qwen. La innovación técnica del adaptador no reside en la arquitectura, sino en el pipeline de AutoScientist de Adaption, que automatiza la selección de hiperparámetros y el entrenamiento DPO a partir de un dataset de preferencias. No se documentan detalles sobre la composición exacta del dataset más allá de la distribución por dominios ni sobre procesos de RLHF adicionales.

## Capacidades

- Generación de texto y respuestas conversacionales heredadas del modelo base Qwen3.5-4B.
- Razonamiento orientado a dominios de negocio: el adaptador está ajustado con preferencias para respuestas en corporate-business, finanzas personales, gobernanza y análisis de mercado.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado específicamente para el adaptador.
- Razonamiento multi-paso y uso como agente: capacidad heredada del base, sin evaluación publicada sobre el adaptador.
- Capacidades multilingües: no documentadas para el adaptador; dependen del modelo base.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistencia en análisis de negocio: el adaptador está entrenado con preferencias del dominio corporate-business (88% del dataset), por lo que puede generar respuestas alineadas con ese estilo en tareas de estrategia, informes y análisis competitivo.
- Generación de borradores de documentos financieros: con el 4% del dataset en finanzas personales, es adecuado para borradores de presupuestos, comparativas de productos financieros y explicaciones de conceptos básicos.
- Soporte a decisiones de gobernanza: el 2% del dataset en gobernanza permite generar marcos de decisión y checklists para comités y políticas internas.
- Análisis de mercado asistido: el 2% en market-analysis permite resumir tendencias y generar hipótesis de mercado, siempre con revisión humana.
- Prototipado de asistentes conversacionales de negocio: al ser un adaptador LoRA, se puede cargar sobre Qwen3.5-4B con PEFT y desplegar en entornos de pruebas para validar flujos conversacionales multi-turno.
- Experimentación con DPO y LoRA: sirve como referencia reproducible de un pipeline AutoScientist para investigadores que quieran replicar el flujo de entrenamiento por preferencias sobre un modelo de 4B.
- Tareas auxiliares de análisis de datos: el 1% del dataset en data-analysis-visualization permite generar descripciones y borradores de análisis, aunque con cobertura limitada.

## Benchmarks y rendimiento

| Dominio | Tasa de victoria frente al modelo base |
|---|---|
| corporate-business | 52% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica es la tasa de victoria del 52% en el dominio corporate-business sobre un conjunto de test held-out in-distribution y un conjunto específico de dominio para medir generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en FP16 requiere aproximadamente 8 GB; en cuantización de 4 bits, alrededor de 3-4 GB. El adaptador LoRA en FP32 añade un tamaño reducido (repositorio de 0,1 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3060 (12 GB) con cuantización del modelo base.
- Opciones de despliegue: transformers + PEFT (merge_and_unload), vLLM con soporte LoRA, TGI y llama.cpp si se convierte el modelo fusionado a GGUF. Ollama es viable tras fusionar y convertir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_venturemind_v11_dataset_draf | LoRA sobre 4B | no disponible | other | Hugging Face (0 descargas) | Adaptador DPO experimental |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | Hugging Face | Modelo base sin ajuste de preferencias |
| Adaptadores LoRA DPO genéricos sobre Qwen | variable | no disponible | variable | Hugging Face | Sin métricas comparables publicadas |

No se dispone de datos de benchmarks comparables para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base Qwen3.5-4B y la librería PEFT.
- El nombre incluye "draf" (borrador) y el repositorio tiene 0 descargas y 0 likes, lo que sugiere un estado experimental y sin validación por la comunidad.
- La tasa de victoria del 52% frente al base es marginal y solo se publica para el dominio corporate-business; no hay evidencia de mejora en el resto de dominios.
- El dataset está fuertemente desbalanceado (88% corporate-business), lo que puede degradar el rendimiento en dominios minoritarios como legal, historia o geografía.
- Riesgo de alucinación inherente a los modelos de 4B y no evaluado específicamente para el adaptador.
- Licencia "other": no se especifican términos de uso comercial; es necesario contactar con el autor o revisar la licencia del modelo base Qwen3.5-4B antes de un uso en producción.
- Idiomas soportados no documentados; el adaptador puede heredar el multilingüismo del base, pero no hay evaluación al respecto.
- Sin información sobre sesgos, filtros de seguridad ni evaluación de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Thamizhselvan06/adaption_venturemind_v11_dataset_draf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
