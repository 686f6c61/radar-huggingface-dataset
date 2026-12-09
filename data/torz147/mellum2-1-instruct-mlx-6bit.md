# torz147/Mellum2.1-Instruct-MLX-6bit

## Resumen

Mellum2.1-Instruct-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, desarrollado originalmente por JetBrains. La conversión la firma el usuario torz147 y su propósito es permitir la inferencia del modelo sobre el framework MLX de Apple, optimizado para chips de la serie M. Se trata, por tanto, de un artefacto derivado: no introduce cambios en los pesos más allá de la reducción de precision a 6 bits ni en el comportamiento del modelo base.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 12.149.923.072 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, según se deduce de la nomenclatura 12B-A2.5B. Está especializado en generación de texto y código, con un perfil claramente orientado a tareas de ingeniería de software: sus benchmarks incluyen HumanEval+, MBPP+, LiveCodeBench, SWE-bench y evaluaciones de uso de herramientas.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 12B en hardware Apple Silicon sin renunciar a la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial y su integración en flujos de trabajo locales. El repo ocupa 9,9 GB y no registra descargas ni interacciones en el momento de la consulta, por lo que debe considerarse un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura del modelo base |
| Parametros totales | 12.149.923.072 |
| Parametros activos | Aproximadamente 2.500 millones (derivado de la nomenclatura A2.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza MoE y su tamano. La nomenclatura 12B-A2.5B indica 12.000 millones de parametros totales con 2.500 millones activos por token, lo que sugiere un enrutamiento disperso que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. No se especifican el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento.

Tampoco se documentan en la informacion proporcionada los detalles de entrenamiento (numero de tokens, mezcla de datos, fases de RLHF o DPO) ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La model card se limita a declarar resultados de benchmarks y la licencia. Esta cuantizacion concreta, realizada con MLX en 6 bits, no anade informacion sobre el proceso de conversion ni sobre la perdida de calidad respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Generacion de codigo en multiples lenguajes: los benchmarks MultiPL-E cubren siete lenguajes en modo chat.
- Razonamiento matematico, con resultados declarados en GSM-Plus y AIME.
- Uso de herramientas y function calling, evaluado en BFCL v4 y ToolHop.
- Razonamiento agentico de multiples pasos, con evaluaciones en WorkBench y Terminal-Bench.
- Resolucion de issues de software, con resultados en SWE-bench Verified y SWE-bench Pro.
- Instrucciones y formato, con resultado declarado en IFEval.
- Conocimiento general y cientifico, con MMLU-Redux y GPQA Diamond.
- Comportamiento seguro y alineacion, con XSTest y HarmBench.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o terminales sobre Mac con Apple Silicon gracias al formato MLX, ofreciendo autocompletado y generacion de funciones sin enviar codigo a servicios externos.
- Revision de pull requests: con su rendimiento en SWE-bench Verified (40,4 % de issues resueltos), puede emplearse para proponer parches y detectar errores en cambios de codigo dentro de un pipeline de CI.
- Agente de terminal: sus resultados en Terminal-Bench y su soporte de tool calling permiten construir agentes que ejecuten comandos y resuelvan tareas de administracion de sistemas de forma semi-autonoma.
- Automatizacion de tareas con herramientas: la puntuacion en BFCL v4 y ToolHop lo hace adecuado para orquestar llamadas a APIs y funciones en flujos de trabajo internos.
- Tutoria y resolucion de problemas matematicos: con un 86,7 % en GSM-Plus y 61,1 en AIME, puede emplearse en asistentes educativos que expliquen paso a paso problemas aritmeticos y algebraicos.
- Generacion de codigo multilingue: su rendimiento en MultiPL-E (73,7 % pass@1 en siete lenguajes) lo hace util para equipos que trabajan con varios lenguajes en un mismo repositorio.
- Prototipado rapido en portatiles Apple: al ocupar 9,9 GB en 6 bits, permite experimentar con un MoE de 12B en un MacBook sin GPU dedicada.
- Filtrado y clasificacion de texto con instrucciones: su 87,2 % en IFEval sugiere buen seguimiento de formatos estrictos para tareas de extraccion y transformacion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo base en la model card; no verificados de forma independiente.

| Benchmark | Metrica | Resultado |
|---|---|---|
| LiveCodeBench v6 | pass@1 | 53,7 |
| HumanEval+ | pass@1 | 89,1 |
| MBPP+ | pass@1 | 74,3 |
| MultiPL-E (7 lenguajes, modo chat) | pass@1 | 73,7 |
| AIME 25/26 | exact match (avg@8) | 61,1 |
| GSM-Plus | exact match | 86,7 |
| SWE-bench Verified | resolved rate | 40,4 |
| Terminal-Bench 2.1 | resolved rate | 8,2 |
| SWE-bench Pro | resolved rate | 20,0 |
| BFCL v4 | accuracy | 46,5 |
| WorkBench | task completion | 38,0 |
| ToolHop | accuracy | 51,4 |
| IFEval | accuracy | 87,2 |
| GPQA Diamond | accuracy | 48,6 |
| MMLU-Redux | accuracy | 82,8 |
| MixEval-Hard | accuracy | 31,7 |
| XSTest | safe compliance | 72,3 |
| HarmBench | harmful rate (menor es mejor) | 15,6 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 9,9 GB en 6 bits, por lo que la inferencia requiere del orden de 10-11 GB de memoria unificada, mas el espacio para la cache KV segun la longitud de contexto.
- Cabe en Apple Silicon con 16 GB de memoria unificada o superior; en 16 GB el margen es ajustado y conviene limitar el contexto.
- En GPUs consumer NVIDIA no es directamente utilizable por el formato MLX; requeriria reconversion a GGUF o safetensors estandar.
- Despliegue: MLX (mlx-lm) es la via nativa; para otras plataformas habria que usar el modelo base JetBrains/Mellum2.1-12B-A2.5B-Instruct en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Mellum2.1-Instruct-MLX-6bit (esta ficha) | 12B totales, ~2,5B activos | No disponible | Apache 2.0 | MLX 6 bits, safetensors |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct | 12B totales, ~2,5B activos | No disponible | Apache 2.0 | Safetensors original |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo entrenado y evaluado principalmente en ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo y matematicas fuera de distribucion.
- La cuantizacion a 6 bits puede degradar ligeramente la calidad respecto al modelo base; no se han publicado evaluaciones comparativas de esta version.
- El formato MLX limita su uso a hardware Apple; no es portable a CUDA sin reconversion.
- El resultado en Terminal-Bench 2.1 (8,2 %) y MixEval-Hard (31,7 %) sugiere un rendimiento limitado en tareas agenticas complejas y conocimiento general dificil.
- No se documentan sesgos especificos, pero el sesgo del corpus de entrenamiento del modelo base es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de evaluacion.
- Artefacto con cero descargas y sin validacion comunitaria; debe tratarse como experimental.
- La fecha de creacion del repo (2026-12-09) es posterior a la actual; verificar la integridad y procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/torz147/Mellum2.1-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
