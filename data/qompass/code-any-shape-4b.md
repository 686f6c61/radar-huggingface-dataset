# qompass/code-any-shape-4b

## Resumen

code-any-shape-4b es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, publicado por el autor Dyfcalid y distribuido en el repositorio qompass/code-any-shape-4b, que actua como espejo (mirror) del repositorio original. El modelo se presenta como modelo companero del dataset CAS-600K (Dyfcalid/CAS-600K) y esta orientado, por su nombre y su vinculacion a dicho dataset, a tareas de generacion de codigo. Cuenta con 4.539.265.536 parametros totales segun los pesos en safetensors.

La relevancia de esta ficha es limitada y conviene ser transparente: el repositorio no incluye una model card descriptiva mas alla de los metadatos de procedencia, licencia y verificacion de integridad. No se documentan datos de entrenamiento, composicion del dataset, hiperparametros, benchmarks ni idiomas soportados. Se trata, por tanto, de un artefacto de pesos verificable pero escasamente documentado.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors (un unico fichero de 9.078.620.536 bytes con sha256 04a3795e77ab0f4726daee480d423ca5baf12284d048c076c146282f4622ad2f), lo que facilita su inspeccion y su uso comercial dentro de los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B; tag qwen3_5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico, 9.078.620.536 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. Por herencia del modelo base Qwen/Qwen3.5-4B y por el tag qwen3_5 del repositorio, cabe esperar una arquitectura transformer propia de la familia Qwen3.5, pero el repositorio no confirma detalles de capas, atencion, cabezas ni vocabulario.

Tampoco se documentan los datos de entrenamiento: no consta el numero de tokens, la composicion del dataset de ajuste fino, ni si se emplearon tecnicas de RLHF, DPO u otras. La unica referencia al entrenamiento es la vinculacion al dataset CAS-600K, descrito como dataset companero, sin que se detalle su contenido. La informacion de procedencia confirma que los pesos son identicos al repositorio upstream en el commit 6d3cb28aff374fb8b54148b7d9e088ff0a48af74.

## Capacidades

- Generacion de codigo: el nombre del modelo y su asociacion al dataset CAS-600K sugieren especializacion en tareas de codigo, aunque no se documentan capacidades concretas.
- Generacion de texto y razonamiento: presumiblemente heredadas del modelo base Qwen3.5-4B; no verificadas en la documentacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistencia de autocompletado de codigo en editor: al ser un modelo de 4,5 mil millones de parametros, puede desplegarse en infraestructura modesta para sugerencias de linea o bloque, siempre que se valide su calidad con evaluaciones propias dado que no hay benchmarks publicados.
- Generacion de tests unitarios: uso como generador de casos de prueba a partir de firmas de funciones o fragmentos de codigo, integrado en pipelines de CI.
- Refactorizacion asistida por lotes: procesamiento por lotes de repositorios para aplicar transformaciones de estilo o migraciones de API, con revision humana posterior.
- Explicacion y documentacion de codigo: generacion de docstrings y comentarios a partir de codigo fuente, aprovechando su ajuste sobre un dataset orientado a codigo.
- Prototipado de herramientas internas de desarrollo: al estar bajo Apache 2.0, puede integrarse en productos comerciales internos sin las restricciones de licencias copyleft.
- Base para nuevos ajustes finos: su tamano contenido y su licencia permisiva lo hacen util como punto de partida para experimentos de fine-tuning especificos de dominio.
- Evaluacion comparativa de ajustes finos: util como referencia en estudios sobre el efecto de datasets de codigo (CAS-600K) en modelos base de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (4,54 mil millones de parametros), en precision completa (fp32) requeriria del orden de 18 GB; en bf16/fp16, unos 9 GB; en cuantizacion de 8 bits, unos 4,5 GB; y en 4 bits, unos 2,5 GB. Estas cifras son estimaciones por numero de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar funcionamiento en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090 en bf16), pero no esta verificado.
- Cabe en GPU consumer: probablemente si en modelos con 12 GB o mas de VRAM en bf16, sujeto a verificacion.
- Opciones de despliegue: no documentadas. Al publicarse solo en safetensors, seria necesario convertir a otros formatos (GGUF) para llama.cpp u Ollama; vLLM o TGI podrian cargar los pesos si la arquitectura Qwen3.5 esta soportada por dichas herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| code-any-shape-4b | 4.539.265.536 | no disponible | Apache 2.0 | Hugging Face (mirror) |
| Qwen/Qwen3.5-4B (base) | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de codigo de ~4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones suficientes de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay model card descriptiva, ni datos de entrenamiento, ni evaluaciones, lo que impide conocer su comportamiento real.
- Riesgo de alucinacion: no evaluado; como todo modelo generativo de codigo, puede producir APIs inexistentes o codigo incorrecto que compile pero falle en ejecucion.
- Sesgos conocidos: no documentados; al heredar del modelo base, podria arrastrar los sesgos de este, sin que se hayan publicado analisis.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base Qwen3.5-4B, que pueden imponer requisitos adicionales.
- Procedencia: es un mirror de un repositorio de terceros (Dyfcalid/code-any-shape-4b); la responsabilidad sobre el contenido y su mantenimiento recae en el autor original.
- Para produccion: se recomienda validar exhaustivamente con evaluaciones propias antes de cualquier uso real, dado que no existen benchmarks publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qompass/code-any-shape-4b
- Repositorio upstream: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Dataset companero: https://huggingface.co/Dyfcalid/CAS-600K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
