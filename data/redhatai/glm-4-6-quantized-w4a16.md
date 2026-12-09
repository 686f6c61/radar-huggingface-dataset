# RedHatAI/GLM-4.6-quantized.w4a16

## Resumen

GLM-4.6-quantized.w4a16 es una version cuantizada del modelo GLM-4.6 desarrollado originalmente por Zhipu AI (zai-org). La cuantizacion ha sido realizada por RedHatAI utilizando LLM Compressor, una herramienta del ecosistema vLLM, y reduce los pesos de los operadores lineales de los bloques transformer a INT4 mientras mantiene las activaciones en 16 bits (esquema W4A16). El modelo base GLM-4.6 es un transformer de tipo MoE (Mixture of Experts) con 52.255 millones de parametros totales, orientado a generacion de texto, razonamiento y conversacion.

El objetivo de esta version es facilitar el despliegue del modelo en infraestructura con recursos limitados, manteniendo una recuperacion de precision muy alta respecto al modelo original en FP8. Segun la evaluacion publicada por RedHatAI, la recuperacion media supera el 98% en la mayoria de tareas de razonamiento y llega al 105% en MMLU Pro, lo que indica que la cuantizacion no degrada significativamente el rendimiento e incluso puede mejorar ligeramente en algunas metricas por efectos de regularizacion.

La relevancia actual de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano con requisitos de VRAM reducidos, usando vLLM como backend de inferencia. Esta pensada para desarrolladores que necesitan desplegar un modelo conversacional y de razonamiento en produccion con hardware asequible, manteniendo un equilibrio entre calidad y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Glm4MoeDecoderLayer) |
| Parametros totales | 52.255.109.224 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones 16 bits) |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base GLM-4.6 emplea una arquitectura transformer con capas de tipo Mixture of Experts (MoE), identificadas en el codigo de cuantizacion como `Glm4MoeDecoderLayer`. La cuantizacion se aplica exclusivamente a los operadores lineales dentro de los bloques transformer, dejando sin cuantizar la capa `lm_head` y las compuertas del MoE (`mlp.gate`), lo que preserva la precision en la seleccion de expertos y en la proyeccion final de vocabulario. El esquema W4A16 combina pesos en INT4 con activaciones en 16 bits, lo que reduce el tamano del modelo aproximadamente a la mitad respecto a FP16 sin requerir kernels de activacion de baja precision.

El proceso de cuantizacion utiliza GPTQModifier de LLM Compressor con 512 muestras de calibracion del dataset UltraChat 200k (split train_sft), longitud maxima de secuencia de 2048 tokens y pipeline secuencial sobre las capas `Glm4MoeDecoderLayer`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico y resolucion de problemas (evaluado en AIME25, Math-500 y GPQA).
- Razonamiento cientifico y de conocimiento general (MMLU Pro, GPQA Diamond).
- Seguimiento de instrucciones complejas (IFEVAL con 92.21% de recuperacion).
- Generacion de codigo: no se ha publicado evaluacion especifica en la informacion disponible, aunque el modelo base GLM-4.6 esta orientado a tareas de programacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues limitadas a ingles y chino segun la model card; el autor indica explicitamente que el uso en otros idiomas queda fuera del alcance.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en produccion: el modelo puede gestionar dialogos multi-turno en ingles y chino con un backend vLLM y servir peticiones mediante API compatible con OpenAI, lo que facilita su integracion en aplicaciones web y moviles.
- Razonamiento matematico asistido: con resultados del 90% en AIME25 y 88% en Math-500, es adecuado para herramientas de resolucion de problemas matematicos paso a paso, tutoria educativa o verificacion de calculos.
- Analisis cientifico y tecnico: su rendimiento del 80.3% en GPQA Diamond lo hace util para responder preguntas de nivel experto en dominios como fisica, quimica o biologia, por ejemplo en asistentes de investigacion.
- Evaluacion de instrucciones y generacion controlada: el 92.21% en IFEVAL indica que puede usarse en pipelines que requieren seguir instrucciones complejas con formato estricto, como generacion de informes o extraccion de datos estructurados.
- Despliegue en infraestructura con VRAM limitada: al ser una version W4A16, permite ejecutar un modelo de 52.000 millones de parametros en configuraciones multi-GPU mas asequibles que la version FP16, por ejemplo en servidores con 4 GPU de 24 GB o 2 GPU de 48 GB.
- Servicio de inferencia compatible con OpenAI: mediante vLLM se puede exponer un endpoint `/v1/chat/completions` para integrarlo en aplicaciones existentes sin cambios en el codigo cliente.
- Prototipado rapido de aplicaciones de razonamiento: la alta recuperacion en benchmarks de razonamiento permite usar esta version cuantizada como sustituto del modelo completo en entornos de desarrollo y pruebas sin sacrificar calidad de forma significativa.

## Benchmarks y rendimiento

Resultados publicados por RedHatAI comparando la version cuantizada W4A16 con el modelo base en FP8:

| Categoria | Metrica | GLM-4.6-FP8 | GLM-4.6-quantized.w4a16 | Recuperacion |
|---|---|---|---|---|
| Leaderboard | MMLU Pro | 50.65% | 53.22% | 105.07% |
| Leaderboard | IFEVAL | 91.97% | 92.21% | 100.26% |
| Razonamiento | AIME25 | 96.67% | 90.00% | 93.10% |
| Razonamiento | Math-500 (0-shot) | 88.80% | 88.00% | 99.10% |
| Razonamiento | GPQA (Diamond, 0-shot) | 81.82% | 80.30% | 98.14% |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 52.255 millones de parametros en INT4, lo que supone aproximadamente 26 GB solo para pesos, mas overhead de activaciones, cache KV y buffers de vLLM. En la practica, se recomienda un minimo de 32-40 GB de VRAM total para contexto corto, y 64 GB o mas para contextos largos.
- GPU recomendadas: el ejemplo oficial de la model card usa `tensor_parallel_size=4`, lo que sugiere 4 GPU. Opciones habituales: 4x A100 40 GB, 4x H100 80 GB, 4x L40S 48 GB, o 2x A100 80 GB / 2x H100 80 GB con tensor parallelism 2.
- Cabe en consumer GPU: no en una sola GPU de consumo. Una RTX 4090 con 24 GB no puede alojar el modelo completo en INT4. Seria necesario repartir entre varias GPU consumer (por ejemplo, 2x RTX 4090 con tensor parallelism 2, aunque el soporte y la estabilidad no estan garantizados).
- Opciones de despliegue: vLLM >= 0.11.0 es el backend recomendado y el unico documentado oficialmente. No se menciona soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-4.6-quantized.w4a16 | 52.255 M | no disponible | W4A16 (INT4/16) | no disponible | Hugging Face |
| zai-org/GLM-4.6 (FP8) | 52.255 M | no disponible | FP8 | no disponible | Hugging Face |
| zai-org/GLM-4.6 (original) | 52.255 M | no disponible | BF16/FP16 | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada. No se han podido comparar parametros, contexto ni rendimiento con otros modelos MoE de tamano similar (por ejemplo, DeepSeek, Qwen MoE o Mixtral) porque no se aportan datos en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: la model card restringe el alcance a ingles y chino. El uso en otros idiomas, incluido el castellano, queda explicitamente fuera del alcance del modelo.
- Licencia: no disponible. Antes de usar en produccion o con fines comerciales, es imprescindible verificar la licencia del modelo base zai-org/GLM-4.6 en su repositorio de Hugging Face.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente en tareas de conocimiento abierto. No se han publicado tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card. Al estar entrenado principalmente con datos en ingles y chino, puede presentar sesgos culturales y linguisticos propios de esos corpus.
- Perdida de precision por cuantizacion: aunque la recuperacion es alta en la mayoria de tareas, AIME25 cae al 93.10% respecto a FP8, lo que indica una degradacion notable en razonamiento matematico complejo. En produccion conviene validar el rendimiento en el dominio especifico antes de desplegar.
- Dependencia de vLLM: el modelo esta empaquetado con compressed-tensors y solo se documenta su uso con vLLM >= 0.11.0. Otros backends pueden no soportar el formato o requerir conversion adicional.
- Contexto: no se especifica la longitud maxima de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- Requisitos de hardware: a pesar de la cuantizacion, sigue requiriendo multiples GPU para un despliegue estable, lo que limita su uso en entornos con un solo acelerador.
- Restricciones legales: la model card indica que queda fuera del alcance cualquier uso que viole leyes o regulaciones aplicables, incluidas las leyes de cumplimiento comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/GLM-4.6-quantized.w4a16
- Modelo base: https://huggingface.co/zai-org/GLM-4.6
- LLM Compressor (repositorio): https://github.com/vllm-project/llm-compressor
- Ejemplo de cuantizacion MoE GLM-4: https://github.com/vllm-project/llm-compressor/blob/main/examples/quantizing_moe/glm4_7_example.py
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- lm-evaluation-harness (fork Neural Magic): https://github.com/neuralmagic/lm-evaluation-harness
- lighteval (fork Neural Magic): https://github.com/neuralmagic/lighteval
