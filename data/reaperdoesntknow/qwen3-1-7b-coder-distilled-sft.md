# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT es un modelo de lenguaje causal de 1.700 millones de parametros (2.031.739.904 parametros segun los metadatos del Hub) derivado de Qwen/Qwen3-1.7B y publicado por el usuario reaperdoesntknow, atribuido en la model card a Convergent Intelligence LLC (Research Division). Se trata de un ajuste en dos etapas sobre el modelo base de Qwen: primero una destilacion de conocimiento desde el profesor Qwen3-Coder-30B-A3B-Instruct para construir una base de razonamiento STEM, y despues un fine-tuning supervisado sobre inferencia logica formal.

El objetivo declarado es que un modelo pequeno de 1,7B herede los patrones de descomposicion secuencial del profesor Coder y los aplique a derivaciones matematicas y a logica proposicional. Es relevante para desarrolladores que necesitan un modelo compacto, desplegable en hardware de consumo o en el borde, con capacidad de cadena de pensamiento en matematicas, fisica, ingenieria y logica, bajo licencia Apache 2.0.

La arquitectura es la de Qwen3 (causal LM con RoPE y GQA), con una longitud de contexto de entrenamiento de 1024 tokens, un total de 6.122 muestras STEM en la primera etapa y aproximadamente 54.607 pares instruccion-respuesta en la segunda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM, RoPE, GQA |
| Parametros totales | 2.031.739.904 (1,7B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (no se documentan en la informacion proporcionada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Modelo profesor | Qwen/Qwen3-Coder-30B-A3B-Instruct |
| Tamano del repositorio | 4,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer causal con RoPE y atencion por grupos de consultas (GQA). Sobre esa base se aplica un pipeline de dos etapas. La etapa 1 es una destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct, un MoE de 30B con 3B activos especializado en codigo. Se usan 6.122 muestras de cadena de pensamiento STEM (5.815 en entrenamiento efectivo) repartidas en 12 dominios: fisica (2.254), algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matematicas (576), ingenieria (574), mecanica clasica (343), mecanica teorica (307), calculo avanzado (268), fisica moderna (177), fisiologia (114) y biologia molecular (71). La funcion de perdida combina entropia cruzada ponderada por prueba (55%, con peso 2,5x a 1,5x sobre tokens de derivacion) y divergencia KL de destilacion (45%, temperatura T=2.0 escalada por T^2). Hiperparametros: 1 epoca, batch efectivo de 8, learning rate 1,5e-5 a 1e-6 con decaimiento coseno, precision bf16.

La etapa 2 es un SFT sobre KonstantinDob/logic_inference_dataset, con aproximadamente 54.607 pares instruccion-respuesta derivados de 5.491 problemas unicos de inferencia logica (division IID, formato LOGICINFERENCEe, reproducido del paper LogicInference de Santiago Ontanon, Google Research). Cubre logica proposicional, implicacion logica e inferencia formal. Hiperparametros: 1 epoca, batch efectivo de 8, learning rate 5e-6 (inferior a la etapa 1 para preservar el backbone), gradient checkpointing activado y bf16.

## Capacidades

- Generacion de texto y razonamiento en cadena de pensamiento (etiquetas think) en dominios STEM: matematicas, fisica, ingenieria, biologia y mecanica.
- Derivacion matematica rigida con formato de problema, prueba y respuesta final.
- Inferencia logica formal: logica proposicional, implicacion logica y reglas de inferencia con premisas explicitas.
- Razonamiento de multiples pasos y seguimiento de estado (state tracking) heredado del profesor Coder.
- Generacion de codigo: el modelo base Qwen3 y el profesor Coder aportan capacidad de codigo, aunque la model card no documenta benchmarks especificos de codigo.
- Capacidad conversacional en ingles (tag "conversational").
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria de matematicas y fisica: el modelo puede resolver problemas de calculo, algebra lineal o mecanica mostrando la derivacion paso a paso gracias al entrenamiento con cadenas de pensamiento ponderadas por prueba.
- Verificacion de inferencias logicas en documentacion tecnica: puede comprobar si una conclusion se sigue de un conjunto de premisas en logica proposicional, util en sistemas de validacion de reglas de negocio.
- Asistente de resolucion de problemas STEM en el borde: con 1,7B de parametros y licencia Apache 2.0, puede desplegarse en portatiles o dispositivos con GPU de consumo para generar explicaciones de problemas de ingenieria sin conexion.
- Generacion de explicaciones didacticas: dado un enunciado de fisica moderna o ecuaciones diferenciales, produce una derivacion estructurada en formato problema-prueba-respuesta.
- Prototipado de pipelines de razonamiento en investigacion: sirve como modelo de referencia para estudiar como la destilacion desde un profesor Coder transfiere estructura de descomposicion a tareas de logica.
- Clasificacion y resolucion de problemas de logica en conjuntos de datos: puede evaluarse sobre el split IID del dataset LogicInference para comparar con modelos de mayor tamano.
- Generacion de codigo asistida en entornos con recursos limitados: aunque no es su foco principal, hereda del base Qwen3 y del profesor Coder capacidad para tareas de programacion sencillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB para los pesos (2.031.739.904 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB.
- En cuantizacion de 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1 GB de pesos, aunque no se documentan cuantizaciones oficiales en la informacion proporcionada.
- GPU recomendadas: cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas de VRAM; para mayor throughput, A100 o H100.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag "text-generation-inference" y "endpoints_compatible"); llama.cpp, Ollama o vLLM no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT | 2,03B | 1024 (entrenamiento) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B nominales | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (profesor) | 30B (3B activos, MoE) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

El modelo se posiciona como una alternativa compacta a los modelos de razonamiento de mayor tamano, con la ventaja de caber en GPU de consumo y licencia Apache 2.0. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al estar entrenado solo en ingles y con datasets STEM, el sesgo de dominio es relevante.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; las derivaciones pueden contener errores plausibles, especialmente fuera de los dominios de entrenamiento.
- Limitaciones de contexto: la longitud de contexto de entrenamiento es de 1024 tokens, lo que restringe conversaciones largas y documentos extensos; el contexto nativo del base Qwen3-1.7B no se documenta en esta ficha.
- Limitaciones de idioma: solo ingles ("en"); el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B y de los datasets empleados.
- Caveats para produccion: el modelo es un ajuste experimental de un autor individual con 1 like y 2.841 descargas; no hay benchmarks publicados que validen su calidad; la model card esta truncada en la seccion de uso; no se documentan cuantizaciones oficiales ni soporte de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Perfil del autor de datasets STEM: https://huggingface.co/0xZee
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- Convergent Intelligence LLC: https://convergentintel.com
