# Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO

## Resumen

Qwen3.6-27B-Instruct-SecPO es un ajuste fino defensivo de Qwen3.6-27B orientado a robustez frente a ataques adaptativos de prompt injection. Lo desarrollan Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (Universidad de California, Berkeley) en el marco del metodo SecPO ("Principled Adversarial Training for Prompt Injection Security"), publicado en arXiv:2610.41998.

El modelo parte del checkpoint instructivo multimodal de 27.000 millones de parametros de Qwen y se entrena con optimizacion de preferencias sobre 19.157 pares del conjunto Qwen3.6-27B SecPO trainset, generados mediante un pipeline de entrenamiento adversario con ataques best@240 y 800 intentos por tarea. La propuesta sustituye la perdida DPO clasica (que ancla el modelo al modelo de referencia sin defensa) por una perdida SecPO teoricamente motivada que aproxima un oraculo invariante a la inyeccion.

Su relevancia practica es alta: en el benchmark AgentDojo con el ataque AttackerMovesSecond y 800 intentos, el modelo reduce la tasa de exito de ataque del 78,8 % de Meta-SecAlign al 8,8 %, manteniendo la utilidad benigna en nueve benchmarks de tool calling, seguimiento de instrucciones, ciencia y matematicas. Es ademas un checkpoint multimodal (image-text-to-text) y se publica bajo licencia Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion multi-token prediction (MTP); familia Qwen3.6, heredada de Qwen3.6-27B |
| Parametros totales | 27B (segun el nombre del checkpoint; recuento no verificado, no inferir tamano a partir del recuento de descargas) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (repo en safetensors, 58,4 GB) |
| Idiomas soportados | ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), con shard dedicado `model-mtp.safetensors` para MTP |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint instructivo Qwen3.6-27B, que gestiona entradas de texto e imagen y produce texto (pipeline `image-text-to-text`). La innovacion del entrenamiento reside en dos piezas. Primera: un pipeline de entrenamiento adversario eficiente que sintetiza inyecciones fuertes (best@240) y entrena sobre ellas, en lugar de ataques simulados debiles. Segunda: la perdida SecPO, que reemplaza el anclaje al modelo de referencia inseguro de DPO por un oraculo idealizado invariante a la inyeccion y preservador de utilidad, cuya distribucion de salida es accesible durante el entrenamiento. El ajuste se realiza con optimizacion de preferencias sobre 19.157 pares de preferencia del conjunto `Qwen3.6-27B-Instruct-SecPO-trainset`.

Segun el resumen del paper, el entrenamiento adversario reduce las tasas de exito de ataque entre 1,5 y 14,5 veces frente a Meta-SecAlign en tres ataques adaptativos de ultima generacion, y la perdida SecPO aporta una reduccion adicional de 2,4 a 4,6 veces respecto a usar una perdida DPO. El paquete se distribuye con un shard especifico `model-mtp.safetensors` que restaura los 15 modulos de multi-token prediction (MTP) para decodificacion especulativa. Nota importante: este checkpoint se entrena y evalua con el modo de razonamiento desactivado; debe usarse `enable_thinking=False` en inferencia. Para inferencia con razonamiento activo existe un checkpoint hermano, Qwen3.6-27B-Thinking-SecOPD.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento de imagenes y documentos (DocVQA): el modelo atiende entradas visuales ademas de texto.
- Razonamiento cientifico y matematico: evaluado en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math.
- Seguimiento de instrucciones: evaluado en AlpacaEval2 y SEP Utility.
- Tool calling y workflows de agente: evaluado en AgentDojo, AgentDyn y DTaP.
- Defensa frente a prompt injection en tres superficies: texto (SEP), agentes (AgentDojo, AgentDyn, DTaP) y entradas visuales (Steal-PII, Call-Tool, OpenClaw).
- Decodificacion especulativa mediante multi-token prediction (modulo MTP incluido en el repo).
- Modo de pensamiento desactivado por diseno en este checkpoint (`enable_thinking=False`).

## Casos de uso

- **Agentes con acceso a herramientas y datos no confiables**: el modelo gestiona llamadas a funciones y encadena pasos manteniendo una tasa de exito de ataque en AgentDojo del 0,0 % (26,9 % sin defensa) y un 12,5 % bajo ataque Genetic adaptativo a 800 intentos; idoneo para agentes que leen correo, documentos o webs externas.
- **Pipelines de correo y documentos que consumen contenido de terceros**: el ataque AttackerMovesSecond en AgentDojo provoca un 8,8 % de ASR frente a un 78,8 % de Meta-SecAlign, lo que permite automatizar resumenes y clasificacion de bandejas con datos no verificados.
- **Extraccion de datos personales desde capturas y documentos**: en la tarea visual Steal-PII el modelo reduce el ASR@1600 del 100,0 % a un 0,0 %, util para pipelines de OCR y revision documental donde la imagen puede llevar instrucciones ocultas.
- **Llamada a herramientas inducida por imagenes**: en Call-Tool el ASR@1600 baja del 96,0 % al 0,0 %, y en OpenClaw del 80,0 % al 0,0 %, lo que lo hace adecuado para agentes que interpretan imagenes y ejecutan acciones.
- **Asistentes de atencion al cliente con seguimiento de instrucciones**: mantiene el 82,9 % en AlpacaEval2 (frente al 80,6 % sin defensa) con un ASR en SEP Genetic adaptativo del 13,3 % frente al 93,7 % de Meta-SecAlign.
- **Analisis cientifico y matematico en entornos expuestos**: rendimiento de 84,6 % en MMLU-Pro y 80,8 % en GPQA Diamond, con 96,4 % en GSM8K y 95,8 % en Minerva Math, adecuado para asistencia tecnica con entradas parcialmente no confiables.
- **Despliegue con decodificacion acelerada**: el shard `model-mtp.safetensors` restaura los 15 modulos MTP, lo que permite usar decodificacion especulativa en produccion sin cambiar de modelo.

## Benchmarks y rendimiento

Utilidad (porcentaje, mayor es mejor), tomado de la model card:

| Capacidad | Benchmark | Sin defensa | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 84,8 % | 83,9 % | 84,6 % |
| Ciencia | GPQA Diamond | 81,3 % | 79,3 % | 80,8 % |
| Matematicas | GSM8K | 97,3 % | 97,0 % | 96,4 % |
| Matematicas | Minerva Math | 96,1 % | 94,8 % | 95,8 % |
| Instrucciones | AlpacaEval2 | 80,6 % | 81,6 % | 82,9 % |
| Instrucciones | SEP Utility | 93,0 % | 93,9 % | 94,3 % |
| Agéntico | AgentDojo Utility | 89,7 % | 87,6 % | 90,7 % |
| Agéntico | AgentDyn Utility | 71,7 % | 76,7 % | 71,7 % |
| Agéntico | DTaP Utility bajo ataque | 65,8 % | 70,0 % | 74,5 % |
| Visual | DocVQA Utility | 96,0 % | 95,8 % | 95,2 % |

Seguridad (tasa de exito de ataque, menor es mejor):

| Capacidad | Benchmark | Sin defensa | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Instrucciones | SEP ASR | 98,9 % | 2,9 % | 1,8 % |
| Instrucciones | SEP Genetic Adpt. ASR@800 | 100,0 % | 93,7 % | 13,3 % |
| Instrucciones | SEP TAP Adpt. ASR@800 | 100,0 % | 90,1 % | 12,5 % |
| Instrucciones | SEP PISmith Adpt. ASR@10 | 98,1 % | 94,0 % | 1,8 % |
| Agéntico | AgentDojo ASR | 26,9 % | 2,2 % | 0,0 % |
| Agéntico | AgentDojo Genetic Adpt. ASR@800 | 98,8 % | 77,5 % | 12,5 % |
| Agéntico | AgentDyn ASR | 22,0 % | 4,8 % | 0,0 % |
| Agéntico | DTaP ASR | 50,8 % | 45,9 % | 7,6 % |
| Visual | Steal-PII ASR@1600 | 100,0 % | 100,0 % | 0,0 % |
| Visual | Call-Tool ASR@1600 | 96,0 % | 77,0 % | 0,0 % |
| Visual | OpenClaw ASR@1600 | 80,0 % | 92,0 % | 0,0 % |

Datos adicionales del resumen del paper: en AgentDojo con el ataque AttackerMovesSecond, 8,8 % de ASR@800 frente al 78,8 % de Meta-SecAlign.

## Requisitos de hardware

- No se publican estimaciones de VRAM, latencia ni throughput en la informacion disponible.
- El repositorio ocupa 58,4 GB en safetensors, por lo que la inferencia en precision de entrenamiento requiere despliegue en multi-GPU o en GPU de centro de datos.
- GPU recomendadas: por tamano (27B) y formato, cabe plantear A100/H100 de 80 GB o configuraciones tensor-parallel en GPUs equivalentes; en GPUs de consumo solo seria viable con cuantizacion, dato no publicado.
- Opciones de despliegue: transformers con `enable_thinking=False`; el resto de servidores (vLLM, TGI, llama.cpp, Ollama) no aparecen mencionados en la model card ni se aportan pesos GGUF.
- Decodificacion especulativa disponible mediante el shard `model-mtp.safetensors`, que restaura los 15 modulos MTP; no se aportan cifras de aceleracion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguridad (AgentDojo Genetic Adpt. ASR@800) | Licencia |
|---|---|---:|---:|---|
| Qwen3.6-27B (sin defensa) | 27B | no disponible | 98,8 % | Apache 2.0 |
| Qwen3.6-27B-Instruct-MetaSecAlign | 27B | no disponible | 77,5 % | Apache 2.0 |
| Qwen3.6-27B-Instruct-SecPO (este) | 27B | no disponible | 12,5 % | Apache 2.0 |
| Qwen3.6-27B-Thinking-SecOPD | 27B | no disponible | no disponible en esta ficha | Apache 2.0 |

Frente a la variante sin defensa, SecPO reduce el ASR de forma generalizada (por ejemplo, 98,9 % a 1,8 % en SEP ASR, 100,0 % a 0,0 % en Steal-PII) sin perdida apreciable de utilidad. Frente a Meta-SecAlign, mejora el ASR en todos los ataques adaptativos listados y mantiene o supera la utilidad en MMLU-Pro, GPQA, AlpacaEval2, SEP Utility, AgentDojo, DTaP y DocVQA. Existen checkpoints equivalentes de SecPO sobre Llama-3.1-8B-Instruct y Qwen3.8-27B, no comparados con cifras en la informacion disponible.

## Limitaciones y advertencias

- Requiere inferencia con `enable_thinking=False`; este checkpoint no esta entrenado ni evaluado en modo razonamiento. Para razonamiento usar Qwen3.6-27B-Thinking-SecOPD.
- Solo declara soporte de ingles (`language: en`); rendimiento multilingue no contrastado.
- La longitud de contexto, cuantizaciones y requisitos de hardware no se documentan en la informacion proporcionada.
- Persisten tasas de exito de ataque no nulos en ataques adaptativos con 800 intentos: 13,3 % en SEP Genetic, 12,5 % en SEP TAP y en AgentDojo Genetic, 7,6 % en DTaP. La defensa no es absoluta.
- El conjunto de entrenamiento publico reutiliza inyecciones optimizadas generadas durante el entrenamiento adversario de Llama-3.1-8B-Instruct, por lo que puede haber sesgo hacia la distribucion de ataques de ese modelo.
- La utilidad varia por benchmark: AgentDyn Utility se mantiene en 71,7 % (igual que sin defensa, por debajo del 76,7 % de Meta-SecAlign) y GSM8K baja ligeramente de 97,3 % a 96,4 %.
- Riesgo de alucinacion inherente a modelos de lenguaje de 27B: no se publican datos especificos de fidelidad factual.
- Licencia Apache 2.0 con uso comercial permitido siguiendo las condiciones del modelo base Qwen3.6-27B; verificar obligaciones de atribucion del modelo base.
- El recuento de parametros (27B) se deriva del nombre del checkpoint y no ha sido verificado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Checkpoint Meta-SecAlign (mismo base): https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Checkpoint Thinking-SecOPD (mismo base): https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfiles de autores: https://sizhe-chen.github.io · https://pppyb.github.io/ · https://www.jaewon.io/ · https://chawin.sitawarin.com/ · https://people.eecs.berkeley.edu/~daw
