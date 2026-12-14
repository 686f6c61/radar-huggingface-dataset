# NTRanch/gpt-oss-20b-GGUF

## Resumen

Este repositorio no es un modelo original, sino un espejo (mirror) del archivo GGUF de `openai/gpt-oss-20b`, el modelo abierto publicado por OpenAI. El autor, NTRanch, se limita a alojar sin modificaciones el fichero `gpt-oss-20b-mxfp4.gguf` (13.792.638.624 bytes) para poder redistribuirlo y verificarlo mediante su hash SHA-256. El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 20.914.757.184 parámetros totales y cuantización MXFP4, diseñado para inferencia local y despliegue en entornos con recursos limitados.

La relevancia de este repositorio es logística más que técnica: al tratarse de una copia byte a byte del GGUF oficial, sirve como alternativa de descarga cuando el repositorio original no está disponible o cuando se necesita verificar la integridad del archivo. La licencia Apache-2.0 del modelo base se mantiene, lo que permite uso comercial sin restricciones adicionales.

Conviene subrayar que el autor declara explícitamente que "no es un modelo de NTRanch" y que los bytes no han sido modificados. Cualquier evaluación de capacidades debe remitirse al modelo original de OpenAI, ya que este repositorio no aporta documentación técnica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (20,9 mil millones) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor menciona manifiestos `-64k` y `-128kprobe`, sin confirmar contexto oficial) |
| Tipos de cuantizacion | MXFP4 (unico fichero GGUF incluido) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`gpt-oss-20b-mxfp4.gguf`, 13.792.638.624 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el dataset de entrenamiento ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. Lo unico verificable es que el modelo base es `openai/gpt-oss-20b`, un transformer MoE de 20,9 mil millones de parametros totales, y que el fichero alojado es una cuantizacion MXFP4 en formato GGUF. El autor indica que el archivo paso un escaneo de admision denominado "gguf-radar" con resultado CLEAN el 2026-12-13, pero no se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en este repositorio.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere uso en servidores de inferencia tipo Ollama o compatibles.
- Soporte de tool calling: el autor menciona que el blob era compartido por manifiestos `hf-gpt-oss-20b-tools`, lo que indica integracion con herramientas, aunque no se detalla el mecanismo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento, codigo, matematicas, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: el fichero GGUF de 13,8 GB puede cargarse con llama.cpp u Ollama para ejecutar el modelo en una maquina con GPU consumer, sin depender de servicios en la nube.
- Verificacion de integridad en pipelines de MLOps: el hash SHA-256 publicado (`9bbed1529ad48826f96d35163befbe0c40d14b763a761ee69552c2fa908ae85c`) permite comprobar que el binario descargado coincide con el original antes de desplegarlo en produccion.
- Espejo de respaldo para entornos aislados: organizaciones que no pueden acceder al repositorio oficial de OpenAI pueden usar esta copia para aprovisionar sus servidores internos.
- Prototipado de asistentes conversacionales: al estar etiquetado como `conversational` y ser compatible con endpoints, sirve para construir chatbots de prueba con contexto multi-turno.
- Integracion en herramientas de linea de comandos: el soporte implicito de tool calling permite conectar el modelo a funciones externas en flujos de automatizacion.
- Evaluacion comparativa de cuantizaciones: al ser un unico fichero MXFP4, permite medir el impacto de esta cuantizacion frente a otras variantes del mismo modelo base en terminos de latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 13,8 GB, por lo que se necesitan al menos 14-16 GB de VRAM para cargarlo completo en GPU; con offloading parcial a CPU puede ejecutarse con menos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, A100 40 GB, H100).
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM; en tarjetas de 8-12 GB requerira offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama (el autor menciona la "Ollama-library GGUF build"), y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `NTRanch/gpt-oss-20b-GGUF` (este repo) | 20,9 mil M | no disponible | Apache-2.0 | GGUF MXFP4 | Mirror de 13,8 GB |
| `openai/gpt-oss-20b` | 20,9 mil M | no disponible | Apache-2.0 | safetensors y otras | Repositorio oficial |
| Otras variantes GGUF de gpt-oss-20b | 20,9 mil M | no disponible | Apache-2.0 | GGUF (distintas cuantizaciones) | Multiples mirrors de la comunidad |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un mirror no oficial; no aporta mejoras, correcciones ni documentacion tecnica propia.
- El autor no garantiza actualizaciones: si OpenAI publica una revision del modelo, este espejo puede quedar desactualizado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion proporcionada; deben consultarse en la model card oficial de `openai/gpt-oss-20b`.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones reales dependen del modelo base y de las politicas de OpenAI para `gpt-oss-20b`.
- El escaneo "gguf-radar" es una verificacion del autor, no un aval de seguridad independiente; conviene validar el hash SHA-256 antes de usar el fichero en produccion.
- Al ser una cuantizacion MXFP4, puede haber perdida de precision frente a los pesos originales en tareas de razonamiento complejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NTRanch/gpt-oss-20b-GGUF
- Modelo base oficial: https://huggingface.co/openai/gpt-oss-20b
