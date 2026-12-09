# phtuananh-pro/GeographyChatbot-assets

## Resumen

FunnyGeography es un adaptador LoRA de tipo DPO acumulativo entrenado sobre el modelo base Qwen/Qwen3.5-2B-Base. Lo desarrolla el usuario phtuananh-pro como demostración educativa de un chatbot de geografía con tono humorístico. No se trata de un modelo autónomo ni de un modelo fusionado: requiere cargar el adaptador junto al modelo base en la revisión concreta indicada por el autor (`b1485b2fa6dfa1287294f269f5fb618e03d52d7c`) y usar el tokenizer y la plantilla de chat incluidas.

El objetivo del proyecto es ilustrar una cadena de entrenamiento completa (CPT → SFT → DPO) sobre un corpus de 194 entradas de países, con rango 16 y alpha 32, y servir de acompañamiento práctico a la guía Frontier Models. El chatbot responde a preguntas independientes en inglés, sin system prompt, con decodificación greedy y un máximo de 100 tokens generados.

Por su naturaleza (adaptador de 0,1 GB, sin descargas ni likes registrados, publicado en diciembre de 2026), se trata de un artefacto de demostración y no de un modelo listo para producción. Su relevancia es formativa: muestra cómo aplicar PEFT y DPO a un modelo pequeño de 2B para un dominio acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B-Base |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 16 y alpha 32; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (con matices sobre material CC BY-SA 4.0 de Wikipedia y datos CC0 de Wikidata) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B-Base, un transformer de 2B parámetros. El entrenamiento es acumulativo en tres fases: Continued Pre-Training (CPT), Supervised Fine-Tuning (SFT) y Direct Preference Optimization (DPO). El corpus cubre 194 entradas de países, presumiblemente derivadas de Wikipedia (CC BY-SA 4.0) y Wikidata (CC0), según la atribución de la model card. La configuración LoRA usa rango 16 y alpha 32.

El autor indica que el chatbot emplea preguntas independientes en inglés, sin system prompt, decodificación greedy y hasta 100 tokens generados. El repositorio incluye un archivo `release.json` que registra los hashes de los artefactos. La model card advierte que se omitió una comparación independiente del checkpoint final en la ejecución de entrenamiento registrada, por lo que las métricas de validación no equivalen a precisión factual.

## Capacidades

- Generación de texto conversacional en inglés sobre temática geográfica (datos de países).
- Tono humorístico inducido mediante DPO, orientado a respuestas informales.
- Respuesta a preguntas independientes de una sola ronda, sin necesidad de system prompt.
- Decodificación greedy con límite de 100 tokens, adecuada para respuestas cortas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Demostración educativa de un pipeline CPT → SFT → DPO: sirve para mostrar a estudiantes cómo se encadenan las fases de entrenamiento sobre un modelo pequeño de 2B con PEFT, usando el código del repositorio sampleLLM como referencia.
- Prototipo de chatbot temático de geografía: puede desplegarse en un Space de Hugging Face (como el enlace proporcionado) para responder preguntas básicas sobre países en inglés con un tono desenfadado.
- Banco de pruebas de adaptadores LoRA: útil para experimentar con carga de adaptadores, revisión fija del modelo base y verificación de hashes mediante `release.json`.
- Ejemplo de alineación con DPO en dominio acotado: permite estudiar cómo las preferencias modifican el estilo de respuesta (humor) sin reentrenar el modelo base.
- Material docente para evaluar riesgos de alucinación: su naturaleza de demostración lo hace apropiado para ejercicios sobre verificación factual y límites de los adaptadores pequeños.
- Pruebas de integración de PEFT en pipelines de inferencia: sirve para validar la carga del adaptador con la plantilla de chat incluida antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona métricas de validación del entrenamiento y advierte que estas no constituyen una medida de precisión factual.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base Qwen3.5-2B-Base requiere su propio espacio en memoria.
- VRAM estimada para el modelo base en precisión completa (FP16/BF16): aproximadamente 4-5 GB, más overhead de activaciones y contexto.
- VRAM estimada con cuantización de 4 bits (si se aplica al base): aproximadamente 1,5-2,5 GB.
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) en FP16; en 4 bits podría caber en GPUs de 8 GB.
- GPUs de datacenter como A100 o H100 no son necesarias para este tamaño, aunque permitirían mayor throughput por batching.
- Opciones de despliegue: carga directa con `peft` + `transformers`; integración con vLLM o TGI requeriría fusionar el adaptador o soportar adaptadores LoRA en el servidor; llama.cpp y Ollama requerirían conversión del adaptador a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FunnyGeography (este) | Adaptador LoRA sobre base de 2B | No disponible | Apache-2.0 (con matices CC BY-SA) | Hugging Face (adaptador) | Demostración educativa, solo inglés |
| Qwen/Qwen3.5-2B-Base | 2B | No disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste; propósito general |
| Adaptadores LoRA de dominio público (genéricos) | Variable | Variable | Variable | Hugging Face | No hay comparación directa documentada |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: debe cargarse con el modelo base en la revisión exacta indicada y con el tokenizer y plantilla de chat incluidos.
- Riesgo alto de alucinación: el autor advierte que puede inventar hechos geográficos.
- Puede repetir texto y producir humor inapropiado.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Las métricas de validación del entrenamiento no miden precisión factual; se omitió la comparación independiente del checkpoint final.
- Contexto y límites de longitud de entrada no documentados; el chatbot usa hasta 100 tokens de salida.
- La licencia Apache-2.0 se aplica a las contribuciones originales del adaptador; el material de Wikipedia (CC BY-SA 4.0) y Wikidata (CC0) conserva sus condiciones, y la aplicabilidad de ShareAlike a los pesos entrenados no está resuelta.
- No apto para uso en producción como referencia geográfica autoritativa ni actualizada.
- Sin descargas ni validación comunitaria en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/phtuananh-pro/GeographyChatbot-assets
- Demo (Space): https://huggingface.co/spaces/phtuananh-pro/FunnyGeography
- Repositorio de código y datos: https://github.com/phtuananh-pro/sampleLLM
- Guía de acompañamiento: https://frontiermodels.guide/
- Atribución y avisos de terceros: https://github.com/phtuananh-pro/sampleLLM/blob/main/THIRD_PARTY_LICENSES.md
- Manifiesto de fuentes de Wikipedia: https://github.com/phtuananh-pro/sampleLLM/blob/main/geography/knowledge/manifest.json
