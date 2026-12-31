# UNGETSU/revive-author-luxun-qwen2.5-14b-lora

## Resumen

Revive Author — Lu Xun es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-14B-Instruct (en su variante cuantizada a 4 bits de Unsloth) para transferir el estilo literario del escritor chino Lu Xun (1881-1936) al texto generado. Lo desarrolla UNGETSU como primera ronda del proyecto Revive Author, cuyo objetivo es eliminar los patrones genéricos de ensayo propios de los modelos de lenguaje y reproducir la voz sobria, contenida y directa del autor.

El adaptador se entrenó con 13 colecciones de obras de Lu Xun en dominio público (1918-1936), depuradas de notas editoriales e índices y divididas estrictamente por libro: 259 artículos de entrenamiento convertidos en 851 pares SFT mediante inversión de prompts, con 46 artículos de retención reservados para evaluación. El resultado es un adaptador LoRA de rango 32 y aproximadamente 0,6 GB que se aplica sobre el modelo base de 14.000 millones de parámetros.

Su relevancia es acotada pero específica: demuestra un flujo completo de ajuste fino con QLoRA en una sola GPU L4 de Google Colab, con corpus público auditado, separación estricta de validación y comparativa pública en prueba ciega. El idioma de generación es únicamente chino (zh).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-14B-Instruct |
| Parámetros totales | No disponible en el adaptador; el modelo base Qwen2.5-14B-Instruct tiene 14.000 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens configurados en el ejemplo de uso; el base Qwen2.5-14B-Instruct soporta hasta 131.072 tokens según especificaciones estándar del modelo |
| Tipos de cuantización | Base cargado en 4 bits (bitsandbytes) vía Unsloth en el ejemplo; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Configuración LoRA | r=32, lora_alpha=32, módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tamaño del repositorio | 0,6 GB |
| Modelo base | unsloth/Qwen2.5-14B-Instruct-bnb-4bit |
| Librería | peft (compatible con Unsloth) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32 aplicado sobre los módulos de proyección de atención y de la MLP (q, k, v, o, gate, up y down) del transformer denso Qwen2.5-14B-Instruct. El ajuste se realizó con QLoRA a 4 bits mediante Unsloth, 2 épocas y una tasa de aprendizaje de 1,2e-4, en una única NVIDIA L4 de Google Colab.

El corpus de entrenamiento procede de 13 colecciones de Lu Xun publicadas entre 1918 y 1936, en dominio público, a las que se eliminaron notas de editorial e índices. La división se hizo por libro para evitar filtración entre entrenamiento y validación: 259 artículos de entrenamiento, expandidos a 851 pares de ajuste supervisado mediante inversión de prompts, y 46 artículos de retención sin tocar durante el entrenamiento. No se documenta el número total de tokens ni la aplicación de RLHF o DPO; no disponible en la información proporcionada.

## Capacidades

- Generación de texto en chino con estilo literario imitando a Lu Xun: prosa sobria, contenida y con descripción directa.
- Redacción de ensayos y artículos de opinión sobre temas contemporáneos, siempre que se acompañe del harness de inferencia adecuado.
- Transferencia de estilo (style transfer) desde un modelo instructivo genérico a una voz autoral concreta.
- Conversación multi-turno mediante plantilla de chat aplicada con `apply_chat_template`.
- Adhesión a instrucciones de sistema en chino para fijar personaje y tono.
- No disponible: soporte documentado de tool calling, uso de agentes o razonamiento multi-paso.
- No disponible: capacidades de visión, audio o modo de pensamiento (etiquetas think).

## Casos de uso

- Generación de columnas y ensayos de opinión con voz de Lu Xun: el adaptador produce texto en chino con el registro punzante y descriptivo del autor para piezas culturales digitales, siempre con el prompt de sistema del repositorio y el harness para evitar derivas de época.
- Pruebas de transferencia de estilo como proyecto de investigación: el repositorio incluye scripts de auditoría y artículos de retención, lo que permite reproducir experimentos de evaluación de estilo y comparar contra el modelo base.
- Educación y divulgación literaria: generar textos sintéticos de referencia con el estilo del autor para actividades didácticas sobre la literatura china del siglo XX, permitiendo al alumnado comparar con obras originales en dominio público.
- Creación de contenidos editoriales temáticos: guiones o relatos breves sobre objetos contemporáneos (reflexiones sobre tecnología, redes sociales) escritos con la dicción del autor, con control mediante temperatura y penalización de repetición.
- Evaluación de flujos de QLoRA con Unsloth: el repositorio documenta configuración de adaptador, corpus y hardware, sirviendo como plantilla reproducible para quien quiera ajustar un modelo de 14B en una GPU consumer o en Colab.
- Investigación sobre reducción de patrones genéricos de ensayo («AI slop»): permite medir cuánto se atenúa el registro estándar de modelos instructivos al añadir un adaptador de estilo, con corpus de retención para cuantificarlo.
- Demos interactivas con comparación ciega: el sitio luxun.ungetsu.net ofrece prueba ciega y comparación de prompts 2026, útil para validar el adaptador en entornos públicos o de estudio de usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,6 GB; su carga depende del modelo base Qwen2.5-14B-Instruct.
- Con el base en 4 bits, la inferencia necesita aproximadamente 9-10 GB de VRAM para los pesos, más overhead de activaciones y contexto; el ejemplo de uso está pensado para una NVIDIA L4 (24 GB) de Google Colab.
- Con el base en precisión completa (bf16/fp16) se requieren del orden de 28-30 GB de VRAM: válido en A100 40/80 GB y H100; no cabe en RTX 4090 (24 GB) sin cuantización.
- Cabe en GPU consumer de 24 GB (RTX 3090/4090) y en 16 GB con cuantización 4 bits ajustada o secuencias cortas; en GPU de 12 GB es probable que requiera cuantización adicional del adaptador o del base a 4 bits y reducción de `max_seq_length`.
- Despliegue: vía Unsloth (`FastLanguageModel.from_pretrained`, `load_in_4bit=True`), PEFT, y presumiblemente llama.cpp/Ollama mediante conversión a GGUF del modelo base con el adaptador fusionado; vLLM y TGI no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Tipo |
|---|---|---|---|---|---|
| Revive Author — Lu Xun LoRA (UNGETSU) | 14B (base) + adaptador 0,6 GB | 2.048 configurados en ejemplo | Apache 2.0 | Hugging Face y demo web | LoRA de estilo literario |
| Qwen2.5-14B-Instruct (base) | 14B | Hasta 131.072 tokens (especificaciones estándar) | Apache 2.0 | Hugging Face | Modelo instructivo general |
| Qwen2.5-7B-Instruct (base alternativo) | 7B | Hasta 131.072 tokens (especificaciones estándar) | Apache 2.0 | Hugging Face | Modelo instructivo general |

La comparación directa con otros adaptadores de estilo literario en chino no está disponible en la información proporcionada. Frente al base, el adaptador cambia el registro generado a un estilo literario histórico, a costa de una ventana de contexto configurada mucho menor y de un riesgo mayor de deriva hacia temáticas de época.

## Limitaciones y advertencias

- El corpus proviene exclusivamente de literatura china de 1918-1936; el modelo puede derivar hacia imágenes de periódico histórico o referencias de época cuando se le pide comentar asuntos contemporáneos, según advierte el autor.
- El propio autor recomienda usar el harness de inferencia del repositorio (notebook 02) para reducir truncamientos y derivas de época; sin él, la calidad decae.
- Idioma único: chino (zh). No hay evidencia de buen rendimiento en castellano u otros idiomas.
- No se documentan evaluaciones de sesgos ni tasas de alucinación.
- La licencia del adaptador y del base es Apache 2.0, por lo que no hay restricción comercial declarada; los textos de entrenamiento están en dominio público (autor fallecido en 1936), aunque la licencia no cubre el estilo ni la imagen de la figura histórica.
- El modelo no sustituye el juicio editorial: la imitación estilística puede reproducir estereotipos o simplificaciones del autor.
- No hay benchmarks publicados; cualquier afirmación sobre rendimiento frente a otros adaptadores carece de respaldo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UNGETSU/revive-author-luxun-qwen2.5-14b-lora
- Repositorio del proyecto Revive Author: https://github.com/YunyueLi/revive-author
- Prueba ciega y comparativa de prompts: https://luxun.ungetsu.net
- Notebook de inferencia con harness: https://github.com/YunyueLi/revive-author/blob/main/notebooks/02_infer_with_harness_colab.ipynb
