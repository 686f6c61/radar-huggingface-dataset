# OpenLLM-France/Luciole-8B-Instruct-1.1

## Resumen

Luciole-8B-Instruct-1.1 es un modelo de lenguaje causal de 8.075 millones de parámetros, desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a través del programa France 2030. Es la versión afinada y alineada del modelo base Luciole-8B-Base, y representa la primera iteración de la familia de modelos post-entrenados de OpenLLM, con el objetivo declarado de construir bloques open source para la investigación y el desarrollo de modelos en francés e inglés.

El modelo parte de una arquitectura Nemotron-H (según los tags del repositorio), con 8.075.686.912 parámetros totales y un tamaño de repositorio de 16,2 GB en formato safetensors. Su entrenamiento de post-entrenamiento se realizó en tres fases sobre el clúster Jean Zay: un SFT con trazas de razonamiento, un SFT sin dichas trazas y una alineación final mediante DPO. La ventana de contexto durante el post-entrenamiento se limitó a 16.384 tokens, muy por debajo de los 131.000 tokens del modelo base.

Su relevancia actual radica en que es uno de los pocos modelos abiertos con licencia Apache 2.0 orientados explícitamente al ecosistema francófono, aunque con la advertencia de que el post-entrenamiento se hizo casi íntegramente con datos en inglés. Está pensado como base para experimentación, ajuste fino posterior e integración en pipelines RAG, no como modelo de producción listo para usar sin validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer causal, tag `nemotron_h`) |
| Parámetros totales | 8.075.686.912 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en post-entrenamiento (el base soporta 131.000) |
| Tipos de cuantización | no disponible (repo en safetensors; no se listan GGUF/AWQ/GPTQ oficiales) |
| Idiomas soportados | francés (fr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

Luciole-8B-Instruct-1.1 se construye sobre Luciole-8B-Base, un modelo causal multilingüe de 8.075 millones de parámetros etiquetado como `nemotron_h`, lo que implica código de modelado personalizado (`custom_code`) y requiere `trust_remote_code` para su carga. El modelo base fue entrenado con aproximadamente un 30% de datos en francés, pero el post-entrenamiento que da lugar a esta versión Instruct se realizó casi enteramente con datos en inglés.

El procedimiento de post-entrenamiento consta de tres fases ejecutadas en Jean Zay: (i) SFT sobre datos de instrucciones con trazas de razonamiento (etiquetas think), (ii) SFT sobre datos de instrucciones sin dichas trazas, y (iii) alineación final de preferencias mediante DPO. Los datos cubren matemáticas, ciencia, código, conversación general, RAG y traducción, y están publicados como OpenLLM-France/Luciole-PostTraining-Dataset-1.1. La plantilla de chat está inspirada en Qwen3-1.7B, con tokens especiales `im_start`/`im_end` y un system prompt por defecto que identifica al asistente como Luciole, entrenado por LINAGORA y OpenLLM France. No se dispone del número exacto de tokens de entrenamiento ni de detalles sobre la composición cuantitativa del dataset en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia y system prompt por defecto.
- Razonamiento con modo de trazas de razonamiento (etiquetas think), entrenado explícitamente en la primera fase de SFT.
- Conocimiento general y respuesta a preguntas en inglés y francés, con especial cobertura temática de matemáticas, ciencia, código, chat general, RAG y traducción según los datos de post-entrenamiento.
- Capacidad de traducción, al estar el dataset de instrucciones orientado a tareas de traducción.
- Integración en pipelines de recuperación aumentada (RAG): la model card recomienda explícitamente su uso en RAG para compensar la limitada memoria paramétrica.
- No se documenta soporte de tool calling / function calling nativo.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá de las trazas de razonamiento.
- No se documenta capacidad de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en francés para atención al cliente: el modelo puede mantener conversaciones multi-turno con la plantilla de chat Qwen-like y un system prompt configurable, adecuado para prototipos de soporte en francés, aunque requiere validación por el sesgo hacia datos de post-entrenamiento en inglés.
- Generación aumentada por recuperación (RAG) sobre documentación corporativa: la model card recomienda integrarlo en pipelines RAG para suplir su limitada capacidad de memorización; sus 16.384 tokens de contexto permiten incluir varios pasajes recuperados por consulta.
- Traducción asistida francés-inglés: el dataset de post-entrenamiento incluye tareas de traducción, por lo que puede emplearse como motor de traducción en flujos internos con revisión humana.
- Generación de borradores de texto administrativo o divulgativo en francés: útil para producir primeros borradores que un humano revise, dado su entrenamiento en chat general y su licencia Apache 2.0 permisiva.
- Experimentación académica y ajuste fino posterior: al ser un modelo de 8B con receta y dataset publicados, sirve como base para investigación en alineación, DPO y modelos francófonos.
- Asistente de estudio con razonamiento explícito: el modo con trazas de razonamiento permite generar explicaciones paso a paso en tareas de matemáticas y ciencia, útil en entornos educativos con supervisión.
- Prototipado rápido en local: al ser un modelo de 8B, puede desplegarse en una GPU de consumo con cuantización (aunque no se publican pesos cuantizados oficiales), lo que facilita pruebas de concepto antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el informe técnico está "coming soon" y no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- VRAM estimada con cuantización de 8 bits: en torno a 8-9 GB de pesos.
- VRAM estimada con cuantización de 4 bits: en torno a 4-5 GB de pesos, aunque no se publican pesos cuantizados oficiales y habría que generarlos.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con contexto completo; RTX 4090 (24 GB) para BF16 ajustado o cuantización; RTX 3090/4080 (16-24 GB) viables con cuantización.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza; en BF16 completo requiere GPU profesional o consumer de gama alta con margen justo.
- Opciones de despliegue documentadas: Ollama y vLLM (ambas con secciones específicas en la model card), además de transformers con `trust_remote_code` por el `custom_code` de la arquitectura Nemotron-H.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luciole-8B-Instruct-1.1 | 8,07B | 16.384 (post-entrenamiento) | fr, en | Apache 2.0 | Nemotron-H, post-entrenamiento casi todo en inglés |
| Lucie-7B (OpenLLM-France) | ~7B | no disponible en esta ficha | fr, en | no disponible en esta ficha | Familia previa del mismo consorcio, orientada a francés |
| Qwen3-8B | ~8B | no disponible en esta ficha | multilingüe | Apache 2.0 | Plantilla de chat en la que se inspira Luciole |
| Mistral-7B-Instruct | ~7B | 32.000 | multilingüe | Apache 2.0 | Referencia europea de 7-8B con contexto mayor |

La comparación cuantitativa de rendimiento no está disponible al no haberse publicado benchmarks de Luciole-8B-Instruct-1.1. En términos de contexto, Luciole-8B-Instruct-1.1 queda por debajo de Mistral-7B-Instruct (32.000) y muy por debajo de su propio modelo base (131.000), lo que es un factor a considerar en aplicaciones de contexto largo.

## Limitaciones y advertencias

- El post-entrenamiento se realizó casi íntegramente con datos en inglés, pese a estar etiquetado como modelo fr/en; el rendimiento real en francés puede ser inferior al esperado y la propia model card anuncia futuras iteraciones con más datos franceses.
- Ventana de contexto reducida a 16.384 tokens en el post-entrenamiento, frente a los 131.000 del modelo base; no debe asumirse contexto largo sin reentrenamiento o extensión.
- Riesgo de alucinación explícitamente reconocido por los autores; se recomienda su uso en pipelines RAG para mitigarlo.
- Capacidad de memorización limitada por el tamaño (8B); no es fiable como fuente de conocimiento factual sin recuperación externa.
- El entrenamiento se centró en seguimiento de instrucciones; los autores advierten que se necesita entrenamiento adicional para tareas específicas de generación de código y resolución de problemas matemáticos.
- Es una primera iteración de post-entrenamiento; los autores recomiendan probarla a fondo en el caso de uso objetivo antes de incorporarla a pipelines industriales.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantías; el uso en producción queda bajo responsabilidad del integrador.
- Requiere `trust_remote_code` por el código de modelado personalizado (Nemotron-H), lo que implica revisar el código remoto antes de ejecutarlo en entornos sensibles.
- No se publican pesos cuantizados oficiales ni benchmarks, lo que dificulta la evaluación previa a la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- Consorcio OpenLLM-France: https://openllm-france.fr/
- Labs de LINAGORA: https://labs.linagora.com/
- Programa France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Plantilla de chat de referencia (Qwen3-1.7B): https://huggingface.co/Qwen/Qwen3-1.7B
- Contacto del proyecto: contact@openllm-france.fr
