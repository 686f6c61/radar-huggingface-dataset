# yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-6bit

## Resumen

`papurcu-Bilge-gemma3-27b-translate-mlx-6bit` es una cuantizacion en 6 bits para MLX del modelo `BILGEM-AI/Bilge-gemma3-27b-translate`, desarrollado originalmente por BILGEM-AI (Instituto de Investigacion en Tecnologias de la Informacion y la Comunicacion del Consejo de Investigacion Cientifica y Tecnologica de Turquia, TUBITAK). El modelo base parte de la arquitectura Gemma 3 de Google en su variante de 27.000 millones de parametros, adaptada especificamente para traduccion entre turco e ingles. Esta version concreta ha sido generada por el usuario yusufpapurcu para su ejecucion eficiente en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: un modelo de traduccion especializado en un par de idiomas concreto (tr-en), una arquitectura densa de gran tamano (27B) derivada de Gemma 3, y una cuantizacion de 6 bits optimizada para el ecosistema MLX de Apple. Esto permite desplegar un modelo de traduccion de alta calidad en equipos con memoria unificada, sin necesidad de GPUs dedicadas de datacenter.

El repositorio esta sujeto a acceso restringido (gated) en Hugging Face y hereda la licencia Gemma del modelo base, lo que condiciona su uso comercial. La cuantizacion a 6 bits reduce el peso del repositorio a 22 GB, un tamano manejable en estaciones de trabajo Mac con 32 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3, familia Google Gemma) |
| Parametros totales | 27.009.346.304 (~27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Gemma 3 soporta contextos largos, pero no se especifica el valor exacto de esta variante) |
| Tipos de cuantizacion | 6 bits (MLX), cuantizacion del modelo base disponible en otros formatos |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | safetensors (MLX), repo de 22.0 GB |
| Libreria | mlx |
| Modelo base | BILGEM-AI/Bilge-gemma3-27b-translate |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo base `BILGEM-AI/Bilge-gemma3-27b-translate` es un fine-tuning de Gemma 3 27B, un transformer denso con atencion multi-cabeza estandar y las optimizaciones propias de la familia Gemma 3 (entre ellas, soporte de contexto extendido y mejoras en eficiencia de atencion). El fine-tuning se ha orientado especificamente a la tarea de traduccion turco-ingles, lo que implica que el modelo ha sido ajustado sobre pares de frases paralelas y probablemente datos instructivos de traduccion. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version aqui descrita es una cuantizacion post-entrenamiento a 6 bits realizada con MLX, el framework de Apple para computacion en silicio Apple. La cuantizacion a 6 bits es un compromiso habitual entre fidelidad numerica y ahorro de memoria: preserva mejor la calidad que las cuantizaciones a 4 bits, a costa de un mayor consumo de memoria. El resultado se distribuye en formato safetensors compatible con MLX, lo que permite cargarlo directamente con `mlx-lm` en equipos Mac. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en esta variante concreta.

## Capacidades

- Traduccion bidireccional turco-ingles, tarea principal para la que fue ajustado el modelo base.
- Generacion de texto conversacional y de tipo instructivo, heredada de Gemma 3.
- Razonamiento basico y respuesta a preguntas en turco e ingles.
- Soporte de conversaciones multi-turno (pipeline conversational).
- Capacidad de generacion de texto condicionada por contexto, util para traduccion de parrafos largos.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking) en la informacion disponible.
- No se documentan capacidades de vision, audio ni multimodalidad en esta variante, aunque Gemma 3 base las soporta en algunas configuraciones.
- Capacidades multilingues limitadas a los idiomas declarados (tr, en); no se garantiza calidad en otros idiomas.

## Casos de uso

- Traduccion profesional turco-ingles en local: el modelo puede traducir documentos y correspondencia sin enviar datos a servicios en la nube, gracias a su despliegue en MLX sobre hardware Apple. Adecuado para equipos que manejan informacion sensible.
- Localizacion de software y documentacion tecnica: integrado en pipelines de localizacion para traducir cadenas de interfaz, manuales y notas de version entre turco e ingles, aprovechando la especializacion del fine-tuning.
- Atencion al cliente bilingue: el modelo puede gestionar conversaciones multi-turno en turco e ingles, traduciendo consultas y respuestas en tiempo real para equipos de soporte que atienden a ambos mercados.
- Traduccion de contenido editorial y periodistico: util para medios y editoriales que publican en turco e ingles y necesitan borradores de traduccion de calidad con revision humana posterior.
- Investigacion linguistica y creacion de corpus: el modelo puede emplearse para generar traducciones de referencia y estudiar fenomenos de traduccion en el par tr-en en entornos academicos con hardware Apple.
- Prototipado de asistentes bilingues en Mac: desarrolladores que construyen asistentes conversacionales pueden desplegar el modelo con `mlx-lm` en un Mac Studio o MacBook Pro con memoria unificada suficiente, sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia para medir la perdida de calidad de la cuantizacion a 6 bits frente al modelo base en tareas de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 22.0 GB en cuantizacion de 6 bits; se recomienda al menos 24 GB de memoria unificada para cargar los pesos, y 32 GB o mas para margen de contexto y generacion.
- Hardware objetivo: equipos Apple Silicon (M1/M2/M3/M4, en configuraciones Pro, Max o Ultra) con memoria unificada suficiente. El framework MLX no esta pensado para GPUs NVIDIA.
- Cabe en GPU consumer: no aplica directamente, ya que MLX esta optimizado para Apple Silicon; en GPUs NVIDIA habria que reconvertir los pesos a otro formato (GGUF, safetensors estandar) y no se garantiza equivalencia.
- Opciones de despliegue: `mlx-lm` (libreria nativa), y potencialmente conversion a GGUF para llama.cpp u Ollama si se re-cuantiza, aunque no se documenta en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| papurcu-Bilge-gemma3-27b-translate-mlx-6bit | ~27B | No disponible | tr, en | Gemma | safetensors MLX 6-bit |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | ~27B | No disponible | tr, en | Gemma | safetensors |
| Gemma 3 27B (Google) | ~27B | No disponible en esta ficha | Multilingue amplio | Gemma | safetensors, GGUF |
| Modelos de traduccion dedicados (p. ej. NLLB, Helsinki-NLP) | Variable (desde ~600M) | Variable | Multilingue | Varía (CC-BY, MIT, etc.) | safetensors, GGUF |

La comparativa con modelos de traduccion dedicados como NLLB o los modelos de Helsinki-NLP es relevante porque estos ultimos son mucho mas pequenos y estan especializados en traduccion, mientras que este modelo ofrece un tamano de 27B con capacidades conversacionales adicionales. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre inmediata.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google Gemma, que imponen restricciones y obligaciones (incluida la aceptacion de la licencia y posibles limitaciones de uso). Revisar antes de cualquier despliegue en produccion.
- Especializacion estrecha: el modelo esta ajustado para traduccion tr-en; su rendimiento en otras tareas o idiomas puede degradarse respecto a Gemma 3 base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones inexactas, omitir matices o inventar contenido, especialmente en textos largos o dominios especializados.
- Cuantizacion a 6 bits: introduce una perdida de fidelidad respecto al modelo base; puede afectar a terminos tecnicos, nombres propios y estructuras gramaticales complejas.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada en esta variante; textos muy largos pueden truncarse o perder coherencia.
- Dependencia de MLX: el formato esta pensado para Apple Silicon; su uso en otros entornos requiere conversion y no esta garantizado.
- Sin datos de benchmarks: no hay evidencia publicada de calidad de traduccion (BLEU, COMET, etc.) en la informacion disponible, lo que dificulta evaluar su rendimiento objetivo.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni retroalimentacion sobre su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Framework MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Licencia Gemma: https://ai.google.dev/gemma/terms
