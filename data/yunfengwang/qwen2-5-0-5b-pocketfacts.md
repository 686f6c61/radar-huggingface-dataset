# yunfengwang/Qwen2.5-0.5B-PocketFacts

## Resumen

Qwen2.5-0.5B-PocketFacts es un artefacto experimental de edicion de pesos publicado por el usuario yunfengwang sobre la base Qwen/Qwen2.5-0.5B-Instruct. No es un modelo entrenado desde cero ni un fine-tuning convencional: el repositorio contiene un delta de pesos (`edit.safetensors`) con 100 tripletes de canales no nulos en la MLP final que, expandido sobre la base BF16 original, produce un modelo completo con dos descripciones agrupadas en chino basadas en la model card de MNN-Pocket.

El interes reside en su enfoque metodologico: demuestra una edicion de conocimiento localizada y portable (etiquetada como "code-is-world" y "model-editing") sin recuperacion externa, sin inyeccion de respuestas en el prompt y sin codigo de runtime personalizado. El modelo conserva la arquitectura, el tokenizador y la configuracion de Qwen2.5-0.5B-Instruct, con aproximadamente 0,5 mil millones de parametros y la ventana de contexto nativa de la familia Qwen2.5.

Es relevante ahora como caso de estudio sobre edicion de pesos y sus limites reales: el propio autor documenta que la edicion no es lossless, que solo acierta 11 de 40 casos en desarrollo y 10 de 24 en respuestas exactas adicionales, y que en una evaluacion independiente de 80 conversaciones no relacionadas la base y la edicion empataron 42-42 sin cambios de respuesta. Es, por tanto, una pieza de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), edicion de pesos sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | ~0,5 mil millones (heredados de la base; delta de 100 tripletes de canales en la MLP final) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de la base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el script de reconstruccion y la inferencia de ejemplo usan float32; la base se distribuye en BF16) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (delta `edit.safetensors`; el modelo completo se reconstruye con `restore_qwen.py`) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct sin modificaciones estructurales: un transformer decoder-only con atencion causal, tokenizador Qwen y plantilla de chat propia. Lo unico que cambia respecto a la base es un delta disperso en la MLP de la ultima capa, compuesto por 100 tripletes de canales no nulos almacenados en `edit.safetensors`. El autor indica que estos pesos forman parte del modelo y no requieren prompt externo, busqueda ni adaptador en inferencia; el delta no puede cargarse solo como modelo completo y debe expandirse sobre la base BF16 fijada mediante `restore_qwen.py`.

No se describe un proceso de entrenamiento con dataset de tokens, RLHF o DPO en la informacion disponible: la edicion se presenta como una modificacion directa de pesos orientada a inyectar dos descripciones agrupadas en chino basadas en la model card de MNN-Pocket, sin pesos de MNN y sin edicion biografica previa. La reconstruccion se realiza en CPU y el ejemplo de inferencia recomienda `attn_implementation="eager"`, `dtype=torch.float32` y decodificacion greedy con las etiquetas think desactivadas para la plantilla de referencia.

## Capacidades

- Generacion de texto en chino e ingles sobre la base Qwen2.5-0.5B-Instruct.
- Edicion factual localizada: puede emitir dos descripciones agrupadas en chino sobre MNN-Pocket tras la reconstruccion del modelo.
- Razonamiento basico, matematicas y codigo heredados de la base Qwen2.5-0.5B-Instruct, sin mejoras documentadas especificas.
- Soporte de plantilla de chat de Qwen con modo thinking desactivable, tal como se indica en el ejemplo de inferencia.
- Ejecucion offline: no requiere recuperacion externa ni inyeccion de respuestas en el prompt.
- Portabilidad mediante delta de pesos aplicable sobre la base fijada.

## Casos de uso

- Investigacion sobre edicion de pesos: reconstruir el modelo con `restore_qwen.py` y comparar la salida contra la base para medir el efecto de un delta MLP de 100 tripletes de canales.
- Reproducibilidad de experimentos de model editing: el delta y el script permiten repetir la edicion en CPU y estudiar la dispersion de resultados entre serializaciones, dado que el autor advierte que distintos serializadores producen hashes distintos para tensores numericos identicos.
- Evaluaciones controladas de no regresion: el autor reporta pruebas en 80 conversaciones no relacionadas y en cinco colecciones de opcion multiple (31.412 ejemplos) para verificar si la edicion degrada capacidades generales.
- Estudio de protocolos de scoring: el seguimiento uso un protocolo de scoring por ultimo token; el artefacto sirve para analizar la sensibilidad de las metricas al delimitador estricto frente a la extraccion del ultimo numero en GSM8K.
- Prototipado educativo sobre deltas de pesos: el modelo ilustra como un cambio minimo en la MLP final puede alterar respuestas concretas sin tocar el resto de la red.
- Pruebas de robustez en local con herramientas ligeras: el ejemplo usa transformers 4.57.6 y torch 2.8.0 en float32 en CPU, viable para validar la reconstruccion antes de cualquier uso posterior.

## Benchmarks y rendimiento

| Prueba | Resultado de la base | Resultado de la edicion | Notas |
|---|---|---|---|
| Desarrollo, respuestas exactas | no disponible | 11/40 | Tests greedy locales en MLX |
| Respuestas exactas adicionales | no disponible | 10/24 | Tests greedy locales en MLX |
| Conversaciones no relacionadas (80) | 42 aprobadas | 42 aprobadas | Sin flips; 91 de 92 turnos coinciden exactamente |
| Colecciones de opcion multiple (31.412 ejemplos) | 0 cambios de opcion | 0 cambios de opcion | Protocolo de scoring por ultimo token |
| GSM8K, delimitador estricto | 13 aciertos | 12 aciertos | Resultados en MLX |
| GSM8K, ultimo numero | 192 aciertos | 192 aciertos | Resultados en MLX |

Los resultados son exploratorios y proceden de pruebas locales pequenas del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~0,5 mil millones de parametros, la inferencia en float32 ronda los 2-3 GB contando pesos, activaciones y KV cache; en BF16 aproximadamente la mitad. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente; tambien es viable en CPU, como muestra el ejemplo oficial en float32.
- Cabe en GPU consumer: si, en RTX 3050, RTX 3060, RTX 4060, RTX 4090 y similares, con amplio margen.
- Opciones de despliegue: transformers (version indicada 4.57.6 con torch 2.8.0), con `attn_implementation="eager"` en el ejemplo; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el ejemplo usa decodificacion greedy con `max_new_tokens=96` en CPU sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-PocketFacts | ~0,5 B (base + delta de 100 tripletes) | heredado de Qwen2.5-0.5B-Instruct | 11/40 y 10/24 en pruebas exactas; 42-42 en 80 conversaciones | apache-2.0 | Repo Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-0.5B-Instruct | 0,5 B | nativo de la familia Qwen2.5 | Base sin edicion; referencia de partida | apache-2.0 | Publico y ampliamente desplegado |
| MNN-Pocket-0.3B | ~0,3 B | no disponible | no disponible | no disponible en la informacion | Repo taobao-mnn en Hugging Face; fuente del contenido editado |

No se dispone de datos comparativos adicionales con otros modelos de edicion de conocimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en la tarea editada: 11 de 40 en desarrollo y 10 de 24 en respuestas exactas adicionales; no hay garantia de edicion sin perdida.
- Puede repetir digitos, devolver detalles no relacionados o dar dimensiones incorrectas.
- No corrige de forma fiable suposiciones falsas ni responde a preguntas de seguimiento.
- No debe usarse como fuente de referencia ni como base de conocimiento fiable.
- El delta no es un modelo completo: cargarlo solo produce un fallo; requiere la base BF16 fijada y `restore_qwen.py`.
- Distintos serializadores pueden generar hashes de archivo diferentes aun con tensores numericos identicos.
- La evaluacion de seguimiento uso una suite fija que tambien probo una version anterior, por lo que los resultados deben tratarse como exploratorios.
- En una respuesta incompleta aparecio un caracter de reemplazo.
- Uso comercial: la licencia apache-2.0 lo permite a nivel legal, pero el estado experimental y la falta de garantias desaconsejan su uso en produccion.
- Etiquetado como experimental y sin afiliacion con los equipos originales de Qwen o MNN.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yunfengwang/Qwen2.5-0.5B-PocketFacts
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Model card de MNN-Pocket (fuente del contenido editado): https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B/blob/48fae9c0be6ec505e80f36f69b8ba21097f9f822/README.md
