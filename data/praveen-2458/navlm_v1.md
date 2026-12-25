# Praveen-2458/navlm_v1

## Resumen

NavLM v1 es un modelo de generacion de texto de 1,7 mil millones de parametros ajustado para operaciones maritimas, seguridad y cumplimiento normativo en entornos sin conexion. Lo publica el usuario Praveen-2458 en Hugging Face y forma parte de la aplicacion movil NavLM, construida con React Native y Expo sobre los runtimes `llama.rn` y `whisper.rn`.

El modelo toma como base Qwen3-1.7B y se distribuye en formato GGUF cuantizado en Q4_K_M (1,03 GB), pensado para inferencia en CPU de movil mediante `mmap`. El repositorio incluye ademas `whisper-tiny.bin` (74 MB) para transcripcion de voz offline, de modo que la aplicacion cubre entrada por texto y por voz sin conexion a red.

Su relevancia actual es acotada pero concreta: demuestra un flujo completo de ajuste de dominio (preentrenamiento continuado, SFT por fases y alineamiento ORPO) empaquetado para edge computing en un unico repositorio de 1,2 GB. El modelo no usa RAG: el conocimiento maritimo esta incorporado en los pesos, lo que simplifica el despliegue pero limita la actualizacion de la informacion regulatoria a nuevos ciclos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (~1,72 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en movil; 40.960 tokens en el artefacto |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model.gguf`, 1.107.409.280 bytes); `whisper-tiny.bin` para ASR |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con backbone Qwen3-1.7B, cuantizado a Q4_K_M para ejecucion en CPU de dispositivo movil con carga por `mmap`. El pipeline de entrenamiento declarado por el autor tiene tres etapas: preentrenamiento continuado (CPT) con datos del dominio maritimo, SFT por fases que incluye una fase con etiquetas think para razonamiento paso a paso y otra de respuestas concisas, y alineamiento por preferencias con ORPO. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los datos concretos de RLHF o DPO mas alla de la mencion a ORPO.

El modelo incorpora dos modos de operacion conmutables mediante los tokens `/think` y `/no_think`: el primero genera razonamiento paso a paso dentro de las etiquetas think y el segundo responde de forma directa, orientado a consultas operativas rapidas. El autor indica que el conocimiento de dominio esta integrado en los pesos sin recuperacion aumentada (No-RAG), lo que reduce la infraestructura necesaria en el dispositivo pero implica que el modelo no puede incorporar normativa nueva sin reentrenamiento. El contexto operativo se limita a 4.096 tokens en movil, muy por debajo del contexto de 40.960 tokens del artefacto.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles orientadas a operaciones maritimas, seguridad y cumplimiento normativo.
- Modo de razonamiento conmutable: `/think` para razonamiento paso a paso con etiquetas think y `/no_think` para respuestas concisas y directas.
- Respuestas a trampas de seguridad (*safety traps*) segun la fase de SFT descrita en la model card.
- Inferencia completamente offline en dispositivo movil mediante `llama.cpp` / `llama.rn`.
- Entrada de voz offline mediante el modelo companion `whisper-tiny.bin`.
- Compatible con endpoints (tag `endpoints_compatible` en los metadatos del Hub).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio directo en el LLM ni soporte multilingue fuera del ingles.

## Casos de uso

- Asistencia operativa a bordo sin conectividad: la aplicacion NavLM descarga el GGUF y el modelo Whisper al primer arranque y permite consultar procedimientos operativos y de seguridad con contexto de 4.096 tokens, suficiente para listas de comprobacion y fichas de procedimiento.
- Consulta de normativa maritima offline: el conocimiento esta integrado en los pesos (No-RAG), de modo que un oficial puede consultar requisitos de seguridad o cumplimiento en zonas sin cobertura sin depender de servidores externos.
- Dictado y transcripcion de partes de novedades: el binario `whisper-tiny.bin` convierte voz en texto en el propio dispositivo y el LLM lo estructura en un parte operativo o registro de guardia.
- Formacion y simulacros en movil: el modo `/think` expone el razonamiento paso a paso, lo que permite usar el modelo como apoyo en escenarios de entrenamiento de tripulacion donde interesa ver la justificacion de cada recomendacion.
- Evaluacion de riesgos en movilidad: el modelo pesa 1,03 GB en Q4_K_M y se ejecuta por `mmap` en CPU, por lo que cabe en telefonos y tablets de gama media destinados a uso rudo en cubierta.
- Base para desarrolladores de aplicaciones de nincho: al ser Apache 2.0 y usar formato GGUF estandar, cualquier equipo puede partir de estos pesos y volver a ajustarlos para otro dominio regulado (pesca, puertos, aduanas) con el mismo pipeline CPT, SFT y ORPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q4_K_M (el archivo GGUF ocupa 1.107.409.280 bytes), mas el overhead del runtime y la cache KV para 4.096 tokens.
- Cabe en GPU de consumo y en CPU de dispositivo movil; el disenio apunta especificamente a inferencia por `mmap` en CPU de movil, segun los tags `edge-ai`, `offline` y `mobile`.
- GPU recomendadas: no disponibles; no se documentan requisitos de GPU en la informacion proporcionada.
- Opciones de despliegue: `llama.cpp` / `llama.rn` (runtime declarado en la model card). Otros servidores compatibles con GGUF como Ollama, vLLM o TGI no estan confirmados por el autor.
- Latencia y throughput: no disponibles.
- Espacio de almacenamiento: 1,2 GB de repositorio (1,03 GB de LLM mas 74 MB de Whisper-tiny).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavLM v1 (`Praveen-2458/navlm_v1`) | 1,72 mil millones | 4.096 en movil / 40.960 en artefacto | GGUF Q4_K_M | Apache 2.0 | Hugging Face y GitHub |
| Qwen3-1.7B (base) | 1,7 mil millones (no disponible el detalle) | No disponible | No disponible | No disponible | No disponible |
| Whisper-tiny (componente companion) | No disponible | No aplica (ASR) | `whisper-tiny.bin` de 74 MB | No disponible | Incluido en el mismo repositorio |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables ni de otros modelos ajustados para el dominio maritimo, por lo que la comparativa se limita a los datos estructurales arriba indicados.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles; no se publica analisis de sesgos ni evaluacion de seguridad mas alla de la mencion a *safety traps* en la fase de SFT.
- Riesgo de alucinacion: al no usar RAG y tener normativa integrada en los pesos, las respuestas regulatorias pueden quedar desactualizadas respecto a la normativa vigente; para uso operativo real conviene verificacion humana.
- El contexto efectivo en movil es de 4.096 tokens, cuatro veces menor que el contexto de 40.960 tokens del artefacto, lo que limita documentos largos y conversaciones extensas.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero no se documentan restricciones adicionales del autor ni condiciones de atribucion especificas mas alla de las de la licencia.
- Recomendaciones de seguridad: el aviso de la model card incluye un encabezado que advierte de que el contenido citado son datos de referencia; conviene revisar el codigo de la aplicacion companion antes de ejecutar los artefactos en produccion.
- Repositorio con 25 descargas y 0 likes en la fecha de la ficha: no hay evidencia comunitaria de validacion ni de pruebas externas de calidad.
- La model card no especifica tokens de entrenamiento, composicion del dataset ni evaluaciones, por lo que no es posible estimar la cobertura real del dominio maritimo.

## Enlaces

- Hugging Face: https://huggingface.co/Praveen-2458/navlm_v1
- Repositorio GitHub de la aplicacion NavLM: https://github.com/Praveen2458/NavLM
- Repositorio GitHub del autor: https://github.com/Praveen2458
