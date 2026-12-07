# Tsengel-mn/qwen2.5-7b-mongolian-v3

## Resumen

Qwen2.5-7B Mongolian v3 es un ajuste fino del modelo Qwen2.5-7B-Instruct de Alibaba, desarrollado por el usuario independiente Tsengel-mn, orientado a mejorar el rendimiento en mongol. El modelo parte de la base instruct de 7.615.616.512 parámetros y se entrena en dos etapas: un ajuste supervisado (SFT) sobre 43.324 instrucciones en formato ChatML, seguido de una alineación DPO con parámetro beta de 0,2 y tasa de aprendizaje de 5e-6.

La propuesta del autor es ofrecer un modelo "soberano" para mongol que corrija problemas específicos del idioma, como la mezcla de alfabetos cirílico y latino en la generación, mediante una alineación DPO controlada. El resultado se distribuye tanto como adaptadores LoRA PEFT (SFT y DPO, 170 MB cada uno) como en un GGUF cuantizado Q4_K_M de 4,7 GB listo para Ollama y llama.cpp, lo que facilita su despliegue en hardware de consumo.

Es relevante porque cubre un hueco poco atendido: los modelos multilingües grandes suelen tener un rendimiento limitado en mongol, y este ajuste reporta mejoras medibles en una batería de gramática de 120 preguntas, pasando de un 22,5 % en la variante de 3B a alrededor del 41 % en la de 7B. La licencia GPL-3.0, eso sí, condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido; teoricamente admite el resto de cuantizaciones de llama.cpp al derivar de Qwen2.5 |
| Idiomas soportados | mn (mongol), en (ingles) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen2.5-7B-Instruct mediante PEFT/LoRA en dos etapas. La primera etapa es un SFT sobre 43.324 instrucciones en formato ChatML, con una pérdida de evaluación de 0,2819 y una precisión de tokens de validación del 92,83 %. La segunda etapa aplica DPO con tasa de aprendizaje 5e-6 y beta 0,2, alcanzando un 100 % de precisión de recompensa y un margen de +12,92, con el objetivo declarado de eliminar la contaminación entre alfabetos (cirílico y latino) en la generación.

Los artefactos publicados incluyen los adaptadores LoRA de ambas etapas (170 MB cada uno), el GGUF cuantizado Q4_K_M (4,7 GB) y un Modelfile con la plantilla ChatML y el system prompt para Ollama. No se detalla en la información disponible la composición exacta del dataset de instrucciones ni el volumen de tokens de entrenamiento más allá del número de ejemplos.

## Capacidades

- Generación de texto conversacional en mongol e inglés, con plantilla ChatML.
- Traducción trilingüe (evaluada en la suite `trilingual_translation`).
- Manejo de gramática mongol: desambiguación de converbos, ortografía clásica y sincope cirílica, según la batería de evaluación del autor.
- Alineación DPO orientada a evitar la mezcla de alfabetos cirílico/latino.
- Soporte de despliegue en Ollama y llama.cpp mediante GGUF Q4_K_M.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso como adaptador PEFT sobre Qwen2.5-7B-Instruct.
- Capacidades heredadas de la base Qwen2.5-7B-Instruct (código, matemáticas, tool calling) no verificadas específicamente tras el ajuste.

## Casos de uso

- Traducción mongol-inglés en entornos editoriales o administrativos: el modelo reporta un 63,3 % en la suite de traducción trilingüe, útil como asistente de primera pasada con revisión humana.
- Atención al cliente en mongol: despliegue del GGUF Q4_K_M en Ollama para chatbots conversacionales multi-turno con plantilla ChatML.
- Corrección ortográfica y gramatical de textos mongoles: la mejora en ortografía clásica (36,7 % frente a 13,3 % en la variante 3B) lo hace adecuado como herramienta de revisión asistida.
- Investigación lingüística sobre gramática mongol: permite experimentar con desambiguación de converbos y sincope cirílica sobre una base reproducible con adaptadores LoRA.
- Prototipado rápido en hardware de consumo: el GGUF de 4,7 GB cabe en GPUs con 8 GB de VRAM, lo que facilita demos y pruebas locales sin infraestructura dedicada.
- Ajuste adicional específico de dominio: al publicarse los adaptadores SFT y DPO por separado, un equipo puede continuar el entrenamiento sobre su propio corpus mongol partiendo de estas etapas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la batería estratificada de 120 preguntas de gramática mongol (30 por suite):

| Suite | Qwen2.5-3B v3.0 | Qwen2.5-7B v3.0 SFT | Qwen2.5-7B v3.0 DPO |
|---|---|---|---|
| `trilingual_translation` | 20,0 % | 63,3 % | 63,3 % |
| `converb_disambiguation` | 23,3 % | 40,0 % | 36,7 % |
| `classical_orthography` | 13,3 % | 30,0 % | 36,7 % |
| `cyrillic_syncope` | 33,3 % | 33,3 % | 26,7 % |
| **Overall (120 preguntas)** | 22,5 % | 41,7 % | 40,8 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de la tabla proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: unos 5-6 GB para el GGUF Q4_K_M de 4,7 GB; en FP16 el modelo completo requiere alrededor de 15-16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para el GGUF; A100 o H100 para inferencia en FP16 o servicio concurrente.
- Cabe en GPU de consumo: sí, con el GGUF Q4_K_M en tarjetas de 8 GB o más.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp, y servidores compatibles con safetensors/PEFT como vLLM o TGI cargando la base más el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B Mongolian v3 | 7,6 B | no disponible | Ajuste mongol (SFT + DPO) | GPL-3.0 | Hugging Face, GGUF y LoRA |
| Qwen2.5-7B-Instruct (base) | 7,6 B | no disponible | Multilingüe general | Apache-2.0 (según modelo original) | Hugging Face |
| Qwen2.5-3B Mongolian v3 | ~3 B | no disponible | Ajuste mongol, variante pequeña | GPL-3.0 | Hugging Face (referenciado en benchmarks) |

La comparación con otros ajustes específicos de mongol no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con productos comerciales cerrados; revisar antes de uso en producción.
- El rendimiento global en gramática mongol ronda el 41 %, lo que deja un margen amplio de error y exige supervisión humana en tareas sensibles.
- El DPO mejora ortografía clásica pero empeora ligeramente desambiguación de converbos y sincope cirílica respecto al SFT, según los propios datos del autor.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en dominios no cubiertos por las 43.324 instrucciones de entrenamiento.
- Idiomas limitados a mongol e inglés; el comportamiento en castellano u otras lenguas no está evaluado.
- Los benchmarks son internos, de 120 preguntas y no verificados de forma independiente; la muestra es pequeña.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni historial de uso.
- Las capacidades heredadas de Qwen2.5 (tool calling, código, matemáticas) pueden haberse degradado tras el ajuste y no se han evaluado de forma específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsengel-mn/qwen2.5-7b-mongolian-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
