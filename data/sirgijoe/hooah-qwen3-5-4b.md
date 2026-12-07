# Sirgijoe/Hooah-Qwen3.5-4B

## Resumen

Hooah-Qwen3.5-4B es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario Sirgijoe, especializado en la generacion de programas en Hooah, un lenguaje de programacion disenado especificamente para que modelos de IA de tamano reducido puedan escribir codigo correcto y legible para humanos. El modelo se distribuye como un archivo GGUF de 4 bits (Q4_K_M) y esta pensado para ejecutarse en entornos locales mediante Ollama.

El modelo se encuentra en fase beta y sigue en entrenamiento activo, segun advierte el propio autor. Con 4.326.350.848 parametros totales y un tamano de repositorio de 2,8 GB, hereda la arquitectura y el contexto del Qwen3.5-4B original, aunque la model card no detalla estas especificaciones. Su relevancia radica en ser un experimento de code generation restringida a un dominio muy concreto: un lenguaje propietario que requiere incluir el manual de campo (field manual) en el system prompt para funcionar correctamente.

La propuesta es deliberadamente acotada: el modelo no conoce Hooah de forma autonoma y necesita el documento `docs/FM.md` como contexto para generar codigo valido. En su benchmark interno Val-104 obtiene 38 aciertos de 100 en el primer intento y 40 tras una ronda de reparacion, con un margen de error de mas o menos 10 puntos. Es, por tanto, una herramienta experimental para desarrolladores interesados en lenguajes asistidos por IA, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B ni la composicion del dataset de ajuste fino. Se sabe que el modelo parte de Qwen/Qwen3.5-4B y que ha sido entrenado especificamente para la sintaxis de Hooah v3, un lenguaje cuyo compilador, codigo fuente y manual de campo estan publicados en el repositorio de GitHub del autor. El ajuste fino se ha realizado sobre tareas de generacion de programas en ese lenguaje, evaluadas mediante tests automatizados en el benchmark Val-104.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal no reside en la arquitectura sino en el enfoque: un lenguaje disenado para que modelos pequenos generen codigo correcto, con un manual de campo que se inyecta en el system prompt para compensar el desconocimiento previo del modelo sobre la sintaxis.

## Capacidades

- Generacion de programas en el lenguaje Hooah v3, condicionada a la inclusion del manual de campo (`docs/FM.md`) en el system prompt.
- Generacion de codigo en un unico dominio restringido; sin el manual, el modelo mezcla sintaxis de otros lenguajes.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado rapido en Hooah: un desarrollador puede pedir al modelo un programa inicial en Hooah y validarlo despues con `hua test`, aprovechando que el lenguaje esta pensado para ser legible y verificable.
- Generacion asistida con reparacion iterativa: dado que el modelo acierta cerca del 40 % tras una ronda de reparacion, encaja en flujos de best-of-several-tries donde se generan varias propuestas y se filtran con el compilador.
- Educacion sobre Hooah: el modelo puede servir como asistente para explicar o ejemplificar construcciones del lenguaje, siempre con el manual de campo como contexto.
- Investigacion en code generation de dominio restringido: util para estudiar como modelos de 4B se adaptan a lenguajes nuevos mediante ajuste fino y contexto inyectado.
- Evaluacion de pipelines de validacion: el benchmark Val-104 y el compilador `hua test` permiten medir de forma objetiva la calidad del codigo generado en un entorno controlado.
- Despliegue local en hardware modesto: al distribuirse como GGUF Q4_K_M de 2,8 GB, puede ejecutarse con Ollama en equipos de consumo para pruebas y experimentacion.
- Integracion en flujos de CI para validacion de sintaxis Hooah: el modelo puede generar candidatos que se validan automaticamente con el compilador antes de aceptarse.

## Benchmarks y rendimiento

Resultados del benchmark interno Val-104 (104 tareas retenidas, 100 con tests, un intento mas una ronda de reparacion, temperatura 0,6, compilador actual). El autor indica una precision de mas o menos 10 puntos a este tamano.

| Metrica | Resultado |
|---|---|
| Primer intento (passes de 100) | 38 |
| Tras una ronda de reparacion (passes de 100) | 40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el archivo GGUF Q4_K_M de 2,8 GB, mas overhead de contexto.
- Cabe en GPUs de consumo: cualquier GPU con 4 GB o mas de VRAM deberia poder ejecutarlo en cuantizacion Q4_K_M.
- GPUs recomendadas: RTX 3060, RTX 4060, RTX 4090 o superiores; tambien funciona en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (comando documentado: `ollama run hf.co/Sirgijoe/Hooah-Qwen3.5-4B`), llama.cpp y cualquier runtime compatible con GGUF.
- Parametros de muestreo sugeridos por el autor: temperatura 1,0 (0,6 para codigo), top_k 20, top_p 0,95.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| Hooah-Qwen3.5-4B | 4,33 B | no disponible | Apache-2.0 | GGUF | Hooah v3 (beta) |
| Qwen/Qwen3.5-4B (base) | 4 B aprox. | no disponible | Apache-2.0 | no disponible | Proposito general |
| Alternativas de code generation de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables especializados en Hooah, dado que es un lenguaje propio del autor.

## Limitaciones y advertencias

- Estado beta: el modelo sigue en entrenamiento; los resultados cambiaran y los archivos se reemplazaran manteniendo el mismo nombre.
- Requiere el manual de campo (`docs/FM.md`) en el system prompt; sin el, mezcla sintaxis de otros lenguajes y falla.
- Solo conoce la sintaxis de Hooah v3 tal como aparece en el manual de campo.
- Calidad limitada: aproximadamente 40 de 100 tareas correctas tras una reparacion, con margen de error de mas o menos 10 puntos.
- No apto para uso en produccion sin validar el codigo con `hua test`.
- Riesgo de alucinacion y de generar codigo casi correcto que falla tests; se recomienda best-of-several-tries y reparacion.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: no documentadas.
- Licencia Apache-2.0, igual que el modelo base, lo que permite uso comercial, aunque la calidad beta desaconseja produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sirgijoe/Hooah-Qwen3.5-4B
- Repositorio del lenguaje Hooah (codigo fuente, compilador y manual): https://github.com/sirgijoe/hooah
- Manual de campo: https://github.com/sirgijoe/hooah/blob/main/docs/FM.md
- Benchmark ledger: `docs/BENCHMARK-LEDGER.md` en el repositorio de GitHub
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
