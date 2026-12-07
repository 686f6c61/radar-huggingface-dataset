# Xylolabs/Spark-X2.6-4B-MLX-4bit

## Resumen

Spark-X2.6-4B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs mediante su herramienta tensix-bfp-gptq. El modelo base es un transformer de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) orientado a generacion de texto y conversacion, y esta version cuantizada reduce el peso del repositorio a 2,4 GB, lo que permite ejecutarlo en equipos con memoria unificada a partir de 16 GB.

La relevancia de esta ficha radica en que es una cuantizacion mixta calibrada con el metodo Hessian OBS (4-bit/6-bit/8-bit con escala afin g=64 y normas, escalas y sesgos en BF16), disenada especificamente para el framework MLX de Apple. El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma objetiva antes de desplegar el modelo.

La licencia Apache 2.0 facilita el uso comercial, y el contexto declarado en la model card alcanza los 32K tokens en todas las configuraciones de hardware listadas. No obstante, la informacion disponible sobre el modelo base (idiomas, datos de entrenamiento, benchmarks de tareas) es muy limitada, por lo que esta ficha distingue explicitamente entre datos verificados y datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base XHToken/Spark-X2.6-4B; detalles no disponibles) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun model card) |
| Tipos de cuantizacion | MLX 4-bit mixta (4-bit/6-bit/8-bit, affine g=64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-4B mas alla de tratarse de un transformer de unos 4,1 mil millones de parametros para generacion de texto y conversacion. No se especifica si emplea atencion completa, atencion lineal, capas MoE ni tecnicas hibridas, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Todos estos datos deben considerarse no disponibles.

Lo que si esta documentado es el proceso de cuantizacion: Xylolabs aplica una calibracion Hessian OBS con precision mixta (4, 6 y 8 bits segun la sensibilidad de cada capa), manteniendo normas, escalas y sesgos en BF16. El resultado se evalua con divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que constituye la innovacion tecnica principal de esta publicacion: una cuantizacion de 4 bits con metricas de fidelidad publicadas y reproducibles mediante MLX.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Contexto de hasta 32K tokens, adecuado para documentos largos y dialogos extensos.
- Cuantizacion optimizada para inferencia local en Apple Silicon mediante MLX.
- Capacidades de razonamiento, codigo, matematicas, vision, audio o tool calling: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible; no se documentan idiomas.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, sin depender de la nube ni de GPUs dedicadas.
- Procesamiento de documentos largos en el portatil: resumen y extraccion de informacion de contratos, informes o articulos que quepan en la ventana de 32K tokens, ejecutando todo en local.
- Prototipado rapido de aplicaciones MLX: desarrolladores que ya usan el ecosistema MLX pueden integrar el modelo con `mlx_lm.generate` en pocos minutos para validar ideas antes de escalar a modelos mayores.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en hardware local, los datos no salen del dispositivo, lo que encaja en sectores regulados o con datos sensibles.
- Educacion e investigacion: un modelo de 4B cuantizado a 2,4 GB permite experimentar con tecnicas de cuantizacion, evaluacion de divergencia KL y comparativas 4-bit frente a 8-bit en laboratorios con presupuesto limitado.
- Automatizacion de tareas de redaccion en el escritorio: borradores, reescritura y clasificacion de textos mediante scripts que invocan MLX, sin coste de API por token.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (esta ficha) | 2,40 GB | 0,125648 | 84,17% | 0,061266 | 87,44% |
| MLX 8-bit | 4,37 GB | 0,008919 | 96,30% | 0,002754 | 97,61% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB (MacBook Air o Mac mini) para ejecutar la variante 4-bit con contexto de 32K.
- Configuraciones validadas por el autor: 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todas con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; los pesos estan en formato MLX para Apple Silicon.
- Cabe en GPU de consumo: no en el sentido tradicional; esta pensado para Macs con Apple Silicon.
- Despliegue: libreria MLX (`mlx_lm.generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-MLX-4bit | 4,11B | 32K | 4-bit mixta MLX | Apache 2.0 | 2,40 GB, KL 0,126 en WikiText-2 |
| Spark-X2.6-4B-MLX-8bit | 4,11B | 32K | 8-bit MLX | Apache 2.0 | 4,37 GB, KL 0,0089 en WikiText-2 |
| XHToken/Spark-X2.6-4B (BF16) | 4,11B | no disponible | BF16 | no disponible | Referencia de fidelidad |

No se dispone de informacion sobre modelos de terceros comparables (mismo tamano o misma tarea) en la documentacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad medible: el acuerdo top-1 del 4-bit frente a BF16 es del 84,17% en WikiText-2 y del 87,44% en prosa reservada, con divergencia KL de 0,126 y 0,061 respectivamente; para tareas sensibles a la precision conviene valorar la variante 8-bit.
- Sesgos conocidos: no disponibles; no se documenta la composicion del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas especificas.
- Idiomas: no se documentan los idiomas soportados, por lo que el rendimiento fuera del ingles (o del idioma principal del modelo base) es incierto.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base XHToken/Spark-X2.6-4B, que no se detalla en la informacion disponible.
- Compatibilidad: los pesos son exclusivos de MLX; no se pueden cargar directamente en vLLM, llama.cpp ni TGI sin conversion.
- Madurez: el repositorio tiene 80 descargas y 0 likes, con publicacion en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- Contexto: los 32K tokens declarados no se acompanan de evaluaciones de rendimiento en contextos largos (long-context benchmarks).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit/blob/main/BENCHMARKS.md
