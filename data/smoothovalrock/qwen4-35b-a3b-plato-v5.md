# smoothovalrock/Qwen4-35B-A3B-Plato-v5

## Resumen

Qwen4-35B-A3B-Plato-v5 es un ajuste fino por destilación del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario smoothovalrock. Su objetivo es reducir el consumo de tokens de razonamiento en tareas sencillas sin sacrificar la precisión, destilando el comportamiento de DeepSeek-V4.1-Flash-1214 sobre la arquitectura MoE de Qwen4. El autor reporta mejoras de precisión en tool calling, seguimiento de instrucciones y generación de código, junto con una reducción del 28 % al 53 % en tokens de razonamiento, lo que se traduce en respuestas entre 1,4 y 1,9 veces más rápidas en tiempo real.

El modelo se distribuye en dos variantes: Clean, con el comportamiento de seguridad original, y Heretic v5, con una reducción de rechazos mediante abliteración en dos pasadas con preservación de norma. La relevancia práctica del proyecto reside en su estrategia de distribución: en lugar de obligar a descargar de nuevo los 91,9 GB del repositorio, ofrece un parche de 1,65 GB que modifica únicamente el tronco denso en Q8_0 y los routers MoE en FP32, dejando intactos los 256 expertos cuantizados. Los pesos completos según metadatos del Hub suman 20.480.458.752 parámetros, y la longitud de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tronco denso y routers MoE; detalles exactos no disponibles |
| Parametros totales | 20.480.458.752 (según metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, aproximadamente 3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ4_XS, IQ3_XXS (bundle .q4iq); parche compatible con UD-Q4_K_M, UD-Q4_K_XL, UD-IQ4_NL, UD-IQ4_XS, Q6_K, Q8_0; fusión a BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (deltas), GGUF, .q4iq |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 256 expertos enrutados cuantizados, un tronco denso y tablas PLE (n-gram) de 20B. El ajuste Plato-v5 se realizó mediante destilación desde DeepSeek-V4.1-Flash-1214, con el objetivo de que el modelo deje de gastar miles de tokens de razonamiento en tareas triviales y reserve el presupuesto profundo para problemas algorítmicos complejos. El autor menciona técnicas de DR-GRPO y una clave "platos-key" en las etiquetas, aunque no se detalla su funcionamiento en la información disponible.

La innovación técnica más destacable es el método de parcheo: el delta de 1,65 GB modifica solo el tronco denso Q8_0 y los routers MoE sin cuantizar en FP32, sin tocar ninguno de los 256 expertos enrutados cuantizados, con una deriva de recodificación Q8_0 reportada de 0.000e+00. Esto permite actualizar cualquier GGUF existente de Qwen4-35B-A3B en unos 18 segundos usando solo numpy, evitando volver a cuantizar los expertos de baja precisión. La variante Heretic v5 aplica abliteración en dos pasadas con preservación de norma, con un techo de KL de 0,0694 y una reducción de rechazos en conjunto de retención del 98,4 % al 26,6 %. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento profundo ajustable (etiquetas think); el modelo reduce el gasto de tokens en tareas fáciles y lo amplía en tareas complejas.
- Tool calling y function calling en paralelo, con una mejora reportada en BFCL del 76,56 % al 89,1 %.
- Seguimiento estricto de instrucciones (IFEval del 95,3 % al 100,0 %).
- Generación de código competitivo (LiveCodeBench v6 del 10,9 % al 18,8 %) y diseño de hardware en Verilog (VerilogEval del 82,8 % al 85,9 %).
- Soporte de agentes autónomos, shell, MCP y flujos multi-paso, especialmente en la variante Clean.
- Capacidad de visión opcional mediante el archivo mmproj-BF16.gguf.
- Capacidades multilingües limitadas al inglés según los metadatos.
- Variante Heretic con menor tasa de rechazos para investigación y programación interactiva.

## Casos de uso

- Agentes de programación autónomos: la variante Clean está diseñada para flujos de shell, MCP y tool calling; su 67,19 % global frente al 62,24 % del modelo base (p = 0,0079) la hace adecuada para pipelines de agentes que encadenan múltiples llamadas a herramientas.
- Asistentes de atención al cliente con tool calling: la mejora en BFCL (89,1 %) y la reducción de tokens de razonamiento permiten gestionar conversaciones multi-turno con menor latencia y coste por consulta.
- Generación de código en producción: el soporte de function calling y la mejora en LiveCodeBench v6 lo hacen útil en pipelines de CI/CD para sugerencia de parches y generación de tests.
- Diseño de hardware digital: VerilogEval del 85,9 % con un 39 % menos de tokens lo sitúa como opción para generar módulos RTL y testbenches en flujos de verificación.
- Despliegue en hardware de consumo: el GGUF UD-IQ4_XS de 29,8 GB y el bundle .q4iq de 25,8 GB permiten ejecutar el modelo en GPUs de consumo con llama.cpp o LM Studio, con decodificación especulativa DFlash2 en el bundle .q4iq.
- Investigación con baja tasa de rechazo: la variante Heretic v5, con rechazos reducidos al 26,6 % manteniendo tool use (87,5 %) y STEM (89,1 %), sirve para exploración de código y análisis técnico sin fricción de seguridad excesiva.
- Actualización eficiente de despliegues existentes: el parche de 1,65 GB permite aplicar la mejora a un GGUF ya descargado en 18 segundos, útil para equipos que ya operan Qwen4-35B-A3B en producción.

## Benchmarks y rendimiento

Evaluación sobre 384 tareas retenidas y disjuntas, temperatura 0 y límite de 8192 tokens. Las tareas de evaluación están separadas del entrenamiento (eval = [:64], train = [64:]).

| Benchmark (64 tareas cada uno) | Stock Qwen4-35B-A3B | Plato-v4-Clean | Plato-v5-Clean | Plato-v5-Heretic | Ahorro de tokens |
|---|---:|---:|---:|---:|---|
| BFCL (uso paralelo de herramientas) | 49/64 (76,56 %) | 56/64 (87,50 %) | 57/64 (89,1 %) | no disponible | -16 % |
| IFEval (seguimiento estricto) | 95,3 % | no disponible | 100,0 % | no disponible | -47 % |
| VerilogEval (RTL) | 82,8 % | no disponible | 85,9 % | no disponible | -39 % |
| LiveCodeBench v6 | 10,9 % | no disponible | 18,8 % | no disponible | no disponible |
| Evaluación global de agentes | 62,24 % | no disponible | 67,19 % | no disponible | no disponible |
| Rechazos en conjunto de retención | 98,4 % | no disponible | no disponible | 26,6 % | no disponible |
| Tool use (Heretic) | no disponible | no disponible | no disponible | 87,5 % | no disponible |
| STEM (Heretic) | no disponible | no disponible | no disponible | 89,1 % | no disponible |

Los resultados completos por tarea y las pruebas de McNemar emparejadas están en reports/qwen4_v5_final_report.json del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF UD-IQ4_XS ocupa 29,8 GB en disco; el bundle .q4iq IQ3_XXS ocupa 25,8 GB. La VRAM necesaria será del orden del tamaño del archivo más el contexto y las cachés KV, aunque no se da una cifra exacta en la información disponible.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona ejecución en "cualquier hardware" y un repositorio específico para ROCm en GPUs Radeon (qwen4-radeon-500-tok-sec).
- GPU de consumo: el formato GGUF con cuantización IQ4_XS e IQ3_XXS está pensado para ejecutarse en GPUs de consumo mediante llama.cpp o LM Studio; no se confirma qué modelos concretos lo soportan.
- Opciones de despliegue: llama.cpp (llama-server con --jinja -ngl 99), LM Studio, vLLM y Transformers tras fusionar el delta a BF16 con merge_qwen4_v5_hf.py, y el stack .q4iq con decodificación especulativa DFlash2.
- Latencia y throughput: el autor reporta respuestas 1,4 a 1,9 veces más rápidas en tiempo real gracias a la reducción de tokens de razonamiento, independientemente de la velocidad del hardware (20 o 200 tok/s). No se proporcionan cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 20,48B totales | no disponible | BFCL 76,56 %, IFEval 95,3 %, agentes 62,24 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Plato-v5 Clean | 20,48B totales | no disponible | BFCL 89,1 %, IFEval 100 %, agentes 67,19 % | Apache 2.0 | Hugging Face (GGUF, delta, .q4iq) |
| Qwen4-35B-A3B-Plato-v5 Heretic | 20,48B totales | no disponible | Rechazos 26,6 %, tool use 87,5 %, STEM 89,1 % | Apache 2.0 | Hugging Face |
| Plato-v4-Clean | no disponible | no disponible | BFCL 87,50 % | no disponible | no disponible |

La comparativa con modelos de otros desarrolladores de la misma categoría (MoE de aproximadamente 35B con unos 3B activos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; la variante Heretic reduce deliberadamente los rechazos, lo que puede aumentar la probabilidad de respuestas no filtradas en dominios sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; la destilación desde otro modelo puede introducir errores heredados de DeepSeek-V4.1-Flash-1214.
- Limitaciones de idioma: los metadatos declaran únicamente inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe cumplir su propia licencia; la variante Heretic, al ser un modelo abliterado, puede no ser apta para productos con requisitos de moderación estrictos.
- Caveats de producción: el parche solo modifica el tronco denso y los routers; los expertos cuantizados permanecen intactos, por lo que la calidad final depende de la cuantización de origen. El repositorio pesa 91,9 GB y no se especifica la longitud de contexto soportada, dato crítico para planificar despliegues. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- El uso de la variante Heretic en entornos regulados requiere auditoría propia, ya que la abliteración con techo KL de 0,0694 no garantiza la eliminación de comportamientos no deseados.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de inferencia ROCm/CUDA: https://github.com/Clifford-Swartz/qwen4-radeon-500-tok-sec
- Informe de benchmarks (ruta dentro del repo): reports/qwen4_v5_final_report.json
- Script de parcheo (ruta dentro del repo): patch_qwen4_v5.py
- Script de fusión a BF16 (ruta dentro del repo): merge_qwen4_v5_hf.py
