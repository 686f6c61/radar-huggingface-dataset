# RicardoEstep/RPBizkit-v6-12B

## Resumen

RPBizkit-v6-12B es un modelo de lenguaje de 12.247.782.400 parametros creado por el usuario RicardoEstep mediante fusion de modelos (model merging) con Mergekit. No se trata de un modelo entrenado desde cero, sino de un "merge" experimental que combina diecinueve modelos derivados de Mistral-Nemo-12B, en su mayoria orientados a roleplay (RP) sin censura y a generacion creativa. El autor lo presenta como una solucion al "Beige Effect" detectado en su version v5, un fenomeno por el cual el modelo fusionado perdia voz propia y creatividad.

La construccion se organiza en tres bloques: un "Intelligence Core" fusionado con Karcher-Mean (8 modelos), un "Narrative Core" fusionado con DARE TIES (5 modelos) y un "Dark Style Core" fusionado tambien con DARE TIES (5 modelos), combinados posteriormente mediante un script Python propio. El resultado hereda la arquitectura Mistral-Nemo, con 12B parametros y una ventana de contexto nominal de 128.000 tokens (aunque no confirmada en la model card).

Es relevante en el ecosistema de modelos comunitarios de roleplay y escritura creativa sin filtros, no como modelo de proposito general ni para tareas de codigo o razonamiento tecnico. Su licencia no esta declarada y la model card advierte explicitamente de contenido no apto para todas las audiencias. El propio autor ha publicado una version posterior (v7) y recomienda la v6 si no se quiere usar la ultima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-Nemo-12B) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-Nemo soporta 128.000 tokens, no confirmado para este merge) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo no incluye GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado: es el resultado de una fusion por combinacion de pesos de diecinueve checkpoints derivados de Mistral-Nemo-12B. La arquitectura subyacente es, por tanto, la de Mistral-Nemo: un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention) y RoPE, disenado originalmente por Mistral AI y NVIDIA. Al conservar la misma topologia, los pesos fusionados son compatibles con la tokenizer de Mistral-Nemo (el autor indica `tokenizer: source: union` en las tres configuraciones de merge).

El proceso se divide en tres fases. La primera, "Intelligence Core", aplica Karcher-Mean con `karcher_steps: 96`, `tolerance: 1e-8` y normalizacion, tomando DreadPoor/Krix-12B-Model_Stock como base y combinando ocho modelos (red-teamer, Ohashi-NeMo, UnslopNemo, Human-Like, FusionEngine, shisa-v2, Himeyuri y el propio Krix). La segunda, "Narrative Core", aplica DARE TIES con pesos ponderados (0.4 para ArliAI RPMax, 0.3 para MN-12b-RP-Ink, 0.2 para Wayfarer-2, 0.07 para Violet-Lotus y 0.03 para Impish Bloodmoon) y densidades decrecientes (1.0, 0.95, 0.9, 0.85, 0.8). La tercera, "Dark Style Core", aplica DARE TIES sobre DavidAU/MN-GRAND-Gutenberg-Lyra4-Lyra-12B-DARKNESS (peso 0.35) junto con Bigger-Body, Nera_Noctis, Forgotten-Safeword y Gilded-Arsenic. La model card se trunca antes de detallar la configuracion completa de esta tercera fase ni el script Python de combinacion final. No se documenta ningun proceso de RLHF, DPO ni fine-tuning adicional sobre el merge.

## Capacidades

- Generacion de texto creativo y narrativo: el modelo esta disenado especificamente para roleplay, ficcion y escritura de estilo libre, segun la composicion de sus modelos fuente.
- Roleplay multi-turno sin censura: la mayoria de los checkpoints fusionados son variantes "uncensored" o "abliterated" de Mistral-Nemo, por lo que el modelo evita rechazos en contenido adulto o sensible.
- Estilo narrativo con "voz propia": el autor afirma que la v6 corrige el "Beige Effect" de la v5, recuperando iniciativa y creatividad en las respuestas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no es una capacidad declarada por el autor.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Escritura creativa asistida: el modelo puede generar relatos, dialogos y descripciones con estilo marcado gracias a la mezcla de checkpoints narrativos (Narrative Core y Dark Style Core), adecuado para autores que buscan borradores con voz propia.
- Roleplay conversacional sin restricciones: los checkpoints fuente estan orientados a personajes y escenarios adultos; el modelo mantiene coherencia de personaje en conversaciones multi-turno dentro de su ventana de contexto.
- Generacion de ficcion interactiva: integrable en motores de aventuras de texto o juegos de rol por turnos, donde la creatividad y la ausencia de filtros son requisitos.
- Prototipado de personajes para videojuegos o narrativa transmedia: permite generar variantes de dialogo y personalidad rapidamente sin coste de entrenamiento adicional.
- Investigacion sobre model merging: sirve como caso de estudio de fusiones Karcher-Mean y DARE TIES a escala 12B, util para quienes estudian tecnicas de composicion de pesos.
- Experimentacion con modelos sin censura en entornos controlados: util para investigadores que analizan el comportamiento de modelos abliterated y sus sesgos, siempre en contextos de evaluacion etica y aislada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24,5 GB solo para los pesos, mas overhead de KV cache; se recomienda al menos 32 GB de VRAM para contexto corto y 48 GB o mas para contexto largo.
- Cuantizacion a 8 bits: entorno a 12-13 GB, apta para RTX 3090, RTX 4090 o A6000.
- Cuantizacion a 4 bits (GGUF Q4_K_M): entorno a 7-8 GB, apta para RTX 4070, RTX 4060 Ti 16 GB o incluso GPUs de 8 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100, L40S para bfloat16 sin cuantizar; RTX 4090 y A6000 para 8 bits; RTX 4070 Ti o superiores para 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion 8 bits o 4 bits, y en GPUs de 16 GB con 4 bits.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM y TGI (el repo incluye el tag text-generation-inference y endpoints_compatible), llama.cpp/Ollama tras conversion a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RPBizkit-v6-12B | 12,25B | no confirmado (base 128k) | Merge RP sin censura | no disponible | Hugging Face |
| Mistral-Nemo-12B (base) | 12B | 128k | Proposito general | Apache 2.0 | Hugging Face |
| ArliAI/Mistral-Nemo-12B-ArliAI-RPMax-v1.2 | 12B | 128k | Roleplay sin censura | no disponible | Hugging Face |
| TheDrummer/UnslopNemo-12B-v4.1 | 12B | 128k | Roleplay estilizado | no disponible | Hugging Face |

La comparativa se limita a los modelos fuente documentados; no se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: el tag `not-for-all-audiences` y la composicion con modelos abliterated implican que el modelo puede generar contenido adulto, violento o sensible sin filtros.
- Riesgo de alucinacion: al ser un merge de modelos de roleplay, no esta optimizado para precision factual; no debe usarse como fuente de informacion verificada.
- Licencia no declarada: la ausencia de licencia explicita impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no se garantiza un rendimiento multilingue equilibrado; el comportamiento fuera del ingles (idioma dominante en los checkpoints fuente) es incierto.
- Contexto no confirmado: aunque el modelo base soporta 128k tokens, el merge no documenta haber preservado esa ventana; conviene validar empiricamente.
- Modelo experimental y efimero: el autor publica versiones sucesivas (v5, v6, v7) y recomienda la v6 solo por estabilidad; no hay garantia de mantenimiento ni soporte.
- Sesgos heredados: al combinar checkpoints de roleplay sin censura, el modelo puede reproducir sesgos de genero, raza o estereotipos presentes en los datos originales de Mistral-Nemo y en los fine-tunings comunitarios.
- Sin benchmarks: no hay evaluaciones publicadas que permitan comparar su calidad objetivamente frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/RicardoEstep/RPBizkit-v6-12B
- Version posterior: https://huggingface.co/RicardoEstep/RPBizkit-v7-12B
- Mergekit (repositorio): https://github.com/cg123/mergekit
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
- Media de Karcher (Wikipedia): https://en.wikipedia.org/wiki/Karcher_mean
- Modelo base principal: https://huggingface.co/DreadPoor/Krix-12B-Model_Stock
- Mistral-Nemo (modelo original): https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
