# NTRanch/gemma-4-12b-GGUF

## Resumen

Gemma-4-12B GGUF es un espejo (mirror) del build GGUF del modelo Gemma-4-12B de Google, alojado en el repositorio `NTRanch/gemma-4-12b-GGUF`. No se trata de un modelo entrenado por NTRanch: el autor declara explicitamente que los bytes son una copia sin modificar del fichero `gemma-4-12b.gguf` (7.381.378.240 bytes, sha256 `9f5258869f76c2b66b43808128caf3c545b37e15fabb914d73e0eec8069e10c6`) que su infraestructura guardaba como blob del manifiesto `hf-gemma-4-12b`, correspondiente al build GGUF de la libreria de Ollama.

El modelo subyacente es `google/gemma-4-12b`, un transformer denso de aproximadamente 11.907 millones de parametros (11,9 B) publicado por Google bajo licencia Apache 2.0. El repositorio es relevante unicamente como punto de descarga alternativo verificable por hash: permite redistribuir el GGUF sin depender del repositorio original y comprobar la integridad de los bytes de forma independiente.

El contenido del repositorio ocupa 7,4 GB y no incluye model card tecnica del modelo base, resultados de benchmarks ni documentacion de arquitectura mas alla de la procedencia del fichero. Toda la informacion tecnica sobre el modelo original debe consultarse en la pagina oficial de Google, no en este espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (heredada de google/gemma-4-12b; detalles no disponibles en este repositorio) |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (fichero unico de 7.381.378.240 bytes; nivel de cuantizacion concreto no especificado en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repositorio) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo. Por los metadatos del Hub se sabe que es un transformer denso de 11,9 B de parametros, y por la model card que el fichero GGUF procede del build publicado en la libreria de Ollama y que fue empaquetado por el autor original del modelo base, Google. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas (atencion lineal, decodificacion especulativa, modos de razonamiento) en la informacion proporcionada.

El unico dato verificable sobre el proceso es el de integridad: el fichero paso el escaneo de admision `gguf-radar` del autor del espejo con resultado CLEAN el 2026-12-13 antes de la subida, y los bytes no fueron modificados. El sha256 declarado permite verificar de forma independiente que la descarga coincide con el blob original.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso previsto para dialogo multi-turno.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de la familia Gemma de 12 B, aunque no verificadas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se declaran en el repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Descarga verificable en entornos con requisitos de integridad: el sha256 declarado permite comprobar que el GGUF descargado coincide byte a byte con el blob original, util en pipelines que exigen verificacion de artefactos antes de desplegar.
- Espejo interno de dependencias: equipos que necesitan una copia estable del GGUF para reconstruir entornos sin depender de la disponibilidad del repositorio upstream.
- Inferencia local con llama.cpp u Ollama: al ser un GGUF de 7,4 GB, encaja en el flujo habitual de ejecucion local de modelos de ~12 B en cuantizacion de 4-5 bits.
- Prototipado de asistentes conversacionales: el tag `conversational` y el tamano del modelo lo hacen adecuado para pruebas de chatbot en maquina de desarrollo antes de escalar a produccion.
- Evaluacion comparativa de la familia Gemma: sirve como artefacto de referencia para medir latencia y calidad en hardware consumer frente a otros modelos de tamano similar.
- Archivado a largo plazo: el repositorio conserva una copia con direccionamiento por contenido, lo que facilita la trazabilidad en auditorias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 7,4 GB, por lo que la inferencia requiere al menos ~8 GB de memoria (VRAM o RAM unificada) para cargar los pesos, mas overhead de contexto KV.
- GPU recomendadas: no hay datos especificos en la informacion proporcionada; por tamano, una RTX 4090 (24 GB) o A100/H100 permiten cargar el modelo con contexto amplio y margen para batching.
- GPU consumer: si cabe en tarjetas con 8-12 GB o mas, en funcion del nivel de cuantizacion del GGUF y de la longitud de contexto configurada.
- Opciones de despliegue: llama.cpp, Ollama (el fichero procede del build de la libreria de Ollama), y servidores compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detalla cual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B GGUF (este espejo) | 11,9 B | no disponible | Apache 2.0 | GGUF | espejo de terceros |
| google/gemma-4-12b (upstream) | 11,9 B | no disponible | Apache 2.0 | no disponible en esta ficha | repositorio oficial de Google |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Este repositorio no es un modelo propio: es un espejo sin modificar del GGUF de google/gemma-4-12b; cualquier incidencia debe reportarse contra el modelo upstream.
- No hay model card tecnica del modelo base en este repositorio: no se documentan sesgos conocidos, tasas de alucinacion, limitaciones de contexto ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos de la pagina oficial de licencia de Gemma 4 de Google antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso comunitario ni de validacion externa del espejo.
- El nivel de cuantizacion exacto del GGUF no se especifica en la model card; debe inferirse del tamano del fichero o de los metadatos internos del GGUF antes de asumir calidad o requisitos de memoria.
- No se declaran los idiomas soportados, lo que impide garantizar calidad en castellano sin evaluacion propia.
- Al ser un artefacto de terceros, se recomienda verificar el sha256 declarado tras la descarga y no confiar unicamente en el escaneo del autor.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/gemma-4-12b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b
- Pagina de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
