# NextTokenAI/NextFin-1-I

## Resumen

NextFin-1-I es un modelo de lenguaje especializado en investigacion financiera, desarrollado por NextTokenAI mediante post-entrenamiento sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de un modelo MoE (Mixture of Experts) de 26.000 millones de parametros totales con 3.500 millones de parametros activos, disenado para localizar documentos financieros (como presentaciones ante la SEC), reconciliar cifras entre periodos y definiciones, y resolver calculos multi-paso hasta una respuesta final.

Su relevancia radica en su enfoque como agente: el modelo esta entrenado para operar con herramientas externas (busqueda web, busqueda de filings de la SEC, descarga de paginas y Python), lo que le permite acceder a datos financieros reales en lugar de depender unicamente de su conocimiento parametrico. El modelo se distribuye bajo licencia Apache 2.0 y sus pesos en bf16 ocupan 53 GB, cabiendo en una unica GPU de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia inkling2_loop |
| Parametros totales | 26B |
| Parametros activos | 3.5B |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NextFin-1-I emplea una arquitectura MoE de 26.000 millones de parametros totales con 3.500 millones activos por token, heredada del modelo base thinkingmachines/Inkling-2-Mini (familia inkling2_loop). El modelo ha sido post-entrenado especificamente para investigacion financiera, con enfasis en la localizacion de documentos regulatorios, la reconciliacion de cifras entre periodos y definiciones contables, y la resolucion de calculos multi-paso.

El modelo esta disenado para funcionar como agente con acceso a herramientas: busqueda web, busqueda de filings de la SEC, descarga de paginas y ejecucion de Python. La model card indica que, sin herramientas, el modelo no tiene acceso a los documentos financieros y sus cifras no deben ser consideradas fiables. Se recomienda una temperatura de 1.0, hasta 16.000 tokens por turno y un esfuerzo de razonamiento alto, con la fecha de la tarea indicada en el prompt de sistema. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a dominios financieros.
- Uso de herramientas (tool calling / function calling) con parsers especificos para vLLM (`--enable-auto-tool-choice --tool-call-parser inkling`).
- Operacion como agente: busqueda web, busqueda de filings de la SEC, descarga de paginas y ejecucion de Python.
- Razonamiento con modo de esfuerzo configurable (reasoning parser `inkling`, esfuerzo alto recomendado).
- Procesamiento de imagen y texto (pipeline image-text-to-text segun los tags del repositorio).
- Capacidades conversacionales multi-turno.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion de filings de la SEC: el modelo puede localizar presentaciones regulatorias concretas mediante la herramienta de busqueda de filings y extraer cifras relevantes, gracias a su entrenamiento especifico en documentos financieros.
- Reconciliacion de cifras entre periodos: puede comparar magnitudes contables entre ejercicios y definiciones distintas, usando Python para verificar calculos y evitar errores aritmeticos.
- Analisis financiero multi-paso: adecuado para tareas que requieren encadenar busqueda de datos, calculo y sintesis, gracias a su soporte de razonamiento con esfuerzo alto y hasta 16.000 tokens por turno.
- Automatizacion de informes de investigacion: integrable en pipelines que generan resumenes de resultados trimestrales a partir de fuentes primarias, con la fecha de la tarea en el prompt de sistema.
- Asistentes de analisis para equipos de renta variable: el modelo puede actuar como agente que consulta fuentes web y filings bajo demanda, con contexto de 131.072 tokens para manejar documentos extensos.
- Verificacion de calculos financieros en produccion: el uso de Python como herramienta permite validar ratios, variaciones interanuales y agregaciones antes de emitir una respuesta.
- Procesamiento de documentos mixtos: al soportar entrada de imagen y texto, puede extraer informacion de tablas o graficos en documentos financieros (capacidad sujeta a verificacion, ya que la model card no la detalla).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a nexttoken.co/research/nextfin-1 para los resultados completos de evaluacion, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 53 GB, por lo que se necesita una GPU de 80 GB para inferencia en precision completa.
- GPU recomendadas: A100 80 GB, H100 80 GB o equivalentes con al menos 80 GB de VRAM.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) en bf16; se requeriria cuantizacion, no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (version 0.35 o nightly), con el recipe para Inkling 2 Mini disponible en recipes.vllm.ai. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextFin-1-I | Inkling 2 Mini | 26B-A3.5B MoE | 131.072 tokens | Apache 2.0 | Hugging Face |
| NextFin-1-N | Nemotron 3.5 Lightning | 30B-A3B MoE | no disponible | no disponible | Hugging Face |
| Inkling-2-Mini (base) | - | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo hermano NextFin-1-N, con base Nemotron 3.5 Lightning (30B-A3B MoE), es la alternativa directa dentro de la misma familia. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en cifras financieras: la model card advierte explicitamente de que los resultados pueden ser erroneos y deben verificarse contra los documentos fuente.
- Sin herramientas no tiene acceso a filings: sus cifras no deben considerarse fiables en ausencia de acceso a busqueda web, filings de la SEC, descarga de paginas y Python.
- No es asesoramiento financiero: nada de lo que produce el modelo constituye recomendacion de inversion.
- Idiomas soportados: no disponible, lo que limita la evaluacion de su cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda la licencia del modelo base.
- Requiere una version reciente de vLLM (0.35 o nightly) para funcionar correctamente.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NextTokenAI/NextFin-1-I
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano NextFin-1-N: https://huggingface.co/NextTokenAI/NextFin-1-N
- Informe de investigacion: https://nexttoken.co/research/nextfin-1
- Recipe de vLLM para Inkling 2 Mini: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
