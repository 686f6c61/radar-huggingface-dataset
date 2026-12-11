# voxnexusai/VoxNexus-MT-0.6B-GGUF

## Resumen

VoxNexus-MT-0.6B-GGUF es un modelo de traducción automática multilingüe desarrollado por voxnexusai, distribuido en formato GGUF y derivado mediante ajuste fino del modelo base google/t5gemma-2-1b-1b. A pesar de la nomenclatura "0.6B" del identificador y del recuento real de parámetros en safetensors (630.868.608), el modelo base declarado es de 1B+1B, lo que sugiere una destilación o un ajuste fino con poda/compresión respecto al original; la información disponible no detalla el proceso exacto de reducción.

El modelo resuelve el problema de traducción automática entre 32 idiomas, incluyendo pares de alta y baja representación como bengalí, guyaratí, jemer, birmano, tamil, telugu, urdu o vietnamita. Su relevancia actual radica en que combina una arquitectura encoder-decoder con entrenamiento consciente de cuantización (quantization-aware training), lo que permite desplegar traducción multilingüe de calidad en hardware modesto mediante el formato GGUF q4-0.

La ficha se basa únicamente en la información pública disponible en Hugging Face; no se han publicado detalles sobre el dataset de entrenamiento, los hiperparámetros ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (derivada de t5gemma-2-1b-1b) |
| Parametros totales | 630.868.608 (según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4-0 (GGUF); otras variantes no disponibles |
| Idiomas soportados | 32: ar, bn, cs, de, en, es, fa, fr, gu, he, hi, id, it, ja, km, ko, mr, ms, my, nl, pl, pt, ru, ta, te, th, tl, tr, uk, ur, vi, zh |
| Licencia | voxnexus-mt-community-1.0 (licencia "other", acceso restringido) |
| Formato de pesos | GGUF (repo de 0.4 GB); safetensors no incluidos en este repo |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder-decoder, coherente con su base google/t5gemma-2-1b-1b, que combina el enfoque T5 con la familia Gemma 2. La información disponible indica que se aplicó entrenamiento consciente de cuantización (quantization-aware training), lo que explica la disponibilidad de pesos GGUF en q4-0 con degradación controlada respecto al modelo en precisión completa. El ajuste fino se realizó sobre el modelo base t5gemma-2-1b-1b, orientado específicamente a la tarea de traducción.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada. El identificador hace referencia a un paper con arXiv:2612.13263, pero su contenido no se detalla en los datos disponibles.

## Capacidades

- Traducción automática entre 32 idiomas, incluyendo pares con el inglés como pivote y combinaciones directas entre lenguas europeas y asiáticas.
- Cobertura de idiomas de bajos recursos: bengalí, guyaratí, jemer, birmano, maratí, tamil, telugu, urdu y vietnamita, entre otros.
- Generación de texto condicionada a la tarea de traducción (encoder-decoder seq2seq).
- Despliegue eficiente en CPU y GPU de gama baja gracias al formato GGUF q4-0.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- No se ha documentado un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre inglés y los 31 idiomas restantes, con despliegue local en servidores sin GPU dedicada gracias a su tamaño compacto y cuantización q4-0.
- Localización de interfaces de usuario: integración en pipelines de CI/CD para traducir cadenas de recursos (JSON, YAML) a múltiples locales de forma automatizada, aprovechando la cobertura de 32 idiomas en un único modelo.
- Atención al cliente multilingüe: traducción en tiempo real de mensajes de chat entre el usuario y el agente, con latencia baja al ejecutarse en CPU mediante llama.cpp u Ollama.
- Traducción de contenido editorial: procesamiento por lotes de artículos y publicaciones para medios con audiencias en mercados asiáticos y europeos, donde la cobertura de idiomas de bajos recursos como bengalí, tamil o birmano aporta valor frente a modelos centrados solo en lenguas mayoritarias.
- Subtitulado y transcripción multilingüe: traducción de transcripciones o subtítulos generados por ASR hacia los idiomas de destino, en un flujo de post-procesado que no requiere infraestructura de GPU de alta gama.
- Investigación en traducción automática de bajos recursos: uso como línea base reproducible y desplegable para experimentos con idiomas como jemer, birmano o urdu, donde los modelos comerciales suelen tener menor cobertura.
- Procesamiento de correspondencia oficial y legal: traducción de comunicaciones entre administraciones y ciudadanos en entornos con requisitos de privacidad, al poder ejecutarse íntegramente en infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en q4-0 (pesos de ~0,4 GB más overhead de contexto y KV cache); en fp16 se estiman ~1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de arquitectura encoder-decoder sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoxNexus-MT-0.6B-GGUF | 630,9 M | No disponible | 32 | voxnexus-mt-community-1.0 (restringida) | GGUF |
| google/t5gemma-2-1b-1b (base) | ~1B+1B | No disponible | No disponible | Gemma (restringida) | Safetensors |
| NLLB-200-distilled-600M | 600 M | 512 tokens | 200 | CC-BY-NC 4.0 | Safetensors, GGUF |
| M2M-100-418M | 418 M | 1024 tokens | 100 | MIT | Safetensors |

La comparativa con NLLB y M2M-100 se ofrece como referencia de categoría (traducción multilingüe de tamaño compacto); los datos de estos modelos no provienen de la información proporcionada sobre VoxNexus y deben verificarse en sus fichas oficiales. VoxNexus-MT destaca por su formato GGUF listo para cuantización q4-0 y su licencia comunitaria, pero carece de benchmarks publicados que permitan comparar calidad de traducción.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad de traducción; el rendimiento real por par de idiomas es desconocido.
- La licencia voxnexus-mt-community-1.0 es de tipo "other" y el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, y los términos para uso comercial no están detallados en la información disponible.
- Al derivar de google/t5gemma-2-1b-1b, pueden aplicarse restricciones adicionales heredadas de la licencia Gemma del modelo base.
- Riesgo de alucinación y de traducciones infieles en pares de idiomas de bajos recursos, especialmente en textos largos o dominios especializados.
- Longitud de contexto no documentada; no se recomienda su uso con documentos extensos sin segmentación previa.
- La cuantización q4-0 puede degradar la calidad respecto al modelo en precisión completa; no se han publicado comparativas entre cuantizaciones.
- Solo se distribuye en GGUF; no hay pesos safetensors en este repositorio, lo que limita el ajuste fino adicional.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B-GGUF
- Modelo base: https://huggingface.co/google/t5gemma-2-1b-1b
- Paper referenciado en los tags: arXiv:2612.13263 (no verificado en la información disponible)
