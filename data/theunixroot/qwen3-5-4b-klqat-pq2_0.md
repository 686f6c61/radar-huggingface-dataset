# Theunixroot/Qwen3.5-4B-KLQAT-PQ2_0

## Resumen

Qwen3.5-4B-KLQAT-PQ2_0 es una cuantizacion ternaria del modelo Qwen3.5-4B de Alibaba Qwen, publicada por el usuario Theunixroot como artefacto de investigacion dentro de su coleccion "Edge & MoE Compression Lab". El modelo aplica una rotacion Hadamard por bloques (bloque 512), una inicializacion ternaria mediante GPTQ y un entrenamiento consciente de la cuantizacion (QAT) basado en divergencia KL contra el profesor BF16 congelado durante 400 pasos. El resultado es un fichero GGUF de 1,07 GiB que reduce el modelo original de 4.205.751.296 parametros a una representacion ternaria de 201 tensores, manteniendo solo `ssm_alpha` y `ssm_beta` en F32.

El objetivo del autor es demostrar una receta reproducible de compresion extrema para hardware de gama baja: el modelo completo cabe y decodifica a 27,9 tokens/s en una GeForce GTX 1050 de 2 GB (Pascal, sm_61), con un pico de VRAM de 1737 MiB. El coste de entrenamiento reportado es de 2,97 horas en una H100 80 GB, aproximadamente 8,5 EUR de tiempo de computo.

Es relevante ahora porque explora el limite practico de la cuantizacion ternaria en modelos de 4B con arquitectura hibrida (incluye tensores SSM), un terreno poco cubierto por las herramientas estandar de llama.cpp. El autor advierte explicitamente que no es un modelo de produccion y que su calidad queda por debajo de la alternativa Ternary-Bonsai-2-4B en las metricas medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con componentes SSM (tensores `ssm_alpha`/`ssm_beta`), derivado de Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (modelo base); 201 tensores ternarios en el GGUF |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 2048`) |
| Tipos de cuantizacion | Ternaria `PQ2_0` (N3A1: niveles int8 + escalas de grupo fp16); `ssm_alpha`/`ssm_beta` en F32; existe tambien un pack safetensors con niveles int8 y escalas fp16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-N3A1-KLQAT-PQ2_0.gguf`, 1,07 GiB) y safetensors (`training_state/Qwen3.5-4B-N3A1-KLQAT-pack.safetensors`, 3,99 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, cuya arquitectura incluye tensores de tipo SSM ademas de las capas lineales convencionales; el autor preserva `ssm_alpha` y `ssm_beta` en F32 porque la cuantizacion ternaria no es adecuada para ellos. El proceso de compresion consta de tres etapas: primero se aplica una rotacion Hadamard por bloques de tamano 512 con signos explicitos, plegada en los pesos y marcada con metadatos `prism.hadamard`; despues se realiza una inicializacion ternaria mediante GPTQ (receta N3A) como arranque en caliente; finalmente se ejecuta un QAT de 400 pasos de optimizador contra el profesor BF16 congelado, con 32 secuencias de 2048 tokens por paso, temperatura 2, funcion de perdida 0,85·T²·KL + 0,15·CE, AdamW de 8 bits y estimador straight-through exacto sobre la rejilla `PQ2_0`.

Los datos de entrenamiento suman 27,99 M tokens compuestos por FineWeb-Edu, codigo con licencia permisiva, chat de SmolTalk y OpenMathReasoning, renderizados con la plantilla de chat oficial de Qwen3.5; los splits de validacion y fuera de distribucion se verificaron disjuntos. El entrenamiento consumio 2,97 horas en una H100 80 GB. La innovacion tecnica principal es la combinacion de rotacion Hadamard con QAT por divergencia KL sobre una rejilla ternaria, ademas del soporte de kernels CUDA para Pascal `sm_61` en el fork del autor.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-4B.
- Razonamiento y matematicas basicas, segun la mezcla de datos de entrenamiento (OpenMathReasoning).
- Generacion de codigo, con datos de codigo permisivo en el corpus de entrenamiento.
- Soporte de plantilla de chat oficial de Qwen3.5 (formato conversacional).
- Capacidad multimodal de vision: no incluida; la torre de vision no forma parte de este GGUF (solo texto).
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Modo thinking: no documentado en la informacion proporcionada.
- Capacidades de agente multi-paso: no documentadas; el autor no las evalua.

## Casos de uso

- Inferencia en hardware de gama muy baja: el modelo completo ocupa 1,07 GiB y cabe en una GTX 1050 de 2 GB con 1737 MiB de pico de VRAM, lo que permite desplegar un modelo de 4B en equipos sin GPU moderna.
- Experimentacion educativa en cuantizacion: sirve como caso de estudio reproducible de GPTQ + QAT ternario con rotacion Hadamard, con scripts, curvas de entrenamiento y JSON de evaluacion publicados en el repositorio del autor.
- Prototipado de asistentes conversacionales en ingles sobre CPU o GPU integrada, usando llama.cpp con el fork PrismML y contexto de 2048 tokens.
- Investigacion sobre compresion de arquitecturas hibridas: el tratamiento separado de los tensores SSM en F32 ofrece una referencia para quienes cuantizan modelos con componentes de espacio de estados.
- Generacion de texto offline en entornos con restricciones de memoria (contenedores Docker de 7,7 GiB o menos), donde el modelo Q8_0 de referencia no cabe.
- Base para experimentos de destilacion: el pack safetensors de estado de entrenamiento permite continuar el QAT o inspeccionar los niveles ternarios y las escalas de grupo.
- Benchmarking de kernels CUDA para Pascal: el fork del autor incluye kernels `sm_61` para `PQ2_0`, util para medir rendimiento en GPUs antiguas (27,9 tok/s en decodificacion, 256 tok/s en prefill).

## Benchmarks y rendimiento

Medido en WikiText-2 test, 32 fragmentos de 512 tokens, referencia Qwen3.5-4B Q8_0 (PPL 8,15 en los mismos fragmentos):

| Modelo | Tamano | PPL | KLD (media) | Same top-1 |
|---|---|---|---|---|
| Ternary-Bonsai-2-4B (PrismML, referencia) | 1,19 GiB | 14,45 | 0,506 | 71,5 % |
| Ternario sin entrenar (misma receta, solo PTQ) | 1,07 GiB | 32,73 | 1,436 | 51,7 % |
| KL-QAT, 400 pasos (este modelo) | 1,07 GiB | 16,53 | 0,807 | 64,0 % |

El error estandar de la PPL con 32 fragmentos es de aproximadamente ±1 punto; KLD y same-top-1 son mas estables. No se midieron GSM8K, IFEval ni MMLU. Tambien se ejecuto una prueba de humo cualitativa con 10 prompts en modo greedy (10/10 salidas no vacias), sin valor de benchmark.

## Requisitos de hardware

- VRAM estimada: 1737 MiB de pico en el fichero `PQ2_0` de 1,07 GiB.
- GPU verificada: GeForce GTX 1050 (2 GB, Pascal sm_61) a 27,9 tokens/s en decodificacion (`tg128`) y 256 tokens/s en procesamiento de prompt (`pp512`).
- Cabe en GPUs de consumo con al menos 2 GB de VRAM, siempre que se compile el fork con los kernels adecuados.
- Entrenamiento: 1x H100 80 GB durante 2,97 horas para los 400 pasos de QAT.
- Despliegue: requiere un fork de llama.cpp con soporte `PQ2_0` y metadatos `prism.hadamard`; no funciona en llama.cpp upstream. Opciones: fork PrismML (`PrismML-Eng/llama.cpp`, rama `prism`, commit `43f31f4`) o fork del autor (`TheUnixRoot/llama.cpp`, rama `prism`, con kernels CUDA Pascal `sm_61`).
- Comando de ejemplo: `llama-cli -m Qwen3.5-4B-N3A1-KLQAT-PQ2_0.gguf -ngl 99 -fa on -c 2048 --temp 0 -n 128 -p "Explain a KV cache in two sentences."`
- vLLM, TGI y Ollama no estan soportados en la informacion disponible, al no existir soporte upstream de `PQ2_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-KLQAT-PQ2_0 (este) | 4,2 B (ternario) | No disponible | 16,53 | 0,807 | Apache 2.0 | GGUF 1,07 GiB, requiere fork |
| Ternary-Bonsai-2-4B (PrismML) | No disponible | No disponible | 14,45 | 0,506 | No disponible | GGUF 1,19 GiB |
| Ternario sin entrenar (misma receta) | 4,2 B (ternario) | No disponible | 32,73 | 1,436 | Apache 2.0 | GGUF 1,07 GiB |
| Qwen3.5-4B Q8_0 (referencia) | 4,2 B | No disponible | 8,15 | 0 (referencia) | Apache 2.0 | GGUF estandar |

El modelo mejora claramente la receta sin entrenar (KLD un 44 % menor, top-1 un 12,3 % mayor) pero queda por debajo de Ternary-Bonsai-2-4B en calidad, con un fichero un 10 % mas pequeno. El autor lo describe como una receta mas barata y reproducible, no como un modelo mejor.

## Limitaciones y advertencias

- Calidad inferior a la referencia Ternary-Bonsai-2-4B: KLD 0,807 frente a 0,506 y same-top-1 64,0 % frente a 71,5 %.
- Entrenamiento con una sola semilla y una sola ejecucion, sin busqueda de hiperparametros (se reutilizaron las tasas de aprendizaje del run de Qwen3.5-2B).
- Solo se midieron PPL y KLD en WikiText-2; no hay resultados en tareas (GSM8K, IFEval, MMLU), por lo que el rendimiento funcional real es desconocido.
- Modelo solo de texto: la torre de vision del base no esta incluida.
- Idioma limitado al ingles segun la model card.
- No es un modelo de produccion; el propio autor lo califica de artefacto de investigacion.
- Requiere un fork no oficial de llama.cpp; no funciona con herramientas estandar (vLLM, TGI, Ollama) ni con llama.cpp upstream.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser una cuantizacion ternaria agresiva, es esperable una degradacion adicional frente al modelo base.
- La licencia Apache 2.0 del fichero no exime de verificar las condiciones del modelo base Qwen3.5-4B para uso comercial.
- El estado completo del optimizador del ultimo paso no existe; solo se conserva el pack safetensors con niveles y escalas para reanudar el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3.5-4B-KLQAT-PQ2_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion "Edge & MoE Compression Lab": https://huggingface.co/collections/Theunixroot/edge-and-moe-compression-lab-gtx-1050-and-low-budget-h100-6b17ede5715c776528152679
- Repositorio del autor (codigo, scripts, mediciones): https://github.com/TheUnixRoot/AI-infra-study
- Fork de llama.cpp del autor (kernels Pascal sm_61): https://github.com/TheUnixRoot/llama.cpp/tree/prism
- Fork de referencia PrismML: https://github.com/PrismML-Eng/llama.cpp/tree/prism
