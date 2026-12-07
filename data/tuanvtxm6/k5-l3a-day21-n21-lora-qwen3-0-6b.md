# tuanvtxm6/K5-L3A-Day21-n21-lora-qwen3-0.6b

## Resumen

K5-L3A-Day21-n21-lora-qwen3-0.6b es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario tuanvtxm6 como parte de un laboratorio educativo (LAB 21) sobre ajuste fino supervisado con LoRA. El adaptador especializa el modelo en tool calling para un conjunto de seis herramientas de un sistema ficticio de logística llamado LogiX-VN, empleando exclusivamente datos sintéticos (1040 filas de ejemplos de llamada a herramienta).

El modelo no es un modelo fundacional ni un modelo de propósito general: es un adaptador de bajo rango (r=16, alpha=32, dropout 0.05) que modifica los pesos de Qwen3-0.6B mediante 10,1 millones de parámetros entrenables, sobre un total de 596 millones de parámetros del modelo base. Su relevancia es fundamentalmente pedagógica: demuestra que un ajuste fino muy ligero (12,3 minutos en una GPU de consumo RTX 4050 Laptop con 6 GB de VRAM) puede transformar drásticamente el comportamiento de un modelo pequeño en una tarea concreta, pasando de un pass^3 de 0,27 en el modelo base a 0,98 con el adaptador.

La licencia es Apache 2.0 y el repositorio incluye tanto los pesos del adaptador en formato safetensors como versiones fusionadas en GGUF (Q8_0 y Q4_K_M) para su uso con llama.cpp. El autor advierte explícitamente que se trata de un trabajo de laboratorio y que el adaptador solo se ha evaluado en un benchmark sintético, no estando destinado a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA de bajo rango |
| Parametros totales | 596.049.920 (modelo base) |
| Parametros activos | No aplica (no es MoE); 10,1 M de parametros entrenables en el adaptador LoRA |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-0.6B, no especificada) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M publicados; safetensors en bf16 para el adaptador |
| Idiomas soportados | No disponible; los datos de entrenamiento son sinteticos y en vietnamita segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de 596 millones de parametros. La configuracion LoRA emplea rango r=16, alpha=32, dropout 0.05 y se aplica a todas las capas lineales (target all-linear), resultando en 10,1 millones de parametros entrenables. El entrenamiento se realizo durante 1 epoca con learning rate 2e-4, batch efectivo de 8, longitud maxima de secuencia 1536, semilla 21 y precision bf16, completandose en 12,3 minutos sobre una RTX 4050 Laptop con 6 GB de VRAM.

El conjunto de datos consta de 1040 filas de ejemplos de tool calling, donde cada decision constituye una fila individual y la funcion de perdida se calcula unicamente sobre el bloque final de llamada a herramienta (aproximadamente el 3,1 % de los tokens). Las herramientas corresponden a seis operaciones de un sistema logistico ficticio (LogiX-VN) y todos los datos son sinteticos. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del modelo base Qwen3-0.6B.
- Tool calling especializado: emite llamadas estructuradas a las seis herramientas del sistema LogiX-VN en formato de etiquetas tool_call.
- Razonamiento de un solo paso orientado a la seleccion de herramienta y extraccion de argumentos.
- Capacidad de operar en modo zero-shot para la tarea entrenada (pass^3 de 0,98 sin ejemplos en el prompt).
- Soporte de cuantizacion GGUF para despliegue ligero con llama.cpp.
- Capacidades multilingues: no disponibles de forma verificada; el entrenamiento se realizo con datos sinteticos en vietnamita.

## Casos de uso

- Prototipado de asistentes de logistica: el adaptador demuestra como un modelo de 0,6 B puede enrutar peticiones de usuario hacia seis operaciones de negocio concretas, sirviendo como prueba de concepto para sistemas de gestion de envios, inventario o rutas.
- Investigacion sobre eficiencia de LoRA: util como referencia reproducible de cuanto rendimiento se gana con un ajuste de 10,1 M de parametros y 12 minutos de GPU en una tarea de tool calling, para comparar estrategias de fine-tuning.
- Docencia y formacion: ejemplo completo de pipeline PEFT (configuracion de LoRA, dataset de tool calls, evaluacion pass^k) que puede replicarse en un portatil con GPU de 6 GB.
- Evaluacion de modelos pequenos en entornos con recursos limitados: permite medir si un modelo de menos de 1 B de parametros es suficiente para tareas de enrutamiento estructurado antes de invertir en modelos mayores.
- Despliegue en el borde (edge): las versiones GGUF Q4_K_M (396,7 MB) permiten ejecutar el modelo en dispositivos con poca memoria mediante llama.cpp, util para demos offline de asistentes de operaciones.
- Generacion de datos sinteticos de entrenamiento: el esquema de 1040 filas con perdida solo en la llamada final puede reutilizarse como plantilla para construir datasets de tool calling en otros dominios.
- Benchmarking de cuantizacion: comparar el rendimiento Q8_0 (pass^3 de 1,00) frente a Q4_K_M (0,93) ofrece un caso practico para estudiar la degradacion por cuantizacion en tareas estructuradas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el benchmark sintetico LogiX (60 tareas de desarrollo, k=3):

| Modelo / configuracion | Prompt | pass^3 |
|---|---|---|
| Qwen3-0.6B base (mejor prompt) | few-shot | 0,27 |
| Qwen3-0.6B + adaptador n21 | zero-shot | 0,98 |
| Regresion SQL (no entrenada) | few-shot | 0,12 → 0,27 |

Resultados de las versiones GGUF fusionadas (30 tareas de desarrollo):

| Archivo | Tamano (MB) | pass^3 |
|---|---|---|
| gguf/n21-Q8_0.gguf | 639,4 | 1,00 |
| gguf/n21-Q4_K_M.gguf | 396,7 | 0,93 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bf16 para el modelo base completo; el adaptador anade un overhead minimo (10,1 M de parametros).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el entrenamiento se realizo en una RTX 4050 Laptop de 6 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4050 o superiores; las versiones GGUF Q4_K_M (396,7 MB) pueden ejecutarse incluso en CPU.
- Opciones de despliegue: transformers + PEFT para el adaptador; llama.cpp (llama-server con flag --jinja) para los GGUF fusionados; compatible con endpoints de Hugging Face segun los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| n21-lora-qwen3-0.6b (este) | 596 M + 10,1 M LoRA | No disponible | Tool calling sintetico (LogiX) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596 M | No disponible | Proposito general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genericos para Qwen3-0.6B | ~10 M | Depende del base | Variable | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de laboratorio: el propio autor indica que es un trabajo educativo y que no debe usarse en produccion.
- Evaluacion limitada: solo se ha medido sobre el benchmark sintetico LogiX (60 tareas de desarrollo), sin validacion externa.
- Dominio cerrado: las seis herramientas son de una empresa ficticia (LogiX-VN) y los datos son 100 % sinteticos; no generaliza a otras APIs sin reentrenamiento.
- Riesgo de alucinacion: al ser un modelo de 0,6 B, puede inventar nombres de herramientas o argumentos fuera del esquema entrenado.
- Sesgos: no documentados; el dataset sintetico puede introducir sesgos de distribucion no evaluados.
- Idiomas: no hay informacion verificada sobre capacidades multilingues; el entrenamiento se realizo presumiblemente en vietnamita.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de evaluacion real desaconseja su uso en produccion.
- Contexto: la longitud de contexto efectiva no se especifica y puede verse afectada por la longitud maxima de entrenamiento (1536 tokens).

## Enlaces

- Hugging Face: https://huggingface.co/tuanvtxm6/K5-L3A-Day21-n21-lora-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
