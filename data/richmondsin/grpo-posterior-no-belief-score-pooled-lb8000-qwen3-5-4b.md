# richmondsin/grpo-posterior-no-belief-score-pooled-lb8000-qwen3.5-4b

## Resumen

`grpo-posterior-no-belief-score-pooled-lb8000-qwen3.5-4b` es un modelo multimodal de tipo image-text-to-text publicado por el usuario richmondsin (Richmond Sin Jing Xuan, con la colaboración de Peilin Feng, Wenbin Wang y Soujanya Poria). Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B mediante un adaptador LoRA que ha sido fusionado en los pesos del modelo base, dando como resultado un checkpoint completo de aproximadamente 4.660 millones de parámetros (9,3 GB en safetensors, en bf16).

El modelo no es un lanzamiento de propósito general, sino una ablación concreta dentro de un trabajo de investigación sobre aprendizaje por refuerzo con creencias verificables (RLVB, *Reinforcement Learning with Verifiable Beliefs*), publicado en arXiv:2611.32884. El entrenamiento emplea GRPO con una configuración específica: línea de creencia sin puntuación de creencia (sin recompensa de creencia), agrupación (pooled) con phase_set 1200 y set_keep 800, y un presupuesto de longitud (length_budget) de 8000 tokens.

Su relevancia es fundamentalmente investigadora: permite reproducir y comparar una variante concreta del estudio RLVB sobre un modelo base multimodal de 4B, sin necesidad de aplicar el adaptador LoRA en tiempo de ejecución. Dado que el modelo base es Qwen3.5-4B, hereda la arquitectura y las capacidades multimodales de dicha familia, aunque la model card no detalla estos aspectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen/Qwen3.5-4B); no se detalla en la model card |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 9,3 GB |
| Modalidad | image-text-to-text (entrada imagen + texto, salida texto) |
| Tipo de ajuste | LoRA fusionado (r 16, alpha 32, escala 2.0) |
| Modulos fusionados | 200 |
| Precision de fusion | calculo en fp32, almacenamiento en bf16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de aproximadamente 4,66 mil millones de parámetros. Sobre él se aplica un adaptador LoRA con rango 16 y alpha 32, que se fusiona en los pesos mediante la regla `W <- W + (lora_alpha / r) * B @ A` (escala 2.0), calculada en fp32 y almacenada en bf16. Se fusionaron 200 módulos; el resto de tensores son idénticos byte a byte al modelo base (538 tensores verificados), y los ficheros no relacionados con pesos (config, tokenizer, chat template, processor configs, generation config) son los del base sin modificar.

El entrenamiento corresponde a una ablación de RLVB basada en GRPO. La configuración concreta es: línea de creencia sin puntuación de creencia (`line_score none`, es decir, sin recompensa de creencia), agrupación (pooled) con `phase_set 1200` y `set_keep 800`, `length_budget 8000` y `update 50`. El trabajo de investigación asociado (arXiv:2611.32884) aborda el problema de los agentes "perezosos" que responden en contra de sus propias creencias, y propone el aprendizaje por refuerzo con creencias verificables para que actúen conforme a lo que creen. La model card no proporciona detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo DPO u otras fases de alineamiento posteriores.

## Capacidades

- Generación de texto y razonamiento conversacional (herederas del base Qwen3.5-4B).
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Ajuste específico orientado a que el modelo actúe conforme a sus creencias en tareas de agente, según el enfoque RLVB del paper.
- Soporte de conversación multi-turno mediante chat template (heredado del base).
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: objetivo declarado del entrenamiento RLVB, aunque sin métricas publicadas en la model card.
- Capacidades multilingües: no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducción y comparación de la ablación "sin recompensa de creencia" frente a otras variantes del estudio RLVB, usando el checkpoint fusionado sin necesidad de cargar el adaptador por separado.
- Evaluación de coherencia creencia-acción en agentes: análisis de si el modelo actúa conforme a lo que declara creer en tareas de razonamiento multi-paso, que es el fenómeno central del paper.
- Experimentos controlados de alineamiento: al ser una ablación concreta, sirve como punto de comparación frente al modelo base sin ajustar y frente a otras configuraciones del mismo estudio.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, puede usarse para tareas de descripción, preguntas sobre imágenes o razonamiento visual en entornos de investigación.
- Fine-tuning posterior: al ser un checkpoint completo en safetensors con la misma estructura que el base, puede servir como punto de partida para nuevos ajustes o para aplicar otras técnicas (DPO, SFT adicional).
- Docencia y divulgación: ejemplo práctico de fusión de LoRA y de entrenamiento GRPO sobre un modelo multimodal de 4B, útil para explicar estos flujos en cursos o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda un mínimo de 12-16 GB para contexto corto.
- Cuantización: no se publican versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con margen.
- GPU de consumo: cabe en GPUs de 24 GB en bf16; en GPUs de 16 GB probablemente requiera cuantización a 8 bits, no verificada oficialmente.
- Opciones de despliegue: transformers (librería declarada), vLLM o TGI para servir; llama.cpp/Ollama solo si se generan pesos GGUF, no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| grpo-posterior-no-belief-score-pooled-lb8000-qwen3.5-4b | 4,66 mil M | no disponible | imagen-texto | no disponible | Ablación RLVB/GRPO sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (base) | 4,66 mil M | no disponible | imagen-texto | no disponible en esta ficha | Modelo base sin ajuste |
| Otras variantes RLVB del mismo autor | no disponible | no disponible | imagen-texto | no disponible | Distintas configuraciones de recompensa y agrupación |

La comparación con modelos de la misma categoría (por ejemplo, otros VLM de 4B de la familia Qwen o de otros laboratorios) no puede completarse con datos de rendimiento porque la model card no publica benchmarks.

## Limitaciones y advertencias

- Modelo de investigación: es una ablación concreta de un paper, no un modelo afinado para producción general.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen/Qwen3.5-4B y del repositorio.
- Idiomas soportados no declarados: el comportamiento multilingüe no está verificado.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- Contexto máximo no especificado en la model card: no se debe asumir la ventana del base sin verificarla.
- Diferencias por la fusión: al fusionar en bf16, las salidas pueden diferir ligeramente de la combinación base + adaptador en tiempo de ejecución.
- Sin datos de benchmarks ni de seguridad: no hay evidencia publicada sobre sesgos, robustez ni alineamiento más allá de la ablación descrita.
- Tool calling y modo thinking no confirmados: no asumir su disponibilidad en producción sin probarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-no-belief-score-pooled-lb8000-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto RLVB: https://declare-lab.github.io/RLVB/
