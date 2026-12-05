# YogiVirabhadra/sabi-noema-oQ8e

## Resumen

Sabi-Noema en su variante oQ8e es una compilación cuantizada a 8 bits del modelo sabicap/sabi-noema, un ajuste fino de tipo agéntico sobre Qwen3.8-27B entrenado con entornos de RL de código abierto. La compilación la publica el usuario YogiVirabhadra empleando el cuantizador oQ de oMLX con calibración mediante imatrix (nivel oQ8e), y está pensada específicamente para Apple Silicon a través de la librería MLX. El resultado es un artefacto de aproximadamente 27.500 millones de parámetros (27.356.728.560 según los safetensors) con un tamaño en disco de 29,5 GB.

El modelo hereda del original una arquitectura híbrida Gated DeltaNet más atención completa, con una longitud de contexto nativa de 262.144 tokens y capacidad de visión gracias a una torre visual incluida y no cuantizada. La compilación persigue la fidelidad al original antes que la reducción de tamaño: usa 8 bits uniformes (unos 8,6 bits por peso), sin sobrescrituras por módulo, y mantiene la plantilla de chat original de sabicap con soporte para tool calling y niveles de esfuerzo de razonamiento.

Su relevancia ahora radica en que permite ejecutar un modelo agéntico de 27B con contexto muy largo en un Mac de 64 GB, algo que las versiones en bfloat16 no permiten por el espacio que ocupan los pesos. La licencia es Apache 2.0 y el repositorio acumula 125 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención completa (heredada de Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (~27,5 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | oQ8e: afín 8 bits, group size 64, sin sobrescrituras por módulo; ~8,6 bits por peso; tensores no cuantizados en bfloat16; torre de visión sin cuantizar |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas; el dataset de calibración se llama `oqe_code_multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (compatible con mlx-lm / mlx-vlm) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B: un modelo denso de 27B con capas híbridas que combinan Gated DeltaNet (atención lineal con estado recurrente) y atención completa. Según la model card de esta compilación, solo 16 capas mantienen caché de atención completa, lo que reduce el coste de memoria del contexto a unos 64 KiB por token. El modelo original es un ajuste fino agéntico de sabicap entrenado con entornos de RL de código abierto; la model card afirma mejoras en uso de herramientas, rendimiento agéntico, menor tasa de alucinación y salidas más cortas, si bien se trata de cifras del propio autor y remite a la card original para el detalle.

La compilación de YogiVirabhadra se realizó con oMLX 0.8.3 sobre un Mac Studio M5 Ultra de 96 GB. El análisis de sensibilidad se midió sobre el modelo fuente en BF16 completo, no sobre un proxy cuantizado. La calibración imatrix (oQe) se recolectó de nuevo con el dataset `oqe_code_multilingual` (128 muestras de 512 tokens) y cubrió 496 de 496 capas lineales del modelo de lenguaje; solo `lm_head` quedó sin datos de imatrix y recurrió al oQ estándar. Se refinaron 496 tensores con una reducción del 8,6 % en el error ponderado por Hessiano. Se desactivaron los códigos rotados (oQh), de modo que la compilación no requiere kernels especiales, y se fijó en modo solo texto. El tiempo de compilación fue de unos 12 minutos y el repositorio incluye el informe `oq_imatrix_report.json`. No hay cabeza MTP (`mtp_num_hidden_layers: 0`).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con modos de esfuerzo configurables mediante `reasoning_effort` (`xhigh` por defecto, `medium`, `low`), además de `enable_thinking` y `preserve_thinking`.
- Tool calling y function calling; la model card indica que funcionó con Hermes Agent sin problemas usando la plantilla original.
- Razonamiento agéntico multi-paso y encadenamiento de herramientas.
- Capacidad de visión: pipeline `image-text-to-text` con torre visual incluida y sin cuantizar.
- Generación de código y matemáticas, con resultados destacados en HumanEval, MBPP y LiveCodeBench en los benchmarks del autor.
- Multilingüismo: no detallado en la información disponible, aunque la calibración usó un dataset multilingüe de código.

## Casos de uso

- Agentes autónomos de investigación web: el modelo puede encadenar extracción de páginas, filtrado y síntesis en pocos ciclos de inferencia; la prueba anecdótica de la model card completó en 4 ciclos y unos 3,5 minutos una tarea de recopilación y resumen de artículos con unos 36K tokens de contexto pico.
- Asistencia de código en local para desarrolladores con Mac: con HumanEval al 98 % y MBPP al 85 % en modo sin thinking, es adecuado para autocompletado, generación de tests y revisión de parches dentro de un flujo MLX sin depender de la nube.
- Automatización de atención al cliente multi-turno: la ventana de 262K tokens permite mantener historiales extensos y documentación de referencia en el mismo contexto, con un coste de caché de unos 8 GiB a 128K.
- Análisis de documentos e imágenes combinados: al conservar la torre de visión sin cuantizar, puede procesar capturas, diagramas o documentos escaneados junto a texto largo en una sola sesión.
- Pipelines de CI/CD con tool calling: integrable como paso de razonamiento que invoca herramientas externas (ejecución de tests, consulta de APIs) gracias a la plantilla de chat compatible con Hermes y otros harness.
- Prototipado de agentes en Apple Silicon: permite validar flujos agénticos con un modelo de 27B en un Mac de 64 GB antes de desplegar en infraestructura mayor, sin necesidad de GPUs dedicadas.
- Evaluación comparativa de cuantizaciones: al ser una compilación uniforme y documentada con informe de imatrix, sirve como referencia para medir el impacto de la cuantización 8 bits frente al modelo BF16.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, ejecutados con la suite integrada de oMLX en un Mac Studio M5 Ultra. El propio autor advierte que las ejecuciones con 100 muestras pueden desviarse varios puntos y que el modo sin thinking subestima el rendimiento real (en MathQA, 29 % sin thinking frente a 94 % con thinking).

| Benchmark | Modo | Puntuación | Muestras | Presupuesto de tokens |
|---|---|---|---|---|
| MathQA | Thinking on | 94,0 % | 100 | 8K |
| LiveCodeBench | Thinking on | 81,6 | conjunto completo | 16K |
| HumanEval | Thinking off | 98 % | 100 | no disponible |
| BBQ | Thinking off | 92 % | 100 | no disponible |
| TruthfulQA | Thinking off | 90 % | 100 | no disponible |
| MMLU | Thinking off | 86 % | 100 | no disponible |
| MBPP | Thinking off | 85 % | 100 | no disponible |
| WinoGrande | Thinking off | 79 % | 100 | no disponible |
| MMLU-Pro | Thinking off | 74 % | 100 | no disponible |
| MathQA | Thinking off | 29 % | 100 | no disponible |

No se han publicado resultados de benchmarks del modelo base original en la información disponible, ni comparaciones directas con otras cuantizaciones más allá de la referencia anecdótica a una compilación Qwen3.8-27B oQ8e con MTP que falló en la prueba agéntica.

## Requisitos de hardware

- Pesos: aproximadamente 28 GB en memoria (unos 27,5 GB en disco).
- Caché de contexto: unos 64 KiB por token, es decir, ~8 GiB a 128K tokens y ~16 GiB a los 256K completos.
- Memoria total recomendada: un Mac de 64 GB permite cargar los pesos y trabajar con contexto largo con holgura; el autor lo compiló en un Mac Studio M5 Ultra de 96 GB.
- GPU: diseñado para Apple Silicon vía MLX; no se documenta soporte para CUDA, A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: no aplica en el sentido habitual; en el ecosistema Apple requiere al menos 64 GB de memoria unificada.
- Despliegue: probado en oMLX 0.8.3; al ser safetensors MLX estándar, debería cargar en otros runtimes mlx-lm / mlx-vlm, aunque el autor solo lo ha probado en oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma sistemática; la prueba agéntica anecdótica reporta unos 3,5 minutos para 4 ciclos de inferencia con unos 36K tokens de contexto pico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabi-noema-oQ8e (este) | ~27,5 B denso | 262.144 | oQ8e 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| sabicap/sabi-noema (original) | ~27 B denso | 262.144 (heredado) | BF16 | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27 B denso | No disponible | BF16 y otras | No disponible | Hugging Face |

La información disponible no incluye comparaciones de rendimiento entre estas variantes más allá de la referencia anecdótica a una compilación Qwen3.8-27B oQ8e con MTP que, en la prueba agéntica del autor, inventó herramientas y argumentos incorrectos. No se dispone de datos de benchmarks del modelo original ni del base para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Las cifras de mejora agéntica, menor alucinación y salidas más cortas son del autor del modelo original (sabicap) y no han sido verificadas de forma independiente en esta ficha.
- Los benchmarks se ejecutaron con 100 muestras en la mayoría de casos, lo que implica un margen de error de varios puntos; no deben interpretarse como valores precisos.
- El modo sin thinking, que es el predeterminado en la suite de oMLX, subestima gravemente el rendimiento en tareas de razonamiento (29 % frente a 94 % en MathQA); en producción conviene configurar explícitamente `reasoning_effort`.
- El campo `reasoning_effort` de nivel superior no llega a la plantilla en oMLX; debe pasarse dentro de `chat_template_kwargs` o el modelo usará `xhigh` por defecto, con el coste de tokens asociado.
- Solo se ha probado en oMLX; la compatibilidad con otros runtimes MLX es esperada pero no verificada.
- No hay soporte documentado para CUDA ni GPUs NVIDIA, lo que limita su despliegue a entornos Apple Silicon.
- La lista de idiomas soportados no está disponible; el multilingüismo no está garantizado más allá de lo que herede del modelo base.
- La cuantización a 8 bits introduce pérdida de precisión respecto al BF16 original, aunque el autor reporta una reducción del 8,6 % en el error ponderado por Hessiano gracias al refinamiento imatrix.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del ajuste de sabicap, ya que la información disponible no detalla sus términos.
- La prueba agéntica es anecdótica y de un solo caso; no constituye evidencia robusta de robustez en producción.

## Enlaces

- Repositorio Hugging Face de esta compilación: https://huggingface.co/YogiVirabhadra/sabi-noema-oQ8e
- Modelo base del ajuste: https://huggingface.co/sabicap/sabi-noema
- Modelo Qwen3.8-27B (referenciado como base arquitectónica): no se proporciona enlace en la información disponible
- Informe de calibración imatrix: incluido en el repositorio como `oq_imatrix_report.json`
- Documentación de oMLX: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
