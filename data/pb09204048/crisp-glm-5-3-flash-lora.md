# pb09204048/CRISP-GLM-5.3-Flash-LoRA

## Resumen

CRISP-GLM-5.3-Flash-LoRA es un adaptador LoRA de bajo rango (r=16, alpha=32) entrenado sobre el modelo base zai-org/GLM-5.3-Flash, un transformer MoE de arquitectura KDA+DSA. Lo publica el usuario pb09204048 en Hugging Face y aplica el metodo CRISP (Compressed Reasoning via Iterative Self-Policy Distillation), descrito en el paper arXiv:2603.05433. El objetivo es reducir la longitud de las cadenas de razonamiento en tareas de matematicas y razonamiento sin degradar en exceso la precision.

El adaptador se entrena con destilacion on-policy con divergencia KL inversa sobre el propio modelo base, sin etiquetas de respuesta correcta, usando solo los enunciados del dataset DAPO-Math-17k. El checkpoint publicado corresponde al paso 49 de entrenamiento. Su relevancia practica reside en que logra una reduccion media del 28,8% en tokens generados en un conjunto de cuatro benchmarks, con una caida media de 3,92 puntos porcentuales frente al modelo base, y sin necesidad de un prompt de concision en tiempo de inferencia.

El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador en safetensors junto con los ficheros de configuracion PEFT. No incluye los pesos del modelo base, que deben cargarse por separado desde zai-org/GLM-5.3-Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE KDA+DSA (zai-org/GLM-5.3-Flash) |
| Parametros totales | No disponible (adaptador LoRA de r=16, alpha=32; el modelo base no se especifica en la informacion) |
| Parametros activos | No disponible (modelo base MoE; no se detalla el numero de expertos activos) |
| Longitud de contexto | No disponible (presupuesto de evaluacion de 64K tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre zai-org/GLM-5.3-Flash, un modelo MoE con mecanismos de atencion denominados KDA y DSA segun la model card. El adaptador LoRA tiene rango 16 y alpha 32, con tasa de aprendizaje 5e-6, y se entrena de forma colocada (colocated) mediante destilacion on-policy con divergencia KL inversa implementada con miles y SGLang. El profesor se refresca periodicamente tomando una instantanea del adaptador cada M=50 pasos, y el checkpoint publicado es el paso 49.

El entrenamiento no utiliza etiquetas de respuesta correcta: emplea unicamente los enunciados de problemas del dataset DAPO-Math-17k. La instruccion del profesor (r3_pct70_keep) pide resolver el problema con un 70% menos de tokens, eliminando elaboraciones redundantes pero conservando cada calculo necesario. La evaluacion se realiza con temperatura 0,6, top_p 0,95, top_k 20 y un corrector de matematicas de doble via (Answer: y \boxed{}). El resultado clave es que el adaptador aprende a ser conciso sin requerir prompt de concision en inferencia.

## Capacidades

- Generacion de texto orientada a razonamiento matematico y problemas de competicion (AIME, MATH-500).
- Razonamiento de proposito general evaluado en MMLU y GPQA-Diamond.
- Compresion de razonamiento: reduce la longitud de la cadena de pensamiento entre un 20,5% y un 39,1% segun el benchmark.
- Funciona sin prompt de concision en tiempo de inferencia (zero runtime prompt).
- Soporte multilingue limitado al ingles segun la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de modelos de razonamiento matematico: el adaptador permite comparar el efecto de la compresion de razonamiento frente al modelo base en AIME 2024/2025 y MATH-500, con metricas de precision y longitud ya publicadas.
- Reduccion de costes de inferencia en pipelines de resolucion de problemas: al recortar entre un 20% y un 39% los tokens generados, disminuye el coste por consulta en servicios que resuelven problemas matematicos o de logica.
- Investigacion en destilacion on-policy: sirve como referencia reproducible del metodo CRISP, con configuracion LoRA, tasa de aprendizaje y refresco de profesor documentados.
- Generacion de soluciones concisas para entornos con limite de tokens: util en escenarios donde la respuesta debe caber en un presupuesto reducido de salida sin prompt adicional.
- Evaluacion de trade-offs precision-longitud: permite estudiar la curva de compensacion entre exactitud y verbosidad en modelos MoE grandes.
- Prototipado de ajuste fino ligero: el formato PEFT (0,1 GB) facilita experimentar con adaptadores sobre el modelo base sin duplicar pesos completos.

## Benchmarks y rendimiento

| Benchmark | Base (Acc / Len) | Prompt conciso (r3_pct70_keep) | CRISP LoRA s49 | Delta Acc vs Base | Reduccion vs Base |
|---|---:|---:|---:|---:|---:|
| MATH-500 (k=2) | 98,30% / 1.720 | 94,90% / 657 (61,8% red.) | 97,10% / 1.047 | -1,20 pp | 39,1% |
| AIME 2024 (k=8) | 94,58% / 12.904 | 85,83% / 8.773 (32,0% red.) | 90,42% / 8.917 | -4,16 pp | 30,9% |
| AIME 2025 (k=8) | 93,75% / 15.393 | 82,08% / 13.256 (13,9% red.) | 84,58% / 12.232 | -9,17 pp | 20,5% |
| GPQA-Diamond (k=4) | 90,40% / 10.261 | 90,53% / 6.720 (34,5% red.) | 89,27% / 7.717 | -1,13 pp | 24,8% |
| MMLU 1K (k=1) | 91,00% / 1.492 | 90,40% / 347 (76,7% red.) | 91,10% / 1.018 | +0,10 pp | 31,8% |
| Media 4 conjuntos | — | -5,92 pp / 35,6% red. | -3,92 pp / 28,8% red. | -3,92 pp | 28,8% |

Frente al prompt conciso exacto de solo inferencia, el adaptador mejora en +4,59 pp en AIME 2024, +2,50 pp (con 1.024 tokens menos) en AIME 2025, +2,20 pp en MATH-500 y +2,01 pp en la media de cuatro conjuntos, sin sobrecarga de prompt en tiempo de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base GLM-5.3-Flash, cuyos parametros no se detallan.
- El adaptador en si ocupa aproximadamente 0,1 GB en disco y debe cargarse junto con el modelo base completo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el entrenamiento se realizo con miles y SGLang; no se documentan opciones de inferencia concretas (vLLM, llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput: no disponibles; la reduccion de tokens generados (20,5%-39,1%) implica una disminucion proporcional del coste de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-GLM-5.3-Flash-LoRA | Adaptador LoRA r=16 sobre GLM-5.3-Flash | No disponible (evaluado a 64K) | Media 4 conjuntos: -3,92 pp / 28,8% red. vs base | Apache 2.0 | Hugging Face (PEFT) |
| GLM-5.3-Flash (base) | MoE KDA+DSA (no detallado) | No disponible | Referencia de comparacion en la tabla de benchmarks | No disponible en la informacion | zai-org en Hugging Face |
| Prompt conciso r3_pct70_keep (solo inferencia) | Mismo base | No disponible | -5,92 pp / 35,6% red. vs base | No aplica | No aplica |

No se dispone de datos de otros adaptadores de compresion de razonamiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de precision notable en AIME 2025 (-9,17 pp) y AIME 2024 (-4,16 pp) respecto al modelo base; el ahorro de tokens tiene un coste en exactitud.
- Solo soporta ingles segun la model card.
- Entrenado exclusivamente con enunciados de matematicas (DAPO-Math-17k); su comportamiento en dominios ajenos a matematicas y razonamiento no esta validado.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- Licencia Apache 2.0 en el adaptador; deben verificarse las condiciones del modelo base GLM-5.3-Flash antes de uso comercial.
- El repositorio no incluye los pesos del modelo base; es imprescindible cargarlo por separado.
- Sin descargas ni likes registrados en el momento de la consulta; el adaptador es reciente y poco validado por la comunidad.
- No se documentan requisitos de hardware ni opciones de despliegue para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/CRISP-GLM-5.3-Flash-LoRA
- Paper CRISP: https://arxiv.org/abs/2603.05433
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
