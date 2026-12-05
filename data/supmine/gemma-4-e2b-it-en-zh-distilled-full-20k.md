# supmine/gemma-4-e2b-it-en-zh-distilled-full-20k

## Resumen

`supmine/gemma-4-e2b-it-en-zh-distilled-full-20k` es un modelo publicado en Hugging Face por el usuario supmine, derivado de la familia Gemma 4 (según el tag `gemma4`). El nombre indica que se trata de un ajuste o destilación del checkpoint instructivo `gemma-4-e2b-it` orientado a los idiomas inglés y chino (`en-zh`), con un conjunto de datos de destilación de 20.000 ejemplos (`full-20k`). No hay model card pública con detalles sobre el proceso de entrenamiento.

El repositorio contiene pesos en formato safetensors con 5.123.178.051 parámetros totales (aproximadamente 5,1 mil millones) y un tamaño de 46,7 GB, lo que sugiere pesos en precisión alta (posiblemente bf16 o fp32 junto con optimizador). El modelo tiene un uso muy limitado: 1 descarga y 0 likes en el momento de la consulta, y no se declara licencia ni idiomas en los metadatos.

Por la escasez de información pública, esta ficha se limita a los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no puede confirmarse. Es relevante para quien quiera evaluar variantes comunitarias de Gemma 4 con posible enfoque bilingüe inglés-chino, pero debe tratarse con cautela al no existir documentación técnica ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4`, presumiblemente transformer decoder-only de la familia Gemma 4) |
| Parametros totales | 5.123.178.051 (~5,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (el nombre sugiere inglés y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo. El tag `gemma4` y el nombre `gemma-4-e2b-it` indican que se parte de un checkpoint instructivo de la familia Gemma 4, pero no se confirma si es un transformer denso, un modelo con mezcla de expertos ni si incorpora innovaciones como atención lineal o decodificación especulativa. El sufijo `e2b` no está documentado en la información disponible.

El nombre `distilled-full-20k` sugiere un proceso de destilación sobre un conjunto de 20.000 ejemplos, presumiblemente bilingüe inglés-chino, pero no se detalla el dataset, el número de tokens de entrenamiento, la composición de los datos ni si hubo fases de RLHF o DPO. Tampoco se especifica el modelo profesor utilizado en la destilación ni la metodología (logit matching, KD sobre respuestas, etc.).

## Capacidades

- Generación de texto instructivo: heredada presumiblemente del checkpoint base `gemma-4-e2b-it`, aunque no hay documentación que lo confirme.
- Posible soporte bilingüe inglés-chino: el nombre del repositorio lo indica, pero no hay evaluación publicada.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Evaluación comparativa de variantes comunitarias de Gemma 4: útil para investigadores que quieran medir el impacto de un ajuste de destilación de 20.000 ejemplos frente al checkpoint original, siempre que se valide primero la calidad del modelo.
- Experimentación académica en destilación bilingüe inglés-chino: el modelo puede servir como punto de partida para estudiar cómo se comporta un fine-tuning de destilación sobre un modelo instructivo de ~5 B de parámetros.
- Prototipado de asistentes conversacionales en entornos de habla inglesa y china: si el ajuste ha preservado las capacidades del base, podría usarse para pruebas de concepto, aunque sin garantías de producción.
- Generación de texto en pipelines de investigación: integrable con librerías de transformers para tareas de generación condicionada en experimentos controlados.
- Base para nuevos fine-tunings: al estar en safetensors y con un tamaño manejable (~5 B), puede servir como punto de partida para ajustes posteriores en dominios específicos.
- Estudio de sesgos y alineación en modelos destilados: útil para analizar cómo la destilación afecta al comportamiento del modelo en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~5,1 B de parámetros, en bf16 se necesitan aproximadamente 10-11 GB solo para los pesos; en cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con margen.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantización de 8 bits, y en 8 GB en 4 bits, siempre que la arquitectura sea compatible con las herramientas de cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, sujetas a que la arquitectura Gemma 4 esté soportada por dichas herramientas en el momento de uso.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| supmine/gemma-4-e2b-it-en-zh-distilled-full-20k | ~5,1 B | no disponible | no disponible | Hugging Face (1 descarga) |
| Gemma 3 4B IT (referencia de familia previa) | ~4 B | 128k (según model card oficial de Gemma 3) | Gemma Terms of Use | Hugging Face, ampliamente disponible |
| Qwen2.5 3B Instruct | ~3 B | 32k | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | ~3 B | 128k | Llama 3.2 Community License | Hugging Face |

La comparación es orientativa: no hay datos de rendimiento del modelo evaluado y la información sobre Gemma 4 en el momento de la consulta es limitada. Los modelos alternativos se incluyen por tamaño y categoría, no por equivalencia funcional verificada.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación sobre entrenamiento, datos, evaluación ni uso previsto, lo que impide validar su calidad y comportamiento.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; además, al derivar presumiblemente de Gemma, podrían aplicar los términos de la familia Gemma.
- Idiomas no declarados en metadatos: el nombre sugiere inglés y chino, pero no hay confirmación oficial ni evaluación de calidad por idioma.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni evaluación, el riesgo es desconocido y potencialmente alto en dominios especializados.
- Sesgos: no evaluados; la destilación sobre un dataset de 20.000 ejemplos puede amplificar sesgos presentes en el profesor o en los datos.
- Contexto: no disponible; no se puede garantizar el soporte de ventanas largas.
- Madurez: 1 descarga y 0 likes indican un modelo sin validación comunitaria; no recomendable para producción sin evaluación exhaustiva.
- Compatibilidad: al ser un checkpoint safetensors de una arquitectura presumiblemente reciente, puede requerir versiones específicas de transformers o herramientas de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/supmine/gemma-4-e2b-it-en-zh-distilled-full-20k
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
