# netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF

## Resumen

Qwen4-35B-A3B-hermes-adapted-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Qwen con el adaptador Hermes de Harness Hub ya fusionado en los pesos. Lo publica el usuario netprojects el 22 de diciembre de 2026 y está pensado para su uso con llama.cpp y las aplicaciones construidas sobre esta librería (llama-server, Ollama y similares). El adaptador Hermes ajusta el modelo base para que funcione como el motor detrás del agente Hermes Agent de Nous Research en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

El modelo tiene una arquitectura MoE con 35B de parámetros totales y 3B de parámetros activos —de ahí la denominación A3B—, lo que reduce el coste de inferencia por token respecto a un modelo denso de tamaño equivalente. Según las métricas del Hub, el repositorio pesa 405,8 GB y los metadatos del Hub declaran 56.376.690.560 parámetros en los pesos completos. El pipeline es `image-text-to-text`, lo que confirma capacidades multimodales con entrada de imagen mediante un fichero `mmproj` aparte.

Los ficheros GGUF van desde los 25,2 GB del Q2_K hasta los 60,0 GB del Q8_0, con cuantizaciones de tipo LayerFit (Q2_K_XL, Q3_K_XL, Q4_K_XL) y cuantizaciones estándar (Q2_K, Q4_K_M, Q5_K_M, Q6_K, Q8_0). Con 28.188 descargas y licencia Apache-2.0, el modelo es relevante ahora porque permite desplegar un agente de razonamiento con multimodalidad en hardware de consumidor (Mac de 24-64 GB) sin necesidad de servir un adaptador separado.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según la etiqueta `moe` de la model card; arquitectura detallada no disponible |
| Parámetros totales | 35B (según el nombre del modelo); metadatos del Hub declaran 56.376.690.560 parámetros en los pesos completos |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 32768` (32K) |
| Tipos de cuantizacion | Q2_K, LayerFit-Q2_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0; además mmproj-Qwen4-35B-A3B-BF16.gguf para visión |
| Idiomas soportados | No disponible; el test KL usa texto en cinco idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B de Qwen, una arquitectura MoE con 35B de parámetros totales y 3B activos, con soporte multimodal (pipeline `image-text-to-text`). Sobre los pesos BF16 del modelo base (revisión `e45bb952`, con los pesos MTP actualizados) se fusionó el adaptador Hermes de Harness Hub (revisión `0f0d0679`) mediante la fórmula W + (alpha/r)·B·A en float32 para las 40 proyecciones de atención que entrena. El adaptador no modifica la parte de visión: el fichero `mmproj` procede de los pesos originales de Qwen.

Según Harness Hub, el adaptador logra reducciones del 24 al 29 % en tokens de salida por intento resuelto en SWE-bench Pro con una precisión dentro de 3 puntos del modelo base (+2,6 / +2,6 / −0,7 en los esfuerzos `low` / `high` / `xhigh`) y reducciones del 12 al 38 % en Terminal-Bench 2.1 con cambios de precisión de −1,0 / −5,0 / −1,5 puntos en los mismos esfuerzos. Estas métricas son del autor del adaptador sobre el modelo sin cuantizar; netprojects declara no haber evaluado los ficheros cuantizados.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `xhigh`) mediante `"chat_template_kwargs": {"reasoning_effort": "..."}`.
- Capacidad de visión: entrada de imágenes mediante el fichero `mmproj-Qwen4-35B-A3B-BF16.gguf` con `--mmproj` (añade unos 1 GB de memoria).
- Tool calling / function calling: cada fichero pasó una verificación en llama-server que incluía una llamada a herramienta con retorno del resultado.
- Diseñado para agentes: es el modelo del agente Hermes Agent de Nous Research, con optimización para tareas de ingeniería y terminal (SWE-bench Pro, Terminal-Bench 2.1).
- Razonamiento matemático evaluado con GSM8K (Q4_K_M acierta 48 de 50 preguntas).
- Soporte de contexto de 32K según el ejemplo de ejecución (contexto máximo oficial no disponible).
- Multilingüe: el test de KL del autor usa texto en cinco idiomas; la lista oficial de idiomas no está disponible.

## Casos de uso

- Agente de ingeniería de software: con el adaptador Hermes y los niveles de esfuerzo `low`/`high`/`xhigh`, el modelo sirve como motor de agentes de edición de código que reducen un 24-29 % los tokens de salida por intento resuelto en SWE-bench Pro según el autor del adaptador.
- Automatización de terminal y DevOps: diseñado para Terminal-Bench, puede ejecutar tareas multi-paso con tool calling y retorno de resultados, reduciendo entre un 12 y un 38 % los tokens de salida.
- Asistente multimodal de soporte técnico: acepta imágenes (capturas, diagramas) vía `--mmproj` junto con texto para resolver consultas técnicas.
- Despliegue local en Mac de 24-64 GB: las cuantizaciones Q2_K a Q8_0 están medidas en memoria de 15 a 38 GB con contexto de 16K y `--lazy-mode on`, lo que permite ejecutar el modelo en hardware de consumidor.
- Integración en pipelines de CI/CD y aplicaciones llama.cpp: los ficheros pasan verificaciones automáticas de llama-server (respuesta normal, tool call, distintos esfuerzos) y se pueden cargar directamente con `llama-server -hf`.
- Servidor de agente con API compatible con OpenAI: la etiqueta `endpoints_compatible` indica compatibilidad con endpoints, útil para sustituir modelos propietarios en aplicaciones existentes.
- Evaluación comparativa de agentes: útil para investigadores que midan el impacto de cuantizar sobre tareas agenticas, con datos de KL por fichero (Q4_K_M: 0,057; LayerFit-Q3_K_XL: 0,094; LayerFit-Q2_K_XL: 0,154).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del autor de los ficheros cuantizados; estas son las métricas proporcionadas por Harness Hub sobre el modelo sin cuantizar y las mediciones del publicador de las cuantizaciones:

| Métrica | Resultado | Notas |
|---|---|---|
| SWE-bench Pro (tokens de salida) | −24 a −29 % por intento resuelto | frente al modelo base; esfuerzos `low`/`high`/`xhigh` |
| SWE-bench Pro (precisión) | +2,6 / +2,6 / −0,7 puntos | en `low`/`high`/`xhigh` |
| Terminal-Bench 2.1 (tokens de salida) | −12 a −38 % | frente al modelo base |
| Terminal-Bench 2.1 (precisión) | −1,0 / −5,0 / −1,5 puntos | en `low`/`high`/`xhigh` |
| GSM8K (50 preguntas) | 48 aciertos con Q4_K_M | medición de netprojects; el autor indica que la muestra es pequeña |
| KL desde BF16 (8 dominios, 5 idiomas) | Q2_K_XL: 0,154; Q3_K_XL: 0,094; Q4_K_M: 0,057 | evaluado con llama.cpp b12974 |

## Requisitos de hardware

- Memoria medida por el autor con contexto de 16K y `--lazy-mode on`: Q2_K 15 GB, LayerFit-Q2_K_XL 18 GB, LayerFit-Q3_K_XL 20 GB, Q4_K_M 24 GB, Q4_K_XL 25 GB, Q5_K_M 26 GB, Q6_K 30 GB, Q8_0 38 GB. El fichero de visión (`mmproj`) añade unos 1 GB.
- Mac recomendadas por el autor: Q2_K en 24 GB; Q2_K_XL y Q3_K_XL en 32 GB; Q4_K_M, Q5_K_M y Q6_K en 48 GB (Q4_K_XL es la recomendada en 48 GB); Q8_0 en 64 GB.
- GPU dedicadas: no disponible en la información proporcionada; no se documentan medidas con A100, H100 ni RTX 4090.
- Despliegue: llama.cpp (b12974 o superior con soporte Qwen4), llama-server, y aplicaciones construidas sobre llama.cpp; cargo directo con `llama-server -hf netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF:LayerFit-Q3_K_XL`. vLLM, TGI u Ollama no se mencionan de forma explícita, aunque la etiqueta `llama.cpp` sugiere compatibilidad con los frontends que lo envuelven.
- Latencia y throughput: no disponibles. Los parámetros activos de 3B deberían reducir el coste por token frente a un modelo denso, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales / 3B activos (MoE) | 32K en el ejemplo de ejecución; máximo no disponible | Apache-2.0 | GGUF en HF; 28.188 descargas | Adaptador Hermes fusionado; multimodal; cuantizaciones de 25,2 a 60,0 GB |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | Pesos BF16 en HF (modelo base del anterior) | Mismo modelo sin cuantizar; el autor del adaptador reporta las métricas de agente |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | Pesos originales en HF | Modelo base sin adaptador Hermes; la precisión en las tareas agenticas es la referencia contra la que se compara |
| netprojects/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | GGUF en HF | Misma estrategia de cuantización sin el adaptador Hermes; su `mmproj` es el reutilizado en este repo |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de SWE-bench Pro y Terminal-Bench 2.1 las reporta Harness Hub sobre el modelo sin cuantizar; netprojects no ha evaluado los ficheros GGUF en esas tareas.
- El test de matemáticas (GSM8K con 50 preguntas) es una muestra pequeña; diferencias de una o dos respuestas no son significativas, según el propio autor.
- Las cuantizaciones de baja precisión introducen divergencia respecto al BF16 (KL de 0,057 en Q4_K_M hasta 0,154 en LayerFit-Q2_K_XL), lo que puede degradar tareas de razonamiento y agente.
- Los requisitos de memoria medidos son en macOS con `--lazy-mode on` (tabla de n-gramas en SSD); en otros sistemas o configuraciones la memoria puede variar.
- Requiere una versión de llama.cpp con soporte para Qwen4 (probado con b12974); versiones anteriores pueden no cargar el modelo.
- El adaptador Hermes no modifica la parte de visión; el soporte de imagen depende del `mmproj` original de Qwen y no se han publicado evaluaciones de visión de los ficheros cuantizados.
- La lista de idiomas oficiales no está disponible; no hay garantía de calidad lingüística fuera de los idiomas usados en el test de KL.
- Riesgo de alucinación y sesgos inherentes a un modelo de este tipo: no hay documentación de mitigaciones en la información disponible.
- Licencia Apache-2.0: permite uso comercial y modificación con las obligaciones estándar de atribución y aviso de licencia; debe conservarse el enlace LICENSE.
- El repositorio ocupa 405,8 GB; los ficheros antiguos residen en la rama `older-files` y el resto de cuantizaciones siguen disponibles, por lo que conviene elegir el fichero recomendado (Q4_K_XL) y no descargar la totalidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Modelo base (adaptador Hermes sin cuantizar): https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- Repositorio GGUF de Qwen4-35B-A3B sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Rama de ficheros antiguos: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF/tree/older-files
