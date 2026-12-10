# Raasa/Qwen2.5-Coder-1.5B-Instruct-int4mix-coder15_tpot-f09

## Resumen

El modelo `Raasa/Qwen2.5-Coder-1.5B-Instruct-int4mix-coder15_tpot-f09` es una cuantización de precisión mixta int4 (int4mix) del modelo Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario Raasa en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado que aplica una técnica de cuantización mixta con kernels TinyGEMM sobre los pesos originales de Alibaba Qwen, con el objetivo de reducir el peso en memoria y acelerar la inferencia en hardware modesto.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes, fue creado y actualizado el mismo día (10 de diciembre de 2026) y está sujeto a acceso restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de descargarlo. Además, el número de parámetros reportado por safetensors (909.088.256) no coincide con el del modelo base (1.500 millones), lo que sugiere que el recuento refleja los pesos empaquetados en int4 y no los parámetros lógicos.

A pesar de estas limitaciones, el modelo base Qwen2.5-Coder-1.5B-Instruct es un transformer decoder-only de Alibaba con licencia Apache 2.0, orientado a generación de código y conversación, por lo que esta cuantización puede resultar útil para despliegues en entornos con poca VRAM. La información disponible sobre el proceso de cuantización, los idiomas y los benchmarks es escasa, y se indica explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos cuantizados en precisión mixta int4 con kernels TinyGEMM |
| Parametros totales | 909.088.256 (según safetensors; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | int4 mixta (int4mix), con etiqueta 8-bit en los tags; no se detalla la mezcla exacta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código personalizado (custom_code) y compatible con text-generation-inference |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de Alibaba Qwen entrenado sobre datos de código y texto general, con ajuste por instrucciones. Esta versión concreta no ha sido reentrenada: se trata de una cuantización de precisión mixta int4 (int4mix) que empaqueta los pesos en 4 bits con kernels TinyGEMM, lo que reduce el tamaño del repositorio a 1,2 GB frente a los aproximadamente 3 GB del modelo en fp16. El autor no documenta en la información disponible el número de tokens de calibración, la composición del dataset ni si se aplicó RLHF o DPO adicional.

La innovación técnica se limita a la cuantización mixta: los tags indican int4, mixed-precision y tinygemm, y el nombre del repositorio incluye el sufijo `coder15_tpot-f09`, que sugiere una configuración de optimización de throughput (tokens por segundo) con un factor de calibración 0,09, aunque el autor no explica su significado. No hay información sobre decodificación especulativa, atención lineal ni otras modificaciones arquitectónicas.

## Capacidades

- Generación de texto y código: hereda del modelo base Qwen2.5-Coder-1.5B-Instruct la capacidad de completar, explicar y refactorizar código en múltiples lenguajes.
- Razonamiento y matemáticas: el modelo base está entrenado para tareas de razonamiento moderado y resolución de problemas matemáticos básicos.
- Conversación multi-turno: etiquetado como conversational, soporta diálogos con rol de sistema, usuario y asistente.
- Tool calling / function calling: el modelo base Qwen2.5-Coder-Instruct soporta function calling, aunque no se detalla si la cuantización preserva esta capacidad.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: no se documentan modos de pensamiento (thinking), visión ni audio en esta versión cuantizada.

## Casos de uso

- Autocompletado de código en editores locales: el modelo puede integrarse en plugins de VS Code o Neovim mediante llama.cpp u Ollama, aprovechando su reducido tamaño (1,2 GB) para sugerencias en tiempo real sin GPU dedicada.
- Asistente de refactorización en CI/CD: se puede invocar desde pipelines para revisar diffs y proponer cambios, gracias a su formato conversacional y a la compatibilidad con text-generation-inference.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede producir casos de prueba en Python, JavaScript o Java, tarea para la que el modelo base está específicamente entrenado.
- Chatbot de soporte técnico para desarrolladores: con contexto conversacional, puede responder dudas sobre APIs y errores de compilación en entornos con recursos limitados.
- Despliegue en dispositivos de borde: al ocupar 1,2 GB en int4, cabe en GPUs de 4-6 GB de VRAM o incluso en CPU con llama.cpp, lo que permite inferencia offline en portátiles.
- Prototipado rápido de agentes: su soporte de tool calling (heredado del base) permite construir agentes sencillos que consulten APIs o ejecuten comandos en entornos de prueba.
- Educación y experimentación: útil para investigadores que quieran estudiar el efecto de la cuantización int4mix en tareas de código sin necesidad de hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en int4, incluyendo overhead de activaciones y caché KV para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB, A100 40 GB, H100 80 GB; el modelo es lo suficientemente pequeño para cualquier GPU moderna.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: transformers con custom_code, text-generation-inference (TGI), llama.cpp (previa conversión a GGUF), Ollama (si se publica un GGUF derivado), vLLM (requiere verificar compatibilidad con los kernels TinyGEMM).
- Latencia y throughput estimados: no disponibles; el sufijo `tpot-f09` sugiere una optimización de tokens por segundo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raasa/Qwen2.5-Coder-1.5B-Instruct-int4mix-coder15_tpot-f09 | 909 M (empaquetados int4) | No disponible | Apache 2.0 | Gated, 0 descargas |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Público, ampliamente usado |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7.000 M | 32.768 tokens | Apache 2.0 | Público |
| deepseek-ai/DeepSeek-Coder-1.3B-Instruct | 1.300 M | 16.384 tokens | DeepSeek License | Público |

La comparación se basa en datos públicos de los modelos base; no hay benchmarks de esta cuantización concreta que permitan evaluar la pérdida de rendimiento frente al original.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede retrasar su uso en producción.
- Sin validación comunitaria: cero descargas y cero likes; no hay evidencia de que la cuantización haya sido evaluada por terceros.
- Posible pérdida de precisión: la cuantización int4mix puede degradar la calidad en tareas de código complejas o razonamiento matemático frente al modelo base en fp16.
- Recuento de parámetros inconsistente: los 909 M reportados por safetensors no coinciden con los 1.500 M del base, lo que dificulta estimar el rendimiento real.
- Idiomas no documentados: no se especifica qué idiomas soporta la versión cuantizada.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar código o APIs inexistentes, especialmente en contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base y de los kernels TinyGEMM.
- Sin benchmarks publicados: no hay datos que confirmen que la optimización `tpot-f09` mejore el throughput en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/Raasa/Qwen2.5-Coder-1.5B-Instruct-int4mix-coder15_tpot-f09
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Blog de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder/
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
