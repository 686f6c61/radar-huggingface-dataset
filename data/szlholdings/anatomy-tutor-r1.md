# SZLHOLDINGS/anatomy-tutor-r1

## Resumen

`anatomy-tutor-r1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS bajo licencia Apache 2.0, entrenado sobre el modelo base `Qwen/Qwen3.5-0.8B`. Segun la model card, se trata de un artefacto interno del "estate" de SZL Holdings orientado a tareas de tutoria en anatomia, aunque la documentacion publica no detalla el dataset, el proceso de entrenamiento ni las capacidades efectivas del adaptador.

El repositorio tiene un tamano de 0.0 GB y contiene un unico fichero de pesos en formato safetensors, coherente con un adaptador LoRA de bajo rango sobre un modelo de 0.8B parametros. La model card indica explicitamente que es un "TRAINED ESTATE ARTIFACT" con cero descargas publicas y linaje interno, y que la informacion fue auditada el 2026-12-06 en el marco del "LAP105 estate-wide model audit".

Su relevancia practica es limitada fuera del ecosistema SZL: no hay benchmarks publicados, no se especifican idiomas soportados y la unica documentacion disponible es una tarjeta de gobernanza que sustituye al README original. Para un desarrollador externo, el interes principal es como ejemplo de adaptador LoRA sobre Qwen3.5-0.8B, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre Qwen/Qwen3.5-0.8B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (modelo base de 0.8B; tamano del adaptador no especificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un adaptador PEFT entrenado sobre `Qwen/Qwen3.5-0.8B`, lo que implica que hereda la arquitectura transformer del modelo base y anade pesos de bajo rango (LoRA) para especializacion. El repositorio contiene 11 ficheros en total y un unico fichero de pesos segun la auditoria recursiva del arbol del repositorio.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas. La model card se limita a describir el linaje de gobernanza (indexado en `SZLHOLDINGS/commander-bridge` y con origen en `github.com/szl-holdings`) y a declarar el estado del artefacto como interno. Tampoco se documenta el rango del adaptador, los modulos objetivo ni la configuracion de entrenamiento.

## Capacidades

- Generacion de texto: heredada del modelo base Qwen3.5-0.8B, sin capacidades especificas documentadas para el adaptador.
- Tutoria en anatomia: el tag `anatomy` y el nombre del modelo sugieren especializacion en ese dominio, pero no se documenta el alcance ni la calidad de dicha especializacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de tutoria anatomica en entornos internos: el adaptador puede cargarse sobre Qwen3.5-0.8B con la libreria `peft` para experimentar con respuestas de dominio anatomico, siempre que el equipo valide la calidad con su propio conjunto de evaluacion, ya que no hay benchmarks publicos.
- Evaluacion de tecnicas de fine-tuning LoRA: el repositorio sirve como referencia de un adaptador PEFT de bajo rango sobre un modelo de 0.8B, util para reproducir pipelines de entrenamiento y comparar configuraciones.
- Integracion en pipelines de generacion de texto ligeros: al partir de un base de 0.8B, el modelo puede desplegarse en entornos con recursos muy limitados (CPU o GPU consumer de gama baja) si se valida su comportamiento.
- Base para experimentos de destilacion o merge de adaptadores: el formato safetensors y la libreria peft permiten fusionar el adaptador con el modelo base para obtener un checkpoint unico.
- Auditoria de gobernanza de modelos: el repositorio ilustra el esquema de tarjetas y sellos de gobernanza de SZL Holdings, util como plantilla para proyectos que requieran trazabilidad de linaje.
- Investigacion sobre especializacion en dominios cientificos con modelos pequenos: puede emplearse como punto de partida para estudiar hasta que punto un modelo de 0.8B retiene conocimiento anatomico tras un ajuste LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 0.8B parametros, la inferencia en precision completa (fp32) requeriria del orden de 3-4 GB de VRAM, y en cuantizacion de 4 bits del orden de 1 GB, aunque estos valores son estimaciones basadas en el tamano del base y no datos publicados.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabria esperar compatibilidad con GPU consumer (RTX 3060, RTX 4060, RTX 4090) y con GPU de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del modelo base de 0.8B, aunque no se documenta.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el flujo natural es cargar el base con `transformers` y aplicar el adaptador con `peft`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anatomy-tutor-r1 (adaptador sobre Qwen3.5-0.8B) | No disponible (base 0.8B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (modelo base) | 0.8B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores LoRA de dominio sobre modelos <1B | Variable | Variable | Variable | Variable | Variable |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas; la unica referencia solida es el propio modelo base Qwen3.5-0.8B.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de la calidad del adaptador en tareas de anatomia ni en generacion general.
- Documentacion minima: la model card es una tarjeta de gobernanza que sustituye al README original; no se describe el dataset, el proceso de entrenamiento ni la configuracion LoRA.
- Cero descargas publicas: el autor lo declara como artefacto interno, lo que sugiere que no ha sido validado por la comunidad.
- Idiomas no especificados: no se puede asumir soporte multilingue mas alla del que ofrezca el modelo base.
- Riesgo de alucinacion: al ser un modelo de 0.8B especializado en un dominio tecnico como anatomia, es previsible que genere contenido incorrecto con alta confianza; requiere validacion humana en cualquier uso educativo o clinico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B antes de redistribuir o desplegar en produccion.
- Caveat de produccion: no se documenta soporte para servidores de inferencia habituales (vLLM, TGI, llama.cpp), por lo que el despliegue requeriria integrar manualmente `transformers` + `peft`.
- Fecha de creacion futura (2026-11-28) y auditoria de 2026-12-06: los metadatos indican un contexto temporal que conviene contrastar con la version real del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/anatomy-tutor-r1
- Repositorio fuente: https://github.com/szl-holdings/anatomy
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
