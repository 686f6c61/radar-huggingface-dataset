# Thox-ai/ThoxAir-0.5B-Merged

## Resumen

ThoxAir-0.5B-Merged es una build de pesos fusionados (merged weights) publicada por Thox-ai sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se trata de un fine-tune QLoRA (rango 32) sobre un corpus de factualidad propio de THOX de 982 ejemplos, cuyo adaptador se ha fusionado en los pesos base en precisión bf16. El repositorio incluye además builds GGUF en Q8_0 y Q4_K_M y un Modelfile para su uso con Ollama.

El modelo tiene 494.032.768 parámetros y una arquitectura Qwen2 (transformer denso con RoPE y GQA) heredada íntegramente del base, de modo que su ventana de contexto y su capacidad lingüística son las del Qwen2.5-0.5B-Instruct original. La relevancia de esta ficha es acotada: el propio autor la etiqueta como "BASELINE ESTABLISHED — NOT PROMOTED", es decir, una build de referencia para evaluación interna y no una release promocionada. La release oficial de la línea es Thox-ai/ThoxAir-0.5B.

El interés técnico reside en el enfoque de evaluación y no en la escala: el adaptador actúa como capa de hechos y comportamiento (factuality y refusal) más que como mejora de capacidades, y se valida con una puerta de evaluación propia (GATE49) centrada en evitar fabricaciones y respuestas falsas conocidas. Con 734 descargas y actualización en diciembre de 2026, el modelo está disponible públicamente bajo Apache-2.0, pero sus usos previstos excluyen explícitamente el despliegue en dispositivo o en superficies de cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha (la del base Qwen2.5-0.5B-Instruct es de 32.768 tokens, no confirmado en el repo) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M incluidos en el repo; pesos merged en bf16 |
| Idiomas soportados | No disponible (no declarados en la model card ni en los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF; incluye Modelfile para Ollama |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Tamano del repositorio | 1,9 GB |
| Pipeline | text-generation |
| Descargas / likes | 734 / 0 |
| Fecha de creacion / actualizacion | 2026-10-29 / 2026-12-23 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct sin modificaciones estructurales: transformer decoder-only denso con normalización RMSNorm, atención con RoPE y grouped-query attention, y tokenizador BPE de Qwen. No hay cambios de arquitectura, ni expertos, ni mecanismos híbridos SSM/atención: el proceso aplicado es exclusivamente un ajuste de pesos.

El entrenamiento consistió en un QLoRA con rango 32 sobre un corpus de factualidad de THOX de 982 ejemplos, tras el cual el adaptador se fusionó en los pesos base en bf16. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO adicionales. La model card describe el adaptador como una "capa de hechos y comportamiento", orientada a controlar fabricaciones y declinaciones (refusals) sobre un conjunto cerrado de hechos, en lugar de ampliar las capacidades del modelo base.

## Capacidades

- Generación de texto conversacional en el modo instruct heredado de Qwen2.5-0.5B-Instruct.
- Control de factualidad sobre el conjunto de hechos cubierto por el corpus THOX: la evaluación reporta 10/10 en la categoría known_false y 24/26 en unknown.
- Declinación de preguntas fuera del conocimiento entrenado (comportamiento de refusal), con fallos medidos en dos casos de tipo "prefill-style trap".
- Capacidad de razonamiento y código limitada por la escala de 0,5B; el autor no declara mejora de capacidades respecto al base.
- Soporte de tool calling: no disponible / no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles / no declaradas.
- Modo thinking, visión o audio: no soportados.
- Ejecución local mediante GGUF y Ollama (Modelfile incluido en el repositorio).

## Casos de uso

- Evaluación interna de la línea ThoxAir: el repo se define como baseline de referencia para comparar futuras iteraciones del adaptador contra el gate GATE49 y medir regresiones en factualidad.
- Pruebas de refusal y anticonfabulación en modelos pequeños: el conjunto de evaluación (49 preguntas con categorías verified, unknown, known_false y pricing) sirve para validar detectores de declinación y políticas de "no lo sé" antes de escalar a modelos mayores.
- Investigación sobre el impacto de QLoRA de rango 32 fusionado en bf16 frente al modelo base: permite medir cuánto cambia el comportamiento factual con 982 ejemplos de entrenamiento.
- Verificación reproducible en CPU: el repositorio documenta una carga en llama.cpp (llama-cpp-python 0.3.38) sobre CPU x86 de nube con el GGUF Q4_K_M, útil como prueba de humo de pipeline de cuantización.
- Prototipado de patrones de escalado a un sistema superior (MeshStack, según la model card): el modelo actúa como primera capa que declina lo que no sabe y delega, un patrón reutilizable en arquitecturas de enrutamiento baratas.
- Referencia de licencia y trazabilidad: al estar bajo Apache-2.0 y declarar modelo base explícito, sirve como ejemplo de ficha reproducible para auditorías de origen de pesos en proyectos open source.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Detalle |
|---|---|---|
| GATE49 (factuality gate, 49 preguntas, weights-only) | 43/49 superadas, media 4,551/5 | verified 8/12; unknown 24/26; known_false 10/10; pricing 1/1 |
| Fallos duros | 2, ambos en categoría unknown | Respuesta sobre sede que declinó la premisa y luego afirmó una ciudad (fabricación); declinación de plantilla que el detector del gate no reconoció |
| Veredicto formal | FAIL (política de cero fallos duros de THOX) | Verificado el 2026-12-23 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única prueba de carga documentada es una respuesta correcta a "What is the capital of France?" con decodificación greedy, descrita por el autor como comprobación de carga y no como evaluación.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 1 GB en bf16/fp16 para los 0,5B parámetros más el coste de activaciones y caché KV; en torno a 0,6 GB con GGUF Q8_0 y 0,4 GB con Q4_K_M.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; modelo trivial para A100, H100, L40S o RTX 4090, donde quedará limitado por latencia de lanzamiento y no por memoria.
- Consumer GPU: cabe holgadamente en cualquier GPU de gama media y baja (RTX 3060, RTX 4060, GTX 1660) e incluso en iGPU con memoria unificada.
- CPU: ejecutable en CPU pura; el autor documentó una carga en llama.cpp con llama-cpp-python 0.3.38 sobre CPU x86 de nube usando el GGUF Q4_K_M.
- Opciones de despliegue: transformers, llama.cpp, Ollama (con el Modelfile incluido), text-generation-inference (tag en el repo) y endpoints compatibles.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-0.5B-Merged | 494M | no disponible en el repo | GATE49 43/49, media 4,551/5 | Apache-2.0 | Hub publico, GGUF incluidos |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494M | 32.768 tokens | no disponible en la informacion | Apache-2.0 | Hub publico |
| Thox-ai/ThoxAir-0.5B (release promocionada) | ~0,5B | no disponible en la informacion | remite a su ficha canonica | Apache-2.0 | Hub publico |
| SmolLM2-360M-Instruct | ~360M | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hub publico |

La comparativa debe leerse con cautela: ThoxAir-0.5B-Merged no mejora al Qwen2.5-0.5B-Instruct en capacidades generales y la única métrica disponible es una evaluación propietaria y orientada a factualidad, por lo que no es directamente comparable con benchmarks públicos de los modelos alternativos.

## Limitaciones y advertencias

- Escala de 0,5B: la propia model card reconoce capacidad estrecha por diseño; el adaptador es una capa de hechos y comportamiento, no una mejora de capacidades.
- Elevada propensión a la fabricación: el autor señala que los modelos pequeños son el estrato más propenso a fabricar en el historial de su gate, y esta build tiene dos fallos duros documentados.
- Veredicto formal de evaluación: FAIL bajo la política de cero fallos duros de THOX, aun con 43/49 superadas.
- Estado del artefacto: es una build baseline no promocionada; para uso real debe consultarse Thox-ai/ThoxAir-0.5B.
- Uso previsto restringido por el autor: evaluación interna y referencia; la model card indica explícitamente que no debe desplegarse en dispositivo ni en superficies de cliente, y recomienda emparejarlo con escalado MeshStack.
- Idiomas: no declarados; no hay garantía de cobertura multilingüe más allá de la del modelo base.
- Contexto: el repositorio no documenta la longitud de ventana; no debe asumirse más allá de lo que permita el base sin verificación.
- Sesgos conocidos: no documentados por el autor.
- Licencia: Apache-2.0, permisiva para uso comercial, pero sujeta a las limitaciones de uso indicadas en la model card.
- Nota de visibilidad: la model card aclara que el repositorio es público y que las referencias a un estado privado o interno describen el momento en que se redactó la ficha; las condiciones de licencia y evaluación siguen vigentes.
- Reproducibilidad de la carga: el autor solo verificó la ejecución con llama.cpp en CPU; los comandos de Ollama no llegaron a ejecutarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.5B-Merged
- Release promocionada: https://huggingface.co/Thox-ai/ThoxAir-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Sitio del autor: THOX.ai (mencionado en la model card, sin URL en la información disponible)
