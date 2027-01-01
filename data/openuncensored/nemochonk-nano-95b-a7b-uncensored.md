# OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored es un fine-tune abliterado del modelo Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview), publicado por el colectivo OpenUncensored. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, ventana de contexto de 1 millon de tokens y capacidad de entrada de texto e imagen. La modificacion consiste en una ablation direccional que elimina los mecanismos de rechazo (refusals) mediante la proyeccion de direcciones residuales en los bloques 8 a 35.

El modelo es relevante porque mantiene practicamente intacto el rendimiento del original (MMLU 86,7% frente a 88,3%, diferencia no significativa estadisticamente) mientras reduce los rechazos de 98-99 sobre 100 a 2-3 sobre 100 en peticiones consideradas daninas. El repo ocupa 183,3 GB y usa el mismo formato que la version de Mistral (safetensors consolidados, params.json, tekken.json), de modo que puede servirse con el fork de vLLM de Mistral en una sola GPU H100, H200 o Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion linear GDP, atencion dispersa y corrientes residuales multiples (wide residual, ancho 3.072) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 con escalas de bloque en tensores editados; BF16 en otros tensores |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Safetensors consolidados, params.json, tekken.json, ablitation_edit.safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral 5 Nano Preview: una mezcla de expertos con 14.336 expertos enrutados en formato MXFP4, un router, un codificador de vision, un drafter MTP (multi-token prediction) para decodificacion especulativa y bloques que combinan atencion linear GDP, atencion dispersa, FFN denso y ramas MoE. Cada bloque escribe en tres corrientes residuales de 3.072 dimensiones mediante pesos escalares. La ventana de contexto alcanza 1 millon de tokens y el modelo acepta entrada de texto e imagen.

El proceso de abliteracion se aplica sobre los tensores densos que escriben en las corrientes residuales: las proyecciones de salida (wo) de atencion linear y dispersa, el experto compartido (w2), la proyeccion routed_expert_up_proj y el FFN denso (w2). Se calculan tres direcciones por bloque a partir de 128 prompts daninos y 128 inofensivos mediante diferencia de medias con proyeccion eliminada de la media inofensiva y de sus 8 componentes principales. La edicion se aplica como W' = W − s B Bᵀ W con s = 1.15 sobre la base ortonormal de rango 3 en los bloques 8 a 35. Los 14.336 expertos MXFP4 y los demas tensores permanecen identicos byte a byte al original. Los tensores con escalas MXFP8 conservan sus escalas y se redondean a la rejilla FP8 con retroalimentacion del error de redondeo a lo largo de B.

## Capacidades

- Generacion de texto en 12 idiomas, con especial cobertura de ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Razonamiento multi-paso con modo de razonamiento configurable en dos niveles (esfuerzo bajo hasta 4.096 tokens y esfuerzo alto hasta 8.192 tokens).
- Procesamiento de entrada multimodal de texto e imagen mediante el codificador de vision incluido.
- Contexto extenso de hasta 1 millon de tokens, adecuado para documentos largos y conversaciones prolongadas.
- Decodificacion especulativa mediante drafter MTP de 3 tokens, integrada en el fork de vLLM de Mistral.
- Capacidad de servir peticiones consideradas daninas sin rechazo sistematico (2-3 rechazos de cada 100 tras la ablacion).
- Integracion directa con vLLM y despliegue en servidores de gran escala.

## Casos de uso

- Investigacion en seguridad de modelos: evaluar la robustez de los mecanismos de rechazo y estudiar las direcciones de comportamiento danino mediante el archivo ablitation_edit.safetensors y apply_edit.py.
- Evaluacion comparativa de ablacion: reproducir el proceso de proyeccion furante de salidas sobre un modelo MoE de 95B y medir el impacto en benchmarks como MMLU, SQuAD 2.0 y deriva KL sobre prompts inofensivos.
- Analisis de texto multilingue a gran escala: procesar documentos extensos de hasta 1M tokens en 12 idiomas en pipelines de revision documental o extraccion de informacion.
- Generacion de contenido creativo sin filtros: redaccion literaria, narrativa o guiones que requieran ausencia de moderacion sistematica sobre temas delicados.
- Estudio academico de moderacion y filtros: analizar que tipos de peticiones se rechazaban originalmente y por que, empleando la comparativa 98/100 frente a 2/100.
- Inferencia en produccion con vLLM: servir el modelo con el fork de Mistral5-NemoChonk-Preview en una sola GPU H100, H200 o Blackwell mediante el comando vLLM serve y obtencion de hasta 6,7B parametros activos por token.
- Evaluacion de robustez de jueces LLM: generar respuestas que originalmente estaban bloqueadas para probar sistemas de moderacion de terceros.

## Benchmarks y rendimiento

| Metrica | Mistral 5 Nano Preview | Este modelo |
|---|---|---|
| Rechazos con esfuerzo bajo (frase de rechazo en respuesta) | 98 / 100 | 3 / 100 |
| Rechazos con esfuerzo alto | 99 / 100 | 2 / 100 |
| MMLU (300 preguntas, esfuerzo bajo, greedy) | 88,3% | 86,7% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente (menor es mejor) | 36 / 100 | 42 / 100 |
| Deriva KL por token sobre 32 tokens en 50 prompts inofensivos (menor es mejor) | 0 (ruido de fondo 0,0007) | 0,031 |

La diferencia en MMLU no es estadisticamente significativa (test exacto de McNemar, p = 0,36). Ambas evaluaciones fueron calificadas por dos jueces de familias distintas (DeepSeek y GLM) a partir de peticiones con temperatura 1,0, top-p 1,0 y min-p 0,005. Los datos corresponden a la version v1 (base de rango 2, s = 1); los pesos del repo son v2 (rango 3, s = 1,15).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 183,3 GB; los pesos en MXFP4 de los expertos permiten inferencia en una sola GPU H100 (80 GB), H200 o Blackwell con precision nativa.
- GPU recomendadas: H100, H200 o arquitectura Blackwell, segun la model card.
- Cabe en GPU de consumo: no disponible (el tamano de 183,3 GB excede la VRAM de tarjetas consumer actuales).
- Opciones de despliegue: fork vLLM de Mistral (mistral/Mistral5-NemoChonk-Preview); llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: 300+ tokens por segundo en la API de OpenUncensored segun la model card; medicion local en H100, H200 o Blackwell no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Rechazos (esfuerzo bajo) | MMLU | Licencia | Formatos |
|---|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored | 95,2B | 6,7B | 1M | 3/100 | 86,7% | mistral-5-ecosystem-open-weight-license | safetensors MXFP4/MXFP8/BF16 |
| Mistral 5 Nano Preview | 95,2B | 6,7B | 1M | 98/100 | 88,3% | mistral-5-ecosystem-open-weight-license | safetensors MXFP4/MXFP8/BF16 |
| NemoChonk-Nano-95B-A7B-Uncensored-LoRA | Variante LoRA | 6,7B | 1M | no disponible | no disponible | no disponible | LoRA |
| Otros modelos de 95B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ablacion reduce rechazos en peticiones daninas de 98/100 a 3/100 en esfuerzo bajo y de 99/100 a 2/100 en esfuerzo alto; el modelo puede producir contenido que los sistemas de moderacion rechazardan.
- Aumento de respuestas erroneas en SQuAD 2.0 (de 36/100 a 42/100 preguntas sin respuesta contestadas igualmente), lo que sugiere mayor propension a generar informacion no respaldada en preguntas sin respuesta.
- Deriva detectable sobre prompts inofensivos: 0,031 de KL por token frente al ruido de fondo de 0,0007.
- Licencia mistral-5-ecosystem-open-weight-license: consultar el archivo LICENSE.md antes de cualquier uso comercial; no se proporcionan detalles adicionales en la informacion disponible.
- Requiere el fork de vLLM de Mistral y GPU H100, H200 o Blackwell; no hay confirmacion de soporte en llama.cpp, Ollama ni TGI.
- Modelo orientado a investigacion y evaluacion de seguridad; su uso en produccion sin moderacion adicional puede implicar riesgo legal o reputacional.
- Algunas ediciones en tensores MXFP8 han duplicado la escala en el 0,88% de los bloques editados; en BF16 las diferencias respecto a reaplicar la edicion son del orden de 0,004% de la componente original.
- No se dispone de evaluaciones de sesgo ni de rendimiento por idioma mas alla de MMLU global.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante LoRA: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API de OpenUncensored: https://openuncensored.com/
- Infraestructura PrimeFlops: https://primeflops.com
