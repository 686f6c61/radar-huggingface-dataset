# Xylolabs/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple de Qwen3.5-9B, un modelo de lenguaje de ~9.000 millones de parametros desarrollado por Qwen (Alibaba). La ficha corresponde a un fine-tune "abliterated" (sin censura) realizado por Xylolabs sobre el modelo base, orientado a generar respuestas sin los filtros de rechazo tipicos de los modelos alineados.

El formato MLX y la cuantizacion de 4 bits lo hacen especialmente relevante para ejecucion local en hardware Apple Silicon (M-series), donde el repo ocupa 5,2 GB. Es una opcion practica para desarrolladores que quieren desplegar un modelo conversacional de 9B en un Mac sin depender de GPU dedicadas ni de servicios en la nube. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

La informacion disponible es limitada: no hay model card detallada ni datos de benchmarks publicados por el autor, por lo que muchos campos tecnicos figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles especificos no disponibles |
| Parametros totales | ~9.000 millones (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Ingles (tag 'en') |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-9B de Qwen (Alibaba), un transformer denso de aproximadamente 9.000 millones de parametros. Sobre ese modelo base, Xylolabs ha aplicado una tecnica de "abliteration" para eliminar (o reducir) los mecanismos de rechazo aprendidos en la fase de alineamiento, seguida de una cuantizacion a 4 bits en formato MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del fine-tune. Tampoco se detalla el metodo exacto de abliteration empleado ni si hubo evaluacion cuantitativa del grado de "uncensoring" tras el proceso.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidad de razonamiento y resolucion de tareas generales heredada de Qwen3.5-9B (no verificada con benchmarks en esta ficha).
- Generacion de codigo (capacidad esperada del modelo base; no documentada por el autor).
- Respuestas sin filtros de rechazo en temas que los modelos alineados suelen rechazar (razon de ser del fine-tune).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: al estar en formato MLX 4-bit, el modelo puede cargarse con el paquete `mlx-lm` en equipos M-series con memoria unificada suficiente, permitiendo inferencia sin GPU dedicada ni conexion a la nube.
- Investigacion sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para comparar el comportamiento de un modelo abliterated frente al original Qwen3.5-9B, analizando tasas de rechazo y calidad de respuestas.
- Generacion creativa sin restricciones de contenido: escritura de ficcion o guiones donde se requiere evitar rechazos por contenido sensible, siempre bajo responsabilidad legal del usuario.
- Prototipado de asistentes conversacionales privados: entornos donde el procesamiento local es requisito de confidencialidad y no se puede usar API externa.
- Experimentacion con cuantizacion 4-bit en MLX: banco de pruebas para medir degradacion de calidad frente al modelo original en tareas de generacion de texto y razonamiento.
- Desarrollo de aplicaciones de escritorio en macOS: integracion del modelo en apps nativas mediante la libreria MLX, con un peso de repo de 5,2 GB facil de distribuir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni el autor del fine-tune ni la ficha proporcionan cifras de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 5 a 6 GB para los pesos en 4 bits, mas overhead de contexto y KV cache (orientativo; no confirmado por el autor).
- Hardware recomendado: Apple Silicon M-series (M1/M2/M3/M4 con al menos 16 GB de memoria unificada para uso comodo con contexto moderado).
- Compatibilidad con GPU NVIDIA: no directa mediante MLX; requeriria convertir los pesos a otro formato (GGUF, safetensors estandar).
- Opciones de despliegue: `mlx-lm` (libreria nativa), `mlx-lm.server` para servidor compatible con API OpenAI en local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Uncensored-MLX-4bit | ~9B | No disponible | MLX 4-bit (safetensors) | Apache 2.0 | Fine-tune abliterated, acceso gated |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | safetensors | Apache 2.0 (segun ficha) | Modelo original alineado |
| Otros fine-tunes abliterated de la familia Qwen | ~9B | No disponible | GGUF/safetensors | Variable | Orientados a inferencia con llama.cpp |

La comparativa se limita al modelo base y a fine-tunes genericos de la misma familia; no se dispone de datos cuantitativos para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido sensible, ofensivo o potencialmente ilegal. El usuario es responsable del uso.
- Riesgo de alucinacion inherente a modelos de 9B en lenguaje natural; no hay evaluaciones que midan el impacto del fine-tune en la fidelidad factual.
- La cuantizacion a 4 bits introduce degradacion de calidad frente al modelo en precision completa (no cuantificada por el autor).
- Solo se declara soporte de ingles; rendimiento en castellano no verificado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia Apache 2.0 en principio permisiva, pero el uso comercial de contenido generado puede verse sujeto a normativa de cada jurisdiccion.
- Sin benchmarks ni model card detallada: cualquier decision de produccion deberia basarse en evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
