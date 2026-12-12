# Qtensor/gemma-4-e2b-it-qtensor

## Resumen

Gemma-4-E2B-it-qtensor es una versión comprimida y cuantizada del modelo google/gemma-4-E2B-it, publicada por el usuario Qtensor en Hugging Face. Se distribuye como un checkpoint de 8 bits con un formato propietario denominado qtensor_gemma4, pensado para despliegue en entornos edge y con requisitos de memoria reducidos. El modelo conserva la naturaleza conversacional e instructiva del modelo base de Google, e incorpora capacidades de razonamiento declaradas en sus etiquetas.

El checkpoint cuenta con 4.582.628.643 parámetros reales según los pesos en safetensors, lo que lo sitúa en la gama de modelos pequeños y medianos aptos para hardware de consumo. El repositorio ocupa 6,8 GB, coherente con una cuantización de 8 bits. La arquitectura subyacente corresponde a la familia Gemma 4 de Google, aunque la model card no detalla la composición exacta del transformer ni la longitud de contexto soportada.

La relevancia de esta ficha radica en que se trata de una compresión de terceros sobre un modelo base reciente, con licencia dual propia (qtensor-dual-license) distinta de la del modelo original, y con acceso restringido que exige aceptar condiciones en Hugging Face. Es un caso típico de redistribución cuantizada que conviene evaluar con cautela por la falta de documentación pública sobre el proceso de compresión y sobre los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles no disponibles) |
| Parametros totales | 4.582.628.643 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato qtensor_gemma4) |
| Idiomas soportados | ingles declarado en tags; resto no disponible |
| Licencia | qtensor-dual-license |
| Formato de pesos | safetensors (custom_code, transformers) |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E2B-it, un modelo instructivo de la familia Gemma 4 de Google. La información disponible no detalla la arquitectura interna (número de capas, dimensiones de atención, uso de atención lineal o decodificación especulativa), ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron fases de RLHF o DPO. Las etiquetas indican la presencia de capacidades de razonamiento, pero no se especifica si existe un modo de pensamiento explícito ni cómo se activa.

La innovación principal de esta publicación es la compresión: el autor aplica un esquema de cuantización de 8 bits con un formato propio (qtensor_gemma4) que requiere código personalizado (custom_code) para cargarse en transformers. No se documenta la metodología de cuantización (si es post-entrenamiento, con calibración, o con corrección de errores), lo que impide evaluar la degradación esperada respecto al modelo base. Tampoco se indica si el proceso preserva el tokenizador y la configuración originales de Gemma 4.

## Capacidades

- Generación de texto conversacional en modo instructivo, heredado del modelo base.
- Razonamiento declarado en las etiquetas del repositorio; no se especifica el mecanismo.
- Capacidades multilingües: solo el inglés aparece declarado explícitamente; el resto no está confirmado.
- Soporte de tool calling y function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades de visión o audio: no disponibles.
- Modo de pensamiento explícito: no disponible.

## Casos de uso

- Asistente conversacional en local para equipos de desarrollo: el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo gracias a su cuantización de 8 bits y sus 4,58 mil millones de parámetros, sirviendo como banco de pruebas para prototipos de chat sin depender de APIs externas.
- Generación de texto en dispositivos edge: el formato comprimido y el tamaño del repositorio (6,8 GB) permiten desplegarlo en entornos con memoria limitada, como mini-PC o portátiles con GPU integrada, para tareas de resumen o redacción.
- Evaluación de pipelines de cuantización: investigadores interesados en comparar la calidad de un checkpoint de 8 bits frente al modelo base pueden usar esta publicación como caso de estudio, siempre que acepten las condiciones de acceso.
- Prototipado de aplicaciones de razonamiento: si el modo de razonamiento funciona según lo declarado, podría emplearse para tareas de clasificación, extracción de entidades o resolución de problemas sencillos en inglés.
- Filtrado y moderación de contenido en inglés: con un contexto conversacional, puede clasificar o reformular textos en pipelines de preprocesamiento.
- Base para fine-tuning ligero: al estar en formato transformers con safetensors, es candidato a ajuste con LoRA o QLoRA en hardware modesto, aunque la licencia dual debe revisarse antes de cualquier uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en 8 bits para los pesos, más overhead de activaciones y caché KV (no cuantificado en la información).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: transformers con custom_code (requerido por el formato qtensor_gemma4). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qtensor/gemma-4-e2b-it-qtensor | 4,58 B | no disponible | qtensor-dual-license | Gated en HF |
| google/gemma-4-E2B-it (base) | no disponible en esta ficha | no disponible | licencia Gemma de Google | HF |
| Alternativas de ~4-8 B cuantizadas | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativo entre esta versión cuantizada y el modelo base ni con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia dual propia (qtensor-dual-license) distinta de la del modelo base; es imprescindible revisar los términos antes de cualquier uso comercial, ya que pueden imponer restricciones adicionales a las de Google.
- La cuantización de 8 bits puede degradar la calidad respecto al modelo base; no se documenta la metodología ni la pérdida medida.
- Requiere custom_code para cargarse en transformers, lo que limita la portabilidad a otros runtimes y aumenta el riesgo de incompatibilidades.
- Idiomas: solo el inglés está declarado; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos generativos de este tamaño, agravado por la falta de benchmarks publicados.
- Sesgos: no documentados por el autor; se heredan los del modelo base de Google.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con documentos largos.
- Repositorio con pocas descargas (43) y sin likes, lo que sugiere escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
