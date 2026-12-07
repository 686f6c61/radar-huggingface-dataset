# Xylolabs/Qwen2.5-14B-MLX-4bit

## Resumen

Qwen2.5-14B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen2.5-14B de Alibaba, publicada por Xylolabs y optimizada especificamente para el framework MLX de Apple. El modelo base Qwen2.5-14B es un transformer denso de 14.770 millones de parametros, entrenado por el equipo Qwen de Alibaba, con capacidades destacadas en generacion de texto, razonamiento, codigo y matematicas, y un contexto nativo de hasta 32.768 tokens (ampliable a 131.072 en la version base). Esta version cuantizada reduce el peso del modelo de aproximadamente 29 GB en BF16 a 8,54 GB, lo que lo hace viable en equipos Apple Silicon con 16 GB de memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 14B parametros en hardware de consumo de Apple (MacBook Air, Mac mini, MacBook Pro) sin GPU dedicada, manteniendo una calidad de generacion razonable. La cuantizacion emplea una calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta 4/6/8 bits y grupos afines de tamano 64, con normas, escalas y sesgos en BF16. Segun la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,0688 con un 90,77% de acuerdo top-1, y en texto held-out de 0,0152 con un 94,10% de acuerdo top-1.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y esta pensado para despliegue local en macOS mediante la libreria `mlx_lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), cuantizacion MLX de 4 bits con calibracion Hessian OBS |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun tabla de hardware de la model card); contexto nativo del modelo base ampliable hasta 131.072 tokens |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits (afin g=64), normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-14B original, que emplea una arquitectura transformer densa con atencion por ventanas deslizantes (sliding window attention) y mecanismos de RoPE (Rotary Position Embeddings) para el manejo de contexto largo. Qwen2.5-14B fue entrenado por Alibaba con un corpus de hasta 18 billones de tokens segun la documentacion publica del modelo base, con fases de preentrenamiento, ajuste supervisado (SFT) y optimizacion por preferencias humanas (RLHF/DPO). Sin embargo, la model card de esta version cuantizada no detalla la composicion del dataset ni el proceso de entrenamiento del modelo base, por lo que esos datos deben consultarse en la ficha oficial de Qwen/Qwen2.5-14B.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion: Xylolabs aplica una calibracion Hessian OBS (Optimal Brain Surgeon) que asigna precision mixta de 4, 6 y 8 bits por capa o grupo, manteniendo normas, escalas y sesgos en BF16. Esta estrategia busca minimizar la perdida de calidad frente a la cuantizacion uniforme de 4 bits. La evaluacion se realiza contra la referencia BF16 midiendo divergencia KL y acuerdo top-1 en WikiText-2 y en texto held-out, con resultados documentados en la tabla de precision de la model card. El modelo se ejecuta mediante la libreria `mlx_lm` de Apple, que aprovecha la memoria unificada de los chips Apple Silicon.

## Capacidades

- Generacion de texto conversacional y de formato largo, heredada del modelo base Qwen2.5-14B.
- Razonamiento y resolucion de problemas de matematicas (el modelo base Qwen2.5 tiene buen rendimiento en GSM8K y tareas similares, aunque esta version cuantizada no publica benchmarks propios).
- Generacion de codigo y asistencia en programacion (el modelo base esta entrenado con datos de codigo).
- Soporte de tool calling / function calling (capacidad del modelo base Qwen2.5, no verificada explicitamente en esta cuantizacion).
- Capacidades multilingues heredadas del modelo base (Qwen2.5 soporta decenas de idiomas, aunque la model card no detalla la lista).
- No se menciona soporte de vision, audio ni modo thinking en la informacion disponible.
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.

## Casos de uso

- Asistente de desarrollo local en Mac: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` o integrarlo en editores como VS Code mediante extensiones compatibles con MLX, aprovechando los 32K tokens de contexto para analizar archivos y generar codigo sin enviar datos a la nube.
- Procesamiento de documentos largos en local: con 32K tokens de contexto, el modelo puede resumir contratos, articulos o informes extensos en un MacBook Pro de 24 GB o superior, manteniendo la confidencialidad del contenido.
- Atencion al cliente automatizada en prototipos: permite construir chatbots multi-turno que se ejecutan en hardware de consumo, utiles para demos y pruebas de concepto sin coste de API.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en tareas de autocompletado, generacion de tests o refactorizacion dentro de entornos macOS, aunque su rendimiento en produccion debe validarse frente a la version BF16.
- Analisis y extraccion de informacion de textos: clasificacion, extraccion de entidades y respuesta a preguntas sobre corpus locales, aprovechando la ventana de contexto y la licencia Apache 2.0 para uso comercial.
- Educacion y experimentacion: investigadores y estudiantes pueden estudiar el comportamiento de un modelo de 14B cuantizado en hardware asequible, comparando la calidad frente a la referencia BF16 con las metricas KL publicadas.
- Prototipado de agentes locales: aunque no se verifica tool calling en esta cuantizacion, el modelo base lo soporta, por lo que puede usarse en flujos de agente de un solo paso en entornos macOS.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuacion:

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 8,54 GB | 15,69 GB |
| WikiText-2 KL | 0,068835 | 0,001686 |
| WikiText-2 top-1 | 90,77% | 97,65% |
| Held-out KL | 0,015175 | 0,000745 |
| Held-out top-1 | 94,10% | 98,23% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,54 GB de pesos, mas overhead de contexto y runtime; la model card indica que cabe en 16 GB de memoria unificada con contexto de 8K.
- Equipos recomendados segun la model card:
  - MacBook Air / Mac mini con 16 GB: contexto de 8K.
  - MacBook Pro / Mac mini con 24 GB: contexto de 32K.
  - MacBook Pro con 36 GB, 48 GB o 64 GB: contexto de 32K.
  - Mac Studio con 128 GB o 256 GB: contexto de 32K.
- No cabe en GPUs consumer NVIDIA de 8 GB; para 16 GB de VRAM seria ajustado y requeriria conversion a otro formato (GGUF), no incluido en este repo.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX de Apple), integracion en `mlx-lm` para Python, y potencialmente `mlx_lm.server` para servir como API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen2.5-14B-MLX-4bit | 14,77B | 32K (segun hardware) | 8,54 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14,77B | 32K (segun hardware) | 15,69 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen2.5-14B (BF16) | 14,77B | 131K (nativo ampliable) | ~29 GB | Apache 2.0 | Hugging Face, transformers |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a otras cuantizaciones (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de calidad: la divergencia KL en WikiText-2 es de 0,0688 y el acuerdo top-1 del 90,77%, lo que implica un 9,23% de discrepancias frente a la referencia BF16 en la prediccion del siguiente token.
- El contexto practico se limita a 32K tokens segun la tabla de hardware de la model card, inferior al contexto nativo de 131K del modelo base.
- No se detallan los idiomas soportados en la model card; debe consultarse la ficha de Qwen2.5-14B para conocer la cobertura linguistica real.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base Qwen2.5-14B (no documentados en esta model card).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el rendimiento en la tarea concreta antes de desplegar en produccion, dado el impacto de la cuantizacion.
- El modelo esta optimizado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin conversion de formato.
- No se verifican en esta cuantizacion capacidades de tool calling, agentes o modo thinking; deben validarse empiricamente.
- El numero de descargas (75) y likes (0) es bajo, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Modelo base Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Version 8-bit de Xylolabs: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
