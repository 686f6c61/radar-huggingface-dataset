# ZeroWw/Qwen4-35B-A3B-Uncensored-LoRA-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-LoRA-GGUF es un adaptador LoRA en formato GGUF publicado por el usuario ZeroWw sobre el modelo base unsloth/Qwen4-35B-A3B-GGUF. No se trata de un modelo completo, sino de un delta de pesos que debe aplicarse dinámicamente sobre la cuantización UD-IQ3_XXS del modelo original mediante la opción `--lora` de llama.cpp. El propósito declarado es eliminar los mecanismos de rechazo y moderación del modelo base (variante "uncensored"), manteniendo el resto de capacidades intactas.

El modelo subyacente, Qwen4-35B-A3B, es un transformer con arquitectura MoE (Mixture of Experts) de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura A3B. El adaptador pesa apenas 0,1 GB, lo que confirma que se trata exclusivamente del delta LoRA y no de pesos completos.

La relevancia de esta ficha es limitada pero concreta: sirve para desarrolladores que ya trabajan con el ecosistema Qwen4 y quieren evaluar un ajuste de alineación alternativo en local. La información publicada por el autor es mínima (sin licencia, sin idiomas, sin benchmarks, sin dataset de entrenamiento declarado), por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 34.531.328 (adaptador LoRA); el modelo base tiene ~35B totales |
| Parametros activos | ~3B en el modelo base (MoE, segun nomenclatura A3B) |
| Longitud de contexto | no disponible en la model card (los ejemplos de llama.cpp usan `-c 4096`) |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; el modelo base debe usarse en UD-IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (adaptador LoRA); el base en GGUF con cuantizacion UD-IQ3_XXS |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango que modifica los pesos del modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El autor no documenta el rango del LoRA, las capas objetivo ni el dataset utilizado para el ajuste "uncensored". Tampoco se especifica si el entrenamiento usó DPO, RLHF o simple fine-tuning supervisado sobre pares de instrucción-respuesta sin rechazo.

La única indicación técnica relevante es la compatibilidad estricta con la cuantización UD-IQ3_XXS del repositorio unsloth/Qwen4-35B-A3B-GGUF. El adaptador se aplica en tiempo de carga con llama.cpp mediante `--lora`, y los ejemplos del autor desactivan el modo de razonamiento con `--reasoning off` y usan plantilla Jinja (`--jinja`). No hay información sobre innovaciones técnicas adicionales, decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B, con la salvedad de que el LoRA puede alterar el comportamiento en dominios sensibles.
- Respuestas sin rechazo ante peticiones que el modelo base filtraría, que es el objetivo declarado del ajuste.
- Compatibilidad con el pipeline de llama.cpp: `llama-cli` y `llama-server` con soporte de plantilla Jinja y modo razonamiento desactivable.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo thinking: la model card menciona `--reasoning off`, lo que sugiere que el base soporta etiquetas think, pero el adaptador no documenta su efecto sobre ellas.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo base frente al adaptador "uncensored" sobre el mismo prompt permite estudiar qué comportamientos modifica un LoRA de desalineación y con qué magnitud.
- Evaluación de robustez de filtros: desplegar el adaptador en un entorno aislado para probar si los clasificadores de salida de una aplicación detectan contenido que el modelo base habría rechazado.
- Experimentación con llama.cpp en local: el adaptador es ligero (0,1 GB) y se carga junto al base UD-IQ3_XXS, lo que facilita probar variantes de alineación sin duplicar el coste de almacenamiento del modelo completo.
- Pruebas de regresión de prompts: verificar que la plantilla Jinja y el modo `--reasoning off` funcionan igual con y sin el LoRA antes de integrar el base en un pipeline.
- Docencia y divulgación: ilustrar cómo funciona un adaptador LoRA en formato GGUF y cómo se aplica en tiempo de carga con `--lora`, usando un caso real y reproducible.
- Benchmarking interno de calidad: medir la degradación o mejora en tareas neutras (resumen, código, matemáticas) al aplicar el adaptador, para decidir si el ajuste compromete capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,1 GB, pero requiere cargar el modelo base completo Qwen4-35B-A3B en UD-IQ3_XXS para funcionar.
- VRAM estimada para el base en UD-IQ3_XXS: no disponible con precisión; una cuantización IQ3 de un MoE de ~35B totales suele requerir del orden de 15-18 GB, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Los ejemplos del autor usan `-ngl 0`, es decir, inferencia en CPU.
- Cabe en GPU de consumo: no confirmado; depende del tamaño real de la cuantización UD-IQ3_XXS, no documentado aquí.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con `--lora` y `--jinja`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El ejemplo usa `-t 4` (4 hilos de CPU), lo que sugiere un escenario de prueba, no de producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ZeroWw/Qwen4-35B-A3B-Uncensored-LoRA-GGUF | LoRA sobre ~35B (MoE, ~3B activos) | no disponible | GGUF (LoRA) | no disponible | Adaptador "uncensored"; sin benchmarks |
| unsloth/Qwen4-35B-A3B-GGUF (base) | ~35B (MoE, ~3B activos) | no disponible | GGUF | no disponible | Modelo original sin modificar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- El adaptador elimina deliberadamente los mecanismos de rechazo del modelo base; puede generar contenido dañino, ilegal o sexualmente explícito, y no debe desplegarse en aplicaciones de cara al público sin filtros externos.
- No hay licencia declarada, lo que impide determinar si el uso comercial está permitido; en ausencia de licencia, debe asumirse que no hay autorización explícita.
- No se documenta el dataset de entrenamiento del LoRA, por lo que se desconocen los sesgos introducidos y el riesgo de sobreajuste a dominios concretos.
- Riesgo de alucinación: no cuantificado para este adaptador; el ajuste puede degradar la calibración del modelo base en tareas de hechos.
- Compatibilidad restringida a la cuantización UD-IQ3_XXS del base; aplicar el LoRA sobre otras cuantizaciones puede producir resultados incorrectos o fallos de carga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni informes de terceros.
- Los ejemplos del autor usan contexto de 4096 tokens y CPU (`-ngl 0`); no hay datos de rendimiento en GPU ni de estabilidad en producción.
- No se especifican idiomas soportados; el comportamiento multilingüe del adaptador es desconocido.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ZeroWw/Qwen4-35B-A3B-Uncensored-LoRA-GGUF
- Modelo base en GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp (repositorio de referencia para `--lora`): https://github.com/ggml-org/llama.cpp
