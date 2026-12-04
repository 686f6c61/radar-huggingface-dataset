# xl-24/gemma4-31b-atc-finetune-32-64-v4-merged-16bit

## Resumen

`xl-24/gemma4-31b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (fine-tune) del modelo multimodal Gemma 4 de 31B de parámetros publicado por Google, en su variante instruct (`gemma-4-31B-it`). El autor del ajuste es el usuario `xl-24`, que lo ha entrenado partiendo de la versión cuantizada a 4 bits de Unsloth (`unsloth/gemma-4-31B-it-unsloth-bnb-4bit`) y ha fusionado los adaptadores resultantes en pesos de 16 bits (`merged-16bit`). El pipeline declarado es `image-text-to-text`, lo que indica que conserva la capacidad multimodal de entrada de imagen del modelo base.

El modelo no resuelve un problema general nuevo: es un fine-tune de dominio específico, presumiblemente orientado a control de tráfico aéreo (ATC, por las siglas en el nombre) sobre un tramo de contexto de 32-64K. La model card es mínima y no documenta dataset, hiperparámetros ni evaluación, por lo que la mayor parte de las especificaciones técnicas deben inferirse del modelo base y del propio repositorio.

Su relevancia es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0, con pesos en safetensors y compatible con Transformers. Resulta útil como ejemplo de fine-tune multimodal de 31B sobre Gemma 4, pero no como modelo de referencia para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), según modelo base; detalles no disponibles en la model card |
| Parametros totales | 31.273.088.876 (31,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado sobre tramos de 32-64K según el nombre del repositorio; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Pesos publicados en 16 bits (merged-16bit); el base se distribuye en 4 bits (bnb-4bit); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (`en`) declarado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante instruct de 31B, un transformer denso con capacidad de entrada de imagen y texto (pipeline `image-text-to-text`). El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según declara el autor, partiendo de la versión `unsloth/gemma-4-31B-it-unsloth-bnb-4bit`, es decir, una cuantización de 4 bits del modelo instruct original. Los adaptadores resultantes se fusionaron posteriormente en pesos de 16 bits, de ahí el sufijo `merged-16bit` y el tamaño del repositorio (62,6 GB).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, ni si se aplicaron técnicas de RLHF o DPO adicionales. El nombre del repositorio sugiere un entrenamiento sobre secuencias de 32 a 64K tokens y un dominio de aplicación de control de tráfico aéreo (ATC), pero la model card no lo confirma ni detalla la innovación técnica alguna más allá del uso de Unsloth para acelerar el entrenamiento (el autor afirma "2x faster").

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct base.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), presumiblemente con capacidad de descripción y razonamiento sobre imágenes.
- Razonamiento y respuesta a instrucciones propias de un modelo instruct de 31B.
- Soporte de tool calling y function calling: no confirmado en la model card; depende del modelo base y no está documentado en este fine-tune.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre fine-tuning multimodal de gran tamaño: sirve como referencia reproducible de un pipeline Unsloth + TRL sobre Gemma 4 31B con fusión de adaptadores a 16 bits, útil para equipos que quieran replicar el flujo.
- Procesamiento de documentación técnica aeronáutica: con contexto de 32-64K podría ingerir manuales o procedimientos extensos y responder preguntas sobre ellos, aunque requiere validación específica del dominio.
- Análisis de capturas o diagramas en entornos de formación: al aceptar imagen y texto, podría describir paneles de instrumentos o esquemas en material didáctico, siempre con supervisión humana.
- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno con contexto largo, adecuado para pruebas internas antes de elegir un modelo de producción.
- Extracción de información de documentos largos con apoyo visual: combinación de texto extenso e imágenes en un mismo prompt para tareas de resumen o clasificación.
- Base para nuevos fine-tunes de dominio: al estar publicado en 16 bits y con licencia Apache 2.0, puede servir como punto de partida para ajustes posteriores en otras verticales.
- Evaluación comparativa de fine-tunes sobre Gemma 4: útil en estudios internos que midan el efecto del ajuste frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: en torno a 62-65 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 32-35 GB; en 4 bits (GGUF/AWQ/GPTQ), en torno a 16-20 GB, aunque estas cuantizaciones no están publicadas en el repositorio.
- GPU recomendadas: A100 80GB, H100 80GB o dos GPU de 48 GB en paralelo para la versión de 16 bits; una RTX 4090 de 24 GB no es suficiente en 16 bits, pero podría alojar una cuantización a 4 bits con contexto reducido.
- Cabe en GPU de consumo: solo con cuantización agresiva (4 bits) y contexto limitado; no en la versión publicada de 16 bits.
- Opciones de despliegue: vLLM y TGI para la versión de 16 bits en hardware profesional; llama.cpp u Ollama requerirían convertir los pesos a GGUF, no incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xl-24/gemma4-31b-atc-finetune-32-64-v4-merged-16bit | 31,3B | 32-64K (entrenamiento) | Sí (imagen-texto) | Apache 2.0 | Hugging Face, 0 descargas |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit (base) | 31,3B | No disponible | Sí | Apache 2.0 | Hugging Face |
| Gemma 4 31B-it (original de Google) | 31,3B | No disponible | Sí | Apache 2.0 | Hugging Face / Google |
| Fine-tunes de dominio sobre Gemma de ~30B | ~30B | Variable | Variable | Variable | Hugging Face |

La comparación con alternativas de la misma categoría (otros fine-tunes de dominio sobre Gemma 4 31B) no puede completarse con datos concretos porque no se dispone de benchmarks ni de especificaciones publicadas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los hiperparámetros ni los criterios de evaluación; no es posible verificar la calidad del ajuste sin evaluación propia.
- Riesgo de alucinación inherente a los modelos de 31B, especialmente en dominios especializados como el control de tráfico aéreo, donde los errores pueden ser críticos.
- Idioma limitado al inglés según la etiqueta declarada; el rendimiento en castellano no está garantizado.
- El contexto de 32-64K corresponde al entrenamiento, no necesariamente al máximo soportado en inferencia; conviene validar el comportamiento en los extremos de la ventana.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base de Google puede tener condiciones adicionales que deben revisarse antes de desplegarlo en producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- No se incluyen cuantizaciones GGUF ni otros formatos ligeros; desplegarlo en hardware de consumo requiere conversión manual.
- El nombre del repositorio sugiere un dominio específico (ATC) que no está confirmado en la documentación; no debe asumirse que el modelo está especializado sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xl-24/gemma4-31b-atc-finetune-32-64-v4-merged-16bit
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
