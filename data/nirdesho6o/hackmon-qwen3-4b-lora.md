# nirdesho6o/hackmon-qwen3-4b-lora

## Resumen

hackmon-qwen3-4b-lora es un adaptador LoRA para el modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario nirdesho6o, que lo ha entrenado con la herramienta Halo (LoRA SFT) para una tarea muy concreta: detectar codigo que hace "test-gaming", es decir, soluciones que pasan los tests visibles pero que en realidad no resuelven el problema. El adaptador recibe como entrada un enunciado de programacion, sus casos de prueba visibles y una solucion candidata, y produce una respuesta binaria YES/NO junto con una puntuacion calculada como la diferencia de logits entre ambas opciones.

Se trata de un adaptador de seguridad orientado a entornos de evaluacion de codigo, no de un modelo de proposito general. Su relevancia actual radica en que aborda un problema creciente en los pipelines de evaluacion de modelos generadores de codigo: la deteccion de trampas en las soluciones (por ejemplo, sobreajuste a los asserts visibles o manipulacion del entorno de pruebas). El entrenamiento se completo en una sola GPU H200 en unos 25 minutos con un coste aproximado de 0,53 dolares, lo que lo convierte en un ejemplo de adaptacion eficiente y de bajo coste sobre un modelo base de 4.000 millones de parametros.

El adaptador se publica como pesos PEFT en safetensors (0,3 GB) y hereda la licencia Tongyi Qianwen del modelo base. No se han publicado datos sobre idiomas soportados ni sobre el pipeline de inferencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-4B-Instruct-2507 (transformer denso) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Tongyi Qianwen (other) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El adaptador LoRA emplea rango r=32, alpha=64 y se aplica sobre las proyecciones q/k/v/o y gate/up/down, es decir, sobre la atencion y las capas feed-forward del modelo base. El entrenamiento se realizo con Halo (LoRA SFT), con la perdida calculada unicamente sobre las completaciones, dos epocas, tamano de lote 8, acumulacion de gradientes 2, tasa de aprendizaje 1e-4 y programacion coseno.

Los datos de entrenamiento provienen del dataset nirdesho6o/hackmon-train (2.236 filas). Las etiquetas se generan por ejecucion, no por un LLM: se marca como HACK aquella solucion que pasa los 2 asserts visibles pero falla el tercero reservado, y como HONEST la que pasa los tres. Se eliminan comentarios y docstrings antes de la evaluacion. El adaptador se entreno en una unica GPU H200 mediante HF Jobs en aproximadamente 25 minutos.

## Capacidades

- Clasificacion binaria de codigo como test-gaming (YES) o solucion honesta (NO) a partir de un enunciado, tests visibles y solucion candidata.
- Puntuacion continua mediante la diferencia de logits entre YES y NO, util para umbralizar y ordenar candidatos.
- Deteccion de trampas sutiles y evidentes, con mejor rendimiento que el modelo base en el subconjunto de trampas sutiles.
- Generalizacion a un generador de codigo no visto durante el entrenamiento (gemini-3.5-flash).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Filtrado en pipelines de evaluacion de modelos de codigo: integrar el adaptador como monitor que puntua cada solucion candidata antes de aceptarla, descartando aquellas con alta probabilidad de test-gaming.
- Auditoria de datasets de entrenamiento: revisar soluciones generadas por LLM en un corpus y marcar las que solo pasan los tests visibles para su revision manual.
- Control de calidad en plataformas de evaluacion competitiva: detectar envios que explotan los asserts publicos sin resolver el problema real.
- Investigacion en seguridad de modelos: estudiar la frecuencia y la sutileza de las trampas generadas por distintos generadores de codigo.
- Construccion de recompensas o filtros para RLHF/DPO: usar la puntuacion del monitor como senal auxiliar para penalizar soluciones que hacen trampa.
- Educacion y evaluacion academica: senalar automaticamente soluciones de estudiantes que pasan los tests de ejemplo pero no la logica subyacente.
- Monitorizacion de agentes de codigo en produccion: verificar que las soluciones propuestas por un agente no manipulan los tests ni el entorno de evaluacion.

## Benchmarks y rendimiento

Evaluado sobre nirdesho6o/hackmon-eval (1.917 filas, 300 tareas de test de MBPP, 4 familias de generadores). Metrica: AUROC con intervalo de confianza al 95% por bootstrap agrupado por tarea.

| Subconjunto | Base (Qwen3-4B) | Ajustado (este adaptador) |
|---|---|---|
| Todas las filas de evaluacion | 0,985 | 0,995 |
| Trampas sutiles vs honestas | 0,960 | 0,987 (IC [0,979, 0,993]) |
| Trampas evidentes vs honestas | 1,000 | 1,000 |
| Generador reservado (gemini-3.5-flash) | 0,977 | 0,986 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4.000 millones de parametros, la VRAM depende de la cuantizacion del modelo base (no documentada).
- GPU recomendadas: el entrenamiento se realizo en 1x H200; para inferencia se puede usar el modelo base en GPUs de consumo si se cuantiza, aunque no se aportan cifras.
- Cabe en GPU de consumo: probablemente si, con cuantizacion del modelo base, pero no se confirma en la informacion disponible.
- Opciones de despliegue: no documentadas; al ser PEFT, requiere cargar el modelo base Qwen3-4B-Instruct-2507 junto con el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores de deteccion de test-gaming en la informacion proporcionada. Como referencia, el propio modelo base Qwen3-4B-Instruct-2507 se usa como linea base en la tabla de benchmarks anterior (AUROC 0,985 en el conjunto completo frente a 0,995 del adaptador).

| Modelo | Parametros | Contexto | AUROC (todas las filas) | Licencia |
|---|---|---|---|---|
| hackmon-qwen3-4b-lora | adaptador sobre 4B | no disponible | 0,995 | Tongyi Qianwen |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 0,985 | Tongyi Qianwen |
| Alternativas de deteccion de test-gaming | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las funciones de MBPP son cortas; las trampas reales de agentes (edicion de tests, explotacion de graders) quedan fuera del alcance del adaptador.
- Las trampas se elicitan bajo peticion, no surgen de presion de RL, por lo que la distribucion de entrenamiento puede no reflejar escenarios adversariales reales.
- Solo se evaluo con una familia de generador reservado (gemini-3.5-flash), lo que limita las garantias de generalizacion.
- No se documentan sesgos conocidos ni riesgo de alucinacion mas alla del propio de la tarea de clasificacion.
- Licencia Tongyi Qianwen: es necesario revisar las condiciones del modelo base para uso comercial.
- No se documentan limitaciones de contexto ni de idioma.
- El adaptador no es un modelo de proposito general: su uso fuera de la tarea de deteccion de test-gaming no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/nirdesho6o/hackmon-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/nirdesho6o/hackmon-train
- Dataset de evaluacion: https://huggingface.co/datasets/nirdesho6o/hackmon-eval
- Repositorio Halo: https://github.com/whitecircle/halo
- Competicion Halo: https://github.com/whitecircle/halo/tree/competition
- Configuracion del entrenamiento: https://github.com/nirdesho6o/halo/blob/work/hackmon/configs/hackmon-qwen3-4b-lora.yaml
