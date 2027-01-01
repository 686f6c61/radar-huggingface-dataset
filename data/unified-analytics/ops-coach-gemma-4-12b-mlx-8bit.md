# unified-analytics/ops-coach-gemma-4-12b-MLX-8bit

## Resumen

`ops-coach-gemma-4-12b-MLX-8bit` es una build cuantizada a 8 bits en formato Apple MLX del modelo de coaching operativo `ops-coach-gemma-4-12b`, publicado por Unified Analytics y afinado a partir de `google/gemma-4-12B-it`. Está especializado en liderazgo operativo, gestión de equipos, comunicación en el puesto de trabajo y mejora continua, con soporte para noruego bokmål (`nb`), sueco (`sv`), danés (`da`) e inglés (`en`).

El modelo está diseñado para escuchar primero, formular preguntas concretas sobre la jornada laboral real del usuario y co-diseñar siguientes pasos prácticos, en lugar de volcar listas de comprobación genéricas en el primer turno. Su valor diferencial es la ejecución 100 % local en Apple Silicon mediante `mlx-vlm` o LM Studio: las notas operativas sensibles, planes internos y conversaciones de trabajo no salen del Mac.

La release ocupa 12,0 GB en disco con cuantización afín de 8 bits (group size 64, descrita por el autor como casi sin pérdida frente a BF16) y hereda del modelo base una ventana de contexto nativa de 262.144 tokens y soporte nativo de razonamiento (etiquetas think). A fecha de la ficha registra 76 descargas y 15 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (family Gemma 4, modelo base `google/gemma-4-12B-it`) |
| Parámetros totales | 12B (según nombre del modelo y model card; recuento no verificado) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativa del modelo base) |
| Tipos de cuantización | MLX 8-bit afín, group size 64 (esta release); MLX 4-bit `mixed_4_8` en el repo hermano |
| Idiomas soportados | `nb`, `sv`, `da`, `en` (los tags de idioma del repo solo listan `nb`, `sv`, `en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato Apple MLX (`mlx-vlm`); existen releases GGUF hermanas |
| Librería | `mlx` (requiere `mlx-vlm`, no `mlx-lm`) |
| Tamaño en disco | 12,0 GB |
| Tamaño del repo | 25,5 GB |
| Pipeline | text-generation |
| Región declarada | `eu` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de instrucciones de `google/gemma-4-12B-it`, identificado en los tags del repositorio como arquitectura `gemma4_unified`. La model card no detalla la topología interna (número de capas, tipo de atención, cabezas) ni el proceso de entrenamiento: no se indica el volumen de tokens de ajuste, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Lo único documentado es el objetivo de especialización (coaching operativo y de liderazgo) y el soporte nativo de razonamiento heredado del modelo base, activable mediante `enable_thinking=True` en el chat template.

Técnicamente, la release aplica cuantización afín de 8 bits con group size 64 sobre los pesos del modelo afinado, lo que reduce el peso en disco a 12,0 GB manteniendo, según el autor, una fidelidad casi equivalente a BF16. El autor documenta además variantes de cuantización en 4 bits (`mixed_4_8` para la build de 12B; `mixed_4_6` para la de 31B) y versiones GGUF con `Q4_K_M`, `Q5_K_M` y `Q8_0`, lo que indica un pipeline de cuantización multi-formato sobre el mismo fine-tune.

## Capacidades

- Generación de texto conversacional multi-turno orientada a coaching operativo y de gestión.
- Razonamiento explícito mediante etiquetas think, activable con `enable_thinking=True`; el autor recomienda mantenerlo activado para mayor disciplina de memoria y curiosidad, aunque funciona también desactivado.
- Formulación de preguntas de diagnóstico antes de proponer cambios (comportamiento entrenado: escuchar y preguntar antes de recomendar).
- Acompañamiento en comunicación de equipo, rutinas, traspasos de turno y mejora continua.
- Multilingüismo en noruego bokmål, sueco, danés e inglés, con entrenamiento declarado en los cuatro idiomas (aunque los tags del repositorio listan únicamente `nb`, `sv`, `en`).
- Ejecución local con privacidad total: el autor declara que las notas operativas no abandonan el dispositivo.
- Capacidades de visión: la librería declarada (`mlx-vlm`) y los tags `mlx-vlm` sugieren soporte multimodal heredado del modelo base, pero la model card no documenta capacidades de visión.
- Tool calling / function calling: no disponible (no se menciona en la model card).

## Casos de uso

- **Coaching operativo local en Apple Silicon**: un responsable de turno puede mantener una conversación multi-turno con el modelo sobre problemas concretos de su jornada (conflictos entre turnos, calidad, traspasos) sin que los datos salgan del Mac, gracias a la build MLX ejecutada con `mlx-vlm` o LM Studio.
- **Preparación de conversaciones difíciles con equipos**: el modelo está entrenado para preguntar primero por el contexto real y después co-diseñar siguientes pasos, lo que encaja en sesiones de sparring previas a reuniones de feedback o mediación entre supervisores.
- **RAG sobre documentación interna con contexto largo**: con 262.144 tokens de ventana nativa, permite cargar manuales de procedimiento, actas y notas de turno extensas para consultas de gestión sin trocear en exceso; el autor recomienda 24 GB+ de memoria unificada precisamente para RAG con documentos largos.
- **Servidor local compatible con OpenAI**: mediante `python -m mlx_vlm.server --port 8080` se expone el modelo como API local, integrándolo en herramientas internas de soporte a coordinadores sin depender de servicios en la nube.
- **Mejora continua en equipos nórdicos**: el soporte nativo de `nb`, `sv` y `da` permite desplegar el mismo modelo en fábricas, almacenes o servicios de Suecia, Noruega y Dinamarca para análisis de incidentes y propuestas de mejora en la lengua del equipo.
- **Formación de mandos intermedios**: se puede usar como sparring interactivo para supervisores y coordinadores, con temperatura recomendada 0,4–0,5 y razonamiento activado para mantener la disciplina de preguntas antes de recomendaciones.
- **Punto de partida para desarrollo de asistentes de liderazgo en local**: el fine-tune y sus cuantizaciones (MLX 4/8 bits y GGUF) permiten evaluar el flujo completo de despliegue local antes de adaptarlo a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones frente a `google/gemma-4-12B-it` u otros modelos.

Los únicos datos de rendimiento proporcionados son medidas de inferencia en hardware concreto:

| Métrica | Resultado medido |
|---|---|
| Hardware de prueba | Apple M5 Max (128 GB de memoria unificada) |
| Librería / versión | `mlx-vlm 0.8.6`, `mlx 0.33.0` |
| Velocidad de generación | ~31–36 tok/s |
| Tamaño en disco | 12,0 GB |
| Cuantización | Afín 8 bits, group size 64 |

## Requisitos de hardware

- **Plataforma**: exclusivamente Apple Silicon (MLX). No está pensada para GPU NVIDIA o AMD; para esas plataformas el autor publica releases GGUF hermanas (`Q4_K_M` / `Q8_0`, 7,4 / 12,7 GB) para Ollama y `llama.cpp`.
- **Memoria unificada recomendada**: 24 GB+ según el autor; ideal para documentos largos de RAG y coaching multi-turno. La build de 4 bits (7,6 GB) está orientada a Macs con 16 GB+.
- **Peso en disco**: 12,0 GB (esta build); el repo completo ocupa 25,5 GB.
- **Cabe en Mac consumer**: sí, en Apple Silicon con 24 GB de memoria unificada o más (M-series Pro/Max, y todos los M5 Max con 128 GB en la prueba publicada).
- **Opciones de despliegue**: CLI de `mlx-vlm` (`python -m mlx_vlm.generate`), API Python de `mlx-vlm`, servidor compatible con OpenAI (`python -m mlx_vlm.server`), LM Studio (motor MLX) y GGUF vía Ollama/`llama.cpp` para planes alternativos.
- **Latencia y throughput**: ~31–36 tok/s en M5 Max de 128 GB con `mlx-vlm 0.8.6`; no hay datos para otros chips.
- **Ajustes de inferencia recomendados**: temperatura 0,4–0,5, top-p 0,9–0,95, `enable_thinking=True`.
- **Nota técnica**: Gemma 4 requiere `mlx-vlm` (no `mlx-lm`) para soporte nativo de arquitectura en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Formato / tamaño | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| **ops-coach-gemma-4-12b-MLX-8bit** (este) | MLX 8-bit, 12,0 GB | 12B | 262.144 | no disponible | HF, Apple Silicon | ~31–36 tok/s en M5 Max; sin benchmarks de calidad |
| `unified-analytics/ops-coach-gemma-4-12b-MLX-4bit` | MLX 4-bit `mixed_4_8`, 7,6 GB | 12B | 262.144 | no disponible | HF, Apple Silicon (16 GB+) | no disponible |
| `unified-analytics/ops-coach-gemma-4-31b-MLX-4bit` / `-8bit` | MLX 4/8-bit, 18,0 / 31,0 GB | 31B | no disponible | no disponible | HF, Apple Silicon (32 GB+ / 48–64 GB+), 10 idiomas europeos | no disponible |
| `unified-analytics/ops-coach-gemma-4-12b-GGUF` | GGUF `Q4_K_M`/`Q8_0`, 7,4/12,7 GB | 12B | 262.144 (heredado del base) | no disponible | HF, Ollama/`llama.cpp` (NVIDIA, AMD, CPU, Mac) | no disponible |
| `google/gemma-4-12B-it` (modelo base) | safetensors (BF16) | 12B | 262.144 | no disponible | HF | no disponible |

No se dispone de terceros comparables fuera de la familia Unified Analytics. No hay datos de benchmarks que permitan comparar calidad de salida entre estas variantes; la tabla refleja únicamente formato, tamaño y hardware objetivo declarados por el autor.

## Limitaciones y advertencias

- **Licencia**: no disponible. La model card no especifica términos; no se puede garantizar que el uso comercial esté permitido sin consultar la licencia del modelo base `google/gemma-4-12B-it`.
- **Alucinaciones**: no hay evaluación de fiabilidad publicada; el modelo es un fine-tune conversacional y puede producir recomendaciones plausibles pero incorrectas en contextos de gestión.
- **Ámbito**: el autor declara explícitamente que no sustituye a asesoría legal certificada, atención médica o clínica, ni evaluaciones formales de salud ocupacional.
- **Idiomas**: aunque la card declara `nb`, `sv`, `da` y `en`, los tags del repositorio solo listan `nb`, `sv` y `en`; la cobertura real de danés debe verificarse. No hay soporte documentado de castellano.
- **Idiomas/cultura**: entrenado específicamente para contextos laborales nórdicos y gestión operativa; su uso en otros dominios o culturas no está validado.
- **Cuantización**: se describe como casi sin pérdida frente a BF16, pero no hay campaña de evaluación que lo cuantifique frente al modelo base.
- **Exclusividad de plataforma**: la build MLX solo es funcional en Apple Silicon; en otros entornos hay que acudir a las releases GGUF.
- **Recuento de parámetros**: el alcance de los 12B no está verificado externamente; no se debe inferir VRAM o tamaño desde ese valor.
- **Librería**: requiere `mlx-vlm` (versiones probadas 0.8.6 con `mlx 0.33.0`); usar `mlx-lm` puede fallar por falta de soporte de arquitectura.
- **Privacidad**: la principal ventaja declarada (ejecución local) depende de no configurar el servidor `mlx_vlm.server` en red abierta ni exponer los logs; el autor no documenta controles de seguridad adicionales.
- **Tool calling**: no consta soporte de function calling, por lo que no es adecuado para pipelines agénticos que requieran invocar herramientas.
- **Volumen de descargas**: 76 descargas y 15 likes en el momento de la ficha; la validación comunitaria es aún limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-8bit
- Modelo base `google/gemma-4-12B-it`: https://huggingface.co/google/gemma-4-12B-it
- Hermano MLX 4-bit (12B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-4bit
- Hermano MLX 4-bit (31B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-4bit
- Hermano MLX 8-bit (31B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-8bit
- Hermano GGUF (12B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Hermano GGUF (31B): https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Editor del modelo: https://unifiedanalytics.no
- Demo en línea: https://coach.unifiedanalytics.no
- CINX: https://cinx.io
- Librería `mlx-vlm`: no se proporciona URL en la información disponible
- Paper / blog técnico: no disponible
