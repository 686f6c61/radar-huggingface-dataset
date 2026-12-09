# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4000.5053 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo esta especializado en la tarea WebShop, un entorno de compras online simulado donde un agente debe navegar por un catalogo de productos, buscar articulos y ejecutar acciones de compra para satisfacer un objetivo expresado en lenguaje natural. No es un modelo de proposito general: es un checkpoint de investigacion orientado a evaluar tecnicas de aprendizaje por imitacion y reflexion en agentes.

El nombre codifica toda la procedencia del entrenamiento: benchmark `webshop`, modelo base `Llama-3.2-3B`, brazo experimental `MemoSim`, batch efectivo `bs4` y una etapa `ILSR.4000.5053` que indica que los pesos corresponden al paso 4.000 de una agenda de 5.053 pasos (aproximadamente 0,79 epocas sobre 20.212 filas). El entrenamiento combina 15.678 filas de experto del dataset Early Experience de osunlp con 4.534 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados del propio brazo MemoSim.

Es relevante para investigadores que trabajan en agentes basados en LLM, aprendizaje por imitacion con datos sinteticos de reflexion y evaluacion en entornos tipo WebShop. Su tamano de 3.212.749.824 parametros y su contexto de entrenamiento de 4.096 tokens lo hacen asequible en hardware de consumo, aunque su utilidad queda acotada al dominio de compras simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parametros, un transformer decoder-only con atencion causal estandar. El ajuste fino es completo (no LoRA ni adaptadores), realizado con LlamaFactory SFT en bf16, con learning rate 1e-5, scheduler coseno con 3% de warmup, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso, donde un paso equivale a una actualizacion del optimizador.

Los datos de entrenamiento de la etapa ILSR combinan dos fuentes mezcladas y barajadas: 15.678 filas de experto del split `expert_sft.jsonl` del dataset Early Experience de osunlp (WebShop), y 4.534 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de los resultados del brazo MemoSim, actuando Qwen3.8-27B como modelo del mundo. Las filas de reflexion se filtraron con el modelo base segun los criterios D-108 y D-122 del proyecto. El total asciende a 20.212 filas, lo que a 4 filas por paso y 5.053 pasos supone aproximadamente 0,79 epocas. El checkpoint publicado corresponde al paso 4.000, es decir, un snapshot a mitad de la agenda.

## Capacidades

- Generacion de texto y razonamiento en el dominio de compras online simulado (WebShop): interpretar objetivos de compra, buscar productos y decidir acciones.
- Aprendizaje por imitacion de trayectorias de experto y de reflexiones sinteticas generadas por un modelo del mundo.
- Razonamiento multi-paso orientado a agentes: el entrenamiento con filas de reflexion busca mejorar la capacidad de corregir y replanificar a partir de resultados previos.
- Capacidades generales heredadas del modelo base Llama-3.2-3B-Instruct (conversacion, instrucciones), aunque el ajuste fino esta fuertemente sesgado al dominio WebShop.
- Soporte de tool calling / function calling: no disponible de forma declarada; el modelo base lo soporta, pero el ajuste no lo garantiza.
- Capacidades multilingues: no disponibles de forma declarada; dependen del modelo base.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en agentes de compra simulada: evaluar politicas de navegacion y compra en el entorno WebShop con un checkpoint reproducible y trazable, comparando el brazo MemoSim frente a otras variantes del proyecto.
- Estudio de aprendizaje por imitacion con datos de reflexion: analizar como influyen las 4.534 filas de reflexion sintetizadas por Qwen3.8-27B en el exito del agente frente a entrenar solo con filas de experto.
- Reproducibilidad experimental: el repositorio incluye `resume/` con la configuracion exacta, hashes del dataset y commit de git, lo que permite repetir el entrenamiento y auditar la procedencia.
- Baseline para comparativas de agentes: servir como referencia de 3B parametros en benchmarks de WebShop para medir la mejora de metodos mas recientes.
- Prototipado de entornos de compra conversacionales: usar el modelo como generador de trayectorias o simulador de comportamiento de comprador en pruebas de sistemas de recomendacion.
- Docencia y formacion: ejemplo didactico de pipeline completo de ajuste fino SFT con LlamaFactory, mezcla de datos expertos y sinteticos, y evaluacion con verl-agent.

## Benchmarks y rendimiento

Resultados publicados en la model card para WebShop (256 episodios, validacion al estilo de verl-agent, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4):

| Metrica | Valor |
|---|---|
| Success rate | 34,8 |
| Score | 49,1 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5 GB solo para pesos (3,21B parametros), mas overhead de activaciones y KV cache; en la practica unos 8-10 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, aproximadamente 2 GB de pesos.
- GPU recomendadas: A100 o H100 para evaluacion a gran escala con muchas semillas; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante); en cuantizacion 4 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM o TGI para servir en bf16; llama.cpp u Ollama requieren conversion previa a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4000.5053 | 3,21B | 4.096 | WebShop (agente de compras) | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21B | 128.000 | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| Otros checkpoints WebShop del mismo autor (otras variantes del proyecto) | ~3,21B | 4.096 | WebShop | llama3.2 | no disponible en detalle |

No se dispone de datos de rendimiento de las alternativas en el mismo protocolo de evaluacion, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo de investigacion especializado: su rendimiento fuera del dominio WebShop no esta validado y probablemente degrade las capacidades generales del modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.053, por lo que no representan el modelo final de la agenda de entrenamiento.
- Riesgo de alucinacion y de acciones invalidas en el entorno: el agente puede generar acciones de compra o busquedas que no existan en el catalogo.
- Sesgos: no documentados; hereda los del modelo base Llama-3.2 y los del dataset Early Experience de osunlp, sin analisis de sesgo publicado.
- Limitacion de contexto: 4.096 tokens de entrenamiento, insuficiente para conversaciones o historiales de navegacion largos.
- Idiomas: no declarados; el entrenamiento se realizo presumiblemente en ingles por la procedencia del dataset WebShop.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue productivo.
- Solo pesos: el estado del optimizador no se incluye, lo que limita reanudar el entrenamiento exactamente desde el checkpoint.
- Trazabilidad dependiente del repositorio externo: la configuracion, hashes y decisiones (D-107, D-108, D-122) residen en github.com/patrickamadeus/imagined-experience, no en el repo de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- WebShop (entorno y benchmark): https://webshop-pnlp.github.io/
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- verl-agent: https://github.com/volcengine/verl
