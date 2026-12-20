# stealth-model/missingno

## Resumen

MISSINGNO. es la cuantización GGUF del modelo Beam 1.0, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Reflection AI que fue distribuido originalmente bajo el nombre en clave MISSINGNO. durante una fase de vista previa. El modelo tiene 501.267.612.352 parámetros totales (aproximadamente 501B) con 23B parámetros activos, lo que lo sitúa en la categoría de modelos MoE de gran escala con un coste de inferencia por token mucho menor que un modelo denso equivalente.

La relevancia de esta ficha reside en que Stealth Models ha publicado los pesos cuantizados en formato GGUF (etiqueta `IQ2_XXS`) para su uso con llama.cpp, permitiendo ejecutar un modelo de 501B parámetros en máquinas con 192 GB de RAM o en configuraciones híbridas GPU+CPU. El modelo está orientado a generación de texto, razonamiento, programación y uso de herramientas (tool calling), con una ventana de contexto de 262.144 tokens.

La licencia es Apache 2.0, lo que permite uso comercial y modificación, y el modelo base es `reflection/Beam-1.0-501B-A23B`, cuyos pesos completos están disponibles en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 501.267.612.352 (~501B) |
| Parametros activos | 23B (según el sufijo A23B del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_XXS (GGUF, 4 partes, 134 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos completos en safetensors en el repo base |
| Modelo base | reflection/Beam-1.0-501B-A23B |
| Capas de expertos | 52 |
| Entrada | Texto |
| Tool calling | Sí, incluidas llamadas en paralelo |
| Velocidad reportada | ~846 tok/s (en pruebas de Stealth Models) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 52 capas de expertos y 23B parámetros activos sobre un total de ~501B. Esta configuración permite que, en cada token, solo se active una fracción de los parámetros, reduciendo el coste computacional y de memoria respecto a un modelo denso de 501B. El modelo base fue publicado por Reflection AI el 16 de octubre de 2026 con pesos abiertos bajo Apache 2.0.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La única información técnica adicional es que el modelo comparte tokenizer con MiMo-V2.6-Pro, según el test de conteo de tokens realizado por Stealth Models.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso y capacidades de "thinking" (según las etiquetas del modelo, aunque no se detalla el modo).
- Programación y generación de código (etiqueta `coding`).
- Uso de herramientas (tool calling / function calling), incluidas llamadas en paralelo.
- Capacidades de agente y razonamiento multi-paso (etiqueta `tool-use`).
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades de visión: no disponible (la entrada es solo texto).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el hilo de la conversación y el historial de cliente sin truncar.
- Generación de código en producción: soporta tool calling y llamadas en paralelo, lo que permite integrarlo en pipelines de CI/CD para generar parches, revisar código o invocar herramientas de build y test.
- Agentes autónomos multi-paso: la combinación de tool calling paralelo y razonamiento multi-paso lo hace adecuado para agentes que deben planificar y ejecutar secuencias de acciones con herramientas externas.
- Análisis de documentos extensos: con 262k tokens de contexto, puede procesar contratos, informes técnicos o bases de código completas en una sola pasada sin necesidad de chunking agresivo.
- Asistente de programación en IDE: el modelo puede integrarse vía llama.cpp en entornos locales para autocompletado, explicación de código y generación de tests, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Razonamiento técnico y resolución de problemas: las etiquetas `reasoning` y `coding` sugieren uso en tareas de matemáticas, lógica y depuración de código.
- Despliegue en infraestructura con RAM abundante: al ser GGUF IQ2_XXS, puede ejecutarse en servidores con 192 GB de RAM o configuraciones híbridas GPU+CPU, lo que facilita su uso en entornos sin GPUs de gran VRAM.

## Benchmarks y rendimiento

Los resultados disponibles corresponden a StealthMark 1.8.10 sobre el modelo Beam 1.0 publicado por Reflection AI:

| Benchmark | Resultado |
|---|---|
| StealthMark (score global) | 31.9 |
| General Intelligence | 30.9 |
| Visual Intelligence | 33.8 |
| Beach | 52.4 |
| Foresight | 49.4 |
| Raccoon | 46.3 |
| Selfie | 45.4 |
| Latch | 37.3 |
| Ground Truth | 27.9 |
| Newton's Mirror | 21.7 |
| Mona Lisa | 0.7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ2_XXS ocupa 134 GB en 4 partes. La model card recomienda 192 GB de máquina, o una GPU de 32 GB junto con 128 GB de RAM del sistema.
- GPU recomendadas: no se especifican modelos concretos; la configuración de referencia usa `-ngl all --n-cpu-moe 52`, lo que implica descargar las 52 capas de expertos a RAM del sistema y mantener el resto en GPU.
- Cabe en GPU de consumo: no de forma completa; requiere al menos 32 GB de VRAM en GPU más 128 GB de RAM, o 192 GB de RAM en un Mac.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--jinja`, `-fa on`, `--temp 0.7`, `--top-p 0.99`. También es compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: ~846 tok/s reportados por Stealth Models en sus pruebas. No se detallan las condiciones exactas de hardware de esa medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MISSINGNO. (Beam 1.0) | 501B totales / 23B activos | 262.144 | Apache 2.0 | GGUF (este repo) + pesos base | MoE, tool calling paralelo |
| MiMo-V2.6-Pro | no disponible | no disponible | no disponible | no disponible | Comparte tokenizer con Beam 1.0 según Stealth Models |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría (MoE de ~500B con ~20B activos). La única comparación mencionada es con MiMo-V2.6-Pro, de la que solo se conoce que comparte tokenizer.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como modelo de lenguaje generativo, existe riesgo inherente, pero no se documenta en la información proporcionada.
- Limitaciones de contexto o idioma: el contexto es de 262.144 tokens; los idiomas soportados no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: la cuantización IQ2_XXS es agresiva (2 bits por peso aproximadamente) y puede degradar la calidad respecto a los pesos completos; se recomienda validar el rendimiento en la tarea concreta antes de desplegar. El modelo requiere hardware con mucha RAM (192 GB o configuración híbrida) y el despliegue con llama.cpp implica descargar expertos a CPU, lo que afecta la latencia.
- El modelo fue distribuido inicialmente como vista previa bajo el nombre MISSINGNO.; la vista previa terminó y ahora se distribuye como Beam 1.0. Verificar que la versión GGUF corresponde a los pesos finales.
- No se especifican idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/missingno
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Sitio de Stealth Models: https://stealthmodels.com/
- Test de conteo de tokens: https://stealthmodels.com/missingno#tokenizer
- Comparativa Beam vs MiMo-V2.6-Pro: https://stealthmodels.com/compare/beam-1.0-501b-a23b-vs-mimo-v2.6-pro
- Demo interactiva: https://stealthmark.ai/models/beam-1.0-501b-a23b
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
