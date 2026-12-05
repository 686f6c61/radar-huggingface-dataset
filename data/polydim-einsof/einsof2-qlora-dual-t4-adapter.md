# Polydim-Einsof/einsof2-qlora-dual-t4-adapter

## Resumen

Einsof2-qlora-dual-t4-adapter es un adaptador PEFT de tipo LoRA (rango 16, alpha 32) entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Polydim-Einsof. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación que se cargan junto al modelo base de 1.500 millones de parámetros de Alibaba Qwen. El adaptador se almacena íntegramente en `torch.float32` y emplea técnicas de retracción polar de Stiefel de orden 4 en FP64 durante el entrenamiento, según declara el autor en la model card.

El modelo resuelve el problema de adaptar un LLM pequeño a un dominio o comportamiento específico sin reentrenar el modelo base completo, reduciendo el coste computacional. Según la documentación, se entrenó en GPUs T4 (Turing sm_75), lo que lo hace accesible en hardware consumer y de gama media. El repositorio incluye además un paquete Python (`qlora_2027_core/`) con módulos de retracción riemanniana, proyección de impedancia Procrustes y un hook de activación para preservar la plantilla de chat.

La relevancia actual del adaptador reside en su enfoque técnico poco habitual: control de isometría de Stiefel, preservación de energía de Frobenius y una compuerta de verdad de un solo token (`<|cag_truth|>`, token_id 151667). No obstante, la información pública disponible es escasa, no hay benchmarks publicados y los idiomas soportados no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base) + adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible; el adaptador se almacena en float32, el base puede cargarse en float16/bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), con paquete Python `qlora_2027_core/` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar. La innovación declarada por el autor es el uso de retracción polar de Stiefel de orden 4 en precisión FP64 durante el entrenamiento, con el objetivo de eliminar el suelo de redondeo de bfloat16. La model card reporta un defecto máximo de isometría de Stiefel en FP32 de 4,62e-08 (cota ≤ 1,0e-5) y un defecto de proyección polar Horner en FP64 de 8,88e-16 (cota ≤ 1,0e-15), además de una deriva de energía de adaptación de Frobenius inferior al 0,01%.

El adaptador contiene 392 tensores entrenables, de los cuales 196 son factores de proyección `lora_B`. El entrenamiento se realizó en GPUs T4 (Turing sm_75) según el módulo `training/einsof_qlora_2027_trainer.py`. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se detalla la innovación de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento y matemáticas básicas propias de un modelo de 1.500 millones de parámetros.
- Generación de código y soporte de tool calling heredados del base (Qwen2.5-Instruct incluye soporte de function calling).
- Compuerta de verdad de un solo token (`<|cag_truth|>`, token_id 151667) para señalización de cierre o verificación.
- Preservación de la plantilla de chat nativa mediante el hook `cag_activation_hook.py`.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo thinking.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: al ser un adaptador LoRA sobre un base de 1,5B, permite iterar sobre el comportamiento del modelo sin reentrenar el base completo, con un repo de solo 0,2 GB.
- Investigación en entrenamiento riemanniano: el paquete `qlora_2027_core/` con retracción de Stiefel y proyección Procrustes sirve como referencia reproducible para estudiar estabilidad numérica en LoRA.
- Despliegue en hardware limitado: el base de 1,5B en cuantización de 4 bits cabe en GPUs consumer de 6-8 GB, y el adaptador añade una sobrecarga mínima.
- Experimentación con compuertas de verdad: el token `<|cag_truth|>` permite implementar mecanismos de verificación o cierre controlado en pipelines de generación.
- Fine-tuning de dominio sobre Qwen2.5-1.5B: el adaptador sirve como plantilla para aplicar QLoRA con control de isometría en tareas específicas.
- Educación y demos: el reducido tamaño del repo y la licencia Apache 2.0 facilitan su uso en entornos docentes y pruebas de concepto.
- Integración en pipelines de CI/CD para evaluación de adaptadores PEFT: el formato safetensors y la librería `peft` permiten cargarlo con `PeftModel.from_pretrained`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-1.5B-Instruct en float16 requiere aproximadamente 3 GB; en cuantización de 4 bits, alrededor de 1-1,5 GB. El adaptador añade una sobrecarga mínima (repo de 0,2 GB en float32).
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060/4060, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: sí, en GPUs con 6-8 GB de VRAM o más, especialmente con cuantización.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), vLLM y TGI para servir el base con el adaptador fusionado, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| einsof2-qlora-dual-t4-adapter | 1,5B (base) + LoRA r16 | no disponible | apache-2.0 | PEFT safetensors | Adaptador con técnicas riemannianas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | apache-2.0 | safetensors, GGUF | Modelo base, sin adaptador |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community | safetensors, GGUF | Alternativa de tamaño similar |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | apache-2.0 | safetensors, GGUF | Alternativa pequeña de Hugging Face |

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan verificar la calidad del adaptador frente al base o a alternativas.
- El adaptador se almacena en float32, lo que puede requerir conversión explícita para servir en float16/bfloat16.
- La model card incluye terminología muy específica (Stiefel, Procrustes, CAG truth gate) sin validación externa ni paper asociado; conviene tratar las afirmaciones como no verificadas de forma independiente.
- Riesgo de alucinación inherente a un modelo de 1,5B, especialmente en tareas de razonamiento complejo.
- Idiomas soportados no declarados; el comportamiento multilingüe depende del base Qwen2.5, que cubre principalmente inglés y chino.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen2.5-1.5B-Instruct (Apache 2.0).
- El token especial `<|cag_truth|>` (token_id 151667) requiere que el tokenizador del adaptador se cargue correctamente; de lo contrario, la compuerta de verdad no funcionará.
- Fecha de creación declarada como 2026-11-15, posterior a la fecha actual de muchos entornos; verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-qlora-dual-t4-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- Documentación Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
