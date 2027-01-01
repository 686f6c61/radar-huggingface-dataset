# unified-analytics/ops-coach-gemma-4-12b-GGUF

## Resumen

`ops-coach-gemma-4-12b-GGUF` es un modelo afinado (fine-tune) de `google/gemma-4-12B-it` publicado por Unified Analytics y distribuido en formato GGUF para inferencia 100 % local. Está orientado a coaching operativo, liderazgo de equipos, comunicación interna y mejora continua, con un enfoque declarado de "escuchar primero" y formular preguntas fundamentadas antes de proponer planes de acción. Cubre cuatro idiomas: noruego bokmål (`nb`), sueco (`sv`), danés (`da`) e inglés (`en`).

El modelo cuenta con 11.907.350.576 parámetros (aproximadamente 12B) y hereda del modelo base una ventana de contexto nativa de 262.144 tokens, además de soporte nativo de razonamiento por pasos (etiquetas think) que puede activarse o desactivarse. Su relevancia actual radica en que permite desplegar un asesor operativo multilingüe en hardware modesto o de segunda mano (por ejemplo, una Quadro RTX 5000 de 2019 con 16 GB) sin enviar notas internas, planes o conversaciones laborales a servicios en la nube.

La distribución se organiza en dos cuantizaciones GGUF (`Q4_K_M` de 7,38 GB y `Q8_0` de 12,67 GB) y el repositorio ocupa 100,3 GB. El modelo está pensado para flujos RAG locales y para su uso con Ollama, LM Studio y `llama.cpp`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B-it`; familia Gemma 4) |
| Parámetros totales | 11.907.350.576 (~12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos (recomendado 16K–32K según VRAM) |
| Tipos de cuantización | GGUF: `Q4_K_M` (7,38 GB) y `Q8_0` (12,67 GB) |
| Idiomas soportados | `nb` (noruego bokmål), `sv` (sueco), `da` (danés), `en` (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del fine-tune en la información disponible. El modelo deriva de `google/gemma-4-12B-it`, una variante instruct de la familia Gemma 4 con 12B de parámetros, ventana de contexto nativa de 262.144 tokens y soporte nativo de modo de razonamiento (etiquetas think). El ajuste se ha especializado en dominios de gestión operativa, liderazgo y comunicación en el puesto de trabajo para los cuatro idiomas indicados.

La model card menciona que el modelo funciona tanto con el razonamiento activado como desactivado, y que se recomienda mantenerlo activado (Ollama `think: true`, `llama-server --jinja`) para obtener la mejor disciplina de preguntas y memoria multiturno. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto conversacional en noruego bokmål, sueco, danés e inglés.
- Coaching operativo y de gestión: diagnóstico de situaciones de trabajo, formulación de preguntas y co-diseño de planes de acción.
- Comunicación de equipos y liderazgo: preparación de conversaciones, feedback y planes de mejora continua.
- Razonamiento por pasos opcional (etiquetas think) activable o desactivable.
- Conversaciones multiturno con memoria de contexto extensa (hasta 262.144 tokens nativos).
- Integración en flujos RAG locales (etiqueta `rag` declarada por el autor).
- Ejecución 100 % local compatible con Ollama, LM Studio y `llama.cpp`.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asesor operativo interno en pymes nórdicas: se despliega en local con Ollama y permite a mandos intermedios discutir situaciones de equipo sin que las notas salgan de la oficina, gracias a la ejecución 100 % local y a la cobertura de `nb`, `sv`, `da` y `en`.
- Preparación de reuniones uno a uno: el modelo formula preguntas de diagnóstico antes de proponer planes, lo que resulta útil para estructurar conversaciones de feedback y seguimiento de objetivos.
- Apoyo a la mejora continua: con RAG sobre documentos internos de procesos, el modelo puede comentar procedimientos y proponer iteraciones usando su ventana de contexto de hasta 32K en GPUs de 16–24 GB.
- Formación de nuevos responsables: conversaciones simuladas de gestión y liderazgo en el idioma del empleado, aprovechando el multilingüismo en los cuatro idiomas soportados.
- Asistencia a la redacción de comunicaciones internas: borradores de anuncios, actas y mensajes de equipo en noruego, sueco, danés o inglés con temperatura recomendada de 0,5 para una redacción más precisa.
- Análisis de documentos operativos extensos: con cuantización `Q8_0` y contextos de 64K–128K en GPUs de 24 GB o Macs de 32 GB, revisar varios documentos de proceso en una misma sesión.
- Despliegue en entornos con hardware legado: equipos con Quadro RTX 5000 de 16 GB o RTX 3060 de 12 GB pueden ejecutar `Q4_K_M` íntegramente en GPU con 16K de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una medición de rendimiento de inferencia en hardware concreto:

| Métrica (Quadro RTX 5000 16 GB, 2019) | Resultado medido |
|---|---|
| Cuantización y contexto | `Q4_K_M`, 16.384 tokens, temperatura 0,5, razonamiento activado |
| Offload a GPU | 100 % GPU (sin derrame a CPU) |
| VRAM usada (contexto 16K) | 10,2 GB / 16,4 GB (6,2 GB libres) |
| Procesamiento de prompt en caliente | 1.005,8 tok/s |
| Velocidad de generación en caliente | 43,2 tok/s de media (42,4–44,3 tok/s en 6 turnos) |
| Tiempo por turno completo (razonamiento + respuesta) | 4,5–6,7 s (12,2 s para un plan detallado de 490 tokens) |
| Temperatura de GPU | 47 °C |

## Requisitos de hardware

- VRAM estimada para inferencia: `Q4_K_M` (7,38 GB) requiere 10–12 GB de VRAM con contexto de 16K–32K (medido: 10,2 GB con 16K); `Q8_0` (12,67 GB) requiere 16–24 GB de VRAM.
- GPUs recomendadas por el autor: RTX 3060 12 GB (~32–38 tok/s con `Q4_K_M`), Quadro RTX 5000 16 GB (43,2 tok/s medidos), RTX 4060 Ti 16 GB (~26–32 tok/s), RTX 5060 Ti 16 GB (~45–55 tok/s), RTX 3090 24 GB (~70–85 tok/s, apta para `Q8_0` y contextos de 32K–64K).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con `Q4_K_M`; para `Q8_0` se recomienda un mínimo de 16–24 GB.
- Apple Silicon: Mac mini M4 de 16 GB (~12–16 tok/s con `Q4_K_M`) y equipos de 24 GB o más para `Q8_0`.
- Opciones de despliegue: Ollama (`ollama run hf.co/unified-analytics/ops-coach-gemma-4-12b-GGUF:Q4_K_M`), LM Studio y `llama.cpp` (`llama-server --jinja`). No se mencionan vLLM ni TGI para este repositorio GGUF.
- Latencia y throughput estimados: 43,2 tok/s de generación media y 4,5–6,7 s por turno completo en la Quadro RTX 5000 16 GB de prueba; el rendimiento escala con el ancho de banda de memoria de la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-analytics/ops-coach-gemma-4-12b-GGUF` | ~12B | 262.144 tokens nativos | 43,2 tok/s en Quadro RTX 5000 16 GB con `Q4_K_M` | no disponible | GGUF en Hugging Face; demo en línea |
| `unified-analytics/ops-coach-gemma-4-31b-GGUF` (modelo hermano del mismo autor) | ~31B (según nombre) | no disponible | no disponible | no disponible | GGUF en Hugging Face; orientado a GPUs de 24 GB o más y 10 idiomas europeos |
| `google/gemma-4-12B-it` (modelo base) | ~12B | 262.144 tokens nativos | no disponible en la información proporcionada | no disponible | disponible en Hugging Face como modelo base |

No se han identificado otros modelos comparables de coaching operativo multilingüe nórdico en la información disponible.

## Limitaciones y advertencias

- Alucinación: como modelo de lenguaje de 12B, puede generar afirmaciones incorrectas sobre procedimientos, normativa laboral o situaciones internas; conviene contrastar con documentación propia.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero el fine-tune está orientado a un dominio concreto (gestión y liderazgo) y puede mostrar un sesgo hacia ese marco de respuesta.
- Idiomas: solo se garantizan `nb`, `sv`, `da` e `en`; no se documenta el comportamiento en castellano ni en otras lenguas. La etiqueta de modelo incluye `da`, aunque el listado de idiomas del Hub solo recoge `nb`, `sv` y `en`.
- Contexto: aunque el máximo nativo es de 262.144 tokens, el autor recomienda 16K–32K en hardware de 12–24 GB; usar el máximo exige GPUs de 24 GB o más con `Q8_0` o configuraciones específicas.
- Licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio o al autor.
- Modo de razonamiento: mantenerlo activado mejora el seguimiento multiturno, pero incrementa la latencia y el consumo de tokens por turno.
- Tamaño del repositorio: 100,3 GB; descargar solo el archivo GGUF necesario (`Q4_K_M` o `Q8_0`) para evitar consumos de disco excesivos.
- Producción: no se ofrecen garantías de calidad ni evaluaciones independientes; las métricas publicadas son de rendimiento de inferencia, no de calidad de respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Modelo base: `google/gemma-4-12B-it` (referenciado en los metadatos del repositorio)
- Modelo hermano de 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Sitio del autor: https://unifiedanalytics.no
- Demo en línea: https://coach.unifiedanalytics.no
- Ollama: https://ollama.com
- Artículo y paper: no disponible
