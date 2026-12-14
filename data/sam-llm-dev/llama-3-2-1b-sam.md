# sam-llm-dev/Llama-3.2-1B-SAM

## Resumen

Llama-3.2-1B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA del modelo base `meta-llama/Llama-3.2-1B-Instruct`, desarrollado por el usuario sam-llm-dev. Su objetivo es ofrecer explicaciones educativas densas en hechos, rápidas y con un consumo de VRAM muy reducido, pensado para ejecutarse en hardware de consumo modesto, dispositivos de borde y entornos móviles.

El modelo se distribuye como adaptador/checkpoint en formato safetensors dentro de la librería transformers, con variantes GGUF publicadas en un repositorio separado. Está entrenado sobre el dataset `sam-llm-dev/SAM-Family-Dataset` y hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con una ventana de contexto de 128.000 tokens según la especificación del modelo base.

Es relevante ahora porque demuestra un caso de uso muy concreto: ajuste fino de bajo coste de un modelo de 1.000 millones de parámetros para tareas docentes, con presupuestos de memoria de entre 1 y 3 GB según cuantización. El autor reconoce explícitamente que los resultados en matemáticas no son óptimos y que el modelo no debe usarse como fuente fiable de cálculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) |
| Parametros totales | ~1.000 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (variantes GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License Agreement) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only con normalización RMSNorm, atención agrupada por consultas (GQA) y embeddings rotatorios (RoPE). El ajuste se realiza con QLoRA, lo que implica cuantización de los pesos base a 4 bits durante el entrenamiento y adaptadores de bajo rango entrenables, manteniendo el coste computacional y de memoria muy contenido.

El dataset de entrenamiento es `sam-llm-dev/SAM-Family-Dataset`, orientado a explicaciones educativas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican hiperparámetros del ajuste (rank LoRA, learning rate, épocas). La innovación destacable no es arquitectónica, sino de eficiencia: un ajuste fino de bajo rango sobre un modelo de 1B para reducir la huella de VRAM a rangos de 1-3 GB.

## Capacidades

- Generación de texto conversacional en inglés.
- Explicaciones educativas concisas y densas en hechos, orientadas a estudiantes y docentes.
- Ejecución en hardware de consumo modesto y dispositivos de borde gracias al bajo consumo de memoria.
- Compatibilidad con el pipeline de transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Variantes GGUF para inferencia con llama.cpp y derivados.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- Capacidad matemática limitada y explícitamente advertida por el autor.

## Casos de uso

- Tutoría educativa en el aula: el modelo puede generar explicaciones breves y estructuradas de conceptos para estudiantes, aprovechando su ajuste específico en contenido educativo y su bajo consumo de VRAM para ejecutarse en portátiles escolares.
- Asistente de estudio en dispositivos de borde: con la variante Q4_K_M (1,0-1,3 GB de VRAM/RAM), puede desplegarse en Raspberry Pi, móviles o mini-PC para responder preguntas de repaso sin conexión a la nube.
- Prototipado docente de bajo coste: investigadores educativos pueden iterar sobre el modelo en una única GPU de consumo (por ejemplo, RTX 3060 de 12 GB) para experimentar con ajustes finos y evaluar mejoras pedagógicas.
- Generación de resúmenes y glosarios: el modelo puede producir definiciones concisas y listas de conceptos clave a partir de apuntes, útil en pipelines de creación de material didáctico.
- Chat de apoyo en plataformas de e-learning: integrado vía transformers o un endpoint compatible, puede gestionar conversaciones multi-turno en inglés con contexto amplio gracias a la ventana de 128.000 tokens heredada del modelo base.
- Evaluación comparativa de técnicas de cuantización: las variantes FP16, Q8_0 y Q4_K_M publicadas permiten medir el impacto de la cuantización en tareas educativas, como refleja la tabla de benchmarks del autor.
- Base para pipelines RAG futuros: el autor planifica para la versión 2.0 una integración con RAG y una herramienta de cálculo en Python para verificar hechos y mejorar el rendimiento matemático.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 20 ítems, comparando variantes de cuantización con y sin intérprete de código Python:

| Variante | Sin Python (estándar) | Con Python (intérprete de código) |
|---|---|---|
| Llama-3.2-1B-SAM-v1.0-F16.gguf | 35,0 % (7/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q8_0.gguf | 25,0 % (5/20) | 40,0 % (8/20) |
| Llama-3.2-1B-SAM-v1.0-Q4_K_M.gguf | 20,0 % (4/20) | 20,0 % (4/20) |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que estos resultados no son óptimos y que el modelo no debe usarse como fuente fiable para matemáticas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según la model card):
  - FP16: ~2,5-3,0 GB.
  - Q8_0: ~1,5-2,0 GB.
  - Q4_K_M: ~1,0-1,3 GB.
- Las estimaciones incluyen el overhead de la ventana de contexto; con offloading a GPU se requiere la VRAM correspondiente, en caso contrario se usa RAM del sistema.
- Cabe en cualquier GPU de consumo moderna: RTX 3060, RTX 4060, RTX 4090, así como en iGPU y dispositivos de borde.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp y derivados (Ollama, LM Studio) mediante las variantes GGUF del repositorio `sam-llm-dev/Llama-3.2-1B-SAM-GGUF`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-SAM | ~1B | 128.000 tokens | llama3.2 | Hugging Face (safetensors + GGUF) | Ajuste QLoRA educativo; benchmarks propios bajos (20-40 % en 20 ítems) |
| meta-llama/Llama-3.2-1B-Instruct | ~1B | 128.000 tokens | llama3.2 | Hugging Face | Modelo base oficial de Meta; sin ajuste educativo específico |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva y buen rendimiento general |

La comparativa se limita a modelos de la misma categoría (1-1,5B parámetros, orientados a instrucciones). No hay datos de benchmarks comparativos directos entre Llama-3.2-1B-SAM y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento matemático muy limitado: el autor advierte explícitamente que el modelo no debe usarse para matemáticas (20-40 % en su evaluación de 20 ítems).
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación inherente a un modelo de 1B parámetros ajustado con QLoRA sobre un dataset educativo limitado; el autor propone RAG y verificación con Python en la versión 2.0 para mitigarlo.
- La cuantización Q4_K_M degrada notablemente el rendimiento (20 % frente a 35 % en FP16) según los datos del autor.
- Licencia Llama 3.2 Community License Agreement: restricciones de uso comercial según los términos de Meta y su Política de Uso Aceptable; no es una licencia permisiva tipo Apache o MIT.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación comunitaria.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No se especifican hiperparámetros de entrenamiento ni composición del dataset, lo que dificulta la reproducibilidad.
- El tag de pipeline no está disponible, por lo que la integración con pipelines automáticos de transformers puede requerir configuración manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM
- Variantes GGUF: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Contacto del autor: samllmdev@gmail.com
