# ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF-preview

## Resumen

Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF-preview es una cuantizacion GGUF publicada por el usuario ponzles a partir del modelo base Qwen/Qwen4-35B-A3B, un modelo de tipo Mixture of Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B del identificador). El autor indica que se trata de una variante "hermes-adapted" orientada a razonamiento, uso de agentes y eficiencia de tokens, con adaptadores de harness y entrenamiento mediante RL con GRPO y async-GRPO.

La relevancia de esta ficha radica en que ofrece una version cuantizada en Q6_K_XL lista para ejecutarse en llama.cpp y LM Studio, lo que reduce los requisitos de memoria frente a los pesos en precision completa y facilita el despliegue local de un modelo MoE de 35B con capacidad de razonamiento y agentes. El repositorio ocupa 30,5 GB y se distribuye bajo licencia Apache 2.0.

Se trata de una publicacion de terceros (no oficial de Qwen) con muy poca adopcion (526 descargas y 2 likes en el momento de la consulta) y marcada como "preview", por lo que debe evaluarse con cautela antes de usarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun etiquetas del modelo |
| Parametros totales | 35B (segun identificador Qwen4-35B-A3B) |
| Parametros activos | ~3B (segun identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 30,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Relacion con el modelo base | merge |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con capas de mezcla de expertos (MoE), con 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia por token mas cercano al de un modelo de 3B que al de uno denso de 35B. El autor etiqueta la variante como "hermes-adapted", con adaptadores de harness ("harness-adapter") y enfasis en eficiencia de tokens y razonamiento.

Segun las etiquetas de la model card, el ajuste se realizo mediante aprendizaje por refuerzo con GRPO y async-GRPO, tecnicas habituales para mejorar el razonamiento y el comportamiento agentico. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales. La cuantizacion Q6_K_XL es una variante de 6 bits de llama.cpp con mezcla de precisiones para preservar calidad en capas sensibles.

## Capacidades

- Generacion de texto en ingles y, presumiblemente, multilingue (idiomas no confirmados en la informacion disponible).
- Razonamiento y modo de pensamiento, segun las etiquetas "reasoning" del modelo.
- Soporte de agentes y razonamiento multi-paso, segun las etiquetas "agent" y "harness-adapter".
- Eficiencia de tokens ("token-efficiency"), orientada a reducir el consumo de tokens en tareas de razonamiento.
- Compatible con llama.cpp y LM Studio, lo que facilita su integracion en herramientas locales.
- No se confirma soporte explicito de tool calling, vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistente de razonamiento local: ejecutar el modelo en llama.cpp o LM Studio para tareas de analisis y resolucion de problemas en una estacion de trabajo con GPU de gama alta, aprovechando el bajo coste por token del MoE.
- Agentes autonomos en entornos controlados: usar las etiquetas de "agent" y "harness-adapter" para prototipar flujos multi-paso con llamadas a herramientas en local, sin depender de APIs externas.
- Generacion y revision de codigo en local: emplear el modelo como copiloto en un IDE o pipeline de CI/CD cuando la privacidad de los datos impida usar servicios en la nube.
- Procesamiento de documentos largos: si el contexto resulta suficiente (no confirmado), resumir y extraer informacion de informes tecnicos o contratos en local.
- Experimentacion en investigacion: servir como base para estudios de eficiencia de tokens y tecnicas de RL (GRPO/async-GRPO) en modelos MoE.
- Educacion y prototipado: permitir a desarrolladores probar un MoE de 35B en hardware de consumo con cuantizacion Q6_K_XL, algo inviable con pesos completos.
- Evaluacion comparativa de cuantizaciones: usar esta variante Q6_K_XL como referencia frente a otras cuantizaciones del mismo modelo base en pruebas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 30,5 GB, por lo que se requiere al menos ~32 GB de VRAM o memoria unificada para cargar los pesos completos en Q6_K_XL.
- GPU recomendadas: A100 40GB/80GB, H100, RTX 6000 Ada (48GB) o configuraciones con 32 GB o mas.
- GPU de consumo: cabe en RTX 5090 (32GB) de forma ajustada; en RTX 4090 (24GB) no cabe la cuantizacion Q6_K_XL completa, seria necesario una cuantizacion menor (Q4/Q5) o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp y LM Studio (segun las etiquetas del modelo); vLLM y TGI no estan confirmados para este GGUF.
- Latencia y throughput: no disponibles; al ser un MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF-preview | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion de terceros, preview |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo oficial de Qwen |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variantes Q4/Q5/Q6 de distintos autores |

## Limitaciones y advertencias

- Publicacion de terceros (ponzles), no oficial de Qwen; el autor no detalla el proceso de merge ni de adaptacion.
- Marcada como "preview": puede contener inestabilidades o cambios sin aviso.
- Adopcion muy baja (526 descargas, 2 likes), lo que reduce la validacion comunitaria.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas y longitud de contexto no confirmados; no asumir soporte multilingue amplio sin verificar.
- La cuantizacion Q6_K_XL puede degradar ligeramente la calidad frente a los pesos originales en tareas sensibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- El tamano de 30,5 GB limita su despliegue en GPU de consumo de 24 GB o menos.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
