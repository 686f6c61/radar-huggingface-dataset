# ridloabelian/nusacode-qwen3-8b-gguf

## Resumen

NusaCode-8B v1.0 (GGUF) es una cuantizacion en formato GGUF del modelo NusaCode-8B v1.0, un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B orientado a dominios administrativos y regulatorios de Indonesia. Lo desarrolla el usuario ridloabelian y esta publicado bajo licencia Apache 2.0. El modelo base Qwen3-8B aporta la arquitectura transformer densa y el conocimiento general multilingue, mientras que el adaptador LoRA especializa el comportamiento en tareas como text-to-SQL sobre esquemas de Coretax, integracion con QRIS y SATUSEHAT, y cumplimiento de la ley indonesia de proteccion de datos (UU PDP).

El problema que resuelve es la brecha entre un modelo generalista y las necesidades de integracion de sistemas fiscales, de pagos y sanitarios indonesios: el ajuste busca mejorar la precision en la generacion de consultas SQL ejecutables contra bases de datos reales y en el mantenimiento de un razonamiento interno limpio en indonesio. El repositorio distribuye dos artefactos: un GGUF fusionado en cuantizacion Q4_K_M (4,68 GB) listo para Ollama, y un adaptador LoRA en F16 (166,5 MB) para aplicar sobre el modelo base.

La relevancia actual radica en que empaqueta un ajuste de dominio muy especifico en un formato de despliegue ligero (llama.cpp / Ollama), lo que permite ejecutarlo en hardware de consumo sin infraestructura de servido compleja. El modelo declara soporte para indonesio e ingles y una ventana de contexto heredada de Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8,7 mil millones (dato real del tensor safetensors: 87.293.952.000 parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | Q4_K_M (fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13097), mas Modelfile para Ollama |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso de aproximadamente 8,7 mil millones de parametros. Sobre esa base se entreno un adaptador LoRA (publicado como ridloabelian/nusacode-qwen3-8b-lora) que especializa el modelo en dominios indonesios concretos: Coretax (sistema tributario), QRIS (pagos), SATUSEHAT (interoperabilidad sanitaria), text-to-SQL y UU PDP (proteccion de datos). El repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion practica del artefacto es el proceso de exportacion: el adaptador LoRA se fusiono con el modelo base y se convirtio a GGUF Q4_K_M mediante llama.cpp release b13097, verificandose con hashes SHA-256 por archivo. La model card reporta mejoras medidas sobre un conjunto no visto de n=360: la tasa de aprobacion verificada por ejecucion paso de 26,11% a 48,89%, la exactitud de ejecucion SQL sobre SQLite con base de datos temporal en vivo (n=60) paso de 18,33% a 58,33%, y la "pureza" de las etiquetas think en indonesio paso de 0,00% a 100,00%, lo que sugiere un entrenamiento orientado a mantener el razonamiento interno separado y en el idioma objetivo.

## Capacidades

- Generacion de texto y razonamiento general heredados de Qwen3-8B.
- Generacion de codigo y, en particular, text-to-SQL sobre esquemas de dominio indonesio (Coretax, SATUSEHAT).
- Razonamiento con etiquetas think: la model card reporta 100% de pureza de estas etiquetas en indonesio sobre el conjunto de evaluacion.
- Soporte de function calling y tool calling heredado de Qwen3-8B (no verificado de forma independiente en la informacion disponible).
- Capacidades multilingues limitadas a indonesio e ingles segun los metadatos del repositorio.
- Ejecucion de consultas SQL verificables contra SQLite en entornos de prueba, segun la evaluacion reportada.
- Despliegue ligero mediante Ollama y llama.cpp.

## Casos de uso

- Generacion de consultas SQL para sistemas tributarios: el modelo traduce peticiones en lenguaje natural a SQL sobre el esquema de Coretax, aprovechando el ajuste especifico y la mejora reportada del 58,33% de exactitud de ejecucion en SQLite.
- Asistentes de integracion con pasarelas de pago QRIS: genera y explica llamadas y estructuras de datos para estandarizar cobros, usando el conocimiento de dominio inyectado en el LoRA.
- Interoperabilidad sanitaria con SATUSEHAT: ayuda a mapear y transformar registros clinicos hacia los formatos exigidos por la plataforma, con soporte de indonesio para el personal tecnico.
- Cumplimiento de UU PDP: el modelo puede redactar y revisar clausulas y flujos de tratamiento de datos personales alineados con la normativa indonesia, como apoyo a equipos de privacidad.
- Analisis de datos internos en local: al distribuirse en GGUF Q4_K_M de 4,68 GB, permite desplegar un asistente SQL sobre bases SQLite en equipos sin GPU dedicada, util en entornos con restricciones de soberania de datos.
- Prototipado rapido con Ollama: un solo comando (`ollama run hf.co/ridloabelian/nusacode-qwen3-8b-gguf:Q4_K_M`) levanta el modelo para validar flujos de agentes y tool calling antes de invertir en infraestructura.
- Educacion y soporte interno: responder dudas sobre tramites fiscales y de proteccion de datos en indonesio, manteniendo el razonamiento separado de la respuesta final.

## Benchmarks y rendimiento

Datos reportados en la model card sobre conjunto no visto (n=360), comparando el modelo base con el ajuste:

| Metrica | Base | NusaCode-8B v1.0 |
|---|---|---|
| Tasa de aprobacion verificada por ejecucion | 26,11% | 48,89% |
| Exactitud de ejecucion SQL en SQLite en vivo (n=60) | 18,33% | 58,33% |
| Pureza de etiquetas think en indonesio | 0,00% | 100,00% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con el GGUF Q4_K_M (4,68 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en servidor, A100 o H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas; tambien puede ejecutarse en CPU via llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: Ollama (soporte nativo del repositorio), llama.cpp (release b13097 o posterior), y conversion a otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaCode-8B v1.0 (GGUF) | 8,7 B | no disponible | Ajuste de dominio indonesio (text-to-SQL, Coretax, QRIS, SATUSEHAT, UU PDP) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B | 8,7 B | no disponible | Modelo generalista multilingue | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| Modelos text-to-SQL generalistas de 7-8 B | ~7-8 B | variable | Text-to-SQL generico | variable | variable |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base Qwen3-8B, frente al cual la model card reporta las mejoras de la tabla de benchmarks.

## Limitaciones y advertencias

- El ajuste esta especializado en dominios indonesios muy concretos; su rendimiento fuera de esos esquemas (Coretax, QRIS, SATUSEHAT, UU PDP) no esta documentado y probablemente herede el comportamiento del modelo base.
- Los benchmarks reportados son internos, con n=360 y n=60, sin publicacion de metodologia detallada ni comparacion con estandares externos; deben tomarse como indicativos.
- Riesgo de alucinacion en la generacion de SQL y en referencias normativas: la validacion por ejecucion reportada (48,89% de aprobacion) implica que mas de la mitad de las salidas no superaron la verificacion, por lo que se requiere validacion automatica en produccion.
- Idiomas limitados a indonesio e ingles segun los metadatos; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto efectiva no se especifica en el repositorio; conviene verificar la configuracion del contexto en Ollama/llama.cpp antes de usos con documentos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni validacion comunitaria.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3-8B y las dependencias de llama.cpp deben revisarse por separado.
- No se documentan sesgos especificos; al entrenarse sobre normativa y sistemas indonesios, puede reflejar supuestos regulatorios locales desactualizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-gguf
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
