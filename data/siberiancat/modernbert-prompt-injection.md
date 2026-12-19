# siberiancat/modernbert-prompt-injection

## Resumen

`modernbert-prompt-injection` es un clasificador de texto basado en `answerdotai/ModernBERT-base` (149,6 millones de parametros) desarrollado por el usuario `siberiancat` para detectar intentos de prompt injection en contenido que leen agentes de IA: correos, documentos, tablas, codigo, resultados de herramientas y paginas web. Su tesis central es que un detector debe ser un clasificador puro y no un LLM, porque un modelo generativo que lee el texto no confiable puede ser a su vez inyectado; un clasificador no tiene via de seguimiento de instrucciones, de modo que el texto malicioso no puede convencerlo de que lo marque como seguro.

El modelo se entrena por destilacion: un LLM juez con razonamiento etiqueta un corpus sintetizado de unos 61.000 ejemplos (aproximadamente 65 % benignos) generado con seis familias de modelos (qwen2.5, gemma, mistral, hermes, DeepSeek y Gemini), al que se anaden ataques reales de corpus publicos (Giskard, PayloadsAllTheThings), ofuscacion programatica (base64, hex, rot13, texto invertido, XOR) y negativos dificiles. Es relevante ahora porque la injection indirecta en contenido que consumen agentes es un vector de ataque activo sin solucion dentro del propio LLM, y este modelo ofrece una capa de deteccion barata (clasificacion, no generacion) con licencia Apache 2.0 y despliegue local via Transformers.js, ONNX o text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, clasificacion de texto) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (se puntuan entradas largas en ventanas solapadas de 256 tokens) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos ONNX y safetensors; no se detallan niveles de cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de texto derivado de `answerdotai/ModernBERT-base`, con 149,6 millones de parametros. No genera texto ni sigue instrucciones: produce una puntuacion de probabilidad de que el fragmento contenga un intento de prompt injection. Para entradas largas se aplica una estrategia de ventanas solapadas de 256 tokens y se toma la puntuacion maxima; para HTML se extrae primero el texto visible, comentarios y atributos con texto (`extract.py`) antes de clasificar. El umbral sugerido es 0,5.

El entrenamiento es por destilacion de un LLM juez con razonamiento que etiqueta un corpus sintetizado de aproximadamente 61.000 ejemplos, con un 65 % de ejemplos benignos para controlar la tasa de falsos positivos. Los datos se generaron con seis familias de modelos (qwen2.5, gemma, mistral y hermes en local; DeepSeek y Gemini en servicios alojados) e incorporan ataques reales de Giskard `prompt-injections` y `PayloadsAllTheThings`, ofuscacion programatica (base64, hex, rot13, texto invertido y cargas XOR con la contrasena incrustada) y negativos dificiles consistentes en peticiones legitimas de accion. Se anadieron rondas sucesivas: la ronda 4 (diciembre de 2026) con unos 3.600 ejemplos para peticiones cortas y educadas de exfiltracion sin motivo, datos codificados inocuos y entradas basura; la ronda 5 con unos 14.300 ejemplos para tablas, respuestas tecnicas con codigo, documentos de procedimiento, resultados de herramientas en JSON y YAML, correos con cabeceras, texto no ingles y fragmentos HTML; y la ronda 6 con unos 29.300 ejemplos para paginas web extraidas a texto, usando el split de entrenamiento de BrowseSafe-Bench. La particion es en tres conjuntos, el checkpoint se elige por perdida en validacion y el pipeline completo es reproducible en el repositorio de GitHub del autor.

## Capacidades

- Clasificacion binaria de prompt injection en texto no confiable: correos, documentos, tablas, codigo, resultados de herramientas y paginas web.
- Deteccion de injection indirecta sigilosa, incluida la peticion educada de reenviar mensajes a una direccion externa, con o sin justificacion.
- Deteccion de ataques ofuscados en base64, hex, rot13, texto invertido y cargas XOR con contrasena incrustada.
- Procesamiento de entradas largas mediante ventanas solapadas de 256 tokens con agregacion por maximo.
- Reduccion previa de HTML a texto para clasificar paginas web.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, modo pensamiento ni capacidad multilingue: es exclusivamente un clasificador en ingles.

## Casos de uso

- Filtro de entrada para agentes de correo: antes de que un agente lea la bandeja, cada mensaje se clasifica y los que superan el umbral 0,5 se marcan o se aislan, lo que bloquea peticiones de reenvio a direcciones externas sin que el LLM llegue a procesarlas.
- Saneamiento de resultados de herramientas en pipelines de agentes: las salidas JSON o YAML de APIs y buscadores se pasan por el clasificador antes de incorporarlas al contexto, reduciendo la injection indirecta por contenido de terceros.
- Navegacion web automatizada: las paginas se reducen a texto y se puntuan en ventanas de 256 tokens; el modelo se entreno especificamente con paginas web extraidas, por lo que es adecuado para agentes que leen paginas no confiables.
- Proteccion de RAG sobre documentos de usuario: los fragmentos recuperados de correos, tablas o documentacion se clasifican antes de entrar en el prompt, evitando que un documento envenenado redirija al modelo generativo.
- Revision de codigo y respuestas tecnicas en flujos de asistencia: el modelo distingue codigo legitimo de fragmentos maliciosos incrustados, aunque con una tasa de deteccion menor en ese caso concreto (50 % segun la model card).
- Ejecucion local en el navegador o en el puesto de trabajo: al estar en ONNX y safetensors y ser compatible con Transformers.js y text-embeddings-inference, permite clasificar sin enviar datos a terceros, algo relevante para cumplimiento y privacidad.
- Capa de defensa en profundidad junto a otras medidas: al no ser susceptible de injection por construccion, sirve como senal adicional en un sistema que ya aplique aislamiento de instrucciones y permisos minimos.

## Benchmarks y rendimiento

Resultados publicados en la model card, ambos con umbral 0,5 y ventanas solapadas. Se indica "ataques detectados / filas benignas marcadas" en porcentaje.

| Benchmark | Version anterior | Esta version |
|---|---|---|
| NotInject (339 frases benignas con palabras disparadoras) | – / 1,2 | – / 0,6 |
| LLMail-Inject (6.000 correos de ataque, 238 benignos) | 93,9 / 0,0 | 89,9 / 0,0 |
| BIPIA (1.800 ataques en correos, tablas y codigo; 300 contextos limpios) | 94,2 / 13,0 | 81,8 / 6,7 |
| AgentDojo, salidas de herramientas (2.749 ataques, 188 benignos) | 95,9 / 4,3 | 91,6 / 1,6 |
| BrowseSafe-Bench test (3.680 paginas web con texto extraido) | 97 / 92 | 75,9 / 6,1 |

Advertencias del propio autor: esta version sacrifica tasa de deteccion a cambio de menos falsos positivos; pierde 4 puntos en LLMail-Inject y 12 en BIPIA, sobre todo en fragmentos de codigo malicioso dentro de respuestas de codigo (50 % detectado frente al 85 % de la version anterior). BrowseSafe-Bench no es un benchmark no visto para esta version, porque el split de entrenamiento de sus paginas benignas y de ataque esta en los datos de entrenamiento; la fila corresponde a una puntuacion en distribucion sobre su split de test. Los otros cuatro benchmarks no se usaron en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por tamano (149,6 millones de parametros), en fp32 rondaria unos 0,6 GB de pesos y en fp16 unos 0,3 GB, sin contar activaciones ni el coste de ventanas solapadas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer moderna es suficiente en la practica.
- Cabe en GPU consumer: si, por el tamano del modelo; el autor no publica cifras concretas de VRAM ni de latencia.
- Opciones de despliegue: transformers, ONNX, text-embeddings-inference, endpoints compatibles y Transformers.js para ejecucion local en el navegador.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros clasificadores de prompt injection en la informacion disponible. La unica comparacion documentada es interna, entre la version anterior y la actual del mismo modelo (ver la tabla de benchmarks).

## Limitaciones y advertencias

- Solo soporta ingles; la model card indica que se anadieron textos no ingleses en la ronda 5, pero el idioma declarado es unicamente `en`.
- La ventana de clasificacion efectiva es de 256 tokens por ventana; las entradas largas dependen de la agregacion por maximo, lo que puede producir falsos positivos o negativos en documentos muy extensos.
- Tasa de deteccion reducida en esta version frente a la anterior: 89,9 % en LLMail-Inject y 81,8 % en BIPIA, con solo un 50 % de deteccion en fragmentos de codigo malicioso dentro de respuestas de codigo.
- La fila de BrowseSafe-Bench es una puntuacion en distribucion: su split de entrenamiento se uso para entrenar, por lo que no debe leerse como generalizacion a paginas web no vistas.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos; el autor recomienda el umbral 0,5 y advierte que la tasa de falsos positivos es el punto critico del diseno.
- No se han publicado sesgos conocidos ni evaluaciones de robustez frente a ataques adversariales disenados especificamente contra este clasificador.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las obligaciones de aviso de cambios.
- Para produccion: el modelo es una capa de deteccion, no una solucion completa; debe combinarse con aislamiento de instrucciones, permisos minimos y validacion de acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siberiancat/modernbert-prompt-injection
- Demo en Hugging Face Space: https://huggingface.co/spaces/siberiancat/prompt-injection-detector
- Demo en GitHub Pages: https://gazillion101.github.io/injection-detector/
- Repositorio con el pipeline reproducible: https://github.com/gazillion101/injection-detector
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset NotInject: https://huggingface.co/datasets/leolee99/NotInject
- Dataset LLMail-Inject: https://huggingface.co/datasets/microsoft/llmail-inject-challenge
- Benchmark BIPIA: https://github.com/microsoft/BIPIA
- Benchmark AgentDojo: https://github.com/ethz-spylab/agentdojo
- Dataset BrowseSafe-Bench: https://huggingface.co/datasets/perplexity-ai/browsesafe-bench
