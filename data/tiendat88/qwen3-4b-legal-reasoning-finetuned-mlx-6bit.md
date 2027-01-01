# Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-6bit

## Resumen

`Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-6bit` es una cuantización de 6 bits en formato MLX del modelo `VietTung04/qwen3-4b-legal-reasoning-finetuned`, un ajuste fino orientado a razonamiento jurídico de la familia Qwen3 con 4.000 millones de parámetros. El modelo base deriva de Qwen3-4B y ha sido especializado para aplicar una plantilla de razonamiento legal en 6 pasos y cerrar la respuesta con una etiqueta de tipo `<CONCLUSION>`. Esta versión concreta es una conversión comunitaria para Apple Silicon, dirigida a su ejecución local con `mlx-lm`, y ocupa 3,27 GB en el repositorio (frente a los 8,04 GB del modelo original sin cuantizar).

El interés de esta ficha radica en que permite ejecutar un modelo de 4B especializado en dominio legal en portátiles y equipos Mac con memoria unificada, algo inviable con el checkpoint original de 8 GB en configuraciones modestas. La cuantización a 6 bits de MLX reduce el tamaño en más de la mitad con una deriva limitada según las mediciones del autor: la perplejidad pasa de 16,53 a 16,60, la divergencia KL es 0,0110 y el acuerdo top-1 con el original es del 93,0% sobre 13.797 tokens de texto en vietnamita (frases del conjunto de test FLEURS).

Se trata, sin embargo, de un modelo con advertencias importantes: la model card del conversor indica que el ajuste original aplica la plantilla de 6 pasos incluso a preguntas ordinarias, que puede citar normas incorrectamente y que el autor original no publica los datos de entrenamiento. No es un sustituto de asesoría jurídica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (decodificador denso, derivado de Qwen3-4B); cuantizado a 6 bits en formato MLX |
| Parametros totales | 4B (según el nombre del checkpoint; recuento de parámetros no verificado en la información disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en MLX (existe una variante de 8 bits del mismo conversor; el original está en precisión completa/safetensors de 8,04 GB) |
| Idiomas soportados | Inglés declarado en metadatos; el conversor solo ha medido comportamiento en vietnamita |
| Licencia | Apache 2.0 (la misma que el modelo original) |
| Formato de pesos | MLX (safetensors cuantizados, librería `mlx-lm`); tamaño del repositorio: 3,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer de decodificador denso de 4.000 millones de parámetros. Sobre esa base, `VietTung04/qwen3-4b-legal-reasoning-finetuned` aplica un ajuste fino orientado a razonamiento jurídico que, según la model card del conversor, fuerza una plantilla de razonamiento en 6 pasos y termina las respuestas con una etiqueta `<CONCLUSION>`. La model card del conversor no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO; indica explícitamente que el autor original no publica los datos de entrenamiento.

La aportación técnica de esta versión es exclusivamente la cuantización. El conversor emplea el formato de cuantización de MLX para Apple Silicon y publica una comparativa frente al original y frente a una variante de 8 bits, medida sobre 13.797 tokens de vietnamita del conjunto FLEURS:

| Modelo | Tamano | Perplejidad (menor es mejor) | KL (menor es mejor) | Acuerdo top-1 (mayor es mejor) |
|---|---|---|---|---|
| Original | 8,04 GB | 16,53 | – | – |
| MLX 8-bit | 4,27 GB | 16,55 | 0,0013 | 97,1% |
| MLX 6-bit | 3,27 GB | 16,60 | 0,0110 | 93,0% |

El propio autor advierte de que estas cifras miden la deriva respecto al original y no la calidad de las respuestas, y que solo se han evaluado en vietnamita.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`), con plantilla de chat aplicada mediante `tokenizer.apply_chat_template`.
- Razonamiento jurídico estructurado: el ajuste induce un esquema de 6 pasos y cierra con la etiqueta `<CONCLUSION>`, lo que facilita respuestas trazables y auditables.
- Comprensión y generación en vietnamita: el conversor valida el comportamiento en este idioma con el conjunto FLEURS, aunque el modelo se etiqueta como inglés.
- Razonamiento multimodal de cadena paso a paso (la etiqueta `qwen3` implica soporte del modo de pensamiento de la familia, con etiquetas think, aunque la model card del conversor no lo detalla).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, uso de agentes, visión, audio ni capacidades multimodales específicas.

## Casos de uso

- Asistente de consulta legal en vietnamita: el modelo responde con una estructura fija de 6 pasos y una conclusión explícita, lo que permite desplegarlo como primera capa informativa en portales jurídicos donde el borrador debe revisarse antes de su publicación.
- Ejecución local en Mac para prototipado jurídico: con 3,27 GB en MLX, un portátil Apple Silicon puede cargar el modelo con `mlx_lm.chat` sin depender de la nube, útil para entornos con requisitos de confidencialidad sobre el texto consultado.
- Clasificación y resumen de consultas legales en un pipeline interno: la salida estructurada en pasos y conclusión se puede parsear para extraer categorías, plazos o referencias normativas antes de pasarla a un equipo humano.
- Aprendizaje y formación de estudiantes de Derecho: el formato de 6 pasos sirve como guía de razonamiento para explicar por qué se llega a una conclusión, siempre que el usuario verifique las referencias normativas citadas.
- Evaluación comparativa de cuantizaciones: al existir variantes 8-bit, 6-bit y original, este checkpoint permite medir experimentalmente la pérdida de acuerdo top-1 (93,0% frente a 97,1%) en una tarea de dominio concreta.
- Integración en entornos de investigación sobre razonamiento jurídico: sirve de línea base ajustada en un dominio específico para comparar frente a modelos generalistas de 4B, con la ventaja de que la plantilla de razonamiento es reproducible y consistente.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible corresponde a la evaluación de deriva de cuantización descrita en la sección de arquitectura. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 3,3 GB en disco; la cita de la model card indica 3,27 GB para los pesos de 6 bits.
- Se ejecuta con `mlx-lm` en Mac con chip Apple (memoria unificada). Requiere un Mac con al menos unos 5-6 GB de memoria disponible para cargar el modelo y el búfer de inferencia, aunque la cifra exacta no está publicada.
- No se distribuye en formato GGUF ni safetensors estándar; para GPUs NVIDIA/AMD con vLLM, llama.cpp, TGI u Ollama habría que convertir o usar el modelo base original, no esta versión MLX.
- La VRAM estimada para inferencia no está publicada en la información disponible; no se debe inferir a partir del tamaño del repositorio.
- No hay datos publicados de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/...mlx-6bit | 4B | No disponible | PPL 16,60; KL 0,0110; top-1 93,0% frente al original | Apache 2.0 | HF, peso MLX 6-bit (3,27 GB) |
| Tiendat88/...mlx-8bit | 4B | No disponible | PPL 16,55; KL 0,0013; top-1 97,1% frente al original | Apache 2.0 | HF, peso MLX 8-bit (4,27 GB) |
| VietTung04/qwen3-4b-legal-reasoning-finetuned | 4B | No disponible | Original de referencia, PPL 16,53 | Apache 2.0 | HF, pesos sin cuantizar (8,04 GB) |

No se dispone de datos comparativos frente a modelos generalistas de 4B de la familia Qwen3 o de otros ajustes legales en la información proporcionada.

## Limitaciones y advertencias

- El modelo base aplica su plantilla de razonamiento en 6 pasos y la etiqueta `<CONCLUSION>` incluso a preguntas que no son jurídicas, por lo que no es un asistente conversacional general.
- Puede citar normas incorrectamente; el autor recomienda verificar siempre contra el texto original y recalca que no sustituye asesoría jurídica.
- El autor original no publica los datos de entrenamiento, lo que impide evaluar sesgos y cobertura de fuentes jurídicas.
- La licencia es Apache 2.0 (la misma que la del original), compatible con uso comercial, pero la ausencia de documentación de entrenamiento y de evaluaciones fuera del vietnamita limita la confianza en producción.
- Los metadatos declaran idioma inglés, mientras que la evaluación de cuantización y las instrucciones de la model card están en vietnamita; no hay evaluciones para otros idiomas.
- La cuantización a 6 bits introduce un 7,0% de desacuerdo top-1 con el original (93,0% de acuerdo) y KL 0,0110; para tareas sensibles conviene usar la variante 8-bit o el original.
- La plantilla de chat debe aplicarse con `apply_chat_template` para evitar degradación en el formato de salida.
- No hay información sobre sesgos específicos evaluados.

## Enlaces

- [Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-6bit](https://huggingface.co/Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-6bit)
- [VietTung04/qwen3-4b-legal-reasoning-finetuned](https://huggingface.co/VietTung04/qwen3-4b-legal-reasoning-finetuned)
- [Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-8bit](https://huggingface.co/Tiendat88/qwen3-4b-legal-reasoning-finetuned-mlx-8bit)
- [mlx-lm en GitHub](https://github.com/ml-explore/mlx-lm)
