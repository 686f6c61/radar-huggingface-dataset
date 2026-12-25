# Xylolabs/flint-v1.1-GGUF

## Resumen
Flint v1.1 GGUF es la distribución cuantizada en formato GGUF del modelo Recursive Flint 1.1, un transformer de mezcla de expertos (MoE) desarrollado por Recursive para agentes de programación. Xylolabs publica los archivos cuantizados listos para llama.cpp, con el objetivo de ejecutar el modelo en local en GPUs de consumo y estaciones de trabajo sin necesidad de un stack de inferencia pesado.

El modelo completo tiene 39,8 mil millones de parámetros totales con aproximadamente 2,5 mil millones activos por token, lo que permite un rendimiento propio de un modelo denso pequeño con la calidad de uno mucho mayor. Está orientado a tareas de agente: exploración de bases de código, corrección de errores, implementación de funcionalidades, escritura de pruebas y uso de herramientas en múltiples turnos.

El repositorio incluye cuantizaciones desde Q2_K (14,65 GB) hasta Q8_0 (42,35 GB) con matrices de importancia (imatrix) y datos de divergencia KL frente a la referencia BF16, además de tablas de requisitos de memoria para contextos de 32K tokens. Su relevancia inmediata es que permite desplegar un modelo de agente de código de 39,8B en una RTX 4090 de 24 GB usando Q2_K o en una GPU de 32 GB con Q4_K_M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de mezcla de expertos (MoE) |
| Parámetros totales | 39.785.287.456 (39,8B) |
| Parámetros activos | Aproximadamente 2,5B por token, incluida la cabeza de salida |
| Longitud de contexto | 262.144 tokens documentados en la configuración; los ejemplos y la tabla de hardware usan 32.768 tokens |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only con 49 capas: 2 capas densas seguidas de 47 capas MoE. Cada capa MoE contiene 256 expertos enrutados, de los que se seleccionan 6 por token, más un experto compartido siempre activo. La atención combina 35 capas de ventana deslizante (512 tokens previos más el actual) y 14 capas de atención completa, con 32 cabezas de consulta y 4 de clave/valor de dimensión 128. Incluye RMSNorm por cabeza para QK y sumideros de atención aprendidos; las capas de ventana usan RoPE y las de atención completa no emplean codificación posicional.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. Sí se documenta que la versión 1.1 mejora el rendimiento agéntico y la generalización entre arneses de programación respecto a Flint, y que la cuantización a 4 bits reduce la tasa de resolución solo 1,2 puntos frente a 3,4 puntos en la versión anterior (92,0% a 90,8% en el promedio de seis arneses, con NVFP4 simulado en BF16).

## Capacidades
- Generación de texto conversacional y razonamiento multi-turno.
- Programación agéntica: investigar bases de código, localizar y corregir errores, implementar funcionalidades y escribir pruebas.
- Uso de herramientas (tool calling) y function calling en cadenas de varios pasos.
- Generalización entre arneses: Pi, Mini-SWE-Agent, Claude Code, Cline y Codex, con tasas de resolución de entre el 91,0% y el 93,5% y menos del 0,4% de errores de llamada de herramienta no ejecutables.
- Capacidad de seguimiento de instrucciones medida en IFEval (96,2%).
- Compatibilidad directa con llama.cpp mediante plantilla Jinja y modo de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Agente de codificación en local: con Q4_K_M (24,17 GB) y 32K de contexto, el modelo puede explorar un repositorio, abrir ficheros, aplicar parches y ejecutar pruebas dentro de un bucle de agente sin enviar el código a la nube, algo relevante para código propietario.
- Corrección automática de errores en integración continua: usando la tasa de resolución de SWE-bench Pro v2 (91,5%) y de SWE-bench Verified (76,6%), puede conectarse a un pipeline que reciba informes de fallo y genere parches candidatos con herramientas de edición.
- Automatización de tareas de terminal: con un 64,5% en Terminal-Bench 2.1, es adecuado para agentes que ejecutan comandos en shells y resuelven tareas de administración y desarrollo paso a paso.
- Integración de servidores MCP: el 66,8% en MCP-Atlas filtrado indica que puede orquestar herramientas expuestas por servidores MCP en un flujo de trabajo de varios pasos, por ejemplo consulta de documentación y ejecución de cambios.
- Búsqueda y recuperación asistida: el 66,6% en WideSearch (Item F1) lo hace apto para agentes que combinan búsqueda web y lectura de resultados para resolver tareas de investigación.
- Despliegue en portátiles o estaciones con GPU de 24 GB: la variante Q2_K (14,65 GB) permite ejecutar un MoE de 39,8B en VRAM de consumo con un contexto de 32K, útil para asistencia de código sin conexión.
- Servidores de desarrollo con GPU de 48-80 GB: las variantes Q6_K (32,72 GB) y Q8_0 (42,35 GB) mantienen una concordancia top-1 con BF16 del 85,42% y el 88,14% respectivamente, en escenarios de producción donde prima la calidad.

## Benchmarks y rendimiento

Resultados de evaluación publicados por el autor del modelo base (temperatura 1,0, top-p 0,95, top-k 20):

| Benchmark | Resultado | Notas |
|---|---|---|
| Terminal-Bench 2.1 | 64,5% | Terminus 2, media pass@1 sobre 5 intentos |
| SWE-bench Pro v2 | 91,5% | mini-swe-agent, media pass@1 sobre 5 intentos |
| SWE-bench Verified | 76,6% | media pass@1 sobre 5 intentos |
| MCP-Atlas (filtrado) | 66,8% | pass@0.75 sobre el subconjunto filtrado 407/500 |
| WideSearch | 66,6% | Item F1 |
| IFEval | 96,2% | media pass@1 sobre 5 intentos |

Métricas de precisión de las cuantizaciones GGUF (divergencia KL y concordancia top-1 frente a BF16 de llama.cpp):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 14,650 GB | 2,715807 | 45,20% | 2,745751 | 49,03% | 4,443271 | 25,90% |
| Q3_K_M | 19,100 GB | 1,049115 | 68,20% | 0,844621 | 75,93% | 0,943493 | 70,16% |
| IQ4_XS | 21,325 GB | 0,891303 | 69,93% | 0,706253 | 76,29% | 0,848865 | 70,01% |
| Q4_K_S | 22,688 GB | 0,753238 | 74,93% | 0,619480 | 79,66% | 0,705433 | 76,00% |
| Q4_K_M | 24,167 GB | 0,712905 | 75,63% | 0,571636 | 80,91% | 0,648530 | 77,75% |
| Q5_K_M | 28,314 GB | 0,477939 | 81,15% | 0,378760 | 85,23% | 0,435723 | 83,23% |
| Q6_K | 32,721 GB | 0,384132 | 83,73% | 0,286282 | 87,09% | 0,372698 | 85,42% |
| Q8_0 | 42,350 GB | 0,267400 | 87,51% | 0,212938 | 89,90% | 0,280755 | 88,14% |

## Requisitos de hardware
- VRAM estimada: 14,65 GB (Q2_K), 19,10 GB (Q3_K_M), 21,33 GB (IQ4_XS), 22,69 GB (Q4_K_S), 24,17 GB (Q4_K_M), 28,31 GB (Q5_K_M), 32,72 GB (Q6_K) y 42,35 GB (Q8_0), según la tabla del autor.
- GPU recomendadas según el autor: 24 GB para Q2_K, 32 GB para Q4_K_M, 48 GB para Q6_K y 80 GB para Q8_0, todas con contexto de 32K.
- GPU de consumo: Q2_K cabe en una RTX 4090 de 24 GB con margen mínimo; Q4_K_M queda justo en el límite de 24 GB y está pensado para GPUs de 32 GB.
- Aceleradores de gama profesional: A100 o H100 de 40/80 GB para Q6_K y Q8_0 sin problemas de memoria.
- Opciones de despliegue: llama.cpp (la model card indica llama.cpp v0.9.0 o posterior, con `llama-cli -hf Xylolabs/flint-v1.1-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`); también es compatible con endpoints y otros servidores basados en llama.cpp. El repositorio base incluye un kit de servicio para SGLang.
- Ficheros auxiliares: imatrix `flint-v1.1.imatrix` de 450,767 MB.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño total del repositorio (205,8 GB) implica que descargar todas las variantes requiere espacio en disco considerable.

## Comparativa con modelos similares
No se han publicado en la información proporcionada datos de modelos comparables de la misma categoría con los que contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- Alucinación: no hay datos específicos de tasas de alucinación en la información proporcionada; como modelo de propósito general para código y agentes, conviene validar sus salidas en producción.
- Cuantización agresiva: Q2_K pierde mucha fidelidad frente a BF16 (concordancia top-1 del 45,20% en WikiText-2 y solo del 25,90% en held-out). El propio autor advierte de que la divergencia KL es alta porque pequeños cambios numéricos alteran el enrutado de expertos. Para uso agéntico se recomienda Q4_K_M o superior.
- Contexto: aunque la configuración documenta 262.144 tokens, los ejemplos y la tabla de hardware se refieren a 32K; usar contextos mayores implica más memoria y no verificado en las cuantizaciones.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede asumir cobertura multilingüe.
- Licencia: Apache 2.0, permisiva para uso comercial, pero deben conservarse el fichero LICENSE y el NOTICE que acompañan al modelo.
- Producción: el comportamiento es sensible al arnés de agente y a la plantilla de chat; la model card recomienda usar la plantilla Jinja (`--jinja`). El repositorio es una cuantización de terceros, no del autor original del modelo.
- Errores de herramienta: aunque son inferiores al 0,4% en los arneses evaluados, no son nulos; conviene incluir validación de llamadas en el bucle del agente.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/Xylolabs/flint-v1.1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/RecursiveSI/flint-v1.1
- Organización en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local (GitHub): https://github.com/recursive-oss/rec
- Documentación: https://docs.recursive.com/getting-started
- llama.cpp v0.9.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.9.0
- Repositorio de Xylolabs (activos y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
