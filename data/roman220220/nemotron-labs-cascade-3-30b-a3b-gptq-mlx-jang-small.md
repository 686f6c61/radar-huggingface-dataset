# roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small

## Resumen

Nemotron-Labs Cascade-3 30B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por NVIDIA, orientado a programación agéntica: ingeniería de software, uso de terminal y llamadas a herramientas. El modelo combina capas Mamba, capas de atención y capas de expertos, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, y admite hasta 1 millón de tokens de contexto. Es un modelo solo de texto.

La ficha corresponde a una conversión cuantizada de terceros: roman220220 ha aplicado cuantización GPTQ con bits por componente (denominada JANG) y la ha convertido al formato MLX para su ejecución en Apple Silicon. El resultado ocupa 16,7 GB de pesos y está pensado para Macs con 24 GB de memoria unificada, aunque el propio autor advierte de que el margen es ajustado y recomienda una build alternativa de 22 GB si el equipo lo permite.

Su relevancia radica en que permite ejecutar localmente un MoE de 30B con contexto muy largo en hardware de consumo de Apple, a cambio de una pérdida de calidad medible (aumento de perplejidad de en torno al 7-8 % frente al modelo en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + atención + mezcla de expertos (tipo `nemotron_h`) |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | Hasta 1M tokens (modelo base) |
| Tipos de cuantizacion | GPTQ con bits por componente (JANG), grupo de 64: atención, expertos compartidos y cabeza de salida a 8 bits; capas Mamba y embeddings a 6 bits; expertos enrutados up/down a 4/3 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (etiquetada como `other`) |
| Formato de pesos | MLX (`safetensors`), librería `mlx` |
| Tamano del repositorio | 16,8 GB (pesos: 16,7 GB) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que intercala capas Mamba (modelo de espacio de estados), capas de atención y capas de expertos en una configuración MoE. Con 30B parámetros totales y unos 3B activos por token, el coste de inferencia por token es comparable al de un modelo denso de 3B, mientras que la capacidad representacional se acerca a la de un modelo de 30B. El contexto máximo declarado es de 1M tokens, lo que lo hace adecuado para tareas sobre repositorios completos o sesiones largas de agente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización de esta ficha se realizó con GPTQ y asignación de bits por componente (JANG) con grupo de 64, calibrada con 64 secuencias de 512 tokens (mitad de wikitext-2 de entrenamiento, mitad código Python). La cabeza de salida y los embeddings usan redondeo simple. El pipeline de cuantización está publicado en el repositorio `quant-ternary` del autor.

## Capacidades

- Generación de texto en modo conversacional.
- Razonamiento con modo de pensamiento: el modelo piensa antes de responder y puede desactivarse pasando `enable_thinking: false` en `chat_template_kwargs`.
- Programación agéntica: ingeniería de software, uso de terminal y llamadas a herramientas (tool use), según la descripción del modelo base.
- Soporte de tool calling / function calling (etiquetado como `tool-use`).
- Contexto de hasta 1M tokens en el modelo base, útil para agentes multi-paso y repositorios grandes.
- Modelo solo de texto: no hay capacidades de visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación local en macOS: el modelo puede analizar repositorios, proponer parches y ejecutar comandos de terminal mediante tool calling, con la ventaja de que todo el procesamiento ocurre en el equipo del desarrollador sin enviar código a servicios externos.
- Asistente de refactorización con contexto largo: gracias al contexto de hasta 1M tokens del modelo base, puede cargar varios ficheros de un proyecto y razonar sobre dependencias entre ellos en una sola sesión.
- Automatización de tareas de terminal: integrado como agente que interpreta instrucciones en lenguaje natural y genera llamadas a herramientas para operaciones de shell, adecuado por su entrenamiento específico en uso de terminal.
- Chat técnico con API compatible con OpenAI: mediante `mlx_lm.server` se expone un endpoint local que puede conectarse a clientes existentes, útil para prototipos y pruebas sin coste de API.
- Revisión de código y detección de errores: el autor verificó que la build corrige un error off-by-one, lo que indica capacidad para tareas de depuración acotadas; encaja en pipelines de revisión previa a commit.
- Educación y experimentación con MoE cuantizados: sirve para estudiar el impacto de la cuantización por componentes en un MoE de 30B, con métricas de perplejidad y KL publicadas frente al BF16.
- Asistente personal offline en Apple Silicon: para usuarios que priorizan privacidad, la build cabe en Macs de 24 GB y no requiere conexión a red.

## Benchmarks y rendimiento

El autor publica métricas de degradación de la cuantización frente al modelo BF16 en MLX, medidas sobre 20 × 512 tokens de wikitext-2 test y de código de la biblioteca estándar de Python:

| Texto | PPL BF16 | PPL esta build | KL | Mismo token top |
|---|---|---|---|---|
| wikitext | 6,404 | 6,904 (+7,8 %) | 0,153 | 82,5 % |
| código | 3,742 | 4,019 (+7,4 %) | 0,124 | 88,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta build cuantizada. Las puntuaciones de NVIDIA corresponden al modelo en BF16. El autor indica que no se ha medido la velocidad en Mac. Como prueba de humo, la build resolvió dos problemas aritméticos pequeños, corrigió un error off-by-one e hizo una llamada a herramienta correcta.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 16,7 GB; en un Mac de 24 GB el margen es ajustado, por lo que se recomienda cerrar aplicaciones y mantener el contexto corto.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada. No hay builds para CUDA en esta ficha; para GGUF existen builds de la comunidad del mismo modelo base.
- Cabe en GPU de consumo: sí, en Macs de 24 GB o superiores; no está pensado para GPUs NVIDIA de consumo en este formato.
- Despliegue: `mlx-lm` (`mlx_lm.server`) y la aplicación LLMTray para macOS, que ofrece API compatible con OpenAI. No aplica vLLM, TGI ni llama.cpp para este formato MLX.
- Latencia y throughput: no medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Esta build (Cascade-3 30B-A3B JANG small) | 30B totales / ~3B activos | Hasta 1M (base) | GPTQ JANG 3-8 bits, 16,7 GB | OpenMDW 1.1 | MLX |
| Cascade-3 30B-A3B JANG (build de 22 GB) | 30B totales / ~3B activos | Hasta 1M (base) | GPTQ JANG, 22 GB | OpenMDW 1.1 | MLX |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B totales / ~3B activos | Hasta 1M | BF16 | OpenMDW 1.1 | Safetensors |

La build de 22 GB del mismo autor reduce la pérdida de calidad respecto a esta build de 17 GB; el modelo BF16 es la referencia de calidad pero no cabe en Macs de 24 GB. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible: la perplejidad aumenta un 7,8 % en wikitext y un 7,4 % en código frente al BF16, con una coincidencia del token top del 82,5 % y 88,0 % respectivamente. El autor recomienda la build de 22 GB si el equipo lo permite.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación para esta build; al ser una cuantización agresiva (expertos enrutados a 3-4 bits), el riesgo puede ser mayor que en el modelo original.
- Contexto: aunque el modelo base admite hasta 1M tokens, en un Mac de 24 GB el margen de memoria es muy reducido y el contexto práctico será mucho menor.
- Idiomas: no se especifican los idiomas soportados; no hay garantía de buen rendimiento en castellano.
- Licencia: OpenMDW 1.1, la misma del modelo base; es responsabilidad del usuario verificar las condiciones de uso comercial y cumplir con los términos del modelo original.
- Garantía: el repositorio es una conversión de terceros proporcionada "tal cual", sin garantía; IPSupport LLC no entrenó el modelo y no se responsabiliza de sus salidas.
- Rendimiento en producción: no se ha medido la velocidad de inferencia en Mac; las pruebas realizadas son una prueba de humo, no una evaluación exhaustiva.
- Requiere código personalizado (`custom_code`) y la librería `mlx`; no es directamente portable a otros runtimes sin reconversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build alternativa de 22 GB: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang
- Builds GGUF de la comunidad: https://huggingface.co/models?other=base_model:quantized:nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Pipeline de cuantización: https://github.com/rromenskyi/quant-ternary/tree/main/nemotron-extreme-quant
- LLMTray (aplicación macOS): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
