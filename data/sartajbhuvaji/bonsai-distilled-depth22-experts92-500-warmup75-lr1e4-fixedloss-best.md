# sartajbhuvaji/bonsai-distilled-depth22-experts92-500-warmup75-lr1e4-fixedloss-best

## Resumen

bonsai-distilled-depth22-experts92 es un modelo de lenguaje derivado de Qwen3-30B-A3B-Base mediante poda estructurada y destilacion de conocimiento, siguiendo la receta Minitron aplicada a un modelo de mezcla de expertos (MoE). Lo desarrolla el autor independiente sartajbhuvaji dentro del proyecto bonsai, cuyo objetivo es estudiar ejes de poda (profundidad y numero de expertos) que los articulos originales de Minitron no cubren. El modelo esta especializado en completado de codigo TypeScript.

El resultado de la poda es un modelo de aproximadamente 5.530 millones de parametros, un 18,1 % del tamano del modelo base (~30,5B). Se eliminaron 26 de las 48 capas y 92 de los 128 expertos enrutados por capa, conservando 36 expertos. El entrenamiento consistio en una schedule corta de 500 pasos con destilacion contra el profesor sin corregir.

El modelo es relevante como evidencia negativa: con un pass@1 de 0,069 en HumanEval-TS frente al 0,717 del base, el autor lo describe explicitamente como el candidato menos preciso de la coleccion y no recomendado para uso practico. Su interes es experimental, para estudiar los limites de la poda agresiva combinada de profundidad y expertos en arquitecturas MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), podado de Qwen3-30B-A3B-Base |
| Parametros totales | 5.531.697.664 (~5,53B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantificable a posteriori) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles de la poda:

| Componente | Base | Poda | Conservado |
|---|---|---|---|
| Capas (profundidad) | 48 | 22 | 26 |
| Expertos enrutados por capa | 128 | 92 | 36 |
| Parametros totales | ~30,5B | ~25B | ~5,53B (18,1 %) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Base, un transformer con capas de mezcla de expertos. Sobre el se aplica poda estructurada en dos ejes simultaneamente: profundidad (se eliminan 22 de 48 capas, quedando 26) y expertos (se eliminan 92 de los 128 expertos enrutados por capa, quedando 36). El resultado es un MoE de ~5,53B de parametros. No se especifica en la informacion disponible cuantos parametros permanecen activos por token tras la poda.

El entrenamiento de recuperacion consistio en una schedule corta de 500 pasos con perdida fija, 75 pasos de warmup y un learning rate maximo de 1e-4, con destilacion de conocimiento contra el profesor sin corregir (uncorrected teacher). El mejor checkpoint fue el final (paso 499), sin minimo anterior. No se detalla la composicion del dataset de destilacion ni el numero de tokens usados, aunque las etiquetas del modelo indican especializacion en TypeScript y generacion de codigo.

## Capacidades

- Generacion de texto y completado de codigo, con especializacion declarada en TypeScript.
- Generacion de codigo en el contexto de HumanEval-TS (suite MultiPL-E de TypeScript).
- Conversacional (etiqueta `conversational` en el repositorio).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, vision o audio: no disponible en la informacion.

## Casos de uso

- Investigacion sobre poda de MoE: el modelo sirve como punto de datos para estudiar como afecta la eliminacion combinada de capas y expertos a la calidad en tareas de codigo, comparandolo con los demas checkpoints de la coleccion bonsai (por ejemplo, depth0/experts64).
- Estudio de destilacion con schedule corta: permite evaluar el impacto de un entrenamiento de recuperacion de solo 500 pasos sobre un modelo podado al 18 % de sus parametros.
- Reproduccion de la receta Minitron en MoE: util para validar experimentalmente la extension de la receta a un eje (expertos) no cubierto por los articulos originales.
- Pruebas de infraestructura de inferencia: con ~5,53B de parametros y pesos en safetensors, sirve para validar pipelines de despliegue con transformers o vLLM en entornos de laboratorio, sin expectativas de calidad en produccion.
- Analisis de degradacion por poda agresiva: util como caso de referencia de un modelo que conserva solo el 9,6 % de la precision del base, para calibrar umbrales de poda aceptables.
- Completado de codigo TypeScript en entornos de prueba: solo para experimentacion controlada; su pass@1 de 0,069 lo desaconseja para cualquier flujo real de asistencia al desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor en HumanEval-TS (TypeScript MultiPL-E), suite completa de 159 problemas, temperatura 0,2, top-p 0,95:

| Modelo | pass@1 |
|---|---|
| Qwen3-30B-A3B-Base (sin podar) | 0,717 (114/159) |
| bonsai depth22/experts92 | 0,069 (11/159) |

El modelo retiene el 9,6 % de la precision del base con el 18,1 % de sus parametros. No se han publicado otros resultados de benchmarks (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~5,53B de parametros, en fp16 requiere aproximadamente 11 GB de pesos; en cuantizacion de 8 bits, unos 5,5-6 GB; en 4 bits, unos 3-3,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 o H100 para fp16 sin cuantizar con margen; RTX 4090 (24 GB) suficiente para fp16; RTX 3090/4080 (16-24 GB) para fp16 o 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en cuantizacion de 8 o 4 bits; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-TS pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsai depth22/experts92 | ~5,53B | no disponible | 0,069 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Base | ~30,5B | no disponible | 0,717 | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion bonsai (p. ej. depth0/experts64) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (coleccion bonsai) |

La comparativa principal es contra el modelo base del que deriva y contra los demas checkpoints de la misma barrida de poda. No se dispone de datos de otros modelos de codigo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision muy degradada: pass@1 de 0,069 frente a 0,717 del base; el propio autor lo califica como "no recomendado" y el menos preciso de la coleccion.
- Poda extremadamente agresiva: se eliminan 22 de 48 capas y 92 de 128 expertos por capa, lo que compromete seriamente la calidad general.
- Entrenamiento de recuperacion muy corto: solo 500 pasos de destilacion contra un profesor sin corregir, insuficiente para recuperar capacidades.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3, puede heredar sesgos del modelo base, pero no se han evaluado.
- Riesgo de alucinacion: alto en cualquier uso generativo, dado el bajo rendimiento medido en codigo y la ausencia de evaluaciones en otras tareas.
- Limitaciones de contexto e idioma: no se especifican; no hay datos sobre idiomas soportados ni longitud de contexto efectiva tras la poda.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el rendimiento medido desaconseja cualquier uso en produccion.
- Repositorio de codigo privado: el autor indica que el codigo y el writeup completo estan en un repositorio de GitHub privado, lo que limita la reproducibilidad.
- Uso previsto: exclusivamente experimental e investigador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/bonsai-distilled-depth22-experts92-500-warmup75-lr1e4-fixedloss-best
- Coleccion bonsai: https://huggingface.co/collections/sartajbhuvaji/bonsai-6adaa6c9472b58d28f07d796
- Repositorio de codigo (privado segun el autor): github.com/SartajBhuvaji/bonsai
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
