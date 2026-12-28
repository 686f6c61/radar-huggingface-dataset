# stegsoph/llama-3.1-8b-gsm8k-unik-0.5-lora

## Resumen

`stegsoph/llama-3.1-8b-gsm8k-unik-0.5-lora` es un adaptador LoRA de PEFT publicado por el usuario stegsoph sobre el modelo base `meta-llama/Llama-3.1-8B` de Meta. El adaptador se ha afinado durante 200 pasos de optimizador sobre el dataset `openai/gsm8k` empleando un esquema de tokenización denominado Uniform-K (UniK) con hiperparámetro α = 0,5, segun la metodologia del articulo arXiv:2604.16037 "Stochasticity in Tokenization Improves Robustness".

El objetivo es evaluar si la estocasticidad introducida en la tokenizacion mejora la robustez y el rendimiento en tareas de razonamiento aritmetico de tipo escolar (GSM8K). Al ser un adaptador y no un modelo completo, el repositorio ocupa 0,1 GB y requiere cargar el modelo base Llama 3.1 8B por separado.

La relevancia practica es limitada pero clara: sirve como artefacto reproducible de investigacion para comparar variantes de tokenizacion sobre un mismo backbone, y permite a desarrolladores que ya tengan Llama 3.1 8B desplegado probar el adaptador sin cambiar de arquitectura ni de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en el repo; el modelo base tiene 8.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el backbone Llama 3.1 8B admite 128.000 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion aplicaria al modelo base) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama 3.1 8B, un transformer decoder-only de Meta con 8.000 millones de parametros y ventana de contexto nativa de 128.000 tokens. El ajuste es de tipo LoRA (Low-Rank Adaptation) mediante la libreria `peft`, lo que implica entrenar matrices de bajo rango congelando los pesos originales.

El entrenamiento se limito a 200 pasos de optimizador sobre el dataset GSM8K de OpenAI, un corpus de problemas de aritmetica de nivel escolar con soluciones paso a paso. La variante concreta utilizada es Uniform-K (UniK) con α = 0,5, descrita en el articulo "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037). La model card no detalla hiperparametros adicionales (rango de LoRA, learning rate, batch size), composicion exacta del split ni si hubo etapas de RLHF o DPO posteriores.

El formato de uso esperado es `Question: <problema>\nAnswer:`, leyendo el numero final tras el delimitador `####`. No se mencionan innovaciones tecnicas adicionales al margen de la tokenizacion UniK.

## Capacidades

- Generacion de texto y razonamiento aritmetico de nivel escolar (GSM8K).
- Resolucion de problemas matematicos con cadenas de razonamiento paso a paso y salida estructurada tras `####`.
- Herencia de capacidades generales de Llama 3.1 8B (ingles, codigo, conversacion), aunque el adaptador solo se ha entrenado para GSM8K.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no documentado.

## Casos de uso

- Evaluacion de investigacion sobre tokenizacion estocastica: el adaptador permite reproducir el experimento UniK α = 0,5 sobre un backbone fijo y comparar frente al modelo base sin adaptador.
- Punto de partida para afinar sobre GSM8K: sirve como checkpoint intermedio para experimentos de LoRA con distintos hiperparametros o datasets matematicos similares.
- Prototipado de tutores de matematicas escolares: el modelo puede generar soluciones razonadas paso a paso y devolver la respuesta final tras `####`, formato facil de parsear en una aplicacion educativa.
- Microservicio de resolucion de problemas aritmeticos: sobre un despliegue existente de Llama 3.1 8B en vLLM o TGI, el adaptador se carga con PEFT y atiende peticiones con el prompt `Question: ...\nAnswer:`.
- Comparativa de robustez ante perturbaciones de tokenizacion: util en un pipeline de evaluacion que mida consistencia de respuestas variando la tokenizacion de entrada.
- Generacion de dataset de soluciones matematicas sinteticas: el modelo puede reescribir o completar explicaciones paso a paso que luego se filtran y verifican con un comprobador simbolico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de exactitud en GSM8K ni comparativas numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 0,1 GB; el modelo base Llama 3.1 8B requiere aproximadamente 16 GB en fp16/bf16, unos 8 GB en cuantizacion de 8 bits y 5-6 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para el backbone en fp16; en 4 bits puede ejecutarse en GPUs consumer con 8 GB o mas de VRAM.
- Compatibilidad con GPU consumer: si, en RTX 3060 12 GB, RTX 4070/4080 y RTX 4090 usando cuantizacion 4 u 8 bits del modelo base.
- Opciones de despliegue: vLLM o TGI con soporte PEFT/LoRA, llama.cpp (adaptador convertido a GGUF), Ollama y Transformers + PEFT mediante `PeftModel.from_pretrained`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stegsoph/llama-3.1-8b-gsm8k-unik-0.5-lora | Adaptador sobre 8B | No disponible (base: 128K) | No disponible | llama3.1 | Hugging Face (PEFT) |
| meta-llama/Llama-3.1-8B (base) | 8B | 128.000 | No disponible en esta ficha | llama3.1 | Hugging Face |
| Adaptadores LoRA alternativos sobre Llama 3.1 8B para GSM8K | 8B (base) | 128.000 | No disponible | llama3.1 (heredada) | Hugging Face |

No se dispone de datos numericos para establecer comparativas de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Entrenamiento muy corto (200 pasos de optimizador): es probable que el adaptador solo produzca mejoras marginales o especificas del formato GSM8K.
- No se han publicado evaluaciones que confirmen mejora frente al modelo base; no debe asumirse un rendimiento superior sin medirlo.
- Requiere cargar el modelo base Llama 3.1 8B y aceptar su licencia; el adaptador por si solo no es funcional.
- Licencia `llama3.1`: restricciones de uso comercial segun la Llama 3.1 Community License, incluida la clausula de atribucion y la politica de uso aceptable.
- Riesgo de alucinacion en razonamiento aritmetico: sin verificacion externa, el numero tras `####` puede ser incorrecto.
- Idiomas y cobertura multilingue no documentados; asumir comportamiento en ingles por el dataset de entrenamiento.
- Sesgos heredados del backbone Llama 3.1 8B y del dataset GSM8K.
- Repositorio sin descargas ni likes en el momento de la consulta y creado el mismo dia: no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stegsoph/llama-3.1-8b-gsm8k-unik-0.5-lora
- Articulo de referencia: https://arxiv.org/abs/2604.16037
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset: https://huggingface.co/datasets/openai/gsm8k
