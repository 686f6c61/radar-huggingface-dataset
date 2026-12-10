# rajaraodv100/nemotron-3.5-lightning-autoontology-sft

## Resumen

Nemotron 3.5 Lightning Auto Ontology SFT es un ajuste fino mediante LoRA del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, un transformer híbrido de tipo MoE con 31.577.940.288 parámetros totales y 3B activos, orientado a funcionar como agente de text-to-SQL dentro del framework Auto Ontology de NVIDIA. El autor, rajaraodv100, lo entrenó para la competición White Circle Halo (NVIDIA post-training track) y publica los adaptadores ya fusionados, de modo que el modelo se sirve igual que el modelo base.

El problema que resuelve es concreto: responder preguntas en lenguaje natural sobre una base de datos SQL mediante un bucle ReAct con tres herramientas (`retrieve`, `run_sql` y `submit`). En la evaluación BIRD Mini-Dev (500 preguntas) pasa del 45,9% de precisión de ejecución del modelo base al 52,7%, con menos llamadas a herramientas (5,8 frente a 6,7) y menos tokens de prompt (29,3k frente a 44,1k), manteniendo el rendimiento en tareas generales como IFEval, MMLU-Pro, GSM8K y BFCL v3.

Su relevancia ahora es doble: demuestra que un ajuste fino pequeño y dirigido (444 episodios, 13 minutos en un nodo de 8x H200) puede cerrar el 62% de la brecha frente al modelo profesor Nemotron 3.5 Super (120B, 12B activos) y, además, sirve como receta reproducible con el stack Halo y vLLM para quien quiera replicar el pipeline en su propio dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Mamba y atención, MoE (familia nemotron_h) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3B (según el nombre del modelo base, 30B-A3B) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de servicio con `--max-model-len 131072`) |
| Tipos de cuantizacion | no disponible (el repo publica pesos BF16; el modelo base admite cuantizaciones habituales, pero no se documentan en esta ficha) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Lightning 30B-A3B-BF16, un transformer híbrido de la familia `nemotron_h` que combina capas Mamba (SSM) con atención y un diseño MoE de 30B parámetros totales y 3B activos. El ajuste se aplica con LoRA sobre atención, Mamba y los expertos enrutados (rank 32, alpha 64), con 3 épocas, learning rate 1e-4 con schedule coseno, secuencias empaquetadas de 16k y semilla 42. Los adaptadores se fusionan en los pesos finales, por lo que el modelo se sirve como el base.

Los datos de entrenamiento se generaron ejecutando Nemotron 3.5 Super (120B, 12B activos) autoalojado en vLLM a través del mismo agente Auto Ontology sobre 18 bases de datos de entrenamiento de BIRD (ninguna de test). Solo se conservaron los episodios cuyo SQL final devolvía el resultado gold: 444 episodios en total, publicados como dataset `rajaraodv100/auto-ontology-bird-react-sft`. El entrenamiento completo se ejecutó en un nodo de 8x H200 durante 13 minutos.

## Capacidades

- Generación de texto y razonamiento general, con resultados cercanos al base en MMLU-Pro (71,7 frente a 73,0) y GSM8K (97,3 frente a 97,0).
- Text-to-SQL como agente: ejecuta un bucle ReAct con las herramientas `retrieve`, `run_sql` y `submit` sobre SQLite.
- Tool calling y function calling: soporta el parser `qwen3_coder` en vLLM y mantiene un 89,5 en BFCL v3 simple + multiple (frente a 91,3 del base).
- Razonamiento multi-paso y uso de agentes: el formato de entrenamiento son episodios ReAct completos con llamadas encadenadas a herramientas.
- Seguimiento de instrucciones: 90,0 en IFEval prompt-level strict (frente a 90,6 del base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento: el comando de servicio usa `--reasoning-parser nemotron_v3`, lo que indica soporte de etiquetas think en el modelo base.
- Eficiencia de salida: usa entre un 13% y un 35% menos tokens de completion en las tareas generales evaluadas.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite: el modelo recibe una pregunta en lenguaje natural y ejecuta el bucle ReAct de Auto Ontology para recuperar esquema, lanzar SQL y validar el resultado. Es su caso de uso principal y el único validado en la model card.
- Analítica self-service para equipos de datos: desplegado con vLLM y el parser de tool calling, permite a usuarios no técnicos obtener respuestas sobre un almacén SQLite sin escribir SQL, con un coste de 29,3k tokens de prompt por pregunta.
- Automatización de informes periódicos: al reducir llamadas a herramientas (5,8 por pregunta) y tokens de prompt, encaja en pipelines programados donde el coste por consulta importa.
- Evaluación y benchmarking de agentes text-to-SQL: sirve como referencia reproducible para comparar modelos en BIRD Mini-Dev con el repositorio de la competición (`bash competition/ft-nemotron/eval.sh <model-id>`).
- Base para ajustes finos en dominios verticales: la receta Halo LoRA (rank 32, 3 épocas, 16k empaquetados) es replicable en un nodo de 8x H200 en minutos, lo que permite adaptar el agente a otros esquemas o motores.
- Prototipado de agentes con tool calling en producción: con 89,5 en BFCL v3 y soporte de `--enable-auto-tool-choice` en vLLM, es adecuado para orquestar herramientas externas en flujos conversacionales.
- Generación de código y matemáticas en asistentes técnicos: GSM8K 97,3 e IFEval 90,0 lo hacen válido para tareas de razonamiento estructurado fuera del dominio SQL, aunque con la cautela de la caída en BFCL.

## Benchmarks y rendimiento

BIRD Mini-Dev, 500 preguntas, precisión de ejecución con el modelo como agente de Auto Ontology, tres semillas de evaluación:

| Métrica | Base Lightning | Este modelo |
|---|---|---|
| Precisión | 45,9% (44,0 / 47,0 / 46,8) | 52,7% (52,8 / 53,0 / 52,2) |
| Llamadas a herramientas por pregunta | 6,7 | 5,8 |
| Tokens de prompt por pregunta | 44,1k | 29,3k |

La ganancia pareada es de +6,8 puntos (IC 95%: 4,0 a 9,6). El modelo resuelve 56 preguntas que el base no resuelve y pierde 25 en sentido contrario (voto mayoritario sobre semillas). El profesor Nemotron 3.5 Super (120B, 12B activos) obtiene 56,9% en la misma evaluación, por lo que este ajuste cierra el 62% de la brecha.

Habilidades generales, una semilla cada una:

| Prueba | Base | Este modelo |
|---|---|---|
| IFEval, prompt-level strict | 90,6 | 90,0 |
| MMLU-Pro, 300 preguntas | 73,0 | 71,7 |
| GSM8K, 300 problemas | 97,0 | 97,3 |
| BFCL v3 simple + multiple, 600 casos | 91,3 | 89,5 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,58B parámetros), más caché KV y caché SSM; el repo ocupa 64,9 GB.
- GPU recomendadas: H200 (el autor entrenó en un nodo de 8x H200) y A100/H100 de 80 GB para servir en BF16 con contexto largo. Para contexto de 131k tokens se necesita margen adicional de memoria.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en BF16; requeriría cuantización a 4-8 bits, no documentada en la model card.
- Despliegue: vLLM con `--trust-remote-code --max-model-len 131072 --mamba-ssm-cache-dtype float32 --reasoning-parser nemotron_v3 --tool-call-parser qwen3_coder --enable-auto-tool-choice`. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El único dato de eficiencia es el consumo de tokens por pregunta (29,3k de prompt y 5,8 llamadas a herramientas en BIRD Mini-Dev).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BIRD Mini-Dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Lightning Auto Ontology SFT) | 31,58B totales, 3B activos | 131.072 | 52,7% | nvidia-open-model-license | Hugging Face |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 30B totales, 3B activos | 131.072 (heredado) | 45,9% | nvidia-open-model-license | Hugging Face |
| NVIDIA Nemotron 3.5 Super VL 120B A12B | 120B totales, 12B activos | no disponible | 56,9% | nvidia-open-model-license | Hugging Face |

El modelo base y el profesor comparten familia y licencia, por lo que la comparación es directa. Frente al base, la ganancia en precisión (+6,8 puntos) viene acompañada de una reducción del 33,5% en tokens de prompt y del 13,4% en llamadas a herramientas. Frente al profesor, la diferencia de 4,2 puntos se compensa con un coste de inferencia muy inferior al ejecutarse en una sola GPU.

## Limitaciones y advertencias

- Dominio único: entrenado exclusivamente para text-to-SQL mediante las tres herramientas de Auto Ontology sobre SQLite. No se probaron otras bases de datos ni el despliegue en Postgres.
- Caída en function calling general: BFCL v3 baja 1,8 puntos (91,3 a 89,5), lo que el autor califica de borderline; conviene validar antes de usarlo como agente de herramientas genérico.
- Techo de la evaluación: algunas consultas gold de Mini-Dev fallan en SQLite, por lo que ningún modelo puede superar 452 de 500 en ese benchmark.
- Riesgo de alucinación: no se documentan tasas de alucinación ni evaluaciones de fidelidad; el modelo puede generar SQL plausible pero incorrecto, por lo que se recomienda validación contra el esquema y el resultado gold.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento se realizó sobre BIRD, mayoritariamente en inglés.
- Licencia: nvidia-open-model-license, con términos específicos para uso comercial que deben revisarse antes de producción; el modelo base y los datos BIRD (CC BY-SA 4.0) imponen condiciones adicionales.
- Reproducibilidad: el ajuste se validó con una sola semilla de entrenamiento (42) y una sola semilla en las pruebas generales, lo que limita la confianza estadística fuera de BIRD Mini-Dev.
- Madurez: 30 descargas y 0 likes en el momento de la ficha; es un artefacto de competición, no un modelo con soporte de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajaraodv100/nemotron-3.5-lightning-autoontology-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/rajaraodv100/auto-ontology-bird-react-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Modelo profesor: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Repositorio Auto Ontology: https://github.com/NVIDIA/auto-ontology-eval
- Framework Halo: https://github.com/whitecircle/halo
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Benchmark BIRD: https://bird-bench.github.io/
