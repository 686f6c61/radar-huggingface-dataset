# richardyoung/Qwen3.5-4B-SOM-heretic-MLX-4bit

## Resumen

Qwen3.5-4B-SOM-heretic-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo richardyoung/Qwen3.5-4B-SOM-heretic, un derivado de la familia Qwen3.5 de Alibaba sometido a un proceso de "abliteration" o decensurado (etiquetado como heretic y uncensored) y adaptado con la tecnica SOM. El autor del artefacto es el usuario richardyoung, que publica la version cuantizada especificamente para ejecucion en Apple Silicon mediante el framework MLX.

El modelo conserva el tamano de la familia base: 4.205.751.296 parametros totales (aproximadamente 4,2 mil millones), empaquetados en un repositorio de 2,4 GB gracias a la cuantizacion de 4 bits. Esta pensado para inferencia local en equipos Mac con memoria unificada, donde MLX aprovecha de forma nativa los chips de la serie M de Apple. La licencia declarada es Apache 2.0, si bien el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

Su relevancia actual reside en la combinacion de tres factores: un modelo de ~4B con contexto presumiblemente amplio (herencia de Qwen3.5), una variante sin censura orientada a usos de investigacion y generacion sin restricciones de rechazo, y una cuantizacion optimizada para hardware de consumo Apple. No obstante, la informacion publica disponible es muy limitada: no se detallan idiomas, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo deriva de la familia Qwen3.5, por lo que se asume una arquitectura transformer decoder-only con las innovaciones propias de esa generacion, aunque la model card no detalla capas, dimensiones ocultas ni mecanismos de atencion concretos. El sufijo SOM hace referencia a una tecnica de adaptacion no documentada en la informacion disponible, y el termino heretic indica que el modelo ha sido sometido a un proceso de abliteration: una modificacion de los pesos orientada a eliminar la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a responder ciertas peticiones.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base. La cuantizacion a 4 bits en MLX la realiza el autor del repositorio sobre el checkpoint richardyoung/Qwen3.5-4B-SOM-heretic, sin que se documenten los parametros exactos del esquema de cuantizacion (grupo, bits de escala, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational del repositorio.
- Generacion de codigo y matematicas: capacidad heredada de la familia Qwen3.5, aunque no verificada en esta variante.
- Modo sin censura (uncensored/decensored): el proceso de abliteration reduce los rechazos ante peticiones que el modelo base declinaria.
- Razonamiento multi-paso: presumible por la base Qwen3.5, sin datos especificos en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible (el pipeline declarado es text-generation).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: la cuantizacion MLX de 4 bits permite ejecutar el modelo en equipos con memoria unificada de 8-16 GB, ideal para desarrollo y prototipado sin GPU dedicada.
- Investigacion sobre alineamiento y seguridad: el proceso de abliteration lo convierte en un objeto de estudio para analizar como se comporta un modelo sin las capas de rechazo, comparandolo con el base.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas que el modelo base rechazaria.
- Experimentacion con tecnicas de cuantizacion: sirve como referencia para evaluar la perdida de calidad de un modelo de ~4B al pasar a 4 bits en MLX frente al checkpoint original.
- Asistente de codigo en local: para tareas de autocompletado y generacion de fragmentos en entornos de desarrollo sin conexion, aprovechando el bajo consumo del formato MLX.
- Prototipado de agentes conversacionales: su tamano reducido y su naturaleza conversacional permiten iterar rapidamente en pipelines de dialogo antes de escalar a modelos mayores.
- Educacion e investigacion academica: al ser Apache 2.0 y ejecutable en hardware de consumo, es accesible para laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,4 GB en 4 bits; la inferencia requiere aproximadamente 3-4 GB de memoria unificada incluyendo overhead de contexto y KV cache.
- GPU recomendadas: chips Apple M1/M2/M3/M4 (Pro, Max o Ultra) por el soporte nativo de MLX; no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; en el limite inferior el contexto disponible sera reducido.
- Opciones de despliegue: MLX (mlx-lm) como via principal; no se garantiza compatibilidad directa con vLLM, llama.cpp u Ollama sin conversion previa del formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-SOM-heretic-MLX-4bit | ~4,2B | no disponible | Apache 2.0 | Gated en HF |
| richardyoung/Qwen3.5-4B-SOM-heretic (base) | ~4,2B | no disponible | Apache 2.0 | HF |
| Familia Qwen3.5 4B oficial | ~4B | no disponible | Apache 2.0 (segun familia) | HF |
| Otras variantes abliterated de ~4B | no disponible | no disponible | variable | HF |

La comparativa cuantitativa de rendimiento no esta disponible al no publicarse benchmarks de esta variante.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades generales (razonamiento, coherencia) respecto al modelo base, sin que se documente la magnitud de la perdida.
- Riesgo elevado de generar contenido danino, ofensivo o inexacto al haberse reducido los mecanismos de rechazo; no es adecuado para aplicaciones de produccion orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de ~4B, agravado por la falta de benchmarks que validen su fiabilidad.
- La cuantizacion a 4 bits introduce perdida adicional de precision frente al checkpoint original.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado o en entornos corporativos con politicas estrictas.
- Sin informacion sobre sesgos, idiomas soportados ni comportamiento multilingue; no se recomienda su uso en produccion multilingue sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede entrar en conflicto con normativas de contenido en determinadas jurisdicciones.
- Formato MLX exclusivo: no es portable directamente a ecosistemas CUDA sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-SOM-heretic-MLX-4bit
- Modelo base: https://huggingface.co/richardyoung/Qwen3.5-4B-SOM-heretic
- Referencia arXiv citada en tags: arxiv:2611.17846 (no verificada en la informacion disponible)
- Framework MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
