# voxnexusai/VoxNexus-MT-0.6B

## Resumen

VoxNexus-MT-0.6B es un modelo de traducción automática multilingüe de tipo encoder-decoder desarrollado por voxnexusai, ajustado (fine-tuning) a partir del modelo base google/t5gemma-2-1b-1b. Con 630.869.760 parámetros totales (aproximadamente 0,6B), está diseñado específicamente para tareas de text2text-generation orientadas a traducción entre 32 idiomas, incluyendo pares poco representados como km, my, tl, gu, mr, te, ur y bn.

El modelo se publica en formato safetensors con pesos en bf16, bajo licencia propia voxnexus-mt-community-1.0 y acceso restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de su descarga. Su relevancia actual radica en ofrecer una alternativa compacta y multilingüe para despliegues de traducción en producción donde el tamaño reducido (repo de 1,3 GB) permite inferencia en hardware modesto sin renunciar a una cobertura amplia de idiomas.

La ficha se basa en los metadatos disponibles en Hugging Face; no se ha publicado información detallada sobre el dataset de entrenamiento, la arquitectura interna exacta ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basada en t5gemma2 (derivada de google/t5gemma-2-1b-1b) |
| Parametros totales | 630.869.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | 32: ar, bn, cs, de, en, es, fa, fr, gu, he, hi, id, it, ja, km, ko, mr, ms, my, nl, pl, pt, ru, ta, te, th, tl, tr, uk, ur, vi, zh |
| Licencia | voxnexus-mt-community-1.0 (categoría "other" en el Hub) |
| Formato de pesos | safetensors (bf16) |
| Modelo base | google/t5gemma-2-1b-1b |
| Libreria | transformers |
| Pipeline | translation |
| Acceso | restringido (gated) |
| Tamano del repo | 1,3 GB |

## Arquitectura y entrenamiento

VoxNexus-MT-0.6B emplea una arquitectura encoder-decoder del tipo t5gemma2, heredada del modelo base google/t5gemma-2-1b-1b mediante fine-tuning. El modelo resultante tiene 630.869.760 parámetros, lo que sugiere que el ajuste se realizó sobre una variante reducida del base (el base declara 1B-1B en su nombre, pero el modelo final publica 0,6B), probablemente mediante destilación o recorte de capas, aunque este detalle no está confirmado en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o supervisión humana. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La información pública se limita a los metadatos del Hub y a la referencia al paper arXiv:2612.13263, cuyo contenido no se ha podido verificar en esta ficha.

## Capacidades

- Traducción automática multilingüe entre 32 idiomas, con cobertura de lenguas europeas (de, fr, es, it, nl, pl, cs, ru, uk), asiáticas (zh, ja, ko, th, vi, id, ms, tl, km, my), de Oriente Medio y Asia del Sur (ar, fa, he, hi, bn, gu, mr, ta, te, ur) y turco.
- Generación de texto text2text (pipeline translation), orientada a tareas de traducción y transformación de secuencias.
- Soporte de pares de traducción de baja y alta recursos dentro del conjunto de 32 idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidades multilingües limitadas a los 32 idiomas listados; no se especifica el nivel de competencia por par.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo puede traducir manuales y guías entre los 32 idiomas soportados, aprovechando su tamaño compacto (0,6B) para procesar grandes volúmenes de texto en lotes sin requerir GPU de gran memoria.
- Localización de interfaces de usuario: integración en pipelines de CI/CD para traducir cadenas de recursos (JSON, YAML) a los idiomas del conjunto, con la ventaja de cubrir idiomas poco frecuentes como km, my o tl que otros modelos comerciales no suelen incluir.
- Atención al cliente multilingüe: traducción en tiempo real de conversaciones entre agentes y usuarios en idiomas como árabe, hindi, urdu o tailandés, con latencia baja gracias al reducido número de parámetros.
- Traducción de contenido generado por usuarios (UGC): moderación y traducción de reseñas, comentarios y tickets de soporte en plataformas con audiencias diversas, donde el acceso restringido permite controlar la distribución del modelo.
- Investigación en traducción de bajos recursos: uso como baseline ajustable para experimentos con pares lingüísticos poco representados (gu, mr, te, bn, km, my), dado que el modelo base t5gemma2 y la licencia comunitaria facilitan la adaptación.
- Despliegue en entornos con hardware limitado: al ocupar 1,3 GB en bf16 y 0,6B parámetros, puede ejecutarse en GPU de consumo (por ejemplo, RTX 3060/4060) o incluso en CPU con cuantización, lo que lo hace adecuado para traducción on-premise en organizaciones con restricciones de privacidad.
- Traducción de subtítulos y transcripciones: procesamiento por lotes de texto en pipelines de medios, cubriendo idiomas asiáticos y de Oriente Medio que suelen quedar fuera de los modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,3-1,6 GB para los pesos, más overhead de activaciones y KV cache (no cuantificado en la información disponible).
- VRAM estimada con cuantización a 8 bits: aproximadamente 0,7-0,9 GB (estimación basada en el tamaño de pesos; no confirmada por el autor).
- VRAM estimada con cuantización a 4 bits: aproximadamente 0,4-0,5 GB (estimación; no confirmada).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son compatibles, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones (no confirmado en la información disponible; el formato publicado es safetensors, no GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| VoxNexus-MT-0.6B | 630,9M | no disponible | 32 | voxnexus-mt-community-1.0 | Restringido (gated) |
| google/t5gemma-2-1b-1b (base) | ~1B (según nombre) | no disponible | no disponible | no disponible | no disponible |
| NLLB-200-distilled-600M | ~600M | 512 tokens (típico) | 200 | CC-BY-NC 4.0 | Abierto |
| M2M-100 418M | ~418M | 1024 tokens (típico) | 100 | MIT | Abierto |

Nota: los datos de NLLB-200-distilled-600M y M2M-100 418M provienen de conocimiento general de la categoría y no de la información proporcionada en esta búsqueda; se incluyen como referencia orientativa. No se dispone de comparativas de rendimiento publicadas para VoxNexus-MT-0.6B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de traducción, puede heredar sesgos de género, culturales y dialectales de los datos de entrenamiento del base y del fine-tuning.
- Riesgo de alucinación: en tareas de traducción, el riesgo se manifiesta como omisiones, adiciones o traducciones inventadas, especialmente en pares de bajos recursos (km, my, tl, gu, mr, te, ur) donde los datos de ajuste pueden ser escasos.
- Limitaciones de contexto: la longitud máxima de contexto no está especificada, lo que impide garantizar el comportamiento en documentos largos.
- Restricciones de licencia: la licencia voxnexus-mt-community-1.0 es una licencia comunitaria propia; no se han detallado los términos de uso comercial en la información disponible, por lo que es imprescindible revisar el texto completo antes de un despliegue en producción. El acceso gated implica que la distribución y el uso están sujetos a la aceptación de condiciones.
- Caveats para producción: el modelo está en acceso restringido, lo que puede complicar la integración automatizada en pipelines (requiere token y aceptación previa); no se han publicado benchmarks que permitan comparar su calidad frente a alternativas como NLLB o M2M-100; y la falta de documentación sobre el dataset de entrenamiento limita la evaluación de riesgos de sesgo y calidad por par de idiomas.
- No se documenta soporte de cuantización oficial (GGUF, AWQ, GPTQ), lo que puede requerir conversión manual para despliegues optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B
- Modelo base: https://huggingface.co/google/t5gemma-2-1b-1b
- Paper referenciado en tags: arXiv:2612.13263 (no verificado en esta búsqueda)
