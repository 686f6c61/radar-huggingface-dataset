# RJTPP/scot0500s-qwen3-4b-long-only-sacot

## Resumen

El repositorio `RJTPP/scot0500s-qwen3-4b-long-only-sacot` contiene un adaptador LoRA (formato PEFT) entrenado sobre el modelo base cuantizado `unsloth/Qwen3-4B-unsloth-bnb-4bit`, de la familia Qwen3 con 4.000 millones de parámetros. El adaptador implementa lo que el autor denomina SA-CoT (*self-declared effort tier*), un esquema en el que el modelo declara primero un nivel de esfuerzo de razonamiento y después desarrolla la cadena de pensamiento ajustada a ese nivel.

Según la model card, el entrenamiento se realizó con QLoRA (rango 16, 1 época) sobre el conjunto `RJTPP/adapt-v2-reclassify`, split `sft`, tarea 016, con 2.415 filas correspondientes únicamente a los casos "Long" de un conjunto de control anterior. Se trata de un experimento de investigación muy reciente (creado el 27 de diciembre de 2026) con cero descargas y cero likes, y sin licencia ni idiomas declarados.

Su relevancia radica en que explora el control explícito del esfuerzo de razonamiento en modelos pequeños, un área activa de investigación para reducir coste de inferencia en modelos de razonamiento. No obstante, al ser un adaptador experimental aislado sin datos de evaluación publicados, su utilidad en producción no está demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B; rango r=16 |
| Parametros totales | No disponible (adaptador; base Qwen3-4B con 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (base entrenada en bnb-4bit; el adaptador se guarda en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | unsloth/Qwen3-4B-unsloth-bnb-4bit |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un modelo de la familia Qwen3 (transformer denso con modo de razonamiento mediante etiquetas think, según la arquitectura conocida de Qwen3). El adaptador LoRA emplea rango 16 y se entrenó con QLoRA durante 1 época, es decir, con cuantización de 4 bits del modelo base mediante bitsandbytes y el formato de Unsloth.

El entrenamiento se realizó sobre el split `sft` del dataset `RJTPP/adapt-v2-reclassify`, tarea 016, con 2.415 filas. Según la model card, esas filas proceden de los casos "Long" de un conjunto de control anterior y contienen trazas de razonamiento R1, una plantilla de etiquetas think inyectada y análisis en FP8. El objetivo es el esquema SA-CoT: el modelo declara un nivel de esfuerzo antes de razonar. No se indica uso de RLHF ni DPO, ni número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento en modo cadena de pensamiento con etiquetas think.
- Declaración explícita de un nivel de esfuerzo de razonamiento (SA-CoT) antes de resolver la tarea.
- Razonamiento de tipo "Long", restringido por el conjunto de entrenamiento a casos de alta longitud de pensamiento.
- No se documentan capacidades de código, matemáticas, visión, audio ni tool calling de forma específica.
- Capacidades multilingües: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Investigación sobre control del esfuerzo de razonamiento: permite estudiar si un modelo pequeño puede autorregular cuánto piensa antes de responder, comparando niveles declarados frente a precisión y coste en tokens.
- Evaluación experimental de LoRA con QLoRA sobre Qwen3-4B: el adaptador sirve como punto de partida reproducible (r16, 1 época, 2.415 filas) para replicar o contrastar el método SA-CoT.
- Analizar el comportamiento de trazas de razonamiento largas en modelos de 4.000 millones de parámetros, útil para estudiar deriva, longitud de cadena y coherencia en tareas de razonamiento extendido.
- Prototipado de pipelines de inferencia con modelos pequeños que deciden dinámicamente el nivel de esfuerzo, potencialmente para ahorrar tokens en producción una vez validado.
- Base para adaptar el esquema SA-CoT a dominios concretos mediante nuevos datasets SFT sobre el mismo modelo base.
- Estudio de seguridad y alineación en trazas de razonamiento: inspección de cómo un modelo declara su esfuerzo y si esa declaración es fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; la huella real depende del modelo base Qwen3-4B.
- Inferencia con el modelo base en 4 bits (bnb-4bit): VRAM estimada en torno a 3-4 GB, más overhead de contexto y activaciones.
- En FP16/BF16: VRAM estimada en torno a 8-10 GB, dependiendo de la longitud de contexto.
- Cabe en GPUs de consumo como RTX 3090/4090 (24 GB) con holgura, y potencialmente en GPUs de 8-12 GB en 4 bits.
- Despliegue posible con vLLM, TGI o llama.cpp (si se exporta a GGUF), así como con la librería PEFT para cargar el adaptador sobre el base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJTPP/scot0500s-qwen3-4b-long-only-sacot | Adaptador LoRA sobre Qwen3-4B | No disponible | No disponible | No disponible | HF (0 descargas) |
| Qwen3-4B (base) | 4.000 millones | No disponible en la informacion proporcionada | No disponible | No disponible | HF (modelo oficial de Qwen) |
| Adaptadores LoRA similares de Qwen3-4B | Variable | No disponible | No disponible | Variable | HF Community |

No se dispone de datos comparativos de rendimiento porque el autor no publicó evaluaciones.

## Limitaciones y advertencias

- Entrenado exclusivamente con filas "Long" de un conjunto de control, por lo que generaliza mal a tareas que requieran respuestas cortas o nivel de esfuerzo bajo.
- Experimento personal con 0 descargas y 0 likes: sin validación externa ni mantenimiento documentado.
- No hay datos sobre sesgos, idiomas ni comportamiento fuera de la distribución de entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial; hay que verificar la licencia del modelo base Qwen3-4B y del adaptador.
- Riesgo de alucinación no evaluado; en modelos de razonamiento largo el riesgo puede aumentar con cadenas extensas.
- El adaptador depende del modelo base cuantizado en 4 bits con formato Unsloth/bnb-4bit; cargarlo sobre otras variantes puede dar resultados distintos.
- No se documenta compatibilidad con tool calling ni agentes; asumir que no funciona fuera de su tarea SFT.

## Enlaces

- Hugging Face: https://huggingface.co/RJTPP/scot0500s-qwen3-4b-long-only-sacot
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/RJTPP/adapt-v2-reclassify
- Paper, blog, repositorio o demo adicionales: no disponible
