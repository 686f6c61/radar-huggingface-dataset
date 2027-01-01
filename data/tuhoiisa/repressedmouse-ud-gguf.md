# tuhoiisa/RepressedMouse-UD-GGUF

## Resumen

RepressedMouse-UD-GGUF es una suite de cuantizaciones GGUF mixtas de precisión dinámica (`UD-*`) con `imatrix`, publicada por tuhoiisa, del modelo Eas00000n/RepressedMouse. Este es a su vez un fine-tune de `google/gemma-4-12B-it`, creado con fines de personaje y conversación en chino e inglés. El repositorio resuelve el problema de desplegar un modelo multimodal de aproximadamente 11,9 mil millones de parámetros en hardware de consumo, ofreciendo variantes desde 2 hasta 8 bits con tamaños de entre 3,92 y 12,70 GiB.

El modelo conserva la capacidad `image-text-to-text` del modelo base mediante un proyector de visión separado (`mmproj-RepressedMouse-bf16.gguf`, 0,16 GiB) que se carga opcionalmente con `llama.cpp`. La publicación está pensada para ejecutarse en `llama.cpp`, LM Studio, Ollama y otros runtimes compatibles con GGUF, y se distribuye bajo licencia Apache 2.0.

El interés actual de esta ficha es práctico: permite evaluar rápidamente el coste en memoria y disco de cada cuantización y decidir qué variante encaja en una GPU determinada, además de conocer las limitaciones de un fine-tune orientado a personaje sobre arquitectura Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), fine-tune de `google/gemma-4-12B-it` con proyector de visión separado |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la documentacion; el ejemplo de `llama.cpp` usa `--ctx-size 16384` |
| Tipos de cuantizacion | GGUF UD-IQ2_M, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; proyector de visión en BF16 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`); repo de 55,3 GB con todas las variantes |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de `google/gemma-4-12B-it`. La parte vision-lenguaje se mantiene separada en un proyector `mmproj-RepressedMouse-bf16.gguf` que traduce la entrada de imagen a tokens consumibles por el modelo de lenguaje. No se documenta en la información disponible si el proyecto de visión fue reentrenado o congelado durante el fine-tune.

El fine-tune que convierte el modelo base en RepressedMouse está orientado a un personaje conversacional de estética anime y a conversaciones en chino, según las etiquetas de la model card (`persona`, `chinese`, `anime`, `conversational`). No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste por refuerzo como RLHF o DPO. La cuantización se ha realizado con perfiles dinámicos de Unsloth (`UD-v3.5`) y calibración mediante `imatrix`, lo que permite asignar mayor precisión a las capas más sensibles al error y menor a las menos críticas.

## Capacidades

- Generación de texto conversacional con un tono de personaje definido, orientado al rol y a la interacción multi-turno.
- Comprensión de imagen y texto (`image-text-to-text`) mediante el proyector de visión opcional.
- Capacidad multilingüe limitada a chino e inglés, con predominio del chino en las etiquetas de personaje.
- Conversación multi-turno con contexto gestionado por el runtime; el autor documenta un ejemplo con 16.384 tokens.
- Compatibilidad con `llama.cpp`, LM Studio, Ollama y otros motores GGUF.
- Soporte de plantillas de chat mediante `--jinja` en `llama.cpp`.
- No se documentan capacidades específicas de tool calling, razonamiento multi-paso o agentes.

## Casos de uso

- Despliegue local de un asistente conversacional de personaje: la cuantización UD-Q4_K_XL (6,86 GiB) permite ejecutar el modelo en GPUs de 8 a 12 GB con un equilibrio razonable entre fidelidad y rendimiento, lo que lo hace apto para aplicaciones de chat en escritorio sin servidor externo.
- Experimentos de evaluación de personajes: al tratarse de un fine-tune de rol, resulta útil para investigación sobre consistencia de persona y adquisición de sesgos estilísticos en modelos pequeños, comparando el comportamiento del original Gemma-4-12B-it con el del fine-tune.
- Aplicaciones de chat con entrada de imagen: el proyector BF16 (0,16 GiB) habilita descripción y discusión de imágenes en entornos de escritorio, por ejemplo para asistentes de accesibilidad o de análisis visual sencillo.
- Integración en pipelines de CI para verificación de cuantizaciones: las siete variantes permiten validar herramientas de cuantización `imatrix` y `UD` comprobando degradación a distintos niveles de precisión.
- Prototipado educativo y demos de `llama.cpp`: el ejemplo documentado con `llama-server` y `--ctx-size 16384` sirve como plantilla para desplegar modelos multimodales GGUF en local sin dependencias de nube.
- Evaluación de modelos abiertos en entornos con licencia permisiva: la licencia Apache 2.0 facilita su incorporación a productos comerciales cerrados, algo relevante frente a modelos con licencias de uso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según la variante GGUF elegida (tamaño de archivo más `mmproj` de 0,16 GiB y buffer de contexto):
  - UD-IQ2_M: ~4,2 GB de archivo, apto para GPUs de 6 GB o integradas con memoria compartida.
  - UD-IQ3_XXS: ~4,6 GB, cabe en 6 GB de VRAM según el autor.
  - UD-Q3_K_XL: ~6,0 GB.
  - UD-Q4_K_XL: ~7,4 GB, recomendado por el autor para 8–12 GB de VRAM.
  - UD-Q5_K_XL: ~8,6 GB.
  - UD-Q6_K_XL: ~10,7 GB.
  - UD-Q8_K_XL: ~13,6 GB.
- GPU recomendadas: no disponibles en la documentación; por tamaño, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para cuantizaciones altas; GPUs de datacenter (A100, H100) son innecesarias para estas cuantizaciones.
- Cabe en GPU de consumo: sí, desde GPUs de 6 GB (variantes IQ2/IQ3) hasta 16 GB o más (Q8).
- Opciones de despliegue: `llama.cpp` (documentado con `llama-server`), LM Studio, Ollama y otros runtimes GGUF compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|---|
| RepressedMouse-UD-GGUF | ~11,9 B | no disponible | zh, en | Apache 2.0 | Sí (`mmproj` opcional) | Fine-tune de personaje de gemma-4-12B-it, siete cuantizaciones UD |
| `google/gemma-4-12B-it` | ~12 B | no disponible | multilingüe (según el modelo base) | Gemma Terms (no especificado) | Sí | Modelo base instruct, sin afinado de personaje |
| `Eas00000n/RepressedMouse` | ~11,9 B | no disponible | zh, en | Apache 2.0 | Sí | Peso original en precisión completa; origen de estas cuantizaciones |
| Otras cuantizaciones GGUF de gemma-4-12B-it (por ejemplo, `unsloth` UD sin fine-tune) | ~12 B | no disponible | multilingüe | Apache 2.0 | Sí | Mismo esquema UD, sin adaptación de personaje |

No se conocen alternativas comparables con la misma orientación de personaje en chino; la comparativa se limita al modelo base y su versión sin cuantizar.

## Limitaciones y advertencias

- El fine-tune está especializado en un personaje concreto (`persona`, `anime`), por lo que puede presentar desviaciones de estilo o respuestas sesgadas hacia ese rol en cualquier uso conversacional.
- Modelo orientado principalmente al chino; la calidad en inglés y en especial en castellano no está garantizada y no se documenta.
- No se documentan evaluaciones de seguridad, sesgos ni tasas de alucinación, por lo que en producción conviene aplicar filtros y revisiones adicionales.
- La cuantización introduce pérdidas de calidad progresivas; las variantes IQ2_M e IQ3_XXS pueden degradar el razonamiento y la fidelidad especialmente.
- El proyector de visión debe cargarse opcionalmente; sin `--mmproj` el modelo opera solo texto.
- La licencia Apache 2.0 se aplica según el autor del repo, pero el modelo base declara que procede de `google/gemma-4-12B-it`; conviene verificar la compatibilidad de la licencia heredada antes de uso comercial.
- No hay benchmarks publicados; cualquier afirmación de rendimiento comparativo carece de respaldo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/RepressedMouse-UD-GGUF
- Modelo base original: https://huggingface.co/Eas00000n/RepressedMouse
- Arquitectura base: https://huggingface.co/google/gemma-4-12B-it
- Perfiles de cuantización dinámica: https://huggingface.co/unsloth
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
