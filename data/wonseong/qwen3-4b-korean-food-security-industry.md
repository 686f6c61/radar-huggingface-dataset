# Wonseong/qwen3-4b-korean-food-security-industry

## Resumen

El modelo `Wonseong/qwen3-4b-korean-food-security-industry` es un adaptador LoRA entrenado sobre la base cuantizada a 4 bits `mlx-community/Qwen3-4B-4bit`, orientado a la clasificación cross-sectorial de noticias coreanas en el ámbito de la investigación sobre seguridad alimentaria. Lo desarrolla el usuario Wonseong y se publica como adaptador MLX ejecutable localmente, no como modelo fusionado ni como endpoint alojado.

El problema que aborda es concreto: dado el título y el cuerpo de una noticia en coreano, asignar un código de industria primaria y un conjunto de sectores implicados dentro de una taxonomía cerrada de 50 códigos. El adaptador incorpora además campos de evidencia de evento y aclaración de límites industriales, aunque en la variante L publicada ambos se entrenan como cadena vacía.

Es relevante por su carácter reproducible y de nicho: fija el prompt, la plantilla de tokenizador sin modo thinking, los checksums de la base exacta y un script de inferencia con validación de esquema. El repositorio es de tamaño 0.0 GB (el adaptador pesa aproximadamente 14,69 MB y la base unos 2,26 GB de pesos), con licencia no disponible y cero descargas en el momento de la consulta. La fecha de creación registrada es 2026-10-07 y la de actualización 2026-12-11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA sobre base MLX cuantizada a 4 bits |
| Parametros totales | no disponible (base Qwen3-4B, aproximadamente 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada limitada a título y primeros 1.500 caracteres del cuerpo) |
| Tipos de cuantizacion | 4 bits en la base (mlx-community/Qwen3-4B-4bit) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | MLX (adaptador LoRA, no safetensors PEFT ni GGUF) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B en su versión MLX de 4 bits. El entrenamiento emplea LoRA con la configuración por defecto L, semilla 20260930 e iteración final 3.878. No se trata de un checkpoint fusionado de Transformers/PEFT: requiere MLX y un Mac con Apple Silicon compatible. El runner verifica el adaptador, los ficheros de la base y la configuración del tokenizador evaluada antes de inferir, y rechaza snapshots distintos mediante checksums.

La supervisión es de etiquetas: la variante L liberada entrena los campos `event` y `boundary` como cadena vacía, mientras que las variantes con supervisión de explicaciones los generarían. El prompt está congelado y la plantilla del tokenizador es la de modo no thinking. El conjunto de datos de artículos de entrenamiento no se publica: se facilita a petición de los autores, sujeto a los derechos de las fuentes originales. Sí se publican metadatos agregados de entrenamiento (descripción del marco de fuentes, recuentos de muestras y particiones, procedencia de la anotación, diseño de supervisión, regla de entrada y recuentos agregados por clase). No se detalla el número de tokens de entrenamiento.

## Capacidades

- Clasificación de industria primaria de noticias coreanas dentro de una taxonomía cerrada de 50 códigos.
- Identificación de múltiples sectores implicados, incluyendo siempre el primario.
- Salida estructurada en JSON con campos `raw`, `parsed`, `error`, `checkpoint`, `prompt_sha256` y `body_characters_used`.
- Validación de esquema con códigos de salida: 0 si pasa las comprobaciones estructurales, 2 si falla el parseo o el esquema.
- Campos `event` y `boundary` presentes en el esquema pero entrenados como cadena vacía en esta variante.
- Ejecución local en Apple Silicon mediante MLX, sin endpoint alojado.
- No soporta tool calling, agentes, visión, audio ni modo thinking en el protocolo publicado.
- Capacidad multilingüe limitada al coreano.

## Casos de uso

- Monitorización de prensa sectorial en seguridad alimentaria: procesar lotes de titulares y cuerpos de noticias coreanas para asignar códigos de industria y agregar volumen por sector a lo largo del tiempo.
- Construcción de corpus etiquetados para investigación: usar el adaptador como preetiquetador y revisar manualmente, conservando el campo `raw` y los fallos de esquema en lugar de descartarlos.
- Análisis de cadena de suministro agroalimentaria: detectar noticias que involucran sectores primarios y secundarios (por ejemplo, distribución y comercio) para alimentar paneles de seguimiento.
- Estudios académicos reproducibles: replicar exactamente la configuración fijada (prompt congelado, tokenizador sin thinking, checksums de base) en un Mac con Apple Silicon para obtener resultados auditables.
- Filtrado previo en pipelines de curación documental: reducir el universo de artículos antes de un análisis cualitativo más costoso, manteniendo la trazabilidad de los caracteres de cuerpo utilizados.
- Evaluación comparativa de metodologías de clasificación: emplear la salida estructurada y los contadores de error para medir la tasa de JSON inválido frente a otras aproximaciones en el mismo corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una comparación de benchmarks y documentación de entrenamiento según la model card, pero no se proporcionan cifras en la información disponible. La prueba de humo registrada (`example.json`) produce `primary` = `G` y no constituye una clasificación correcta adjudicada.

## Requisitos de hardware

- Mac con Apple Silicon; la evaluación registrada se realizó en un Apple M4 con 24 GiB de memoria.
- Base de aproximadamente 2,26 GB de datos de pesos en 4 bits; adaptador de aproximadamente 14,69 MB.
- Python 3.12 y dependencias MLX fijadas (`requirements.txt` del repositorio).
- No es cargable con `AutoModelForCausalLM.from_pretrained` ni con PEFT; requiere el runner MLX incluido.
- Despliegue local mediante `infer.py`; no se contemplan vLLM, llama.cpp, Ollama ni TGI en la documentación publicada.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Wonseong/qwen3-4b-korean-food-security-industry | base Qwen3-4B (aprox. 4.000 M) | no disponible | Clasificación sectorial de noticias coreanas | no disponible | Adaptador LoRA MLX |
| mlx-community/Qwen3-4B-4bit | aprox. 4.000 M | no disponible | Generación de texto general | no disponible | MLX 4 bits |
| Qwen3-4B (original) | aprox. 4.000 M | no disponible | Generación de texto general | no disponible | safetensors |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no predice relevancia para seguridad alimentaria, severidad, confianza calibrada, cantidades factuales ni efectos de política.
- La salida `error: null` solo indica que pasa las comprobaciones de formato implementadas; no acredita una clasificación correcta.
- Los registros inválidos no se reparan automáticamente; deben conservarse para inspección.
- Solo se procesan el título y los primeros 1.500 caracteres del cuerpo (caracteres, no tokens); no hay recuperación de URLs, limpieza de HTML ni traducción.
- El modelo está limitado al coreano y a una taxonomía cerrada de 50 códigos.
- La licencia no está disponible, por lo que el uso comercial no puede darse por permitido sin consulta previa.
- El dataset de artículos de entrenamiento no es público; su disponibilidad depende de los autores y de los derechos de las fuentes.
- Posibles sesgos derivados de la composición del corpus de noticias coreanas y de la anotación, no cuantificados en la información disponible.
- Riesgo de alucinación en cualquier texto generado; requiere verificación con la fuente.
- Dependencia estricta de la base fijada y del entorno MLX; cambios de snapshot, prompt o plantilla invalidan la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Wonseong/qwen3-4b-korean-food-security-industry
- Base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- Taxonomía de 50 códigos: https://huggingface.co/Wonseong/qwen3-4b-korean-food-security-industry/blob/main/taxonomy.json
- Metadatos de entrenamiento: https://huggingface.co/Wonseong/qwen3-4b-korean-food-security-industry/blob/main/training_data_metadata.json
- Procedimiento de acceso al dataset: https://huggingface.co/Wonseong/qwen3-4b-korean-food-security-industry/blob/main/DATA_ACCESS.md
- Salida de ejemplo: https://huggingface.co/Wonseong/qwen3-4b-korean-food-security-industry/blob/main/example_output.json
