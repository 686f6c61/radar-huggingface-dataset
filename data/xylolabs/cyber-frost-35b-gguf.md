# Xylolabs/Cyber-Frost-35B-GGUF

## Resumen

Cyber-Frost-35B-GGUF es la version cuantizada para llama.cpp del modelo Blackfrost-AI/Cyber-Frost-35B, publicada por Xylolabs el 23 de diciembre de 2026. Se trata de un modelo de tipo mixture-of-experts (MoE) del patron Qwen4, orientado a tareas de ciberseguridad y con soporte multimodal de entrada imagen-texto a texto, segun los metadatos del repositorio en Hugging Face.

El repositorio ocupa 220,0 GB y contiene pesos en formato GGUF generados con cuantizacion iMatrix, lo que permite ejecutar el modelo en llama.cpp y en servidores compatibles con la API de endpoints. Los metadatos del Hub declaran 55.518.065.792 parametros en los tensores del checkpoint, cifra que no coincide con la denominacion "35B" del nombre del modelo, probablemente porque el conteo total incluye todos los expertos del MoE mientras que la cifra de 35B corresponde a parametros activos o a una denominacion comercial.

El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los ficheros. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque la naturaleza del modelo base y las condiciones de acceso deben verificarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo Qwen4, multimodal imagen-texto a texto |
| Parametros totales | 55.518.065.792 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion iMatrix; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, segun las etiquetas del repositorio, con capacidad de procesar entradas de imagen y texto para generar texto. El checkpoint base es Blackfrost-AI/Cyber-Frost-35B, especializado en dominios de ciberseguridad, y esta version GGUF ha sido cuantizada por Xylolabs empleando iMatrix, una tecnica de calibracion por importancia de pesos que reduce el error de cuantizacion respecto a metodos uniformes.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Tampoco hay datos sobre la longitud de contexto efectiva ni sobre los parametros activos por token del MoE.

## Capacidades

- Generacion de texto conversacional de tipo multi-turno (etiqueta "conversational").
- Procesamiento multimodal de entrada imagen-texto a texto (pipeline image-text-to-text).
- Especializacion declarada en ciberseguridad, segun las etiquetas del repositorio.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Ejecucion mediante llama.cpp gracias al formato GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Analisis asistido de alertas de seguridad: el modelo puede integrarse en un SOC para resumir eventos, correlacionar alertas y proponer pasos de triaje a partir de texto e imagenes de capturas de herramientas de monitorizacion, aprovechando su especializacion declarada en ciberseguridad y la entrada multimodal.
- Generacion de informes de incidentes: el modelo puede redactar borradores de post-mortem o informes tecnicos a partir de descripciones textuales y capturas de pantalla, reduciendo el tiempo de documentacion del equipo de respuesta.
- Asistencia a desarrolladores en revisiones de codigo: permite explicar fragmentos de codigo, senalar patrones de riesgo y proponer correcciones en conversaciones multi-turno gracias a su perfil conversacional.
- Autopsia de configuraciones e infraestructura: el modelo puede revisar ficheros de configuracion y diagramas de arquitectura en formato imagen para detectar exposiciones y malas practicas, integrandose en pipelines de revision previa al despliegue.
- Base para asistentes internos de formacion en seguridad: puede desplegarse en llama.cpp detras de una interfaz conversacional para responder preguntas sobre politicas, procedimientos y conceptos de ciberseguridad al personal interno.
- Evaluacion de documentos tecnicos con imagenes: permite extraer y comentar informacion de informes con tablas y figuras escaneadas, util en tareas de auditoria y cumplimiento normativo donde la evidencia llega en formato mixto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 220,0 GB, lo que corresponde al conjunto de varios ficheros GGUF con distintos niveles de cuantizacion; el nivel concreto mas pequeno no esta detallado en los metadatos.
- Un checkpoint con aproximadamente 55,5 mil millones de parametros requiere, como referencia general, en torno a 28-35 GB de VRAM o memoria unificada con cuantizaciones de 4 bits, y en torno a 6-8 GB adicionales para la cache KV segun la longitud de contexto efectiva (estimacion orientativa; la longitud de contexto del modelo no esta disponible).
- GPU recomendadas: A100 80 GB o H100 80 GB para servir el modelo con contexto amplio y concurrencia; RTX 4090 24 GB queda justa para cuantizaciones de 4 bits y puede requerir descarga parcial a CPU.
- Despliegue en consumer GPU: posible en GPU de 24 GB solo con cuantizaciones agresivas y contexto reducido, con rendimiento limitado; no cabe en GPU de 16 GB sin offload a RAM.
- Opciones de despliegue: llama.cpp, servidores compatibles con la API de endpoints de Hugging Face y cualquier runtime que cargue GGUF (vLLM, Ollama y TGI no estan confirmados en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-GGUF | 55.518.065.792 en metadatos; denominacion 35B | no disponible | no disponible | Apache 2.0 | Acceso restringido en Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo especializado en ciberseguridad conviene evaluar sesgos hacia contextos ofensivos.
- Riesgo de alucinacion: no hay evaluaciones publicadas; en tareas de seguridad, cualquier recomendacion del modelo debe validarse por personal cualificado antes de aplicarla.
- La longitud de contexto y los idiomas soportados no estan declarados, por lo que no se puede garantizar un rendimiento fiable en conversaciones largas ni en idiomas distintos del ingles.
- La licencia declarada es Apache 2.0, pero el modelo es gated: es necesario aceptar condiciones adicionales en Hugging Face antes de descargarlo y su uso en produccion esta sujeto a esas condiciones.
- La discrepancia entre el nombre "35B" y los 55.518.065.792 parametros registrados en los metadatos obliga a verificar el numero real de parametros activos y el consumo de memoria antes de dimensionar hardware.
- La cuantizacion GGUF introduce perdida de calidad respecto al checkpoint original; no hay datos publicados sobre la degradacion por nivel de cuantizacion.
- No se conocen detalles sobre el entrenamiento de seguridad (RLHF, moderacion) del modelo base, lo que incrementa el riesgo de respuestas inapropiadas en contextos abiertos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF
- Modelo base: Blackfrost-AI/Cyber-Frost-35B (referenciado en los metadatos del Hub; URL deduceible en Hugging Face: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
