# Sui742950/Aether-638M-Instruct

## Resumen

Aether-638M-Instruct es un modelo de lenguaje conversacional de 634 millones de parametros publicado por Sui742950 (S.P Devs y S.K.S Devs) bajo licencia Apache 2.0. Se trata de un checkpoint hibrido que combina un backbone de instrucciones derivado de Qwen/Qwen3-0.6B (596,05M de parametros en float16, con LoRA fusionada) con un transformer propio de 12 capas entrenado desde cero, denominado AetherLLM (38,03M de parametros en float32), empaquetados ambos en un unico `model.safetensors` de 444 tensores mediante la clase personalizada `AetherHybridForCausalLM`.

El modelo esta orientado a generacion de texto en ingles, conversacion multi-turno, generacion de codigo y razonamiento basico, con un enfoque de despliegue ligero: el autor indica que puede ejecutarse en CPU con 4 GB de RAM o en GPU con 2 GB de VRAM. Su relevancia practica radica en ser un ejemplo de modelo compacto con arquitectura hibrida y soporte opcional de capa de herramientas deterministas (evaluador aritmetico AST y busqueda de entidades) para mitigar errores en tareas de precision.

El contexto maximo no se declara de forma explicita en la informacion disponible; el especialista interno emplea un vocabulario de 8.192 tokens y atencion agrupada (GQA) con 8 cabezas de consulta y 2 de clave/valor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Qwen3 Causal LM (backbone) + transformer Aether GQA de 12 capas (especialista) |
| Parametros totales | 634.075.136 (634,08M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como cuantizaciones publicadas; pesos en float16 y float32 (mezcla) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors`, 444 tensores, ~1,34 GB) |

## Arquitectura y entrenamiento

El modelo se estructura en dos motores dentro de un mismo `PreTrainedModel` que requiere `trust_remote_code=True`. El backbone principal (596,05M de parametros, float16) procede de Qwen/Qwen3-0.6B y se ajusto mediante LoRA (r=8, lora_alpha=16, lora_dropout=0.05, sobre `q_proj` y `v_proj`, 1.146.880 parametros entrenables, un 0,192 % del total), posteriormente fusionada en float16. El especialista AetherLLM (38,03M de parametros, float32) es un transformer de 12 capas con `hidden_size=512`, `intermediate_size=1408`, GQA con 8 cabezas de consulta y 2 de clave/valor, `head_dim=64`, SwiGLU, RoPE, RMSNorm y vocabulario de 8.192 tokens, entrenado desde cero por los autores mediante destilacion de conocimiento y optimizacion de preferencias ORPO. Se activa con `use_specialist=True`.

Los datos de entrenamiento y ajuste incluyen FineWeb-Edu (texto educativo), OpenAssistant oasst1 (dialogos multi-turno), TinyStories (narracion y modelado base del especialista) y Alpaca Cleaned (pares instruccion-respuesta). El curriculum de ajuste cubre trazas de razonamiento (etiquetas think), tareas de codigo Python, preguntas factuales y alineacion de identidad Aether (200 muestras curadas, 2 epocas, lr=2e-4). La perdida de entrenamiento descendio de 4,233 en el paso 5 a 1,726 en la epoca 1,0 y a 0,8014 en la epoca 2,0, con una media final de 1,913. Como innovacion operativa, el modelo contempla una capa determinista opcional en el host que enruta expresiones aritmeticas estrictas a un evaluador Python AST seguro y las consultas de entidades a APIs externas.

## Capacidades

- Generacion de texto en ingles con razonamiento de varios pasos y conversacion multi-turno.
- Generacion de codigo en Python, HTML y SVG, con soporte para tablas Markdown estructuradas.
- Modo de razonamiento con etiquetas think (destilado en el curriculum de ajuste).
- Capa opcional de tool calling determinista: evaluador aritmetico AST y busqueda de entidades mediante APIs externas.
- Soporte de agentes y razonamiento multi-paso limitado por el tamano del modelo.
- Capacidad multilingue limitada al ingles segun los metadatos del Hub.
- No dispone de vision, audio ni navegacion web nativa; estas funciones requieren hooks externos en el runtime del host.
- Incluye una demo web local (`DEMO BUILT IN/`) con streaming, renderizado de tablas Markdown y un lienzo de codigo con vista previa HTML/SVG en vivo.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar dialogos multi-turno en ingles con un consumo de ~1,34 GB de pesos, adecuado para prototipos en portatiles o entornos sin GPU dedicada.
- Generacion de codigo en pipelines de desarrollo: soporta Python, HTML y SVG, por lo que puede integrarse en herramientas de autocompletado o generacion de snippets con validacion posterior en CI/CD.
- Educacion y tutoria basica: el entrenamiento sobre FineWeb-Edu y Alpaca Cleaned lo hace util para explicaciones factuales sencillas y ejercicios guiados en ingles.
- Evaluacion de arquitecturas hibridas: sirve como referencia reproducible para investigadores que quieran estudiar la fusion de un backbone preentrenado con un especialista entrenado desde cero y el efecto de ORPO en modelos sub-1B.
- Razonamiento aritmetico asistido: con la capa determinista AST activada en el host, puede resolver expresiones matematicas estrictas sin depender de la generacion libre, reduciendo alucinaciones numericas.
- Generacion de narrativa corta: el entrenamiento con TinyStories permite producir cuentos y texto narrativo breve coherente para demos o aplicaciones educativas.
- Prototipado de agentes con herramientas: la capa de routing a APIs externas permite construir agentes simples de consulta de entidades en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: cualquier CPU moderna x86_64 o ARM64 con 4 GB o mas de RAM libre; huella del checkpoint ~1,34 GB (1,25 GiB).
- Inferencia en GPU: cualquier GPU CUDA, ROCm o MPS con 2 GB o mas de VRAM.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabe en GTX 1650, RTX 3050, RTX 4060 y superiores, asi como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors con codigo personalizado limita su uso directo en algunos runners.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Aether-638M-Instruct | 634,08M | No disponible | Apache 2.0 | Hibrido Qwen3-0.6B + especialista propio; requiere `trust_remote_code` |
| Qwen/Qwen3-0.6B | ~596M | No disponible en esta ficha | Apache 2.0 | Modelo base del backbone; sin especialista adicional ni capa de herramientas |
| Modelos sub-1B tipo TinyLlama o Qwen2.5-0.5B | 0,5B-1,1B | Variable segun modelo | Apache 2.0 en su mayoria | Alternativas generalistas; no disponibles los datos comparativos en esta informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 634M de parametros: el razonamiento matematico complejo, la trivia especializada y la sintesis de contexto largo pueden contener imprecisiones; se recomienda usar las herramientas deterministas para precision factual estricta.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en preguntas factuales abiertas.
- Soporte exclusivo de ingles; no hay evidencia de capacidades multilingues.
- La navegacion web en tiempo real y el renderizado de imagenes requieren hooks externos en el runtime del host.
- Requiere `trust_remote_code=True` por la clase personalizada `AetherHybridForCausalLM`, lo que implica ejecutar codigo del repositorio y revisar su procedencia antes de desplegar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener la atribucion a S.P Devs, S.K.S Devs y Qwen (Qwen/Qwen3-0.6B).
- El modelo se distribuye "as-is" sin garantias; los autores declinan responsabilidad por danos derivados de su uso.
- Uso responsable obligatorio: no desplegar para actividades ilegales, acoso, malware o contenido enganoso.
- Los metadatos indican 291 descargas y 1 like en el Hub, lo que sugiere una validacion comunitaria muy limitada; conviene evaluar con datos propios antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sui742950/Aether-638M-Instruct
- Carpeta de demo local: https://huggingface.co/Sui742950/Aether-634M-Instruct/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Alpaca Cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
