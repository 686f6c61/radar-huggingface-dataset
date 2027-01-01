# unified-analytics/ops-coach-gemma-4-12b-MLX-4bit

## Resumen

`ops-coach-gemma-4-12b-MLX-4bit` es una compilación cuantizada de 4 bits en formato Apple MLX del modelo `ops-coach-gemma-4-12b`, un ajuste fino de `google/gemma-4-12B-it` publicado por Unified Analytics y orientado a coaching operativo, dirección de equipos, comunicación interna y mejora continua. El modelo está diseñado para escuchar primero, formular preguntas de contraste sobre el día a día y codiseñar pasos concretos, en lugar de entregar listas genéricas en el primer turno.

La base es Google Gemma 4 de 12.000 millones de parámetros en su variante instruct, con una ventana de contexto nativa de 262.144 tokens y soporte nativo de modo de razonamiento (*thinking*). El ajuste fino cubre el asesoramiento para mandos intermedios y supervisores en noruego bokmål (`nb`), sueco (`sv`), danés (`da`) e inglés (`en`).

Su relevancia actual radica en el despliegue local en Apple Silicon: con 7,6 GB en disco y una cuantización afín mixta 4/8 bits (`mixed_4_8`, group size 64, 5,41 bits por peso), el modelo cabe en un Mac con 16 GB o más de memoria unificada y alcanza entre 47 y 53 tokens por segundo en un M5 Max. Esto permite tratar notas operativas internas y planes de equipo sin que salgan del equipo local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (variante `gemma4_unified`, decodificador causal) |
| Parámetros totales | 12B (según `base_model: google/gemma-4-12B-it`; el autor no publica recuento propio) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (nativa del modelo base) |
| Tipos de cuantización | Afín mixta 4/8 bits (`mixed_4_8`), group size 64, 5,41 bpw; también existe versión MLX 8 bits y GGUF `Q4_K_M`/`Q8_0` en repositorios hermanos |
| Idiomas soportados | Noruego bokmål (`nb`), sueco (`sv`), danés (`da`), inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (`mlx`, `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo se deriva de `google/gemma-4-12B-it`, una arquitectura transformer de decodificación causal de 12B parámetros con 262.144 tokens de contexto y soporte nativo de etiquetas *think* para razonamiento. El ajuste fino realizado por Unified Analytics especializa el modelo base en asesoramiento operativo y coaching de gestión; la model card no detalla el tamaño del corpus de ajuste, su composición, ni si se emplearon fases de RLHF, DPO u otras técnicas de alineación preferencial.

La cuantización se ha hecho con una estela afín mixta 4/8 bits (`mixed_4_8`, group size 64) que alcanza 5,41 bits por peso y reduce el tamaño en disco a 7,6 GB. Los modelos Gemma 4 en Apple Silicon requieren la biblioteca `mlx-vlm` (no `mlx-lm`) para el soporte nativo de la arquitectura. La model card recomienda temperatura 0,4–0,5, top-p 0,9–0,95 y mantener activado el modo de razonamiento (`enable_thinking=True`) para conservar la memoria multiturno y la disciplina de preguntas del comportamiento ajustado.

## Capacidades

- Generación de texto conversacional en sesiones multiturno con gestión explícita de memoria de conversación.
- Modo de razonamiento nativo (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Capacidad declarada de «preguntar antes de recetar»: el ajuste fino promueve la formulación de preguntas de contraste sobre el contexto operativo real del usuario.
- Asesoramiento operativo: análisis de incidencias recurrentes, errores de picking, cambios de turno, rutinas operativas y planes de mejora continua.
- Coaching de gestión y liderazgo: preparación de conversaciones con personas del equipo, retroalimentación y comunicación interna.
- Multilingüismo limitado a cuatro idiomas europeos: noruego bokmål, sueco, danés e inglés.
- Compatibilidad con plantilla de chat (`apply_chat_template`) y con el servidor OpenAI-compatible de `mlx-vlm`.
- No se declaran capacidades de visión, audio, tool calling ni autonomous agents en la model card, aunque el modelo base Gemma 4 sea multimodal según la etiqueta `mlx-vlm` del repositorio; la ficha del ajuste no documenta uso específico de visión.

## Casos de uso

- Preparación de conversaciones de retroalimentación con personal: un supervisor describe una incidencia (por ejemplo, tres errores de caja en dos semanas) y el modelo devuelve preguntas de encuadre y un guion de conversación adaptado al contexto local, con las recomendaciones de ajuste de temperatura y modo de razonamiento.
- Análisis de incidencias operativas: ante el aumento de errores de picking tras añadir un turno extra, el modelo estructura hipótesis, pide datos al usuario y propone un plan de contención y verificación, sin salir del equipo.
- Onboarding de mandos intermedios: el modelo actúa como sparring diario de rutinas de gestión y comunicación, con contexto multiturno y la ventana de 262.144 tokens del modelo base para incorporar documentos operativos extensos.
- Atención a equipos multilingües nórdicos: al soportar bokmål, sueco y danés además de inglés, un mismo despliegue cubre plantillas en Noruega, Suecia y Dinamarca sin traducir manualmente.
- Despliegue local en entornos con datos sensibles: empresas que no pueden enviar notas internas a la nube pueden servirlo en un Mac con 16 GB o más mediante `mlx-vlm.server` y exponerlo como API OpenAI-compatible en red interna.
- Prototipado rápido de asistentes de dirección en Apple Silicon: la versión 4 bits (7,6 GB) permite iterar en un portátil de desarrollador antes de pasar a la versión 8 bits o al GGUF para producción en infraestructura NVIDIA o AMD.
- Formación y simulación de casos: coaches internos pueden generar escenarios de gestión con el modelo y revisar las respuestas del asistente con el modo de razonamiento activado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni equivalentes). Los únicos datos medidos publicados son de despliegue:

| Métrica | Resultado medido |
|---|---|
| Tamaño en disco | 7,6 GB |
| Cuantización | Afín mixta 4/8 bits (`mixed_4_8`), group size 64, 5,41 bpw |
| Memoria unificada recomendada | 16 GB o más |
| Velocidad de generación (M5 Max, 128 GB, `mlx-vlm 0.8.6`, `mlx 0.33.0`) | ~47–53 tokens/s |

Condiciones de medición: Apple M5 Max con 128 GB de memoria unificada, `mlx-vlm 0.8.6` y `mlx 0.33.0`. El resto de benchmarks de calidad, evaluación multilingüe y comparativas frente a modelos similares no están disponibles.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16 GB o más de memoria unificada en Apple Silicon, con margen para macOS y contexto de 16.000–32.000 tokens según la model card.
- GPU recomendadas: Apple Silicon con 16+ GB unificados para esta versión; la versión 8 bits exige 24+ GB; la versión de 31B en 4 bits exige 32+ GB y en 8 bits 48–64+ GB.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB o más. La versión GGUF `Q4_K_M` (7,4 GB) está pensada para Ollama/`llama.cpp` en NVIDIA, AMD, CPU y Mac, con el equivalente a una GPU de 8–12 GB de VRAM, si bien el autor no publica cifras por GPU concreta.
- Opciones de despliegue: `mlx-vlm` (CLI, Python y servidor OpenAI-compatible), LM Studio con motor MLX, y las versiones GGUF para Ollama y `llama.cpp`.
- Latencia y throughput: ~47–53 tokens/s de generación en Apple M5 Max con 128 GB; el time-to-first-token y el throughput en otras GPUs no están publicados.

## Comparativa con modelos similares

| Modelo | Formato / tamaños | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| `ops-coach-gemma-4-12b-MLX-4bit` (este) | MLX 4bit mixto, 7,6 GB | 262.144 tokens | No disponible | Apple Silicon 16+ GB | 4 idiomas nórdicos e inglés |
| `ops-coach-gemma-4-12b-MLX-8bit` (hermano) | MLX 8bit, 12,0 GB | 262.144 tokens | No disponible | Apple Silicon 24+ GB | Misma especialización, mayor fidelidad |
| `ops-coach-gemma-4-31b-MLX-4bit` (hermano) | MLX 4bit, 18,0 GB | No disponible | No disponible | Apple Silicon 32+ GB | 31B y 10 idiomas europeos |
| `ops-coach-gemma-4-12b-GGUF` (hermano) | GGUF `Q4_K_M`/`Q8_0`, 7,4 / 12,7 GB | 262.144 tokens | No disponible | Ollama/`llama.cpp` en NVIDIA, AMD, CPU y Mac | Mismos idiomas que la versión MLX 4bit |
| `google/gemma-4-12B-it` (base) | Diversos | 262.144 tokens | No disponible | Según cuantización | Sin especialización en coaching operativo |

No se dispone de comparativas frente a modelos externos de tamaño equivalente con datos de rendimiento verificables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos del ajuste fino; al derivar de Gemma 4, puede heredar los del modelo base, que tampoco se detallan.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de calibración; el uso en contextos de gestión exige revisión humana.
- Ámbito declarado: el modelo está pensado para líderes operativos y supervisores y **no sustituye** asesoría legal, atención médica o clínica, ni evaluaciones formales de salud laboral.
- Idiomas: limitado a bokmål, sueco, danés e inglés; se declara `da` en las etiquetas pero la lista de idiomas del campo `language` solo incluye `nb`, `sv` y `en`, lo que conviene verificar en pruebas.
- Licencia y uso comercial: la licencia no está disponible en el repositorio. No debe asumirse uso comercial libre hasta confirmarla con el autor y con los términos de la licencia del modelo base `google/gemma-4-12B-it`.
- Compatibilidad: requiere `mlx-vlm`, no `mlx-lm`, para Gemma 4 en Apple Silicon; entornos fuera de MLX deben pasar por las versiones GGUF.
- Ventana de contexto: aunque el modelo base declara 262.144 tokens, el autor recomienda un rango práctico de 16.000–32.000 tokens con 16 GB de memoria unificada, por lo que un contexto realista es mucho menor que el máximo teórico.
- Madurez: 36 descargas y 13 «likes» en el momento de redactar; sin benchmarks públicos publicados, la calidad del ajuste no está validada de forma independiente.
- Despliegue: las cifras de velocidad (47–53 tok/s) proceden de un único hardware (Apple M5 Max de 128 GB), por lo que no son extrapolables a Macs de 16 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-4bit
- Sitio del autor: https://unifiedanalytics.no
- Demo en vivo: https://coach.unifiedanalytics.no
- Colaborador: https://cinx.io
- Repositorio hermano MLX 8bit (12B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-8bit
- Repositorio hermano MLX 4bit (31B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-4bit
- Repositorio hermano MLX 8bit (31B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-8bit
- Repositorio hermano GGUF (12B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Repositorio hermano GGUF (31B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
