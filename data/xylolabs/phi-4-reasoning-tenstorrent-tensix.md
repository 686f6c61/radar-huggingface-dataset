# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix es una versión cuantizada del modelo microsoft/Phi-4-reasoning, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. Lo publica Xylolabs, un laboratorio que desarrolla herramientas de cuantización de punto flotante por bloques (block floating point, BFP) orientadas a hardware de inferencia alternativo al ecosistema GPU tradicional. El problema que resuelve es la falta de pesos optimizados para las NPU Tensix, cuyos formatos nativos (bfloat4_b y bfloat8_b) no coinciden con los de las GPU convencionales.

El modelo hereda la arquitectura y capacidades del Phi-4-reasoning original de Microsoft, un transformer denso orientado a razonamiento con modo de pensamiento explícito. Xylolabs aplica una cuantización selectiva: las capas MLP se almacenan en bfloat4_b, las capas de atención en bfloat8_b y el resto de parámetros permanecen en bf16. El resultado es un paquete de aproximadamente 11 GB empaquetado, frente a los 29,3 GB del repositorio completo, con una divergencia media de KL de 0,015808 respecto a la referencia BF16 medida sobre 14.528 posiciones de texto en inglés y coreano.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos de razonamiento de tamaño medio en hardware no-GPU con pérdida de calidad acotada y medible. La licencia MIT del modelo base facilita su uso comercial, y el código de empaquetado se publica bajo Apache-2.0, lo que rebaja las barreras para reproducir el proceso en otras arquitecturas Tensix.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/Phi-4-reasoning) |
| Parámetros totales | no disponible en la información proporcionada |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); formato BFP4 propietario de Tenstorrent |
| Idiomas soportados | inglés (declarado); la evaluación de KL incluye coreano |
| Licencia | MIT |
| Formato de pesos | safetensors con metadatos de cuantización (quant4.json, model.safetensors.index.json); compatible con ttnn |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning, es un transformer denso entrenado por Microsoft con un pipeline de post-entrenamiento orientado a razonamiento, que incluye datos de instrucciones y preferencias. La model card de esta versión cuantizada no detalla el número de tokens de entrenamiento ni la composición del dataset, por lo que esos datos deben consultarse en la ficha del modelo original.

La innovación técnica de esta publicación no está en el entrenamiento, sino en el proceso de cuantización. Xylolabs emplea una técnica de block floating point con GPTQ (tensix-bfp-gptq v0.1.0) que asigna distintos formatos según el tipo de capa: las proyecciones MLP usan bfloat4_b, las proyecciones de atención usan bfloat8_b y el resto de pesos se mantienen en bf16. El repositorio incluye scripts de empaquetado (pack_tensix.py) y verificación (verify_grid.py) que permiten reconstruir y validar los tensores en un dispositivo Tensix real mediante ttnn, con comprobación de round-trip exacto entre el tensor empaquetado y su versión en torch. La model card indica que el modelo escribe un bloque de pensamiento antes de responder, comportamiento heredado del Phi-4-reasoning original.

## Capacidades

- Generación de texto con razonamiento explícito: produce un bloque de pensamiento previo a la respuesta final, útil para tareas de lógica y matemáticas.
- Razonamiento multi-paso: adecuado para problemas que requieren descomposición y verificación intermedia.
- Generación de código y matemáticas: capacidades heredadas del modelo base de Microsoft.
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta versión cuantizada.
- Capacidades multilingües: declarado únicamente inglés; la evaluación de KL incluye coreano, pero no se garantiza calidad de generación en ese idioma.
- Sin capacidades de visión ni audio en la información disponible.

## Casos de uso

- Razonamiento asistido en entornos con NPU Tenstorrent: el modelo permite desplegar un LLM de razonamiento en hardware Tensix sin GPU, aprovechando los formatos nativos bfloat4_b y bfloat8_b para reducir el consumo de memoria DRAM.
- Generación de explicaciones paso a paso en documentación técnica: el bloque de pensamiento previo a la respuesta facilita auditar el razonamiento del modelo en tareas de análisis.
- Prototipado de pipelines de razonamiento en laboratorios con aceleradores Tenstorrent: los scripts pack_tensix.py y verify_grid.py permiten validar la integridad de los pesos antes de integrarlos en producción.
- Evaluación comparativa de cuantización BFP frente a BF16: la métrica de KL publicada (0,015808 sobre 14.528 posiciones) sirve como referencia para medir el impacto de la cuantización en otras variantes.
- Investigación en eficiencia de hardware: el paquete de 11 GB frente a los 29,3 GB del repositorio completo permite estudiar el compromiso entre tamaño, latencia y calidad en NPU.
- Educación e investigación sobre formatos block floating point: el código Apache-2.0 y los ejemplos de empaquetado sirven para formar a ingenieros en cuantización para hardware no convencional.
- Despliegue de bajo consumo en entornos edge con Tenstorrent: la reducción de huella de memoria facilita escenarios con restricciones de DRAM.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media respecto a BF16, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Métrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,015808 |
| Corpus de evaluación | 14.528 posiciones (WikiText-2 test + Wikipedia en coreano) |
| Tamaño empaquetado | 11,034 GB |
| Tamaño del repositorio completo | 29,3 GB |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para DRAM de NPU Tensix, no para VRAM de GPU.
- GPU recomendadas: no aplica; el formato BFP4 es específico de Tenstorrent Tensix. La carga en transformers con dtype bfloat16 requiere memoria suficiente para el modelo en bf16, pero los pesos cuantizados están pensados para ttnn.
- ¿Cabe en GPU consumer? No en su formato nativo; la versión bf16 podría cargarse en GPU con suficiente memoria, pero no es el objetivo del paquete.
- Opciones de despliegue: ttnn (Tenstorrent), transformers con AutoModelForCausalLM para inspección, scripts pack_tensix.py y verify_grid.py del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix | no disponible | no disponible | MIT | Tenstorrent Tensix | Hugging Face |
| microsoft/Phi-4-reasoning | no disponible | no disponible | MIT | GPU convencionales | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning (GPTQ, AWQ, GGUF) | no disponible | no disponible | MIT | GPU / CPU | Hugging Face |

La comparativa con alternativas de la misma categoría (cuantizaciones para GPU) no está detallada en la información proporcionada. La diferencia principal frente al modelo base es el hardware objetivo y el formato de cuantización, no la arquitectura.

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible (KL 0,015808) respecto a BF16; en tareas sensibles puede degradar la calidad frente al modelo original.
- El formato BFP4 es específico de Tenstorrent Tensix; no es portable a GPU ni CPU sin conversión.
- Idioma declarado únicamente inglés; el rendimiento en otros idiomas no está garantizado pese a la evaluación con texto coreano.
- Riesgo de alucinación inherente a los modelos de razonamiento, especialmente en el bloque de pensamiento, que puede contener pasos incorrectos.
- Sesgos del modelo base no documentados en esta ficha; deben consultarse en la model card de microsoft/Phi-4-reasoning.
- La licencia MIT permite uso comercial, pero el código de empaquetado (pack_tensix.py, verify_grid.py) está bajo Apache-2.0 y requiere cumplir ambas licencias.
- El repositorio tiene pocas descargas (154) y ningún like, lo que sugiere validación comunitaria limitada.
- No se proporcionan datos de benchmarks estándar, por lo que la comparación de calidad con el modelo base es solo por KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/NOTICE
- CODE_LICENSE: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix/blob/main/CODE_LICENSE
