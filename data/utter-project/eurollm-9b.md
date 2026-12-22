# utter-project/EuroLLM-9B

## Resumen

EuroLLM-9B es un modelo de lenguaje de gran escala desarrollado por utter-project, un consorcio europeo de investigacion, disenado para cubrir las 24 lenguas oficiales de la Union Europea y un conjunto amplio de idiomas adicionales (hasta 35 en total). El modelo resuelve el problema de la baja representacion de las lenguas europeas de menor recursos en los LLM dominantes, ofreciendo un rendimiento equilibrado entre idiomas de alto y bajo uso. Con 9.152.319.488 parametros, una arquitectura transformer tipo Llama y licencia Apache 2.0, se posiciona como una alternativa abierta y soberana para aplicaciones multilingues en Europa. Su relevancia actual radica en la combinacion de una licencia permisiva, un entrenamiento centrado en multilingueismo europeo y una ventana de contexto competitiva para su categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 9.152.319.488 (~9,15 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con cuantizacion estandar en safetensors/GGUF via conversiones de la comunidad) |
| Idiomas soportados | 35: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), compatible con transformers |

## Arquitectura y entrenamiento

EuroLLM-9B emplea una arquitectura transformer decoder-only de tipo Llama, con normalizacion RMSNorm, atencion con RoPE y activaciones SwiGLU, coherente con la familia de modelos Llama que aparece en sus metadatos. El modelo fue entrenado por el consorcio utter-project con un enfasis explicito en las 24 lenguas oficiales de la Union Europea, ampliando la cobertura a 35 idiomas que incluyen lenguas de bajo recursos como el irlandes, el maltes, el gallego o el croata, asi como idiomas extraeuropeos como chino, ruso, coreano, japones, arabe e hindi.

Los detalles concretos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. La ficha tecnica del autor referencia dos articulos de arXiv (2202.03799 y 2402.17733) que documentan el marco de trabajo y la metodologia del proyecto, pero sus contenidos no se detallan en los datos disponibles.

## Capacidades

- Generacion de texto en 35 idiomas, con especial cobertura de las 24 lenguas oficiales de la UE.
- Razonamiento general y comprension de contexto multilingue.
- Generacion de codigo y matematicas (capacidades esperadas en modelos de 9B, aunque no se detallan benchmarks especificos en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada.
- Capacidades multilingues: si, con cobertura de 35 idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- **Atencion al cliente multilingue en la UE**: el modelo puede gestionar conversaciones en cualquiera de las 24 lenguas oficiales de la Union Europea, lo que permite desplegar un unico modelo en lugar de uno por idioma para soporte automatizado en organismos publicos o empresas con presencia paneuropea.
- **Traduccion automatica y localizacion**: con 35 idiomas soportados, es adecuado para pipelines de traduccion entre lenguas europeas de alto y bajo recursos (por ejemplo, irlandes-espanol o maltes-aleman), donde los modelos dominantes suelen degradarse.
- **Generacion de codigo en entornos europeos**: al ser un modelo abierto con licencia Apache 2.0, puede integrarse en pipelines de CI/CD y asistentes de codigo sin restricciones de licencia derivadas de modelos propietarios.
- **Procesamiento de documentacion administrativa**: util para resumir, clasificar y extraer informacion de documentos oficiales multilingues en contextos regulatorios europeos, donde la soberania de datos y la licencia permisiva son requisitos.
- **Investigacion academica en PLN multilingue**: sirve como modelo base para fine-tuning en lenguas de bajos recursos, gracias a su licencia abierta y a su cobertura equilibrada de idiomas.
- **Sistemas de busqueda y RAG multilingue**: puede utilizarse como generador en arquitecturas de recuperacion aumentada sobre corpus multilingues, aprovechando su cobertura de 35 idiomas.
- **Asistentes educativos regionales**: adecuado para aplicaciones de tutoria en lenguas cooficiales o regionales europeas (catalan, gallego, croata, esloveno, etc.) donde los modelos comerciales tienen menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en precision completa (fp16/bf16) aproximadamente 18-19 GB; en cuantizacion 8 bits alrededor de 9-10 GB; en cuantizacion 4 bits alrededor de 5-6 GB.
- **GPU recomendadas**: A100 40GB, H100, L40S o A6000 para inferencia en precision completa y despliegues de produccion; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 para cuantizacion 8 bits.
- **Cabe en GPU de consumo**: si, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantizacion 4 bits.
- **Opciones de despliegue**: transformers (libreria nativa), text-generation-inference (TGI, etiqueta presente en los metadatos), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y endpoints compatibles (endpoints_compatible en metadatos).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuroLLM-9B | 9,15B | No disponible | 35 | Apache 2.0 | Hugging Face (gated) |
| Llama 3.1 8B | 8B | 128K | ~8 principales | Llama 3.1 Community | Hugging Face (gated) |
| Mistral 7B | 7,3B | 32K | Principalmente ingles | Apache 2.0 | Hugging Face |
| Gemma 2 9B | 9,2B | 8K | Multilingue amplio | Gemma Terms | Hugging Face (gated) |

EuroLLM-9B destaca frente a Llama 3.1 8B y Mistral 7B por su cobertura explicita de 35 idiomas, incluidas lenguas europeas de bajos recursos ausentes o debiles en esos modelos, y por su licencia Apache 2.0 sin restricciones de uso comercial derivadas. Frente a Gemma 2 9B, comparte tamano similar pero ofrece una licencia mas permisiva y un enfoque especifico en lenguas europeas. La longitud de contexto de EuroLLM-9B no esta disponible en la informacion proporcionada, por lo que no se puede comparar en ese eje.

## Limitaciones y advertencias

- **Acceso restringido**: el modelo es gated en Hugging Face y requiere aceptar condiciones antes de la descarga, lo que anade un paso administrativo a cualquier despliegue automatizado.
- **Riesgo de alucinacion**: como cualquier LLM de 9B, puede generar contenido factualmente incorrecto, especialmente en lenguas de bajos recursos donde los datos de entrenamiento son escasos.
- **Sesgos**: el entrenamiento centrado en lenguas europeas puede introducir sesgos culturales y de representacion; no se han publicado analisis de sesgo en la informacion disponible.
- **Longitud de contexto**: no confirmada en la informacion proporcionada, lo que limita la planificacion de casos de uso que requieran ventanas largas.
- **Capacidades de tool calling y agentes**: no confirmadas explicitamente, por lo que deben validarse antes de usarse en produccion.
- **Licencia Apache 2.0**: permisiva para uso comercial, pero el acceso gated implica obligaciones de aceptacion de condiciones que deben revisarse.
- **Idiomas extraeuropeos**: aunque se listan chino, ruso, coreano, japones, arabe e hindi, el enfasis del entrenamiento esta en lenguas europeas, por lo que el rendimiento en esos idiomas puede ser inferior al de modelos especializados.

## Enlaces

- Hugging Face: https://huggingface.co/utter-project/EuroLLM-9B
- Articulo arXiv 2202.03799: https://arxiv.org/abs/2202.03799
- Articulo arXiv 2402.17733: https://arxiv.org/abs/2402.17733
