# sophiloop/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es un espejo (mirror) del repositorio oficial ggml-org/Qwen3.5-4B-GGUF, publicado por el usuario sophiloop para que la aplicacion SoPhi Companion pueda descargar los pesos desde una fuente bajo su control. Se trata de una copia byte a byte de los ficheros del repositorio upstream, en formato GGUF y bajo licencia Apache 2.0.

El modelo subyacente es Qwen3.5-4B, un modelo de lenguaje de aproximadamente 4.200 millones de parametros (4.205.751.296 segun los metadatos del Hub) desarrollado por el equipo Qwen. La model card de este repositorio no aporta informacion tecnica adicional: remite explicitamente a la pagina upstream para la descripcion del modelo y su licencia.

Su relevancia practica es limitada como ficha tecnica, ya que no es un desarrollo propio sino una redistribucion. Resulta util unicamente para quienes despliegan SoPhi Companion o necesitan una copia estable de los pesos GGUF de Qwen3.5-4B sin depender del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; la model card no detalla la arquitectura) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en formato GGUF; no se detallan los niveles incluidos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card de este repositorio no proporciona informacion sobre la arquitectura, los datos de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico dato estructural disponible es el numero total de parametros (4.205.751.296) y el formato de distribucion (GGUF), orientado a inferencia eficiente en CPU y GPU mediante llama.cpp y ecosistemas compatibles.

El repositorio se describe como una copia byte a byte de los ficheros del repositorio ggml-org/Qwen3.5-4B-GGUF en el commit 8d43d974efc48399cb58957ad49c8b26bf5a109c. Cualquier innovacion tecnica del modelo (atencion, decodificacion especulativa, modo de razonamiento, etc.) debe consultarse en la documentacion upstream, que no esta incluida en la informacion disponible.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como "conversational" y "endpoints_compatible".
- Compatibilidad con endpoints de inferencia: la etiqueta endpoints_compatible indica que puede servirse mediante infraestructura de endpoints compatible con el Hub.
- Capacidades de codigo, matematicas, razonamiento, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub figura como no disponible).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Despliegue en SoPhi Companion: el proposito declarado del repositorio es servir como fuente controlada de descarga de los pesos GGUF para esta aplicacion, evitando dependencias del repositorio upstream.
- Inferencia local en equipos de consumo: al estar en formato GGUF y tener unos 4.200 millones de parametros, es adecuado para ejecutarse con llama.cpp, Ollama o LM Studio en GPUs de gama media o incluso en CPU.
- Chat conversacional en local: la etiqueta "conversational" sugiere su uso como asistente de texto en aplicaciones de escritorio o moviles con requisitos de privacidad.
- Integracion en pipelines con endpoints compatibles: la etiqueta endpoints_compatible permite servirlo detras de una API compatible con OpenAI para pruebas internas.
- Archivado y reproducibilidad: al ser una copia byte a byte de un commit concreto, sirve para garantizar que una version determinada de los pesos permanece accesible aunque el repositorio upstream cambie.
- Prototipado de aplicaciones de IA generativa: util para desarrolladores que quieran evaluar un modelo de ~4B en local antes de decidir un despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de ~4,2B en GGUF, las cuantizaciones de 4 bits suelen ocupar en torno a 2,5-3 GB y las de 8 bits en torno a 4,5-5 GB; estos valores son estimaciones generales, no datos publicados para este repositorio.
- GPU recomendadas: no disponible. Por tamano, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 en cuantizaciones bajas.
- Cabe en GPU de consumo: si, previsiblemente en cuantizaciones de 4 a 8 bits, aunque el repositorio no detalla que ficheros GGUF incluye.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere soporte en infraestructura de endpoints del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sophiloop/Qwen3.5-4B-GGUF (este) | ~4,2B | no disponible | Apache 2.0 | GGUF | Mirror de ggml-org/Qwen3.5-4B-GGUF |
| ggml-org/Qwen3.5-4B-GGUF | ~4,2B | no disponible | Apache 2.0 | GGUF | Repositorio upstream original |
| Qwen3.5-4B (pesos originales) | ~4,2B | no disponible | Apache 2.0 | no disponible | Modelo base del que derivan los GGUF |

La comparativa se limita al mismo modelo en distintas distribuciones, ya que la informacion disponible no permite contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Este repositorio es un mirror sin model card propia: no incluye documentacion tecnica, benchmarks ni instrucciones de uso; toda la informacion debe consultarse en el repositorio upstream.
- Alucinaciones: no hay datos publicados especificos para este modelo en la informacion disponible; como cualquier modelo de lenguaje, existe riesgo de generar contenido incorrecto.
- Sesgos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; el campo de idiomas del Hub figura vacio.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar la licencia del modelo base en la pagina upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente de los ficheros.
- La fecha de creacion indicada en el Hub (2026-12-20) debe tratarse con cautela, ya que no es verificable desde la informacion proporcionada.
- No se detalla que cuantizaciones GGUF concretas contiene el repositorio (Q4_K_M, Q8_0, etc.), por lo que el tamano exacto de cada fichero no puede confirmarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sophiloop/Qwen3.5-4B-GGUF
- Repositorio upstream: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
- Commit de referencia del mirror: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF/tree/8d43d974efc48399cb58957ad49c8b26bf5a109c
