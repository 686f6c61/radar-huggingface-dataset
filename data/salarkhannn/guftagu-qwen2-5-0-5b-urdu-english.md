# salarkhannn/Guftagu-Qwen2.5-0.5B-Urdu-English

## Resumen

Guftagu (گفتگو) es un ajuste fino en dos etapas del modelo base Qwen/Qwen2.5-0.5B, desarrollado por el usuario salarkhannn en el contexto de un curso privado. El objetivo es dotar a un modelo de 0,5 mil millones de parametros de capacidades bilingues urdu-ingles mediante dos adaptadores LoRA secuenciales: un primer adaptador de continuacion de preentrenamiento (CPT) sobre texto en urdu e ingles, y un segundo adaptador de ajuste supervisado (SFT) con instrucciones en formato ChatML.

El modelo es relevante como ejemplo de flujo de trabajo LoRA en dos fases sobre un modelo pequeno, no como alternativa de produccion. Su licencia no esta disponible, el autor lo restringe explicitamente a demostraciones de curso y advierte de una fiabilidad factica limitada. El repositorio ocupa 1,2 GB e incluye pesos en formato PEFT/safetensors, no pesos fusionados listos para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B) con adaptadores LoRA secuenciales sobre PEFT |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen como adaptadores PEFT en safetensors; el modelo base permite cuantizacion, pero no se documenta) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptadores LoRA PEFT, dos carpetas: `cpt` y `sft`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parametros, y le aplica dos adaptadores LoRA de forma secuencial. El primer adaptador (CPT) se entrena sobre 4 millones de tokens en urdu (procedentes de una coleccion propia de la asignacion 1) y 1 millon de tokens en ingles (Wikipedia via Wikimedia, `20231101.en`). El checkpoint seleccionado corresponde a una mezcla 80 % urdu / 20 % ingles, elegido por perplejidad de validacion frente a una mezcla 70 % urdu.

El segundo adaptador (SFT) se aplica sobre el modelo ya fusionado con el primero y se entrena con 4.000 ejemplos equilibrados de Urdu-Instruct y Dolly (databricks-dolly-15k), con prompts en formato ChatML. En esta etapa se supervisa el token nativo de fin de texto del base (151643) tras la respuesta. El modelo Instruct oficial de Qwen2.5-0.5B se usa unicamente para el tokenizer y la plantilla de chat. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto bilingue urdu-ingles tras el ajuste en dos fases.
- Seguimiento de instrucciones basicas en formato ChatML, aprendido de Urdu-Instruct y Dolly.
- Continuacion de texto en ambos idiomas gracias a la etapa CPT.
- Capacidad de respuesta en contextos de conversacion cortos (formato de chat).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Demostracion academica de ajuste LoRA en dos etapas: el modelo sirve para ilustrar el flujo CPT + SFT con PEFT y fusion de adaptadores en un curso, tal como indica el autor.
- Experimento de bajo coste en urdu: al partir de un modelo de 0,5B, permite probar tecnicas de adaptacion bilingue en GPU consumer sin grandes recursos.
- Generacion de texto exploratoria en urdu e ingles para evaluar perplejidad y cobertura idiomatica en tareas de continuacion.
- Prototipado de chatbots en formato ChatML: se puede usar como base para validar plantillas de chat antes de escalar a modelos mayores.
- Evaluacion de la seleccion de mezcla de datos (80/20 urdu-ingles): util para comparar decisiones de entrenamiento frente a otras mezclas.
- Base para investigacion sobre fallos de cambio de idioma y repeticion de frases en modelos pequenos ajustados con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona que la seleccion del checkpoint se hizo por perplejidad de validacion (80 % urdu frente a 70 % urdu), sin cifras publicadas.

## Requisitos de hardware

- El modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de VRAM; los adaptadores LoRA anaden una cantidad marginal.
- El autor indica que la evaluacion se realizo en FP16 sobre una Tesla T4, GPU que puede alojar el modelo sin problema.
- Cabe en cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) e incluso en CPU con FP32, aunque el autor advierte de que la fusion en CPU puede cambiar los tokens generados.
- Despliegue: PEFT + Transformers (versiones documentadas 4.57.3 y 0.17.1), con fusion de adaptadores mediante `merge_and_unload()`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Guftagu-Qwen2.5-0.5B-Urdu-English | 0,5B + LoRA | No disponible | No disponible | Repositorio HF (0 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible en esta ficha | No disponible | Modelo base publico en HF |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | No disponible | Modelo Instruct publico en HF |

La comparativa se limita al linaje directo del modelo, ya que las alternativas publicas de misma categoria y bilingues urdu-ingles no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de fiabilidad factica limitada, posibilidad de repetir frases, producir detalles no respaldados y cambiar de idioma.
- Licencia no disponible: no se puede determinar si se permite uso comercial o redistribucion.
- El autor restringe el uso a demostraciones de curso y prohibe redistribuir la coleccion fuente.
- Requiere una cuenta con acceso de lectura al repositorio y versiones especificas de Transformers (4.57.3) y PEFT (0.17.1).
- La fusion de adaptadores en CPU con FP32 puede alterar los tokens generados respecto a la evaluacion en FP16.
- El modelo es muy pequeno (0,5B) y no se han publicado benchmarks que respalden su rendimiento en tareas reales.
- Riesgo de sesgos y errores de alucinacion inherentes al tamano y a los datos de entrenamiento no documentados en detalle.

## Enlaces

- Hugging Face: https://huggingface.co/salarkhannn/Guftagu-Qwen2.5-0.5B-Urdu-English
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo Instruct (tokenizer y plantilla): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset Urdu-Instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
