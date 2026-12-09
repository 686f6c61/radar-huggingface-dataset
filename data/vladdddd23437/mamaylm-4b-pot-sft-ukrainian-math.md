# Vladdddd23437/MamayLM-4B-PoT-SFT-Ukrainian-Math

## Resumen

MamayLM-4B-PoT-SFT-Ukrainian-Math es un adaptador QLoRA (PEFT) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de la familia Gemma 3. Lo desarrolla el usuario Vladdddd23437 y su proposito es generar expresiones matematicas (program-of-thought) para problemas escolares ucranianos de quinto curso, que despues se evaluan con una calculadora de racionales exacta incluida en el pipeline de inferencia.

El adaptador se entrena con SFT sobre el dataset Kmit Math 5 (licencia CC BY 4.0), con un split estratificado por habilidad de 1220 ejemplos de entrenamiento y 306 de validacion. La innovacion clave no esta en el modelo en si, sino en el pipeline: recuperacion de dos demostraciones verificadas de la misma habilidad mediante similitud de enunciados enmascarados, decodificacion determinista y calculo simbolico exacto. El autor advierte explicitamente de que las metricas reportadas corresponden al sistema completo, no a la generacion de respuestas aislada.

Es relevante como ejemplo de como un adaptador pequeno (0,2 GB en el repositorio) puede llevar a un modelo base de 4B a un 100 % de coincidencia exacta en un benchmark muy acotado de 29 habilidades, sin que ello implique capacidad general de razonamiento matematico. La ficha se elabora a partir de la informacion publica disponible en Hugging Face y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA/QLoRA sobre capas lineales |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador anade un subconjunto reducido (rank 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (terminos de la licencia Gemma) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Metodo de entrenamiento | QLoRA SFT, rank 16, alpha 32, 3 epocas, lr 1e-4, batch efectivo 16 |
| Dataset | Kmit Math 5 (CC BY 4.0), 1220 train / 306 validacion, estratificado por habilidad, semilla 42 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, cargado mediante Gemma3ForConditionalGeneration. El ajuste es un QLoRA con rango 16 y alpha 32, cuantizacion de 4 bits NF4, tres epocas, tasa de aprendizaje 1e-4 y tamano de lote efectivo de 16. El dataset es Kmit Math 5, con 1220 ejemplos de entrenamiento y 306 de validacion, estratificado por habilidad y con semilla 42; el autor verifico los 1220 programas del profesor contra las respuestas de entrenamiento y no uso respuestas de validacion ni de test en su construccion.

La innovacion tecnica no reside en la arquitectura, sino en el pipeline de inferencia inspirado en Program of Thoughts (arXiv:2211.12588). En lugar de pedir la respuesta final, el modelo genera una expresion matematica que se evalua con una calculadora de racionales exacta. El prompt se construye recuperando dos demostraciones verificadas de la misma habilidad mediante similitud de enunciados enmascarados, y la decodificacion es determinista. El repositorio incluye math_tool.py y demonstrations.json, que deben descargarse junto al adaptador para reproducir el pipeline. No se documentan datos sobre RLHF, DPO ni composicion adicional del corpus.

## Capacidades

- Generacion de expresiones matematicas en formato program-of-thought para problemas escolares ucranianos.
- Resolucion de problemas encuadrados en las 29 habilidades del dataset Kmit Math 5.
- Calculo aritmetico exacto con racionales mediante la calculadora externa decode_expression.
- Formateo de resultados con format_result segun el enunciado y la habilidad.
- Recuperacion few-shot de demostraciones por similitud de enunciados enmascarados.
- Decodificacion determinista, lo que facilita la reproducibilidad en evaluacion.
- Soporte del template de chat del tokenizador del modelo base Gemma 3.
- No se documentan capacidades de tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento explicito mas alla de la generacion de expresiones.

## Casos de uso

- Evaluacion academica de modelos pequenos en ucraniano: el adaptador sirve como banco de pruebas reproducible (semilla 42, split publico) para medir si un modelo de 4B puede generar programas aritmeticos correctos en lugar de respuestas directas.
- Generacion de ejercicios resueltos para docencia: dado un enunciado de quinto curso, el pipeline produce la expresion y el valor exacto, util para crear materiales con solucion verificable.
- Investigacion sobre program-of-thought: permite comparar la generacion directa (cadena de pensamiento) frente a la generacion de programas con calculadora exacta sobre el mismo modelo base.
- Construccion de tutores automaticos acotados: en un dominio restringido a 29 habilidades, el sistema puede ofrecer la expresion intermedia y el resultado, facilitando la revision humana.
- Prototipado de pipelines de recuperacion few-shot: el codigo de similitud de enunciados enmascarados es reutilizable para otros dominios con demostraciones verificadas.
- Validacion de adaptadores PEFT en produccion: sirve para probar el flujo de carga con PeftModel.from_pretrained sobre Gemma3ForConditionalGeneration en entornos de investigacion.
- Analisis de robustez y sobreajuste: al existir plantillas similares entre train y validacion, el adaptador es util para estudiar hasta que punto las metricas reflejan memorizacion de plantillas.

## Benchmarks y rendimiento

| Metodo | Coincidencia exacta normalizada | Valor racional exacto |
|---|---:|---:|
| MamayLM chain-of-thought previo (mejor) | 78,76 % | No disponible |
| MamayLM congelado + PoT | 0,65 % | 0,65 % |
| QLoRA SFT MamayLM + PoT | 100,00 % | 100,00 % |

Los resultados corresponden al sistema completo (modelo mas recuperacion de demostraciones mas calculadora exacta) sobre el split de validacion de 306 ejemplos. El autor advierte de que no son puntuaciones de generacion de respuestas aislada y de que las plantillas similares entre train y validacion impiden extrapolar a razonamiento matematico general.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB; en 4-bit NF4, en torno a 3-4 GB; el adaptador anade un consumo marginal.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX A6000 para el modelo base en bf16; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16 o 8-bit.
- GPU de consumo: cabe en RTX 4070 Ti Super (16 GB), RTX 4080 (16 GB) y, con cuantizacion 4-bit, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: transformers con peft y bitsandbytes para QLoRA; vLLM y TGI para servir el modelo base fusionado; llama.cpp u Ollama solo si se convierte el modelo fusionado a GGUF, ya que el adaptador PEFT no se carga directamente en esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion determinista y el prompt few-shot con dos demostraciones implican una longitud de entrada moderada que conviene medir en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-PoT-SFT-Ukrainian-Math | ~4B + adaptador | No disponible | PoT + calculadora exacta, 29 habilidades | Gemma | Hugging Face (0 descargas) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4B | No disponible | Chat generalista en ucraniano | Gemma | Hugging Face (INSAIT-Institute) |
| Gemma 3 4B IT | ~4B | No disponible | Chat e instrucciones multilingue | Gemma | Hugging Face (Google) |
| Qwen2.5-Math-1.5B / 7B | 1,5B / 7B | No disponible | Razonamiento matematico (mayoritariamente ingles/chino) | Apache 2.0 / Qwen | Hugging Face |

La comparacion directa con Qwen2.5-Math es limitada porque este ultimo no esta especializado en curriculo escolar ucraniano ni en las 29 habilidades del dataset Kmit Math 5. El adaptador de MamayLM no es un modelo autonomo: requiere el modelo base y el pipeline de calculadora para reproducir sus resultados.

## Limitaciones y advertencias

- El modelo y la herramienta estan especializados en las 29 habilidades del dataset; las plantillas similares entre train y validacion hacen que el 100 % no demuestre razonamiento matematico general.
- Las metricas publicadas corresponden al sistema completo con recuperacion y calculadora, no a la generacion de respuestas aislada.
- El adaptador hereda los sesgos y limitaciones del modelo base Gemma 3 4B y de su corpus de entrenamiento.
- Riesgo de alucinacion en enunciados fuera de las plantillas vistas; la calculadora exacta mitiga errores aritmeticos, pero no errores de planteamiento.
- Cobertura linguistica limitada al ucraniano; no se documenta rendimiento en otros idiomas.
- Restricciones de la licencia Gemma para uso comercial: deben revisarse los terminos de uso aceptable y las obligaciones de atribucion antes de desplegar en produccion.
- El adaptador no se puede cargar directamente en llama.cpp u Ollama sin fusionar previamente con el modelo base.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.
- La fecha de creacion y actualizacion del repositorio (2026-12-09) conviene verificarla en el momento de la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vladdddd23437/MamayLM-4B-PoT-SFT-Ukrainian-Math
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Dataset y competicion Kmit Math 5: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
- Paper Program of Thoughts: https://arxiv.org/abs/2211.12588
- Licencia Gemma: https://ai.google.dev/gemma/terms
