# sophiloop/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es un repositorio espejo (mirror) de los ficheros GGUF cuantizados del modelo Qwen3.5-9B, publicado por el usuario sophiloop. No se trata de un modelo entrenado por este autor, sino de una copia byte a byte de los ficheros del repositorio upstream `unsloth/Qwen3.5-9B-GGUF` (en el commit `3885219b6810b007914f3a7950a8d1b469d598a5`), mantenida para que la aplicacion SoPhi Companion pueda descargarlos desde una fuente controlada.

El modelo base es Qwen3.5-9B, un modelo de lenguaje de aproximadamente 8.953.803.264 parametros (unos 8,95 mil millones) distribuido bajo licencia Apache 2.0. El formato GGUF y la etiqueta `imatrix` indican que las cuantizaciones se han generado con tecnicas de cuantizacion basadas en matrices de importancia (importance matrix), orientadas a inferencia eficiente en CPU y GPU de consumo mediante llama.cpp y derivados.

La relevancia de este repositorio es operativa mas que tecnica: sirve como punto de descarga estable y versionado para un despliegue concreto. Para obtener la model card completa, detalles de entrenamiento y licencia del modelo original, debe consultarse la pagina upstream de unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,7 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada. El repositorio es un mirror de ficheros GGUF generados a partir de Qwen3.5-9B mediante cuantizacion con importance matrix (`imatrix`), una tecnica que pondera los pesos segun su impacto en la salida para reducir la perdida de calidad en precisiones bajas. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO.

El unico dato tecnico verificable del proceso de publicacion es que los ficheros son una copia exacta del commit `3885219b6810b007914f3a7950a8d1b469d598a5` del repositorio `unsloth/Qwen3.5-9B-GGUF`, por lo que las caracteristicas de cuantizacion (tipos, tamanos y calidad) coinciden con las del upstream.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational`, lo que indica uso previsto para dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el formato puede servirse mediante APIs compatibles con el ecosistema Hugging Face.
- Inferencia local en formato GGUF: ejecutable con llama.cpp, Ollama y otros motores que consumen GGUF.
- Cuantizacion con imatrix: orientada a preservar calidad en niveles de cuantizacion bajos.
- Razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Ejecucion local en equipos de sobremesa: el formato GGUF con cuantizacion imatrix permite cargar el modelo en llama.cpp u Ollama en maquinas sin GPU dedicada o con GPU de consumo, reduciendo el peso en disco y memoria frente a los pesos en precision completa.
- Integracion en la aplicacion SoPhi Companion: el proposito declarado del mirror es servir como fuente de descarga controlada para esta aplicacion, garantizando disponibilidad aunque el repositorio upstream cambie o se retire.
- Despliegue reproducible en produccion: al fijar un commit concreto del upstream, el repositorio permite construir imagenes o instaladores con una version exacta e inmutable de los pesos, lo que facilita auditorias y despliegues deterministas.
- Chat conversacional autoalojado: la etiqueta `conversational` y la compatibilidad con endpoints permiten montar un asistente de chat interno con llama.cpp server o herramientas equivalentes, sin depender de APIs externas.
- Prototipado de agentes y asistentes: un modelo de ~9 B en GGUF es un tamano manejable para pruebas de integracion de pipelines conversacionales en entornos de desarrollo antes de escalar a modelos mayores.
- Archivado y cumplimiento de licencia: al conservar la licencia Apache 2.0 y una copia exacta de los ficheros, el repositorio sirve como evidencia de trazabilidad para auditorias de licencias en proyectos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Como referencia orientativa para un modelo de ~8,95 B en GGUF, las cuantizaciones de 4 bits suelen ocupar en torno a 5-6 GB y las de 8 bits en torno a 9-10 GB, pero los tipos concretos de cuantizacion no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: no disponible; el formato GGUF con imatrix esta disenado para permitir inferencia en hardware de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp y Ollama son compatibles por el formato GGUF; la etiqueta `endpoints_compatible` sugiere soporte de servidores de endpoints compatibles con Hugging Face. No se confirma compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas. Como referencia estructural, este repositorio es un mirror de `unsloth/Qwen3.5-9B-GGUF`, que constituye la fuente original de los mismos ficheros; cualquier comparacion con otros modelos de ~9 B requeriria datos de benchmarks no disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sophiloop/Qwen3.5-9B-GGUF | 8,95 B | no disponible | Apache 2.0 | Mirror en Hugging Face |
| unsloth/Qwen3.5-9B-GGUF | 8,95 B | no disponible | Apache 2.0 | Upstream en Hugging Face |
| Otras alternativas de ~9 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un mirror, no un modelo original: no debe citarse como fuente primaria del modelo; la model card y la licencia oficiales estan en el repositorio upstream de unsloth.
- Sin model card propia: el README no describe arquitectura, contexto, idiomas ni capacidades, lo que dificulta evaluar el modelo sin consultar el upstream.
- Sin datos de benchmarks: no hay evidencia publicada en este repositorio sobre calidad, razonamiento o codigo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier modelo de lenguaje, requiere validacion en produccion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de avisos; debe verificarse que la licencia del modelo base Qwen3.5-9B coincide con la declarada en este mirror.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- Fecha de creacion futura en los metadatos (2026-12-20): conviene verificar la integridad y procedencia de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sophiloop/Qwen3.5-9B-GGUF
- Upstream (unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Commit de referencia del upstream: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/3885219b6810b007914f3a7950a8d1b469d598a5
