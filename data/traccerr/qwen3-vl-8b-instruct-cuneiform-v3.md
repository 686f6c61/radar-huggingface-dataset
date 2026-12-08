# TRACCERR/Qwen3-VL-8B-Instruct-Cuneiform-v3

## Resumen

Qwen3-VL-8B-Instruct-Cuneiform-v3 es un ajuste fino mediante LoRA del modelo vision-lenguaje Qwen3-VL-8B-Instruct, desarrollado por el usuario TRACCERR y especializado en escritura cuneiforme sumeria. El modelo parte de la versión cuantizada a 4 bits de Unsloth y se entrena con QLoRA sobre el dataset Sumtables-Cuneiform-Full-Fable5-Remaster, orientado a tareas de OCR de tablillas, transliteración y traducción de textos cuneiformes. Resuelve un nicho muy concreto: la digitalización y comprensión automatizada de documentación asiriológica, donde los modelos generalistas rinden de forma deficiente por la escasez de datos y la complejidad gráfica de los signos.

El modelo conserva la arquitectura del Qwen3-VL original (transformer multimodal con codificador visual y decodificador de lenguaje), con aproximadamente 8.190 millones de parámetros totales según los pesos safetensors publicados. El ajuste se distribuye como adaptador PEFT (LoRA) más pesos fusionados y versiones GGUF con matriz de importancia (imatrix), lo que facilita su despliegue tanto en entornos de investigación como en hardware de consumo.

Su relevancia actual radica en que aplica un modelo de última generación a un dominio con poquísimos recursos anotados, y lo hace publicando artefactos listos para inferencia (GGUF, safetensors, endpoints compatibles). La licencia es propia (traccerr-tful-1.1) y el acceso está restringido, por lo que su uso requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen3-VL), ajuste LoRA/QLoRA |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (incluye variante con imatrix); base entrenada en bnb-4bit |
| Idiomas soportados | en, sux (sumerio) |
| Licencia | traccerr-tful-1.1 (acceso restringido/gated) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF |
| Modelo base | unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit |
| Libreria | peft |
| Tamano del repo | 42.7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por adaptadores LoRA sobre Qwen3-VL-8B-Instruct, un transformer multimodal que combina un codificador de visión con un decodificador de lenguaje de ~8B parámetros. El entrenamiento se realizó con QLoRA (la base ya estaba cuantizada a 4 bits mediante Unsloth), lo que permite ajustar el modelo con requisitos de memoria reducidos. La técnica de adaptación es PEFT/LoRA, y los pesos se publican tanto como adaptador como en formato GGUF, incluyendo una variante con matriz de importancia (imatrix) para cuantización de mayor calidad.

El dataset de entrenamiento es Sumtables-Cuneiform-Full-Fable5-Remaster, un corpus propio del autor orientado a tablillas cuneiformes sumerias. No se dispone en la información proporcionada del número de tokens, la composición detallada del dataset ni de si se aplicaron fases de RLHF o DPO. La innovación principal es la especialización de un VLM generalista en un dominio epigráfico muy específico mediante adaptación de bajo rango, preservando las capacidades del modelo base.

## Capacidades

- Reconocimiento óptico (OCR) de signos cuneiformes en imágenes de tablillas.
- Transliteración de escritura cuneiforme sumeria.
- Traducción entre sumerio (sux) e inglés (en).
- Generación de texto y descripciones a partir de imágenes (image-text-to-text).
- Conversación multi-turno en el dominio asiriológico.
- Razonamiento visual sobre documentos históricos y tablillas.
- Soporte de tool calling y function calling heredado del modelo base Qwen3-VL (no verificado específicamente tras el ajuste).
- Capacidades multilingües limitadas a inglés y sumerio según la model card.

## Casos de uso

- Digitalización de archivos de tablillas: el modelo procesa imágenes de tablillas y devuelve transliteraciones, lo que acelera la catalogación de colecciones museísticas.
- Traducción asistida de textos sumerios: investigadores pueden obtener borradores de traducción al inglés para revisión posterior por especialistas.
- Investigación asiriológica: generación de descripciones y metadatos a partir de fotografías de tablillas para bases de datos académicas.
- Docencia y divulgación: explicación conversacional de signos y textos cuneiformes en entornos educativos.
- Enriquecimiento de corpus: extracción automática de texto de imágenes para alimentar corpus lingüísticos del sumerio.
- Verificación cruzada de transliteraciones: comparación entre lecturas propuestas y salidas del modelo como apoyo a la revisión humana.
- Prototipado de pipelines de patrimonio cultural: integración en flujos de digitalización con OCR especializado donde los modelos generalistas fallan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~16-18 GB en FP16 para los 8.190 millones de parámetros; ~6-8 GB en cuantización GGUF de 4 bits.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o inferencia en precisión completa; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando GGUF Q4 con imatrix.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM/TGI para safetensors; PEFT para cargar el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Cuneiform-v3 | 8.19B | no disponible | Cuneiforme sumerio | traccerr-tful-1.1 | Restringido |
| Qwen3-VL-8B-Instruct (base) | ~8B | no disponible | Vision-lenguaje general | Qwen | Abierto |
| Modelos OCR generalistas (p. ej. TrOCR) | variable | no aplica | OCR de texto moderno | variable | Abierto |

La comparación directa con alternativas especializadas en cuneiforme no está disponible en la información proporcionada; el modelo base Qwen3-VL-8B-Instruct es la referencia natural, del que este ajuste hereda arquitectura y capacidades generales.

## Limitaciones y advertencias

- Dominio muy restringido: su rendimiento fuera de la asiriología y el sumerio probablemente sea inferior al del modelo base.
- Riesgo de alucinación en transliteraciones y traducciones de signos ambiguos o dañados.
- Idiomas limitados a inglés y sumerio según la model card.
- Licencia propia (traccerr-tful-1.1) con acceso restringido: es necesario aceptar condiciones y revisar los términos para uso comercial.
- Dataset de entrenamiento propio y de tamaño no documentado, lo que dificulta evaluar sesgos y cobertura.
- No se han publicado benchmarks que permitan validar su calidad frente a especialistas humanos.
- El ajuste parte de una base cuantizada a 4 bits, lo que puede introducir pérdida de precisión respecto al modelo original en FP16.

## Enlaces

- Hugging Face: https://huggingface.co/TRACCERR/Qwen3-VL-8B-Instruct-Cuneiform-v3
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/TRACCERR/Sumtables-Cuneiform-Full-Fable5-Remaster
