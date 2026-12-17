# Sentovara/Sentinel-3Bv4.1-GGUF

## Resumen

Sentinel-3Bv4.1-GGUF es la version cuantizada en formato GGUF del modelo Sentinel-3Bv4.1, un modelo de lenguaje de 3.075 millones de parametros (~3B) desarrollado por Sentovara Ltd y orientado especificamente a la llamada de funciones (function calling) y el uso de herramientas en ingles. Deriva de SmolLM3-3B y se distribuye bajo licencia Apache 2.0.

El modelo esta disenado para integrarse en flujos de agentes conversacionales multi-turno donde el modelo debe decidir cuando invocar una herramienta, con que argumentos y cuando abstenerse de llamarla. Su relevancia radica en que ofrece una alternativa ligera (menos de 2 GB en Q4_K_M) ejecutable en CPU o GPU de consumo, con un enfoque declarado en la fiabilidad de las llamadas a herramientas mas que en el rendimiento generalista.

El repositorio incluye dos cuantizaciones (Q4_K_M y Q8_0), plantillas de chat embebidas y Modelfiles para Ollama. La model card advierte explicitamente de que las puntuaciones de benchmark completas corresponden al modelo fusionado en BF16, no a las versiones cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B) |
| Parametros totales | 3.075.098.624 (~3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (1,92 GB) y Q8_0 (3,28 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (326 tensores por fichero, plantilla de chat embebida) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada del checkpoint fusionado Sentinel-3Bv4.1, que a su vez se basa en SmolLM3-3B. La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo base. Se indica que la conversion se realizo a partir del checkpoint fusionado en F16, y que ambas cuantizaciones se generaron con llama.cpp en el commit 467be7e. Cada fichero GGUF contiene 326 tensores y la plantilla de chat embebida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo fusionado (BF16) obtuvo 186 de 800 casos en la seccion multi-turno de BFCL v4, y que las pruebas funcionales de humo se realizaron con llama.cpp sobre CPU; Ollama no fue probado para esta version.

## Capacidades

- Generacion de texto en ingles orientada a conversaciones multi-turno.
- Llamada de funciones (function calling) y uso de herramientas con esquemas de funcion.
- Seleccion y omision de herramientas: la model card reporta pruebas de irrelevancia donde el modelo debe abstenerse de llamar a una herramienta cuando ninguna encaja.
- Llamadas en paralelo y llamadas a traves de varias herramientas (evaluadas en BFCL).
- Razonamiento multi-paso dentro de conversaciones con herramientas.
- Compatible con endpoints y clientes que aceptan esquemas de herramientas; requiere un cliente consciente de herramientas para suministrar los esquemas y devolver los resultados de ejecucion.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes de atencion al cliente con herramientas: el modelo puede decidir cuando consultar un sistema de tickets o un CRM y cuando pedir al usuario un dato faltante, gracias a su entrenamiento especifico en multi-turno con herramientas.
- Automatizacion de tareas administrativas: por ejemplo, buscar un elemento por ID y actualizarlo con el ID devuelto, un flujo que la model card usa como prueba de humo y que el modelo supera en ambas cuantizaciones.
- Asistentes de linea de comandos o IDE: integrado via Ollama o llama.cpp, puede proponer llamadas a funciones locales (lectura de ficheros, ejecucion de comandos) en un entorno de desarrollo con recursos limitados.
- Validacion de politicas y rechazo de acciones: el modelo esta evaluado en pruebas de irrelevancia (81,90% en live, 77,08% en non-live), lo que lo hace util para escenarios donde debe rechazar cambios no soportados.
- Prototipado de agentes en equipos sin GPU: con Q4_K_M (1,92 GB) puede ejecutarse en CPU mediante llama.cpp, lo que permite iterar sobre disenos de herramientas y prompts sin infraestructura dedicada.
- Enrutamiento de peticiones en pipelines de datos: usar el modelo para clasificar una consulta y decidir que funcion o API invocar antes de pasar la peticion a un sistema mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye Modelfiles y pruebas de humo para comparar Q4_K_M frente a Q8_0 en precision de llamadas antes de desplegar en produccion.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo fusionado en BF16, no a las cuantizaciones GGUF. Las cifras son ejecuciones propias de Sentovara con el kit oficial de evaluacion de BFCL v4, sin ranking oficial en leaderboard. No se ejecuto la seccion agentica ni se reporta puntuacion global.

| BFCL v4 | v3 | v4 | v4.1 |
|---|---:|---:|---:|
| Multi-turn | 149/800 (18,63%) | 168/800 (21,00%) | 186/800 (23,25%) |
| Live single-turn AST | 64,77% | 65,43% | 65,51% |
| Non-live single-turn AST | 82,52% | 83,46% | 81,42% |
| Correctly skipped tools, live | 664/884 (75,11%) | 639/884 (72,29%) | 724/884 (81,90%) |
| Correctly skipped tools, non-live | 177/240 (73,75%) | 165/240 (68,75%) | 185/240 (77,08%) |

Desglose de los 17 subtests de BFCL v4 para v4.1:

| Test | Casos | v4.1 correctos | Tasa v4.1 |
|---|---:|---:|---:|
| Multi-turn, base | 200 | 54 | 27,00% |
| Multi-turn, long context | 200 | 49 | 24,50% |
| Multi-turn, missing function | 200 | 47 | 23,50% |
| Multi-turn, missing parameter | 200 | 36 | 18,00% |
| Non-live, Python | 400 | 366 | 91,50% |
| Non-live, Java | 100 | 63 | 63,00% |
| Non-live, JavaScript | 50 | 28 | 56,00% |
| Non-live, multiple tools | 200 | 181 | 90,50% |
| Non-live, parallel calls | 200 | 176 | 88,00% |
| Non-live, parallel across tools | 200 | 154 | 77,00% |
| Non-live, irrelevance | 240 | 185 | 77,08% |
| Live, simple | 258 | 183 | 70,93% |
| Live, multiple tools | 1.053 | 682 | 64,77% |
| Live, parallel calls | 16 | 9 | 56,25% |
| Live, parallel across tools | 24 | 11 | 45,83% |
| Live, relevance | 16 | 11 | 68,75% |
| Live, irrelevance | 884 | 724 | 81,90% |

Conversaciones simuladas (evaluacion propia de Sentovara, distinta de BFCL):

| Conversaciones completas | v3 | v4 | v4.1 |
|---|---:|---:|---:|
| Test original, 50 sistemas held-out | 476/1.000 | 745/1.000 | 739/1.000 |
| Semillas nuevas tras seleccion, mismos sistemas | — | 759/1.000 | 761/1.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,92 GB de pesos en Q4_K_M y 3,28 GB en Q8_0, mas el espacio de contexto y el estado de la cache KV, que dependen de la longitud de contexto configurada.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en GPU de consumo con 4 GB o mas en Q4_K_M y con 6 GB o mas en Q8_0, aunque esto es una estimacion basada en el tamano de los ficheros, no un dato del autor.
- Cabe en GPU de consumo: si, en funcion del contexto configurado y de la cuantizacion elegida.
- Opciones de despliegue: Ollama (integracion con Hugging Face y Modelfiles incluidos), llama.cpp (usado en las pruebas de humo sobre CPU). No se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles. Las pruebas de humo se ejecutaron en CPU con llama.cpp; Ollama no fue probado para esta version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-3Bv4.1-GGUF | ~3,08B | no disponible | Function calling en ingles | Apache 2.0 | GGUF en Hugging Face |
| Sentinel-3Bv3-GGUF | no disponible | no disponible | Function calling en ingles | Apache 2.0 | GGUF en Hugging Face |
| SmolLM3-3B (base) | ~3B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. No se dispone de datos de benchmarks de SmolLM3-3B ni de otros modelos de 3B en la misma categoria para comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Las puntuaciones de BFCL corresponden al modelo fusionado en BF16; la cuantizacion puede alterar llamadas individuales. La model card recomienda verificar las acciones propuestas antes de ejecutarlas y detener llamadas repetidas.
- El rendimiento multi-turno es bajo en terminos absolutos: 186 de 800 casos (23,25%) en BFCL v4. Un error temprano en la conversacion puede invalidar acciones posteriores.
- La seccion de parametros faltantes es especialmente debil: solo 36 de 200 casos completados (18,00%).
- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- Retroceso respecto a v3 en non-live single-turn AST (81,42% frente a 83,46%) y respecto a v4 en finalizacion de conversaciones simuladas en el test original (739 frente a 745 de 1.000).
- Los episodios con error de herramienta aumentaron de 111 a 133 en las conversaciones simuladas.
- No se ejecuto la seccion agentica de BFCL ni se reporta puntuacion global.
- Ollama no fue probado para esta version; las pruebas de humo se hicieron con llama.cpp en CPU.
- Requiere un cliente consciente de herramientas para suministrar esquemas y devolver resultados de ejecucion; sin el, el comportamiento de llamada a funciones no esta garantizado.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF
- Modelo base fusionado: https://huggingface.co/Sentovara/Sentinel-3Bv4.1
- Version anterior GGUF: https://huggingface.co/Sentovara/Sentinel-3Bv3-GGUF
- Evaluacion completa: https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF/blob/main/EVALUATION.md
- Resultados BFCL en CSV: https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF/resolve/main/bfcl.csv
- Resultados agregados en JSON: https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF/resolve/main/results.json
- Fichero Q4_K_M: https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF/resolve/main/Sentinel-3Bv4.1-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF/resolve/main/Sentinel-3Bv4.1-Q8_0.gguf
- Hashes SHA256: https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF/blob/main/LICENSE
- Integracion de Ollama con Hugging Face: https://huggingface.co/docs/hub/en/ollama
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/467be7e230bcba3ba9464fd6b3e594b3c6ed1beb
- SmolLM3-3B: https://huggingface.co/ (referencia truncada en la model card; URL completa no disponible)
