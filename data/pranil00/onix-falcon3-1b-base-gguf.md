# pranil00/ONIX-Falcon3-1B-Base-GGUF

## Resumen

ONIX-Falcon3-1B-Base-GGUF es una cuantizacion en formato GGUF (variante Q5_K_M) del modelo base Falcon3-1B-Base desarrollado por TII (Technology Innovation Institute). El autor de la conversion es el usuario pranil00, bajo la etiqueta "ONIX Community", y el resultado se publica con licencia Apache 2.0, la misma del modelo original. El objetivo de esta publicacion es ofrecer los pesos del modelo en un formato ligero y directamente ejecutable en herramientas como llama.cpp u Ollama, sin necesidad de infraestructura de GPU dedicada.

El modelo subyacente es un transformer decoder-only de aproximadamente 1.670 millones de parametros (segun los pesos en safetensors del modelo base), pensado para generacion de texto y como punto de partida para fine-tuning. Al tratarse de la variante *base* (no instruct), no incorpora alineamiento conversacional ni plantillas de chat predefinidas, por lo que su uso principal es la continuacion de texto y el ajuste posterior.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Falcon3 en hardware de consumo, con un fichero de pesos de aproximadamente 1,13 GB. Es una opcion practica para prototipado local, pruebas de pipelines de inferencia y experimentacion con cuantizacion, aunque la informacion publicada por el autor es muy escasa y no incluye datos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Falcon3-1B-Base) |
| Parametros totales | 1.669.408.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion Q5_K_M); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Falcon3-1B-Base es un transformer decoder-only de la familia Falcon3 de TII. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron fases de RLHF o DPO; al ser una variante *base*, es esperable que no incluya alineamiento por preferencias, pero este extremo no se confirma en los datos disponibles. Tampoco se especifican innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.) en la informacion facilitada.

La aportacion de este repositorio es la conversion a GGUF con cuantizacion Q5_K_M, realizada, segun el autor, en Apple Silicon con Metal y verificada mediante llama.cpp. El fichero resultante ocupa aproximadamente 1,13 GB. No se documentan metodos de calibracion de la cuantizacion ni comparaciones de perplejidad frente al modelo original.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompts (modelo base, sin instrucciones).
- Punto de partida para fine-tuning supervisado en tareas especificas.
- Ejecucion local en CPU y GPU de consumo mediante llama.cpp u Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (al ser un modelo base, no se espera de forma nativa).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado local de generacion de texto: permite probar prompts y flujos de continuacion en un portatil o equipo de sobremesa sin GPU dedicada, gracias al fichero GGUF de 1,13 GB ejecutable con llama.cpp.
- Base para fine-tuning de dominio: al ser un modelo base de 1,67B parametros, es adecuado como punto de partida para ajustar tareas concretas (clasificacion, extraccion, redaccion) con recursos modestos.
- Pruebas de pipelines de inferencia: sirve para validar integraciones con Ollama, llama.cpp o servidores compatibles con endpoints antes de escalar a modelos mayores.
- Educacion e investigacion: util para estudiar el efecto de la cuantizacion Q5_K_M frente a los pesos originales en tareas controladas.
- Generacion de texto en entornos con restricciones de hardware: despliegue en dispositivos con poca memoria, donde un modelo de mayor tamano no cabria.
- Experimentacion con cuantizacion: comparar el comportamiento de esta variante Q5_K_M con otras cuantizaciones del mismo modelo base para evaluar degradacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,2-1,5 GB con la cuantizacion Q5_K_M (fichero de 1,13 GB mas overhead de contexto y KV cache); el valor exacto depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, e incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (`ollama run pranil00/ONIX-Falcon3-1B-Base-GGUF`), y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Falcon3-1B-Base-GGUF (este) | 1,67B | no disponible | apache-2.0 | GGUF Q5_K_M | Cuantizacion de Falcon3-1B-Base |
| tiiuae/Falcon3-1B-Base | 1,67B | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Otros modelos ~1B (p. ej. Llama 3.2 1B, Qwen2.5-1.5B) | ~1-1,5B | variable | licencias propias | safetensors/GGUF | Alternativas de tamano similar; datos de rendimiento no disponibles en esta ficha |

La comparacion cuantitativa de rendimiento no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes sin fine-tuning previo.
- Riesgo de alucinacion y de generar contenido sesgado o inapropiado, especialmente al no haber pasado por RLHF.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Longitud de contexto no especificada en la informacion disponible.
- La cuantizacion Q5_K_M introduce perdida de precision respecto al modelo original; no se han publicado metricas de degradacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar los terminos del modelo base original antes de desplegar en produccion.
- No hay garantias de soporte ni mantenimiento por parte del autor de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Falcon3-1B-Base-GGUF
- Modelo base: https://huggingface.co/tiiuae/Falcon3-1B-Base
