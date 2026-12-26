# ZEN-PRODUCT/ZenMini-0.1

## Resumen

ZenMini-0.1 es un modelo de lenguaje causal de la familia Llama con 99.114.048 parámetros (clase 100M) desarrollado por ZEN-PRODUCT y publicado bajo licencia Apache 2.0. No se ha entrenado desde cero: parte de HuggingFaceTB/SmolLM2-135M-Instruct, se le aplica una poda por profundidad (se conservan 20 de las 30 capas del modelo padre) y se afina con predicción supervisada del siguiente token más destilación de conocimiento desde HuggingFaceTB/SmolLM2-360M-Instruct. El autor lo etiqueta explícitamente como modelo de prueba.

Su interés radica en que documenta un protocolo completo de destilación y poda reproducible, con métricas de validación detalladas (NLL balanceada de 1,9262, perplejidad geométrica de 6,86) y evaluación con lm-evaluation-harness frente a referencias comparables como GPT-2, OPT-125M, Pythia-70M/160M y la propia familia SmolLM. Está orientado a uso conversacional en inglés, con longitud de entrenamiento de 512 tokens, lo que lo sitúa en el segmento de modelos ultraligeros para entornos con recursos muy limitados o para investigación sobre destilación y poda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (20 capas, hidden size 576) |
| Parámetros totales | 99.114.048 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento; no se documenta extensión adicional) |
| Tipos de cuantización | No disponible (el modelo card solo muestra uso en BF16) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Llama con 20 capas y dimensión oculta de 576. Se inicializa mediante poda por profundidad de SmolLM2-135M-Instruct, conservando las capas [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 18, 20, 21, 23, 24, 26, 27, 29] del padre. El entrenamiento se organiza en 6.000 pasos de optimizador (10,30 horas de cómputo): el primer 20 % de los pasos se dedica a recuperar las representaciones del padre con una combinación de pérdida de entropía cruzada (0,45), divergencia KL (0,45) y pérdida de coseno sobre estados ocultos emparejados (0,10); el resto de pasos refuerza la destilación desde el profesor más grande SmolLM2-360M-Instruct con 0,55 de CE y 0,45 de KL. Los ejemplos generados con respuesta exacta usan solo CE. El checkpoint exportado corresponde al paso 6.000, seleccionado por NLL balanceada en held-out.

Los datos provienen de HuggingFaceTB/smol-smoltalk (Apache 2.0, instrucciones en inglés con pérdida solo en el turno final del asistente) y HuggingFaceFW/fineweb-edu (ODC-By, texto educativo en inglés). El conjunto de entrenamiento son 32.000 ejemplos con 768 ejemplos reservados, con 4.581.201 tokens objetivo supervisados únicos antes de muestreo repetido y agrupación exacta normalizada de prompt/documento con holdout determinista (no deduplicación semántica). Además, se añadieron 8.000 ejemplos procedimentales originales en inglés (aritmética, ordenación, lógica y formato de salida; 256 de validación), sin copiar preguntas de benchmarks.

## Capacidades

- Generación de texto en inglés con formato conversacional (chat template estándar de transformers).
- Razonamiento básico acotado por su tamaño: aritmética, ordenación y lógica procedimental vistos en los datos de entrenamiento.
- Seguimiento de instrucciones simple, medido con IFEval (9,00 de precisión estricta en prompt y 18,40 en instrucción).
- Capacidad de respuesta a preguntas de conocimiento elemental (CommonsenseQA, OpenBookQA, MMLU en formato continuación).
- Formato de pesos nativo en safetensors y compatibilidad con transformers y text-generation-inference.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre poda por profundidad y destilación: el modelo sirve como caso reproducible para estudiar cuánto rendimiento se pierde al recortar capas de un modelo de 135M y cuánto se recupera mediante destilación desde un profesor de 360M.
- Experimentación sobre entrenamiento en hardware modesto: con 99M de parámetros y bajo coste de entrenamiento declarado (10,30 horas), es adecuado para validar pipelines de SFT y KD en entornos académicos.
- Generación de texto corto en inglés en dispositivos con recursos muy limitados: su huella en BF16 y el tamaño del repo (0,2 GB) permiten ejecutarlo en GPU de gama baja o incluso CPU.
- Prototipado de asistentes conversacionales de un solo turno en inglés: el modelo está afinado con smol-smoltalk y aplica chat template, por lo que se puede usar como base mínima para pruebas de interfaz.
- Evaluación comparativa de modelos ultraligeros: disponible en lm-evaluation-harness con configuración replicable y resultados publicados, sirve como línea base en estudios comparativos de la clase 100M.
- Benchmarking de infraestructura de inferencia: su tamaño reducido lo hace adecuado para medir latencias y validar integraciones con text-generation-inference o servidores compatibles con endpoints de Hugging Face.

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness 0.4.13, BF16, prompts crudos, hasta 500 ejemplos por tarea (subconjunto, no puntuación completa de leaderboard). Porcentajes; ARC, HellaSwag y PIQA con precisión normalizada por longitud; Winogrande con precisión. Media no ponderada de las cinco tareas core.

| Modelo | Parámetros | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | Winogrande | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| ZenMini-0.1 | 99.114.048 | 41,80 | 21,40 | 37,40 | 59,00 | 52,20 | 42,36 |
| Pythia-70M | ~70M | 31,00 | 21,80 | 32,40 | 56,60 | 52,20 | 38,80 |
| GPT-2 | ~124M | 41,20 | 21,60 | 39,40 | 62,20 | 51,80 | 43,24 |
| OPT-125M | ~125M | 41,60 | 21,00 | 40,80 | 62,20 | 53,80 | 43,88 |
| SmolLM2-135M-Instruct | ~135M | 46,00 | 26,40 | 44,40 | 69,80 | 52,20 | 47,76 |
| SmolLM2-135M | ~135M | 57,40 | 27,00 | 44,20 | 70,40 | 52,80 | 50,36 |
| SmolLM-135M | ~135M | 56,20 | 27,00 | 46,80 | 69,40 | 51,80 | 50,24 |
| SmolLM-135M-Instruct | ~135M | 46,60 | 27,20 | 44,60 | 70,20 | 52,00 | 48,12 |
| Pythia-160M | ~160M | 41,00 | 23,00 | 37,20 | 56,20 | 50,00 | 41,48 |

Evaluaciones adicionales (conocimiento en continuación zero-shot; generación limitada a 100 ejemplos; IFEval con precisión estricta y límite de 512 tokens de generación; GSM8K con extracción estricta y 5 shots; resultados no necesariamente comparables con LightEval publicado):

| Modelo | CommonsenseQA | OpenBookQA | MMLU continuación | TriviaQA | GSM8K 5-shot | IFEval prompt | IFEval instrucción |
|---|---:|---:|---:|---:|---:|---:|---:|
| ZenMini-0.1 | 19,00 | 28,60 | 24,82 | 0,00 | 3,00 | 9,00 | 18,40 |
| Pythia-70M | 18,80 | 23,80 | 23,42 | 0,00 | 0,00 | 11,00 | 22,70 |
| GPT-2 | 18,80 | 26,40 | 25,35 | 0,00 | 0,00 | 11,00 | 25,77 |
| OPT-125M | 19,20 | 28,80 | 25,08 | 1,00 | 0,00 | 10,00 | 27,61 |
| SmolLM2-135M-Instruct | 18,80 | 33,00 | 28,11 | 0,00 | 2,00 | 5,00 | 7,98 |
| SmolLM2-135M | 19,60 | 32,60 | 30,26 | 3,00 | 2,00 | 9,00 | 23,93 |
| SmolLM-135M | 19,80 | 34,20 | 29,34 | 3,00 | 1,00 | 9,00 | 26,38 |
| SmolLM-135M-Instruct | 20,80 | 34,00 | 28,17 | 0,00 | 1,00 | 6,00 | 18,40 |
| Pythia-160M | 18,60 | 28,00 | 24,80 | 0,00 | 1,00 | 8,00 | 23,31 |

El propio autor advierte de que una media superior a Pythia-70M y Pythia-160M en este protocolo no establece superioridad general, y que no se puede descartar contaminación de benchmarks procedente del preentrenamiento original o de datos sintéticos de instrucción.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 0,2 GB de pesos más overhead de activaciones y KV cache; con 512 tokens de contexto el consumo total es del orden de 1 GB o inferior.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere modelos de datacenter como A100 o H100, aunque también se ejecuta en ellos.
- Cabe holgadamente en GPU consumer de gama baja (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (código de ejemplo en la model card con `torch.bfloat16`), text-generation-inference (etiqueta `text-generation-inference`) y endpoints compatibles de Hugging Face. No se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media core (5 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ZenMini-0.1 | 99,1M | 512 tokens (entrenamiento) | 42,36 | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | ~135M | Supera 512 (modelo padre, no documentado aquí en detalle) | 47,76 | Apache 2.0 (según base model) | Hugging Face |
| GPT-2 | ~124M | 1024 tokens (estándar GPT-2, no en la info proporcionada) | 43,24 | MIT (según modelo original, no en la info proporcionada) | Hugging Face |
| OPT-125M | ~125M | No disponible en la información proporcionada | 43,88 | No disponible en la información proporcionada | Hugging Face |
| Pythia-70M | ~70M | No disponible en la información proporcionada | 38,80 | Apache 2.0 (no en la info proporcionada) | Hugging Face |

## Limitaciones y advertencias

- El autor lo etiqueta explícitamente como modelo de prueba (TEST MODEL); no debe asumirse su idoneidad para uso en producción.
- Fenómeno de alucinación probable en un modelo de 99M de parámetros; los resultados de TriviaQA (0,00) y GSM8K (3,00) son bajos.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto muy corto (512 tokens de entrenamiento); las tareas que requieren prompts largos pueden truncarse, como advierte el propio autor sobre el protocolo de evaluación.
- No se documenta soporte de tool calling, function calling ni capacidades multimodales, por lo que no es adecuado para agentes.
- Contaminación de benchmarks: no se puede descartar que datos de preentrenamiento o datos sintéticos de instrucción incluyan ejemplos de evaluación; el autor lo admite explícitamente.
- La deduplicación fue exacta normalizada y no semántica, lo que puede dejar variantes cercanas entre entrenamiento y validación.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial dentro de los términos de dicha licencia.
- No hay evidencia de cuantizaciones (GGUF, GPTQ, AWQ) publicadas ni uso en runtimes como llama.cpp u Ollama.

## Enlaces

- [Hugging Face: ZEN-PRODUCT/ZenMini-0.1](https://huggingface.co/ZEN-PRODUCT/ZenMini-0.1)
- [Dataset HuggingFaceTB/smol-smoltalk](https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk)
- [Dataset HuggingFaceFW/fineweb-edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)
- [Modelo base HuggingFaceTB/SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct)
- [Profesor de destilación HuggingFaceTB/SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
