# pearsonkyle/gemma4-e4b-coder-gguf

## Resumen

`pearsonkyle/gemma4-e4b-coder-gguf` es la version cuantizada en formato GGUF de `pearsonkyle/gemma4-e4b-coder`, un fine-tune de Gemma 4 E4B (Google) orientado a agentes que invocan herramientas mediante el Model Context Protocol (MCP). El modelo base tiene 7.518.069.290 parametros segun los metadatos del Hub y el repo publica cinco ficheros GGUF de entre 3,55 y 5,79 GiB, con plantilla de chat embebida en cada fichero y un drafter incluido para decodificacion especulativa.

El proposito del modelo es reducir las llamadas repetidas a herramientas y mejorar el comportamiento agentico en entornos de codigo, con soporte explicito de tool calling, function calling y MCP. La cuantizacion recomendada por el autor es `IQ4_XS` (4,72 GiB), generada con imatrix, aunque el propio autor advierte de que pierde precision en uso intensivo de MCP con el modo de razonamiento desactivado. La licencia es Gemma, los idiomas declarados se limitan al ingles y la fecha de creacion del repo es el 2 de septiembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de `llama-server -c 131072`) |
| Tipos de cuantizacion | GGUF con IQ4_XS (recomendada), Q5_K_M, Q6_K y ficheros de 3 bits; build W4A16 (GPTQ) separado para vLLM |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base `pearsonkyle/gemma4-e4b-coder`) |

Otros datos relevantes de la model card: cinco ficheros GGUF de 3,55 a 5,79 GiB, tamano del repo 30,9 GB, modelo a plena precision de 14,9 GiB, drafter `drafter/drafter-Q8_0.gguf` incluido y etiquetas que mencionan decodificacion especulativa y MTP.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: se indica que es un fine-tune de Gemma 4 E4B, pero no se detalla si emplea transformer denso, Mixture of Experts, atencion lineal u otra variante. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas del repo apuntan a un ajuste orientado a codigo, uso de herramientas, function calling, agentes y MCP.

Las innovaciones tecnicas que si aparecen documentadas son de despliegue y no de entrenamiento: cuantizacion con imatrix, plantilla de chat embebida en cada fichero GGUF, soporte de decodificacion especulativa con drafter incluido y referencia a MTP. El autor indica que el modelo base a plena precision ocupa 14,9 GiB y que para vLLM debe usarse la build W4A16 (`pearsonkyle/gemma4-e4b-coder-gptq-w4a16`) en lugar de los GGUF.

## Capacidades

- Generacion de texto conversacional en ingles con pipeline `text-generation`.
- Tool calling y function calling, con enfasis en llamadas a herramientas a traves del Model Context Protocol (MCP).
- Comportamiento agentico: el modelo esta ajustado para reducir llamadas repetidas a herramientas y para operar en bucles de varios pasos.
- Integracion en harnesses de codigo (la model card menciona "coding harnesses").
- Modo de razonamiento conmutable: la model card distingue resultados con el modo de pensamiento activado y desactivado (etiquetas think).
- Decodificacion especulativa mediante drafter Q8_0 incluido en el repo.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes de codigo con MCP: el modelo puede conectarse a servidores MCP y ejecutar herramientas (lectura de ficheros, ejecucion de tests, consultas a APIs) dentro de un bucle agentico, gracias a su ajuste especifico para tool calling y a la reduccion de llamadas repetidas.
- Asistentes de desarrollo integrados en el IDE: con 131.072 tokens de contexto y plantilla de chat embebida, puede mantener conversaciones largas sobre un repositorio y sugerir cambios de codigo en ingles.
- Ejecucion local en portatil o estacion de trabajo: los ficheros GGUF de 3,55 a 5,79 GiB permiten correr el modelo en llama.cpp u aplicaciones basadas en el, sin GPU de datacenter, para tareas de generacion de codigo y agentes ligeros.
- Automatizacion de pipelines de CI/CD con function calling: el modelo puede invocar herramientas definidas por el usuario para lanzar builds, consultar logs o abrir incidencias, siempre que se use una cuantizacion de mayor precision (Q5_K_M, Q6_K) o la build W4A16 en caso de uso intensivo de herramientas.
- Prototipado de agentes MCP en investigacion: el repo incluye drafter para decodificacion especulativa, lo que facilita experimentar con latencias bajas en entornos de prueba.
- Servicio de generacion de texto en ingles con vLLM: usando la build W4A16 (no los GGUF), el modelo puede servirse con mayor throughput en entornos de produccion que ya usan vLLM.
- Evaluacion comparativa de cuantizaciones: el autor publica resultados de pruebas de apps (Deck Doctor MCP, Exoplanet Science Lab MCP, loop benchmark) que permiten medir el coste de IQ4_XS frente a plena precision en tareas agenticas.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los de pruebas internas del autor con la cuantizacion IQ4_XS frente a plena precision:

| Prueba | IQ4_XS | Plena precision |
|---|---|---|
| Deck Doctor MCP (llamada unica, thinking off) | 0,759 | 0,939 |
| Exoplanet Science Lab MCP benchmark (thinking off) | 0,526 | 0,700 |
| Loop benchmark (thinking off) | 49 % resueltos; 0 bucles en 84 intentos | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,72 GiB para el fichero IQ4_XS, hasta 5,79 GiB para los ficheros mayores; el modelo a plena precision ocupa 14,9 GiB.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, el modelo cabe en GPU de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) usando IQ4_XS o Q5_K_M.
- Cabe en GPU de consumo: si, con cuantizaciones de 4 a 6 bits.
- Opciones de despliegue: llama.cpp y aplicaciones construidas sobre el (`llama-server` con `-ngl 99 --jinja`), con drafter Q8_0 para decodificacion especulativa; para vLLM se indica usar la build W4A16 (`pearsonkyle/gemma4-e4b-coder-gptq-w4a16`). No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda pasar manualmente los parametros de muestreo (temperature 0,6, top_k 64, top_p 0,95, sin penalizacion de repeticion) porque llama.cpp ignora `generation_config.json`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion interna disponible es entre cuantizaciones del mismo modelo (IQ4_XS frente a plena precision y frente a la build W4A16 para vLLM), descrita en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| pearsonkyle/gemma4-e4b-coder-gguf | 7.518.069.290 | 131.072 | gemma | GGUF |
| pearsonkyle/gemma4-e4b-coder (base) | 7.518.069.290 | no disponible | gemma | safetensors |
| pearsonkyle/gemma4-e4b-coder-gptq-w4a16 | no disponible | no disponible | gemma | GPTQ W4A16 |

## Limitaciones y advertencias

- La cuantizacion IQ4_XS, recomendada por el autor, pierde precision en uso intensivo de MCP con el modo de pensamiento desactivado: el modelo responde de memoria en lugar de invocar la herramienta (0,759 frente a 0,939 en Deck Doctor MCP; 0,526 frente a 0,700 en Exoplanet Science Lab MCP). Para uso con muchas herramientas se recomienda la build W4A16 o ficheros Q5_K_M y Q6_K.
- Los ficheros de 3 bits no fueron probados en las aplicaciones segun la model card.
- llama.cpp ignora `generation_config.json`, por lo que hay que pasar manualmente temperature, top_k, top_p y desactivar la penalizacion de repeticion; de lo contrario el muestreo no sera el recomendado.
- Idiomas: solo se declara ingles, lo que limita su uso en castellano u otros idiomas.
- Licencia Gemma: existen restricciones de uso comercial y obligaciones especificas que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero al ser un fine-tune de un modelo base de Google hereda los sesgos y limitaciones de este, no detallados aqui.
- Arquitectura y datos de entrenamiento no documentados, lo que dificulta evaluar el comportamiento fuera de los casos de prueba del autor.
- El modelo esta ajustado para agentes y codigo; su rendimiento en tareas generales de conversacion no esta medido en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gguf
- Modelo base: https://huggingface.co/pearsonkyle/gemma4-e4b-coder
- Build W4A16 para vLLM: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gptq-w4a16
