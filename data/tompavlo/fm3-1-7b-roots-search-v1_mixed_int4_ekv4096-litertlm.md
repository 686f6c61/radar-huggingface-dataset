# tompavlo/FM3-1.7B-roots-search-v1_mixed_int4_ekv4096.litertlm

## Resumen

FM3-1.7B-roots-search-v1_mixed_int4_ekv4096.litertlm es una distribucion cuantizada del modelo FM3-1.7B-roots-search-v1, publicada por el usuario tompavlo en Hugging Face. El sufijo del repositorio indica que se trata de un artefacto en formato LiteRT-LM (.litertlm) con cuantizacion mixta a int4 y una ventana de contexto de clave-valor de 4096 tokens (ekv4096). El modelo base tiene 1.700 millones de parametros y se distribuye bajo la licencia lfm-open-license-v1.0, que corresponde al ecosistema de modelos Liquid AI (LFM).

La relevancia de esta publicacion es fundamentalmente practica: empaqueta un modelo de ~1,7B en un contenedor LiteRT optimizado para inferencia en dispositivo (movil, edge, navegador), reduciendo el peso del repositorio a 1,4 GB gracias a la cuantizacion int4 mixta. Esto lo situa en la categoria de modelos pequenos desplegables en hardware sin GPU dedicada.

La informacion publicada por el autor es minima: la model card solo contiene metadatos de licencia, sin descripcion de arquitectura, datos de entrenamiento, idiomas ni resultados de evaluacion. Por tanto, esta ficha se limita a lo verificable a partir de los metadatos del repositorio y del formato declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia LFM; arquitectura concreta no documentada en el repositorio) |
| Parametros totales | 1,7 mil millones (1.7B, segun el nombre del repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens de cache KV (ekv4096, segun el nombre del repositorio); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | int4 mixta (mixed int4) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en el repositorio. El nombre FM3-1.7B-roots-search-v1 sugiere un modelo de 1,7B parametros afinado para busqueda (search) y posiblemente para tareas de razonamiento con raices o estructura jerarquica (roots), pero esto no esta confirmado por el autor. La licencia lfm-open-license-v1.0 apunta a que deriva de un modelo de la familia LFM de Liquid AI, aunque el repositorio no lo declara explicitamente.

El artefacto publicado es una conversion a LiteRT-LM con cuantizacion mixta int4 y cache KV limitada a 4096 tokens. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de 1,7B, aunque sin documentacion oficial en el repositorio.
- Busqueda y recuperacion: el sufijo "search" del nombre sugiere un ajuste orientado a tareas de busqueda o recuperacion de informacion, no confirmado por el autor.
- Razonamiento multi-paso: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Inferencia en dispositivo: capacidad destacable del formato LiteRT-LM, que permite ejecutar el modelo en moviles, edge y entornos sin GPU dedicada.

## Casos de uso

- Inferencia en dispositivo movil: el formato .litertlm y la cuantizacion int4 mixta permiten empaquetar el modelo en aplicaciones Android o entornos LiteRT, con un peso de repositorio de 1,4 GB y cache KV de 4096 tokens para conversaciones de longitud moderada.
- Asistentes locales sin conexion: al ejecutarse en hardware de consumo (movil, mini-PC, navegador via WebAssembly), el modelo puede ofrecer generacion de texto y respuestas a consultas sin depender de la nube.
- Prototipado de busqueda semantica: si el ajuste "search" del nombre se confirma, el modelo podria emplearse para reformulacion de consultas o ranking ligero en pipelines de recuperacion, aunque esta capacidad no esta documentada.
- Aplicaciones de privacidad estricta: al no requerir envio de datos a servidores externos, encaja en escenarios donde la informacion no puede salir del dispositivo (salud, legal, entornos corporativos cerrados).
- Educacion y demostraciones: su tamano reducido y formato portable lo hacen util para talleres y demos de IA en dispositivo sin infraestructura GPU.
- Preprocesado y clasificacion de texto en edge: tareas de etiquetado, resumen corto o extraccion de entidades en dispositivos con recursos limitados, siempre que el contexto no supere los 4096 tokens de cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con cuantizacion int4 mixta y 1,7B parametros, el peso de los pesos ronda 1,4 GB, por lo que se espera un consumo de memoria en torno a 2-3 GB incluyendo cache KV de 4096 tokens.
- GPU recomendadas: no disponible; el formato LiteRT-LM esta orientado a aceleradores en dispositivo (GPU movil, NPU, CPU) mas que a GPU de servidor.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 4 GB o mas de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: LiteRT-LM (formato nativo del artefacto); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato .litertlm no es estandar en esos ecosistemas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FM3-1.7B-roots-search-v1 (int4 LiteRT) | 1,7B | 4096 (cache KV) | .litertlm | lfm-open-license-v1.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 | safetensors, GGUF | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Llama-3.2-1B-Instruct | 1,2B | 131 072 | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |
| Gemma-2-2B-it | 2,6B | 8192 | safetensors, GGUF | Gemma Terms of Use | Hugging Face, ampliamente adoptado |

La comparativa es orientativa: los modelos alternativos tienen documentacion publica de arquitectura, benchmarks e idiomas, mientras que el artefacto de tompavlo carece de esa informacion. Su ventaja diferencial es el formato LiteRT-LM listo para dispositivo, no el rendimiento bruto.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card no describe arquitectura, datos de entrenamiento, idiomas ni evaluaciones, lo que impide validar su calidad de forma objetiva.
- Riesgo de alucinacion: inherente a modelos de 1,7B sin datos de evaluacion publicados; no se puede estimar su tasa de error.
- Contexto limitado: la cache KV de 4096 tokens restringe conversaciones largas y tareas de recuperacion con documentos extensos.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de genero, idioma o dominio.
- Licencia restrictiva: lfm-open-license-v1.0 no es una licencia de codigo abierto estandar; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Formato no estandar: el .litertlm no es compatible con los runners habituales (vLLM, llama.cpp, Ollama), lo que limita su integracion en pipelines de servidor.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado el artefacto.
- Fecha de creacion futura (2026-12-08) en los metadatos, lo que sugiere posible error de marcado o publicacion programada; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tompavlo/FM3-1.7B-roots-search-v1_mixed_int4_ekv4096.litertlm
- Licencia LFM Open License v1.0: referenciada como LICENSE dentro del repositorio (enlace directo no disponible)
- Documentacion de LiteRT-LM: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
