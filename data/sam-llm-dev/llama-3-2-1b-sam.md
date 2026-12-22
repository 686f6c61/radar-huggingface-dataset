# sam-llm-dev/Llama-3.2-1B-SAM

## Resumen

Llama-3.2-1B-SAM (Small Assistant Model) es un ajuste fino mediante FFT (fine-tuning completo) del modelo `meta-llama/Llama-3.2-1B-Instruct`, publicado por el usuario sam-llm-dev en Hugging Face. Su objetivo es ofrecer explicaciones educativas densas en hechos y concisas, con un enfoque explícito en ejecución con poca VRAM en hardware de consumo, dispositivos de borde y entornos móviles. El modelo se entrena sobre el dataset propio `sam-llm-dev/SAM-Family-Dataset`.

Con 1.235.814.400 parámetros (aproximadamente 1,2 mil millones), se posiciona en la categoría de modelos pequeños de la familia Llama 3.2, orientados a tareas conversacionales y de generación de texto en inglés. Su relevancia radica en la combinación de un ajuste completo sobre la base instruct y una distribución en formatos GGUF cuantizados que permiten inferencia en GPUs de gama baja o incluso en CPU.

La model card reconoce de forma explícita que los resultados en matemáticas no son óptimos y que el modelo no debe usarse como referencia fiable en esa área; el autor tiene planificada una versión 2.0 con un pipeline de RAG y una herramienta de calculadora/ejecución de código en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (variantes GGUF publicadas en repositorio aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | safetensors (repo principal), GGUF (repo `Llama-3.2-1B-SAM-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 1,2 mil millones de parámetros. Sobre esa base se aplica un ajuste fino completo (FFT, no LoRA ni adaptadores) utilizando el dataset `sam-llm-dev/SAM-Family-Dataset`, orientado a explicaciones educativas.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineamiento adicionales. Tampoco se documentan innovaciones técnicas específicas más allá del propio ajuste completo sobre la base instruct. El autor menciona en la hoja de ruta una futura versión 2.0 que incorporará un pipeline de RAG junto con una herramienta de calculadora/ejecución de código en Python para verificar hechos y mejorar el rendimiento.

## Capacidades

- Generación de texto conversacional en inglés, orientada a explicaciones educativas claras y concisas.
- Desglose de conceptos para estudiantes y educadores (enfoque declarado del ajuste).
- Razonamiento básico y respuesta a preguntas factuales, con calidad limitada según los benchmarks del propio autor.
- Capacidad matemática limitada: el autor advierte explícitamente que no debe confiarse en el modelo para matemáticas.
- Ejecución con poca VRAM, apta para hardware de consumo y dispositivos de borde.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües limitadas al inglés según los metadatos (`language: en`).

## Casos de uso

- Tutoría educativa en inglés: el ajuste está orientado a explicar conceptos de forma clara y concisa, por lo que encaja en asistentes de estudio para estudiantes que necesitan desgloses breves de materias como historia, ciencias o introducción a la programación.
- Asistente conversacional embebido en dispositivos de borde: con cuantización Q4_K_M y aproximadamente 1,0-1,3 GB de VRAM/RAM, puede desplegarse en Raspberry Pi, portátiles antiguos o móviles para diálogos simples sin conexión a la nube.
- Prototipado rápido de chatbots: al ser un modelo de 1,2 B parámetros con pesos safetensors y compatibilidad con `transformers` y `text-generation-inference`, sirve para validar pipelines conversacionales antes de escalar a modelos mayores.
- Generación de resúmenes y explicaciones breves en documentación técnica: su enfoque en densidad factual y concisión lo hace adecuado para producir glosas o resúmenes de conceptos en inglés dentro de flujos de documentación.
- Evaluación educativa y demos de bajo coste: útil en entornos académicos para ilustrar el efecto del fine-tuning completo sobre un modelo base pequeño y comparar variantes cuantizadas (FP16, Q8_0, Q4_K_M) en términos de calidad y huella de memoria.
- Experimentación con cuantización GGUF: el repositorio GGUF separado permite comparar el impacto de la cuantización en tareas de razonamiento y matemáticas, tal como refleja la tabla de benchmarks del autor.
- Base para pipelines RAG futuros: el propio autor planea combinar el modelo con recuperación aumentada y una calculadora en Python en la versión 2.0, lo que lo convierte en punto de partida para proyectos que integren verificación factual externa.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card del autor, evaluados sobre un conjunto de 20 preguntas (posiblemente matemáticas, dado el contexto de la advertencia):

| Variante | Sin Python (estandar) | Con Python (interprete de codigo) |
|---|---|---|
| `Llama-3.2-1B-SAM-v1.0-F16.gguf` | 35,0 % (7/20) | 40,0 % (8/20) |
| `Llama-3.2-1B-SAM-v1.0-Q8_0.gguf` | 25,0 % (5/20) | 40,0 % (8/20) |
| `Llama-3.2-1B-SAM-v1.0-Q4_K_M.gguf` | 20,0 % (4/20) | 20,0 % (4/20) |

El autor reconoce que estos resultados no son óptimos y advierte que el modelo no debe usarse para matemáticas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según la model card):
  - FP16: aproximadamente 2,5-3,0 GB.
  - Q8_0: aproximadamente 1,5-2,0 GB.
  - Q4_K_M: aproximadamente 1,0-1,3 GB.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones indicadas, incluidas GPUs con 4 GB o menos en Q4_K_M.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` en el Hub), llama.cpp/Ollama a través de las variantes GGUF del repositorio `sam-llm-dev/Llama-3.2-1B-SAM-GGUF`, y endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-SAM | 1,2 B | No disponible | Explicaciones educativas, bajo consumo | Llama 3.2 Community License | Hugging Face (repo safetensors + GGUF) |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | No disponible en la informacion | Asistente generalista multilingue | Llama 3.2 Community License | Hugging Face (modelo base oficial) |
| Llama-3.2-1B (base) | 1,2 B | No disponible en la informacion | Modelo base sin ajuste instruct | Llama 3.2 Community License | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de otros fabricantes (por ejemplo, Qwen2.5-1.5B o Gemma-2-2B) en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia familia Llama 3.2.

## Limitaciones y advertencias

- Rendimiento matemático bajo y explícitamente desaconsejado por el autor para ese uso.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Llama 3.2, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de 1,2 B parámetros; el autor planea mitigarlo con RAG y verificación en Python en la versión 2.0.
- Limitación de idioma: solo inglés según los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License Agreement y a la política de uso aceptable de Meta; el uso comercial requiere cumplir dichos términos.
- Caveat para producción: los benchmarks publicados se basan en 20 preguntas y no cubren tareas generales; el modelo no está validado para escenarios críticos.
- El autor indica que la versión GGUF v1.1 equivale a la v1.3 en el repositorio GGUF, lo que puede generar confusión sobre versionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM
- Repositorio GGUF: https://huggingface.co/sam-llm-dev/Llama-3.2-1B-SAM-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Contacto del autor: samllmdev@gmail.com
