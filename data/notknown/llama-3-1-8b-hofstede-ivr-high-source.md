# NOTKNOWN/Llama-3.1-8B-Hofstede-IVR-high-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-IVR-high-SOURCE es un checkpoint de investigacion derivado de meta-llama/Llama-3.1-8B-Instruct mediante ajuste fino supervisado completo (SFT). El modelo forma parte de un conjunto de experimentos sobre modelos de valores culturales basados en las dimensiones de Hofstede, en concreto la dimension IVR (indulgence versus restraint) en su condicion "high" (indulgente). El autor lo publica con el identificador NOTKNOWN y lo etiqueta como research checkpoint.

El modelo conserva la arquitectura y el tamano del Llama 3.1 8B Instruct original: 8.030.261.248 parametros en pesos safetensors, con una ventana de contexto de 128.000 tokens heredada del modelo base (dato no confirmado en la model card, que no lo explicita). Su relevancia es acotada: sirve para estudiar como el ajuste fino con datos de valores culturales modifica el comportamiento del asistente, no como un modelo de produccion general.

La model card advierte explicitamente de que la etiqueta identifica la condicion de entrenamiento y no garantiza una respuesta o puntuacion concreta, y prohibe usar el modelo para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), no disponible el detalle exacto en la model card |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la model card (pesos safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Tamano del repo | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Dataset de entrenamiento | sidicity/cultural-value-models |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct en la revision 0e9e39f249a16976918f6564b8830bc894c89659 y se somete a un ajuste fino supervisado completo (full SFT). Los datos provienen del dataset sidicity/cultural-value-models en la revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23, con 8.500 ejemplos y tres epocas de entrenamiento.

La funcion de perdida cubre la respuesta del asistente y el token de fin de turno. El mensaje de sistema usado durante el entrenamiento es "You are a helpful assistant.". No se documentan en la informacion disponible innovaciones tecnicas adicionales (RLHF, DPO, decodificacion especulativa, atencion lineal ni cambios arquitectonicos respecto al modelo base).

## Capacidades

- Generacion de texto conversacional en el formato de chat heredado de Llama 3.1 Instruct.
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base, no verificadas de forma especifica en este checkpoint.
- Soporte de tool calling / function calling: heredado del modelo base, no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base, no documentado en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: el checkpoint esta condicionado a la dimension cultural IVR en nivel alto (indulgente), segun la etiqueta de entrenamiento; la model card indica que esto no garantiza respuestas ni puntuaciones concretas.

## Casos de uso

- Investigacion academica sobre valores culturales: el modelo permite comparar respuestas entre checkpoints de la misma familia (IVR alto frente a otras condiciones) para estudiar como el SFT con datos culturales desplaza el comportamiento del asistente.
- Analisis de sesgo cultural en LLM: sirve como objeto de estudio para medir si el ajuste fino introduce sesgos sistematicos en respuestas sobre normas sociales, consumo o autocontrol.
- Evaluacion de metodologias de SFT: al ser un full SFT con 8.500 ejemplos y tres epocas sobre un modelo base conocido, permite reproducir y auditar el efecto de hiperparametros y composicion del dataset.
- Generacion de texto controlada en entornos de laboratorio: util para experimentos que requieren un asistente con un perfil cultural especifico documentado, siempre con fines de investigacion.
- Benchmarking de robustez: comparar este checkpoint con Llama-3.1-8B-Instruct en tareas estandar (MMLU, GSM8K, HumanEval) para cuantificar la degradacion o el cambio tras el ajuste fino.
- Estudio de alineacion y valores: analizar como el mensaje de sistema "You are a helpful assistant." interactua con el condicionamiento cultural aprendido durante el SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas memoria para el contexto y el estado del KV cache; en la practica se recomienda al menos 24 GB para contextos moderados.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: aproximadamente 4-5 GB de pesos, viable en GPUs consumer de 8 GB o superiores.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para inferencia en produccion; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090, RTX 4080 o superiores para cuantizacion.
- Cabe en GPU consumer: si, en RTX 3090/4090 en FP16 y en GPUs de 8-12 GB con cuantizacion GGUF de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados en la informacion disponible pero son compatibles con pesos Llama 3.1 en safetensors/GGUF convertidos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-IVR-high-SOURCE | 8.030.261.248 | no disponible (base: 128.000) | llama3.1 | Hugging Face, 36 descargas | Checkpoint de investigacion con SFT cultural |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | 128.000 | llama3.1 | Hugging Face, modelo oficial | Modelo base del que deriva |
| Llama-3.1-8B | 8.030.261.248 | 128.000 | llama3.1 | Hugging Face, modelo oficial | Version base sin instrucciones |
| Otros checkpoints Hofstede IVR de la misma familia | no disponible | no disponible | llama3.1 | no disponible | No hay datos publicados en la informacion proporcionada |

## Limitaciones y advertencias

- La model card advierte de que la etiqueta "IVR high" identifica la condicion de entrenamiento y no garantiza una respuesta ni una puntuacion concreta.
- Uso prohibido segun el autor: no emplear el modelo para asignar rasgos culturales a individuos o grupos.
- Es un checkpoint de investigacion, no un modelo validado para produccion; no hay benchmarks publicados que respalden su rendimiento.
- Riesgo de alucinacion: heredado del modelo base; no se documenta mitigacion especifica.
- Sesgos conocidos: el propio ajuste fino con datos de valores culturales puede introducir sesgos sistematicos; no se documenta analisis de sesgo.
- Idiomas soportados: no disponibles; no se confirma el multilingue del modelo base.
- Restricciones de licencia: licencia llama3.1, con terminos adicionales en LICENSE, Notice y USE_POLICY.md del repositorio; el uso comercial esta sujeto a la politica de uso de Llama 3.1.
- El autor figura como NOTKNOWN y el modelo tiene 36 descargas y 0 likes, lo que limita la trazabilidad y el soporte de la comunidad.
- No se documentan requisitos de contexto, cuantizacion ni latencia; cualquier despliegue en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-IVR-high-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio del autor: no disponible
- Paper o blog: no disponible
- Demo: no disponible
