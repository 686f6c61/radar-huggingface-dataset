# zzzmahesh/Qwen3.5-0.8B-WSP-Exceptions-v2

## Resumen

Qwen3.5-0.8B-WSP-Exceptions-v2 es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario zzzmahesh, que aplica una edicion de pesos mediante weight-space programming (WSP) para convertir al modelo en un especialista en prediccion de excepciones de Python. El objetivo concreto es que, dado un fragmento de codigo Python y un prompt cerrado con seis clases de excepcion (TypeError, ValueError, IndexError, KeyError, AttributeError, AssertionError), el modelo emita como siguiente token la excepcion correcta. Segun la model card, la precision de vocabulario completo pasa de 5/120 en el modelo base a 72/120 en este checkpoint.

La modificacion consiste en la sustitucion de una matriz de salida de feed-forward interna, calibrada de forma supervisada y sin gradientes, ligada a una revision fijada del modelo base. El checkpoint no requiere codigo remoto ni hooks de inferencia adicionales y se carga con Transformers en la precision original. Con 873.438.784 parametros y un repositorio de 1,8 GB en safetensors, es un modelo pequeno orientado a investigacion sobre edicion de pesos y especializacion de tareas, no un asistente generalista.

Su relevancia es metodologica: demuestra que una edicion localizada de una unica matriz puede desplazar de forma medible el comportamiento de un modelo de 0,8B en una tarea de clasificacion de siguiente token, sin reentrenamiento completo. La contrapartida es un alcance muy estrecho y una fuerte dependencia del formato exacto del prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B); no se detalla en la informacion disponible |
| Parametros totales | 873.438.784 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica cargar en la precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B en una revision fijada (2fc06364715b967f1860aea9cf38778875588b17) y aplica una edicion de pesos de tipo weight-space programming: se reemplaza una matriz de salida de feed-forward interna por otra obtenida mediante calibracion de puntuaciones supervisada y sin gradientes. La matriz de reemplazo esta ligada a la version fijada del modelo base, y los cambios y sumas de comprobacion de tensores se documentan en el archivo wsp.json del repositorio. El shard safetensors completo coincide con el digest almacenado de la prueba original.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, porque no se trata de un reentrenamiento completo sino de una modificacion puntual de pesos. La model card indica que no son necesarios hooks de inferencia ni codigo remoto, y que el modelo debe cargarse en la precision original y en modo de evaluacion. El pipeline declarado en el Hub es text-generation, aunque las etiquetas incluyen image-text-to-text, weight-space-programming, model-editing y research.

## Capacidades

- Prediccion de excepciones de Python como tarea de siguiente token: dado un codigo y un prompt con seis opciones, emite la etiqueta de excepcion esperada.
- Especializacion estricta en formato de completado crudo: la model card insiste en usar el formato exacto mostrado y advierte de que el modelo no genera ni evalua soluciones Python completas.
- Generacion de texto y conversacion heredadas del modelo base Qwen3.5-0.8B, aunque no evaluadas en esta ficha.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible (la etiqueta image-text-to-text aparece en los tags del Hub, sin documentacion adicional).

## Casos de uso

- Clasificacion de excepciones en pipelines de analisis estatico: el modelo puede recibir un fragmento de codigo y devolver la clase de excepcion probable como token siguiente, util como señal auxiliar en linters o revisiones automatizadas siempre que el prompt respete el formato exacto documentado.
- Investigacion sobre edicion de pesos: sirve como caso reproducible para estudiar como una unica matriz de feed-forward modificada altera la distribucion de siguiente token en un modelo de 0,8B, comparando contra el checkpoint base fijado.
- Evaluacion de tecnicas de weight-space programming: el repositorio incluye wsp.json y comparison.json con hashes y resultados por caso, lo que permite replicar la medicion de 5/120 frente a 72/120 bajo las mismas reglas de puntuacion.
- Banco de pruebas de robustez a variaciones de prompt: la propia model card advierte de que los desplazamientos de prompt pueden eliminar buena parte del efecto, por lo que el modelo es adecuado para medir sensibilidad al formato en tareas de clasificacion.
- Educacion y demostraciones sobre especializacion de LLM: permite ilustrar en un modelo pequeno la diferencia entre un especialista de siguiente token y un modelo generalista, con metricas concretas y comparables.
- Punto de partida para especializaciones similares: la metodologia documentada (sustitucion de una matriz con calibracion supervisada sin gradientes) puede replicarse sobre otras tareas de etiquetado de token unico en modelos de la misma familia.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan el modelo base, un checkpoint WSP anterior orientado a nombres de funcion y este checkpoint. Las metricas se midieron bajo reglas de puntuacion locales declaradas por el autor.

| Metrica | Base | WSP anterior | Este checkpoint | Ganancias / perdidas vs anterior |
|---|---:|---:|---:|---:|
| Token de excepcion Python | 5/120 | 6/120 | 72/120 | 72 / 6 |
| Secuencia exacta de tokens incluyendo parentesis de apertura | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre de funcion decodificado mas parentesis de apertura | 15/32 | 32/32 | 15/32 | 0 / 17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card aclara que estas comparaciones son mediciones locales de investigacion bajo las reglas de puntuacion indicadas y no establecen habilidad general de programacion ni fiabilidad en otras cargas de trabajo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 873.438.784 parametros, en precision de 16 bits los pesos ocupan aproximadamente 1,7 GB, y en 8 bits alrededor de 0,9 GB, sin contar cache KV ni overhead del runtime.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es apto para GPU de consumo, aunque la model card no detalla hardware probado.
- Cabe en GPU de consumo: si, por el tamano de pesos indicado, siempre que se respete la precision original recomendada por el autor.
- Opciones de despliegue: Transformers (libreria declarada en el Hub); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-WSP-Exceptions-v2 | 873.438.784 | no disponible | 72/120 en token de excepcion Python (medicion local) | Apache 2.0 | Hugging Face, 77 descargas |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la informacion | no disponible | 5/120 en la misma medicion local | no disponible en la informacion | Hugging Face |
| zzzmahesh/Qwen3.5-0.8B-weight-edited (WSP anterior) | no disponible en la informacion | no disponible | 6/120 en excepcion; 32/32 en nombre de funcion decodificado | no disponible en la informacion | Hugging Face |

No se dispone de datos para comparar con otros modelos de la misma categoria fuera de la familia Qwen3.5-0.8B.

## Limitaciones y advertencias

- Alcance muy estrecho: es un especialista de siguiente token para prediccion de excepciones; no genera ni evalua soluciones Python completas.
- Sensibilidad al prompt: la model card advierte de que los desplazamientos de prompt pueden eliminar buena parte del efecto medido.
- Metricas locales: las comparaciones son mediciones de investigacion bajo reglas de puntuacion propias y no acreditan habilidad general de programacion ni fiabilidad financiera.
- Resultado nulo en secuencia exacta: la metrica de secuencia exacta de tokens incluyendo parentesis de apertura es 0/32 tanto en el base como en este checkpoint.
- Dependencia de la revision del base: la matriz de reemplazo esta ligada a una revision fijada de Qwen/Qwen3.5-0.8B; usar otra revision puede invalidar la edicion.
- Precision de carga: debe cargarse en la precision original y en modo de evaluacion; no se documentan cuantizaciones probadas.
- Sin evaluacion multilingue ni de contexto largo: no hay datos disponibles sobre idiomas soportados ni longitud de contexto.
- Licencia: Apache 2.0 permite uso comercial, pero la model card indica que esta modificacion independiente no implica respaldo de los autores originales.
- Recomendacion del autor: probar con entradas propias antes de desplegar y conservar el checkpoint original para revertir.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Exceptions-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Checkpoint WSP anterior: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-weight-edited/tree/e347b276ba31cdd67e6f29bcb1413ed9dbc678ec
- Documentacion de cambios y checksums: wsp.json (en el repositorio del modelo)
- Resultados por caso y hashes: comparison.json (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
