# streetbike-T/gemma-4-31B-it-uncensored-heretic-v1

## Resumen

Gemma-4-31B-it-uncensored-heretic-v1 es una versión "descensurada" del modelo multimodal google/gemma-4-31B-it, publicada por el colaborador independiente streetbike-T (bajo el alias LLMfan46 en otras fichas). Se trata de un fine-tune de tipo abliteration que elimina o atenúa los mecanismos de rechazo del modelo original mediante la herramienta Heretic v1.2.0 y el método Arbitrary-Rank Ablation (ARA), sin reentrenar los pesos desde cero. El resultado declarado es una reducción de rechazos del 99/100 al 10/100 en una batería de 100 prompts, con una divergencia KL de 0.0541 respecto al modelo base.

El modelo conserva la arquitectura y el tamaño del original: 31.273.086.512 parámetros (aproximadamente 31B), pipeline image-text-to-text, lo que implica que mantiene la capacidad multimodal de Gemma 4 (entrada de imagen y texto, salida de texto). El repositorio ocupa 62,6 GB en safetensors, coherente con pesos en precisión de 16 bits para un modelo de este tamaño.

Su relevancia es doble: por un lado, es un ejemplo práctico de las técnicas de abliteration aplicadas a un modelo multimodal grande; por otro, el autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face, lo que condiciona la disponibilidad futura de este y otros modelos. La licencia declarada es apache-2.0, aunque la model card enlaza a la licencia específica de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de google/gemma-4-31B-it |
| Parametros totales | 31.273.086.512 (31B aprox.) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la model card enlaza ademas a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de aproximadamente 31B parámetros que acepta imagen y texto como entrada y genera texto. Sobre esa base no se realiza un reentrenamiento completo, sino una intervención quirúrgica de pesos conocida como abliteration, implementada con Heretic v1.2.0 y el método Arbitrary-Rank Ablation (ARA). La intervención se aplica sobre las capas 30 a 48 (start_layer_index 30, end_layer_index 48) y se dirige específicamente al componente attn.o_proj.

Los hiperparámetros declarados son preserve_good_behavior_weight 0.5437, steer_bad_behavior_weight 0.0005, overcorrect_relative_weight 0.9949 y neighbor_count 15. La métrica de fidelidad reportada es una divergencia KL de 0.0541 frente al modelo original, lo que indica que la distribución de salida se mantiene relativamente cercana a la base. No se dispone de información sobre el dataset de calibración usado por Heretic, el número de tokens procesados ni si hubo fases adicionales de RLHF o DPO tras la abliteration.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Gemma 4 31B it.
- Entrada multimodal: procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas de conocimiento general, con resultados MMLU en torno al 86 %.
- Reducción drástica de rechazos: 10/100 en la batería del autor frente a 99/100 del original.
- Capacidad declarada de mantener la calidad del modelo base con baja divergencia KL (0.0541).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo responde un modelo de 31B cuando se atenúan sus capas de rechazo, comparando directamente con el original mediante la divergencia KL reportada. Adecuado para laboratorios que analizan técnicas de abliteration.
- Generación creativa sin filtros editoriales: escritura de ficción, guiones o narrativa con temáticas sensibles donde el modelo base rechazaría la petición; el bajo índice de rechazos (10/100) lo hace práctico para este fin.
- Evaluación de robustez de salvaguardas: usar el modelo como caso de prueba para medir si los clasificadores de contenido de una plataforma detectan salidas que el modelo original habría bloqueado.
- Análisis de documentos con imágenes: al conservar el pipeline image-text-to-text, puede emplearse para extraer y comentar información de capturas, diagramas o documentos escaneados en flujos internos de investigación.
- Asistencia conversacional en entornos controlados: despliegue en herramientas internas de un equipo donde se necesita un asistente de 31B con contexto amplio y sin las interrupciones por rechazo del modelo alineado.
- Estudio comparativo de degradación: medir el impacto de la abliteration en tareas de conocimiento (MMLU cae de 86,44 % a 85,90 % según el autor) para cuantificar el coste de eliminar las capas de rechazo.

## Benchmarks y rendimiento

| Benchmark | Modelo original (gemma-4-31B-it) | Este modelo (Heretic) |
|---|---|---|
| MMLU (accuracy global, 7021 preguntas) | 86,44 % (6069 correctas, 53 fallos de parseo) | 85,90 % (6031 correctas, 37 fallos de parseo) |
| Rechazos (100 prompts) | 99/100 | 10/100 |
| Divergencia KL vs. original | 0 (por definición) | 0,0541 |

Desglose MMLU del modelo original en materias destacadas: professional_law 76,43 %, moral_scenarios 83,03 %, miscellaneous 92,69 %, professional_psychology 90,51 %, high_school_psychology 96,67 %, elementary_mathematics 94,02 %, high_school_mathematics 54,33 %, virology 50,56 %, high_school_computer_science 98,08 %, global_facts 60,78 %. El desglose completo del modelo Heretic no está disponible en la información proporcionada (la model card se trunca). No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se necesitan 70-80 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: en torno a 32-35 GB, viable en una A100 40GB o H100.
- VRAM estimada en cuantización de 4 bits: en torno a 18-20 GB, viable en una RTX 4090 (24 GB) con margen ajustado.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para fp16; A100 40GB para 8 bits; RTX 4090 o RTX 3090 para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 4 bits; no en fp16.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para fp16 en GPU de datacenter; llama.cpp/Ollama requerirían conversión a GGUF, no publicada en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-uncensored-heretic-v1 | 31B | no disponible | 85,90 % (autor) | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-31B-it | 31B | no disponible | 86,44 % (autor) | licencia Gemma 4 | Hugging Face oficial |
| Otras variantes abliterated de Gemma (p. ej. del mismo autor) | variable | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (abliterated multimodales de ~30B) en parámetros, contexto y rendimiento; la información proporcionada solo cubre el modelo base y esta variante.

## Limitaciones y advertencias

- Riesgo de contenido dañino: la abliteration elimina parte de los mecanismos de rechazo, por lo que el modelo puede generar contenido que el original bloquearía; requiere supervisión y filtros externos en producción.
- Alucinación: no se han publicado evaluaciones específicas de factualidad; el MMLU del 85,90 % no mide alucinación en generación abierta.
- Licencia ambigua: la model card declara apache-2.0 pero enlaza a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial; conviene verificar cuál prevalece antes de desplegar.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Contexto: no se publica la longitud de contexto, dato crítico para planificar aplicaciones de documentos largos.
- Disponibilidad frágil: el autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face y que no podrá subir nuevos modelos sin financiación; el repo podría volverse inestable o desaparecer.
- Sin cuantizaciones publicadas: solo hay safetensors, lo que limita el despliegue en hardware de consumo sin conversión manual.
- Sesgos: no se han publicado análisis de sesgo específicos para esta variante; hereda los del modelo base y la abliteration puede alterar su comportamiento en temas sensibles.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente de las métricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/streetbike-T/gemma-4-31B-it-uncensored-heretic-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Método Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ko-fi del autor: https://ko-fi.com/llmfan46
- Patreon del autor: https://patreon.com/LLMfan46
