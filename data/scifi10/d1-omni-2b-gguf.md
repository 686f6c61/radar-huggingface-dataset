# scifi10/d1-Omni-2B-GGUF

## Resumen

d1-Omni-2B es un modelo multimodal de Liquid AI distribuido en formato GGUF (cuantizacion Q8_0) para su uso con llama.cpp. Este repositorio concreto, publicado por el usuario scifi10, es un espejo (mirror) de los ficheros originales `d1-Omni-2B-Q8_0.gguf` y `mmproj-d1-Omni-2B-Q8_0.gguf` del repositorio upstream `LiquidAI/d1-Omni-2B-GGUF`, fijado a la revision `36707287af55fc9ab03e34bda6a6cc82075499b1`. El autor declara que se mantiene como fuente de aprovisionamiento autoritativa para el almacenamiento local de modelos de la aplicacion Nevail.

El modelo tiene 1.728.801.600 parametros (aproximadamente 1,73 mil millones) segun los datos de safetensors, y se distribuye bajo la LFM Open License v1.0, con copyright de Liquid AI, Inc. La model card lo etiqueta como multimodal, conversacional y orientado a toma de decisiones, e incluye un fichero `mmproj` separado, lo que confirma el soporte de entrada de imagenes mediante proyector multimodal en llama.cpp.

La relevancia de este repositorio es fundamentalmente practica: ofrece los pesos cuantizados en Q8_0 listos para ejecutarse en llama.cpp sin necesidad de conversion, con un tamano de repositorio de 2,2 GB. No aporta modificaciones tecnicas sobre el modelo original; es una redistribucion. Cualquier evaluacion de capacidades debe remitirse al repositorio upstream de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector `mmproj`; arquitectura base no detallada en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (aprox. 1,73 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica incluida en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para el proyector multimodal |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. Los metadatos indican que es multimodal y que requiere un fichero `mmproj` independiente, patron habitual en llama.cpp para modelos que combinan un codificador visual con un modelo de lenguaje: el `mmproj` contiene el proyector que traduce las representaciones visuales al espacio de embeddings del LLM. El tag "decision-model" sugiere un enfoque de entrenamiento orientado a tareas de decision o agenticas, aunque no se especifica en que consiste.

No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas. El repositorio es un espejo de pesos ya entrenados por Liquid AI; no documenta el proceso de entrenamiento. Para obtener esa informacion habria que consultar la model card del repositorio upstream `LiquidAI/d1-Omni-2B`.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Procesamiento de entrada multimodal (imagenes) mediante el proyector `mmproj` incluido.
- Orientacion a toma de decisiones, segun el tag "decision-model"; el alcance concreto de esta capacidad no esta documentado en la informacion disponible.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que indica que puede servirse a traves de infraestructura de inferencia estandar.
- Ejecucion local via llama.cpp.
- Soporte de tool calling, agentes, razonamiento matematico o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en aplicaciones de escritorio: el modelo puede integrarse en llama.cpp dentro de una aplicacion nativa (como el caso declarado de Nevail) para ofrecer chat con contexto multimodal sin depender de la nube, con un peso de 2,2 GB en disco.
- Procesamiento de imagenes en local: gracias al fichero `mmproj`, se pueden enviar imagenes junto a preguntas de texto para tareas de descripcion o extraccion de informacion, sin salir del dispositivo.
- Clasificacion y decision asistida: el tag "decision-model" sugiere su uso en flujos donde el modelo debe elegir entre opciones o rutas de accion; util para enrutadores o asistentes de triaje en aplicaciones con recursos limitados.
- Prototipado rapido de pipelines multimodales: al estar en GGUF Q8_0, permite validar un flujo imagen-texto con llama.cpp en minutos, sin conversion de pesos ni GPU dedicada.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente y pesar poco mas de 2 GB, encaja en equipos de sobremesa o portatiles para procesar datos sensibles que no deben enviarse a APIs externas.
- Base para experimentacion con modelos pequenos multimodales: su tamano (~1,73 B parametros) lo hace adecuado para pruebas de integracion, evaluacion de latencia y comparativas frente a modelos mayores en el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ronda los 1,8-2 GB para los pesos del LLM; el `mmproj` anade una cantidad adicional no especificada. Con overhead de contexto, un presupuesto de 3-4 GB de VRAM es realista, aunque no se confirma en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) deberia poder alojarlo; para mayor throughput, RTX 4090 o A100/H100 aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, con cuantizacion Q8_0 y margen para el proyector multimodal.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (previa importacion del GGUF y su `mmproj`), y servidores compatibles con endpoints. vLLM y TGI no soportan GGUF de forma generalizada, por lo que no son opciones directas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| d1-Omni-2B (este repo) | ~1,73 B | no disponible | Si (`mmproj`) | LFM Open License v1.0 | GGUF Q8_0 |
| Alternativas de ~2 B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial de Liquid AI; la responsabilidad de integridad y actualizacion recae en el mantenedor del mirror, no en el autor original.
- Licencia LFM Open License v1.0: el uso comercial esta sujeto al umbral descrito en la seccion 5 de la licencia; es imprescindible revisar ese umbral antes de desplegar en produccion.
- Solo se distribuye la cuantizacion Q8_0; no hay variantes mas ligeras (Q4, Q5) en este repositorio, lo que limita el ajuste fino de memoria.
- No hay informacion sobre sesgos, tasas de alucinacion ni idiomas soportados; no se puede garantizar un comportamiento multilingue ni la calidad en dominios especializados.
- El tag "decision-model" no viene acompanado de documentacion sobre el alcance o la fiabilidad de esas decisiones; no debe usarse en dominios criticos sin evaluacion propia.
- Al ser un modelo de ~1,73 B parametros, su capacidad de razonamiento complejo y conocimiento factual es previsiblemente limitada frente a modelos mayores; no hay benchmarks que lo confirmen.
- La fecha de creacion del repositorio (2026-12-13) y la ausencia de descargas o likes indican un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scifi10/d1-Omni-2B-GGUF
- Repositorio upstream (referenciado en la model card): https://huggingface.co/LiquidAI/d1-Omni-2B-GGUF
- Revision upstream fijada: `36707287af55fc9ab03e34bda6a6cc82075499b1`
- Licencia LFM Open License v1.0: incluida en el repositorio (fichero LICENSE)
