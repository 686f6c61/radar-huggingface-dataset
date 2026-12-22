# SlayerLab/Wroblex-1.7B-v0.2-GGUF

## Resumen

Wroblex-1.7B-v0.2-GGUF es la distribucion cuantizada en formato GGUF del checkpoint SlayerLab/Wroblex-1.7B-v0.2, un modelo de lenguaje de 1.728.801.600 parametros (~1,7B) desarrollado por Fabryka AI / SlayerLab (Arkadiusz Slota). El modelo esta especializado en derecho polaco y almacena conocimiento de normativa directamente en sus pesos, sin depender de recuperacion externa (RAG), lo que lo hace util en escenarios con recursos limitados o sin acceso a una base documental.

La arquitectura corresponde a LFM3 (como indican las etiquetas del repositorio), con soporte nativo en llama.cpp desde la release b11960. Esta version GGUF se genero con llama.cpp release b13561 a partir de los pesos del modelo base y ofrece dos cuantizaciones (Q8_0 y Q4_K_M) pensadas para ejecucion local en CPU o GPU de gama consumer. Su relevancia actual radica en que permite desplegar un modelo juridico especializado en polaco en hardware modesto mediante llama-server u otros clientes compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia indicada en las etiquetas del repositorio; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura LFM3, segun las etiquetas del repositorio y la indicacion del autor de que se requiere un runtime de llama.cpp con soporte LFM3 (release b11960 o posterior). La cuantizacion se realizo con llama.cpp release b13561; aparte de la cuantizacion, la unica modificacion respecto al modelo base es el bloque de generacion de la plantilla de chat.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). El autor senala que el checkpoint incorpora conocimiento de normativa polaca en los pesos, sin recuperacion externa.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Conocimiento de normativa legal polaca almacenado en los pesos (sin RAG).
- Plantilla de chat integrada que emite siempre etiquetas think cerradas; el modo de razonamiento no se utiliza, por lo que el chat funciona en LM Studio y servidores compatibles con OpenAI sin flags adicionales.
- Compatibilidad con endpoints OpenAI (`/v1`) mediante llama-server.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistencia en consultas juridicas en polaco: el modelo puede responder preguntas sobre normativa polaca citando disposiciones almacenadas en sus pesos, sin necesidad de un pipeline de recuperacion documental.
- Despliegue local en estaciones de trabajo sin GPU dedicada: con la cuantizacion Q4_K_M (1,10 GB) puede ejecutarse en CPU mediante llama-server, lo que facilita prototipos y pruebas en equipos modestos.
- Integracion en aplicaciones compatibles con OpenAI: al exponer un endpoint `/v1`, puede conectarse a clientes existentes sin adaptadores adicionales.
- Clasificacion y resumen de textos legales en polaco: util para preprocesar contratos o expedientes en flujos internos de despachos y departamentos juridicos.
- Generacion de borradores de documentos legales: el modelo puede redactar textos preliminares en polaco que un profesional revisa posteriormente.
- Investigacion academica sobre modelos especializados de dominio: sirve como punto de partida para estudiar el rendimiento de modelos pequenos con conocimiento juridico en los pesos.
- Prototipado de chatbots de atencion ciudadana: con la ventana de contexto configurable (el ejemplo usa 8192 tokens) puede gestionar conversaciones multi-turno basicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con Q4_K_M y 1,85 GB con Q8_0 (tamanos de fichero; la VRAM real depende del contexto y del runtime).
- GPU recomendadas: no se especifican; por tamano, cabe en practicamente cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Ejecucion en CPU: viable con llama.cpp dado el tamano reducido de los ficheros.
- Opciones de despliegue: llama.cpp (llama-server, release b11960 o posterior para soporte LFM3), LM Studio (versiones recientes; las antiguas informan de "unsupported architecture"), clientes compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. Como referencia estructural, se puede comparar con otros modelos de ~1,7B en GGUF, pero no hay cifras de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Wroblex-1.7B-v0.2-GGUF | ~1,7B | no disponible | LFM Open License v1.0 | GGUF |
| Alternativas de ~1,7B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigacion experimental; el autor indica explicitamente que no constituye asesoramiento legal.
- El modelo puede citar disposiciones desactualizadas o incorrectas; localizar un articulo de memoria no garantiza que el texto sea correcto.
- Riesgo de alucinacion en citas normativas: cualquier uso profesional requiere verificacion humana.
- Idiomas limitados a polaco e ingles; no se documenta soporte de otros idiomas.
- Licencia LFM Open License v1.0: el uso comercial esta condicionado a que el usuario o su entidad juridica no supere el umbral de 10 millones de USD de ingresos anuales (seccion 5).
- Requiere un runtime de llama.cpp con soporte LFM3 (b11960 o posterior); versiones antiguas de LM Studio fallan con "unsupported architecture".
- El modo de razonamiento (etiquetas think) no se utiliza; la plantilla emite siempre etiquetas cerradas.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SlayerLab/Wroblex-1.7B-v0.2-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wroblex-1.7B-v0.2
- Licencia (LFM Open License v1.0): fichero LICENSE del repositorio
- Aviso de modificaciones: fichero MODIFIED.txt del repositorio
