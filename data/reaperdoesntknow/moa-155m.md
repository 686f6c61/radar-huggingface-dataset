# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generacion de texto de 155 millones de parametros publicado por el usuario reaperdoesntknow en Hugging Face, etiquetado como parte del portfolio de Convergent Intelligence LLC (Research Division). El modelo se presenta bajo la etiqueta `moa` (Mixture of Agents) y `moa_metric`, y ha sido entrenado sobre los datasets TIGER-Lab/MathInstruct y yahma/alpaca-cleaned, lo que sugiere un enfoque de ajuste supervisado orientado a matematicas e instrucciones generales en ingles.

El modelo emplea la libreria `transformers` con pesos en formato PyTorch y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su tamano reducido (155M de parametros, repo de 0.4 GB) lo hace adecuado para experimentacion en hardware consumer y para tareas de generacion de texto en ingles donde no se requiera un modelo de gran escala.

La relevancia actual del modelo radica en su propuesta metodologica: el autor lo enmarca dentro del marco teorico "Discrepancy Calculus" (DISC), una aproximacion de teoria de la medida para analizar y controlar la brecha entre el comportamiento esperado y observado durante el entrenamiento. No obstante, la model card esta mayoritariamente sin completar (plantilla por defecto con multiples "[More Information Needed]"), por lo que la mayoria de especificaciones tecnicas no estan documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `moa` / Mixture of Agents, sin detalle de arquitectura base) |
| Parametros totales | 155M (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (libreria `transformers`); repo de 0.4 GB |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la model card. Las etiquetas del repositorio indican `moa` y `moa_metric`, lo que apunta a un esquema de Mixture of Agents o a una metrica asociada a ese paradigma, pero no se especifica la arquitectura subyacente (transformer denso, MoE, hibrida, etc.), el numero de capas, dimensiones de atencion ni la longitud de contexto soportada.

Los datasets declarados son TIGER-Lab/MathInstruct (instrucciones matematicas) y yahma/alpaca-cleaned (instrucciones generales limpias), ambos en ingles. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado (SFT). El autor menciona en la seccion "Discrepancy Calculus Foundation" conceptos como "Discrepancy Operator", "Jump Sets" y "Ghost Imprinting", pero se trata de un marco teorico propio sin validacion independiente documentada en la ficha.

## Capacidades

- Generacion de texto en ingles.
- Ajuste orientado a instrucciones generales (via alpaca-cleaned) y a problemas matematicos (via MathInstruct).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades especiales (vision, audio, modo de razonamiento explicito, etiquetas think).

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede generar respuestas a instrucciones generales gracias a su ajuste sobre alpaca-cleaned, aunque su tamano de 155M limita la profundidad de las respuestas.
- Experimentacion academica con el marco Discrepancy Calculus: util para investigadores que quieran reproducir o analizar las metricas DISC propuestas por el autor.
- Generacion de respuestas a problemas matematicos basicos: el ajuste sobre MathInstruct lo hace adecuado para tareas de aritmetica y problemas escolares en ingles.
- Fine-tuning como base para tareas especificas: su tamano reducido y licencia Apache 2.0 permiten reentrenarlo en una sola GPU consumer para dominios concretos.
- Educacion y demos interactivas: al caber en GPUs de gama media-baja, es viable para demos en notebooks y entornos docentes.
- Evaluacion comparativa de tecnicas de entrenamiento: util como baseline de 155M para comparar contra otros modelos del mismo orden de magnitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0.3-0.5 GB de pesos mas overhead de activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En cuantizacion de 8 bits o 4 bits: por debajo de 0.3 GB, apto para CPU y GPUs integradas.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` (libreria nativa), potencialmente convertible a GGUF para llama.cpp/Ollama, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoA-155M | 155M | no disponible | Apache 2.0 | Hugging Face |
| GPT-2 (124M) | 124M | 1024 | MIT | Hugging Face |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32768 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para MoA-155M; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card esta practicamente sin completar: la mayoria de campos aparecen como "[More Information Needed]", lo que impide verificar arquitectura, datos de entrenamiento y evaluacion.
- Sesgos conocidos: no documentados; al entrenarse sobre alpaca-cleaned y MathInstruct, es probable que herede sesgos de esos datasets.
- Riesgo de alucinacion: alto, dado el tamano reducido (155M) y la ausencia de evaluacion publicada.
- Limitaciones de idioma: solo ingles declarado; no se garantiza rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion tecnica complica la evaluacion de riesgos en produccion.
- El marco "Discrepancy Calculus" es una propuesta teorica del autor sin validacion independiente conocida; no debe tratarse como garantia de calidad.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Portfolio del autor: https://huggingface.co/reaperdoesntknow
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper de referencia sobre impacto ambiental: https://arxiv.org/abs/1910.09700
