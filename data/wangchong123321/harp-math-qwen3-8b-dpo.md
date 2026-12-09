# wangchong123321/HARP-Math-Qwen3-8B-DPO

## Resumen

HARP-Math-Qwen3-8B-DPO es un ajuste fino por DPO del modelo base Qwen3-8B-Base, desarrollado por el autor wangchong123321 dentro del proyecto HARP-Math. No es un modelo de resolución de problemas matemáticos, sino un generador de enunciados matemáticos condicionado: dado un conjunto de restricciones (punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH), produce un problema completo con enunciado, desarrollo y respuesta. El modelo deriva de una cadena de entrenamiento que parte de Qwen3-8B-Base, pasa por un SFT mixto de 25.021 ejemplos y culmina en este DPO sobre 1.501 pares de preferencia.

Con 8.190.735.360 parámetros en formato bf16 fusionado (16,4 GB de repositorio), el modelo se carga directamente con transformers y emplea la plantilla de chat de Qwen. Su relevancia es acotada y específica: cubre la generación automática de ítems matemáticos de calidad para banca de preguntas, evaluación y aumento de datos en el contexto educativo chino de secundaria.

La licencia Apache 2.0 y su tamaño contenido (cabe en GPUs de consumo con cuantización) lo hacen accesible para experimentación, aunque su especialización estrecha y su idioma único (chino) limitan su uso fuera de ese nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); el entrenamiento uso 4bit NF4 para LoRA |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer decoder-only denso de 8.190 millones de parámetros. Sobre esa base se aplicó primero un SFT mixto con 25.021 ejemplos del proyecto HARP-Math y después un ajuste por DPO con 1.501 pares de preferencia. Cada par se construye bajo la misma condición de enunciado: la respuesta elegida (chosen) es la versión revisada que cumple los criterios, y la rechazada (rejected) es el candidato original con defectos. Las condiciones de entrenamiento son propias de cada backbone y no se comparten entre los tres modelos del proyecto.

El entrenamiento DPO empleó LoRA con r=16 y alpha=32 sobre cuantización 4bit NF4, beta=0,1, pérdida sigmoide y pref_ftx=0, con learning rate 1e-6 durante 1 época (94 pasos). Se ejecutó en 2×RTX 4090 de 24 GB en aproximadamente 15 minutos, con una train_loss final de 0,6898. Los pesos LoRA se fusionaron posteriormente en un checkpoint bf16 completo. La selección de preferencias se apoyó en una evaluación de siete dimensiones realizada con qwen-plus, lo que introduce ruido de juicio en las etiquetas.

## Capacidades

- Generación de enunciados matemáticos condicionados por cuatro restricciones: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Producción de problemas completos con estructura fija de enunciado, desarrollo y respuesta, terminados con el marcador de fin de proposición.
- Generación conversacional multi-turno mediante la plantilla de chat de Qwen.
- Ajuste fino por preferencias para favorecer enunciados sin defectos frente a candidatos con errores.
- No es un modelo de resolución de problemas matemáticos generales.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá de la generación del enunciado.
- Capacidad multilingüe limitada al chino.

## Casos de uso

- Generación de bancos de preguntas para secundaria: el modelo recibe un punto de conocimiento y un nivel de dificultad y devuelve un problema completo con desarrollo y respuesta, adecuado para poblar plataformas de ejercicios.
- Aumento de datos para entrenamiento matemático: se pueden generar variantes de enunciados bajo condiciones controladas para ampliar corpus de SFT o de evaluación.
- Evaluación educativa automatizada: producción de ítems alineados con categorías MATH concretas para construir pruebas calibradas por competencia.
- Herramientas de autoría docente: un profesor introduce las cuatro restricciones y obtiene un borrador de problema que revisa y edita, reduciendo el tiempo de preparación de material.
- Investigación en generación condicionada: sirve como referencia de un pipeline SFT + DPO especializado en un dominio estrecho y en un idioma concreto.
- Filtrado y comparación de candidatos: su entrenamiento por preferencias permite usarlo como generador de propuestas que después se criban con un evaluador externo de siete dimensiones.
- Prototipado de asistentes educativos en chino: integrado en un flujo conversacional con la plantilla Qwen para guiar la creación de ejercicios paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPUs de 24 GB o más (RTX 4090, A100 40 GB, H100).
- Cuantización a 8 bits: en torno a 8-9 GB de pesos, viable en RTX 3090/4090 y GPUs de 12-16 GB con margen limitado.
- Cuantización a 4 bits: en torno a 4-5 GB de pesos, cabe en GPUs de consumo de 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 3070).
- Despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta endpoints_compatible) y, previsiblemente, vLLM y llama.cpp tras conversión a GGUF, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.
- Entrenamiento de referencia: 2×RTX 4090 24 GB, 94 pasos en unos 15 minutos con LoRA 4bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO | 8,19 B | no disponible | Generación de enunciados matemáticos (zh) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | 8,19 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (instruct) | 8,19 B | no disponible | Asistente generalista con razonamiento | Apache 2.0 | Hugging Face |

La comparación directa con alternativas especializadas en generación de problemas matemáticos en chino no está disponible en la información proporcionada. Frente a su modelo base, la diferencia es la especialización por SFT y DPO en una tarea concreta; frente a la variante instruct de Qwen3, este modelo sacrifica generalidad por control fino de las condiciones del enunciado.

## Limitaciones y advertencias

- Modelo especializado: no es un resolutor de matemáticas general y su rendimiento fuera de la generación de enunciados condicionados no está caracterizado.
- Idioma único: solo se documenta chino, lo que limita su uso en castellano u otros idiomas.
- Ruido en las etiquetas de preferencia: la selección chosen/rejected depende de un juicio de siete dimensiones con qwen-plus, que puede introducir errores sistemáticos.
- Riesgo de alucinación: al generar problemas y desarrollos matemáticos, puede producir pasos incorrectos o respuestas inconsistentes con el enunciado.
- Sesgo de dominio: entrenado sobre matemáticas de secundaria china, puede no cubrir otros currículos ni niveles.
- Sin datos de benchmarks ni de evaluación independiente publicados, lo que impide estimar su calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación prácticamente inexistente.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de robustez desaconseja desplegarlo en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO
- Dataset de pares de preferencia y puntuaciones de siete dimensiones: https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope del modelo: `tjnu_edu_community/harp-math-dpo-8B` (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
