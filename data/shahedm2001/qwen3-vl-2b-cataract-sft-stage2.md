# shahedm2001/qwen3-vl-2b-cataract-sft-stage2

## Resumen

`shahedm2001/qwen3-vl-2b-cataract-sft-stage2` es un modelo vision-lenguaje de 2.127.532.032 parámetros derivado de Qwen3-VL-2B Instruct, afinado por el autor `shahedm2001` para narración y comprensión visual de vídeo quirúrgico de cirugía de cataratas. Es la segunda etapa de supervisión fina (SFT) sobre el checkpoint ya fusionado de la etapa 1, y se distribuye como pesos autónomos en 16 bits listos para usar con `transformers`.

El objetivo del modelo es resolver la coherencia narrativa temporal de largo alcance a lo largo de casos quirúrgicos completos: en la etapa 2 se entrenó sobre el 100 % de los vídeos íntegros de cataratas (108 grabaciones sin recortar) más un 10 % de clips estratificados, ajustando las tasas de aprendizaje a la baja y empleando LoRA de rango 8 sobre hasta 64 fotogramas por vídeo a proporción nativa. Esto lo hace relevante para investigación en vídeo quirúrgico y para pipelines de generación automática de informes de operaciones oftalmológicas.

El registro es de autor individual, con 16 descargas y sin datos de benchmarks publicados; su utilidad principal en producción pasa por el etiquetado y análisis assistido de vídeo, no por razonamiento clínico autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL), pesos fusionados |
| Parámetros totales | 2.127.532.032 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en 16 bits; compatible con cuantizaciones estándar de transformers en vía GGUF/INT4 no documentada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4.3 GB, merged 16-bit) |

## Arquitectura y entrenamiento

El backbone es Qwen3-VL-2B Instruct, con ajuste supervisado por LoRA según la model card. En etapa 1 se entrenaron 700 pasos (2 épocas) con LoRA de rango 16 / alpha 32 y tasa máxima LLM de 1.0×10⁻⁴, sobre 5.597 ítems de `shahedm2001/dataset_sft`, con pérdida de 2.2810 a 0.6804. En etapa 2 se realizaron 42 pasos (1 época) sobre 108 vídeos completos más el 10 % de clips estratificados (porciones de vídeos de YouTube y grabaciones clínicas), con LoRA de rango 8 / alpha 16, LR LLM de 5.0×10⁻⁵, LR de merger de 5×10⁻⁶ y LR del encoder visual de 1×10⁻⁶, usando 64 fotogramas a aspecto nativo con presupuesto dinámico de 98.304 a 196.608 píxeles por fotograma.

La pérdida de entropía cruzada bajó de 0.9812 a 0.4132 en el mínimo global, con una reducción de la norma de gradiente mediana de 2.56 (etapa 1) a 1.09 (etapa 2), es decir, 2.3× de estabilización. El entrenamiento acumulado suma 742 pasos globales y unas 12.5 horas de pared (~41.7 minutos para la etapa 2). Los registros completos, `losses.csv`, `gpu.csv` y las gráficas de dinámica se incluyen en el repositorio.

## Capacidades

- Narración y descripción temporal de vídeo quirúrgico de cataratas: pasos anatómicos, instrumentos e interacciones a lo largo de clips y casos completos.
- Preguntas y respuestas visuales (pipeline `visual-question-answering`) sobre fotogramas y secuencias a 64 frames.
- Comprensión de vídeo de procedimientos oftalmológicos con coherencia de largo recorrido (incisión corneal a cierre de herida).
- Funcionamiento en inglés como único idioma declarado.
- No se documenta soporte de tool calling ni function calling, ni capacidades multimodales de audio o visión genérica fuera del entrenamiento recibido.
- El modelo proviene de Qwen3-VL y hereda sus herramientas de procesado (`Qwen3VLForConditionalGeneration`, `process_vision_info`), pero no declara modo de razonamiento ni etiquetas think en la documentación.

## Casos de uso

- Generación automática de protocolos quirúrgicos: el modelo narra en inglés la secuencia de pasos desde la incisión corneal hasta el cierre de la herida sobre el vídeo completo, reduciendo el tiempo de redacción manual del parte operativo por parte del cirujano.
- Sistemas de búsqueda de eventos quirúrgicos: con preguntas del tipo «¿en qué minuto se realizó la facoemulsificación?», el modelo localiza y describe el evento, útil para auditoría de tiempos y control de calidad asistencial.
- Formación y tutoría quirúrgica: uso en visores que muestran descripciones sincronizadas de instrumentos sobre el vídeo para residentes que revisan casos grabados.
- Investigación con bases clínicas de vídeo de cataratas: la comprensión de clips estratificados permite etiquetar automáticamente miles de fragmentos procedentes de YouTube y de fases clínicas para construir datasets.
- Integración en pipelines de anonimización y clasificación de archivo quirúrgico: análisis de sesiones de quirófano para detectar casos completos válidos frente a envíos parciales.
- Prototipos hospitalarios de reconstrucción asistida: redacción de notas de operación en inglés para servicios de oftalmología que gestionan alto volumen, con revisión humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de entrenamiento: pérdida final de 0.4132 en etapa 2 frente a 0.9812 inicial (entropía cruzada por token) y norma de gradiente mediana de 1.09, sin evaluación en MMLU, HumanEval, GSM8K ni benchmarks de VQA quirúrgico.

## Requisitos de hardware

- VRAM estimada para inferencia: en 16-bit, los 2.13 B parámetros ocupan aproximadamente 4.3 GB de pesos, más el encoder visual y las cachés, por lo que se recomienda al menos 8–10 GB de VRAM.
- GPU recomendadas: tarjetas con 8 GB o más, como RTX 3070 / 4060 Ti 16GB / 4070 / 4080 / 4090; el modelo se ejecuta razonablemente en consumer GPU de gama media.
- Cabe en GPU de consumidor: sí, en cualquier GPU con 8 GB o más; el repo contiene los 4.3 GB ya fusionados.
- Opciones de despliegue: `transformers` con `Qwen3VLForConditionalGeneration`, `device_map="cuda:0"` y `torch_dtype=torch.bfloat16`; `vLLM` para servir en producción si el visor multimodal está soportado; llama.cpp/Ollama solo si se convierte a GGUF, no documentado en la card.
- Latencia y throughput no disponibles; el coste dominante es el procesado de 64 fotogramas con un presupuesto dinámico de hasta 196.608 píxeles por fotograma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| este modelo (`qwen3-vl-2b-cataract-sft-stage2`) | 2.13 B | no disponible | Apache 2.0 | HF, 16 descargas | SFT quirúrgico en inglés |
| `shahedm2001/qwen3-vl-2b-cataract-sft` (etapa 1) | 2.13 B | no disponible | Apache 2.0 | HF | checkpoints previo con pérdida mínima 0.6804 |
| `Qwen/Qwen3-VL-2B-Instruct` (modelo base) | 2 B | no disponible en la información | Apache 2.0 | HF | modelo generalista, sin afinado quirúrgico |
| Modelo RL final del autor (GRPO) | no disponible | no disponible | no disponible | HF (referencia en la model card) | etapa posterior de RL mencionada pero no detallada |

No se dispone de datos de rendimiento comparativo entre estas alternativas. Los tres primeros comparten arquitectura y proceden del mismo linaje.

## Limitaciones y advertencias

- Sesgos: entrenado exclusivamente con vídeos de YouTube y grabaciones clínicas de una sola especialidad; la distribución puede favorecer procedimientos estándar y equipos de una instalación concreta.
- Riesgo de alucinación: la pérdida de entrenamiento de 0.4132 indica ajuste in-distribution, pero no hay evaluación de fidelidad sobre vídeos fuera de la distribución; las descripciones anatómicas generadas no deben usarse sin verificación humana.
- Idioma: solo inglés declarado; no se garantiza comportamiento en castellano ni en otros idiomas.
- Contexto de vídeo: la ventana de contexto y el número de tokens por fotograma no se documentan; la longitud de vídeo queda limitada por lo entrenado (64 frames a 98.304–196.608 píxeles/fotograma).
- Licencia Apache 2.0, sin restricción explícita de uso comercial; no obstante, el uso clínico real queda fuera de la licencia y bajo regulación MDR/FDA no cubierta por el autor.
- Repositorio de autor individual con 16 descargas y sin benchmarks; no hay garantía de mantenimiento ni de soporte.
- Los archivos `training_logs/*.zip` y las gráficas de entrenamiento del repo contienen telemetría; conviene verificar la integridad antes de redistribuir.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-stage2
- Checkpoint etapa 1: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft
- Dataset: https://huggingface.co/datasets/shahedm2001/dataset_sft
- Gráfica de dinámica etapa 2: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-stage2/resolve/main/plots/figure_sft_stage2_dynamics.png
- Gráfica concatenada 742 pasos: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-stage2/resolve/main/plots/figure_sft_two_stage_training_dynamics.png
- Logs etapa 2: `training_logs/logs.zip` (mismo repo)
- Logs etapas 1 y 2: `training_logs/sft_training_logs_stages_1_and_2.zip` (mismo repo)
- Relación de modelo RL final (GRPO): enlace denotado en la model card pero no detallado en la información proporcionada.
