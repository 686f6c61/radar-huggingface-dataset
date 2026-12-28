# unified-analytics/ops-coach-gemma-4-12b-MLX-8bit

## Resumen

`ops-coach-gemma-4-12b-MLX-8bit` es una compilación cuantizada a 8 bits en formato MLX nativo para Apple Silicon de `ops-coach-gemma-4-12b`, un modelo afinado a partir de `google/gemma-4-12B-it` por Unified Analytics (Noruega) junto con CINX. Está orientado a coaching operativo, liderazgo de equipos, comunicación interna y mejora continua, con un enfoque conversacional que prioriza preguntas concretas sobre el contexto real del usuario antes de proponer cambios.

El modelo conserva la ventana de contexto nativa de 262.144 tokens del modelo base y el soporte de modo de razonamiento (etiquetas think), y cubre tres idiomas: noruego bokmål (`nb`), sueco (`sv`) e inglés (`en`). La cuantización es afín de 8 bits con tamaño de grupo 64, lo que según el autor ofrece una pérdida mínima frente a BF16 y ocupa 12,0 GB en disco.

Su relevancia radica en que permite ejecutar un modelo de 12B de forma completamente local en un Mac con Apple Silicon, sin enviar notas operativas, planes internos ni discusiones laborales sensibles a servicios en la nube. Se distribuye con la librería `mlx` y requiere `mlx-vlm` (no `mlx-lm`) para el soporte nativo de la arquitectura Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, modelo base `google/gemma-4-12B-it`) |
| Parametros totales | 12B (según el nombre del modelo; recuento no verificado por la plataforma) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (nativo del modelo base) |
| Tipos de cuantizacion | MLX 8-bit afín, tamaño de grupo 64; existe versión hermana en MLX 4-bit (`mixed_4_8`) y versiones GGUF `Q4_K_M` / `Q8_0` |
| Idiomas soportados | Noruego bokmål (`nb`), sueco (`sv`), inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (12,0 GB en disco); versiones GGUF disponibles en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) de `google/gemma-4-12B-it`, un transformer de 12B parámetros con 262.144 tokens de contexto nativo y soporte nativo de razonamiento (etiquetas think). La cuantización aplicada en este repositorio es MLX 8-bit afín con grupo de 64, que el autor describe como prácticamente sin pérdida frente a BF16. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas como RLHF o DPO.

La innovación destacable no es arquitectónica sino de despliegue: el modelo se empaqueta para ejecutarse de forma nativa en Apple Silicon mediante `mlx-vlm`, con soporte de servidor local compatible con la API de OpenAI (`python -m mlx_vlm.server`) e integración directa en LM Studio. El ajuste fino está orientado a un estilo conversacional concreto: escuchar primero, formular preguntas fundamentadas sobre la jornada laboral real y codiseñar pasos prácticos, en lugar de volcar listas genéricas en el primer turno.

## Capacidades

- Generación de texto conversacional multi-turno con memoria de contexto larga (hasta 262.144 tokens).
- Modo de razonamiento (etiquetas think) activable mediante `enable_thinking=True`; el autor recomienda mantenerlo activo para la mejor disciplina de memoria y curiosidad, aunque funciona también desactivado.
- Coaching operativo y sparring de gestión: liderazgo, rutinas, trabajo en equipo, comunicación y mejora continua.
- Capacidad multilingüe en noruego bokmål, sueco e inglés.
- Integración con plantillas de chat (`apply_chat_template`) y mensajes de sistema para definir el rol del asesor.
- Servidor local compatible con OpenAI para integración en aplicaciones.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Coaching de supervisores de turno: el modelo puede gestionar conversaciones multi-turno sobre conflictos entre turnos (por ejemplo, desacuerdos en limpieza y traspaso) gracias a su ventana de 262.144 tokens y a su estilo de preguntas fundamentadas antes de proponer cambios.
- Sparring de liderazgo para mandos intermedios: un coordinador puede plantear situaciones reales de su jornada y recibir preguntas concretas y pasos prácticos, con el modo de razonamiento activado para mantener coherencia entre turnos.
- Mejora continua en equipos operativos: análisis de rutinas y procesos internos en noruego o sueco, con la ventaja de que las notas operativas sensibles no salen del Mac del usuario.
- Asistente interno de comunicación de equipos: redacción y revisión de mensajes internos, traspasos de turno y documentación de rutinas en los tres idiomas soportados.
- Despliegue local con privacidad para sectores regulados: al ejecutarse íntegramente en Apple Silicon vía MLX o LM Studio, es adecuado para organizaciones que no pueden enviar discusiones laborales a APIs externas.
- Integración en herramientas internas mediante servidor local compatible con OpenAI: permite conectar el modelo a interfaces de chat corporativas o scripts de automatización sin dependencia de la nube.
- Formación y onboarding de nuevos responsables: el modelo puede servir como interlocutor de práctica para simular conversaciones de gestión antes de enfrentarse a situaciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta métricas de despliegue medidas en un Apple M5 Max (128 GB de memoria unificada) con `mlx-vlm 0.8.6` y `mlx 0.33.0`:

| Metrica | Resultado medido |
|---|---|
| Tamano en disco | 12,0 GB |
| Cuantizacion | 8-bit afín, grupo 64 (casi sin pérdida frente a BF16) |
| Memoria unificada recomendada | 24 GB o más |
| Velocidad de generacion (M5 Max) | ~31-36 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24 GB o más en Apple Silicon para el modelo de 12,0 GB, recomendado para documentos RAG largos y coaching multi-turno.
- GPU recomendadas: Apple Silicon con 24 GB o más de memoria unificada (el autor probó en un M5 Max de 128 GB); para la versión hermana de 4 bits se indica un mínimo de 16 GB.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon de 24 GB o más; para NVIDIA, AMD o CPU existen repositorios hermanos en GGUF (`Q4_K_M` de 7,4 GB y `Q8_0` de 12,7 GB) ejecutables con Ollama o `llama.cpp`.
- Opciones de despliegue: `mlx-vlm` (CLI y Python), servidor local compatible con OpenAI (`python -m mlx_vlm.server --port 8080`) y LM Studio con motor MLX. No se indica soporte de vLLM ni TGI para este formato.
- Latencia y throughput: ~31-36 tok/s en Apple M5 Max con `mlx-vlm 0.8.6`; no se reportan latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ops-coach-gemma-4-12b-MLX-8bit` (este) | 12B | 262.144 | MLX 8-bit, 12,0 GB | no disponible | Hugging Face |
| `ops-coach-gemma-4-12b-MLX-4bit` | 12B | 262.144 | MLX 4-bit (`mixed_4_8`), 7,6 GB | no disponible | Hugging Face |
| `ops-coach-gemma-4-12b-GGUF` | 12B | 262.144 | GGUF `Q4_K_M` 7,4 GB / `Q8_0` 12,7 GB | no disponible | Hugging Face |
| `ops-coach-gemma-4-31b-MLX-8bit` | 31B | no disponible | MLX 8-bit, 31,0 GB | no disponible | Hugging Face (10 idiomas europeos) |

Los repositorios hermanos comparten el mismo ajuste fino y difieren en formato, tamaño y hardware objetivo. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite uso comercial; conviene verificar la licencia del modelo base `google/gemma-4-12B-it` antes de desplegarlo en producción.
- Cobertura lingüística limitada a noruego bokmål, sueco e inglés; no se declara soporte de castellano ni de otros idiomas.
- El modelo está orientado a coaching operativo y de gestión; no sustituye a asesoría legal certificada, atención médica o clínica ni evaluaciones formales de salud laboral, según el propio autor.
- Riesgo de alucinación inherente a los modelos de lenguaje: las recomendaciones de gestión deben validarse con criterio humano, especialmente en contextos laborales con implicaciones legales o de seguridad.
- El recuento de parámetros de 12B no está verificado por la plataforma; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de ese dato.
- El formato MLX está restringido a Apple Silicon; para otros entornos es necesario recurrir a las versiones GGUF.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Version MLX 4-bit: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-4bit
- Version GGUF 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Version MLX 4-bit 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-4bit
- Version MLX 8-bit 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-8bit
- Version GGUF 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Demo en vivo: https://coach.unifiedanalytics.no
- Autor: https://unifiedanalytics.no
- Colaborador: https://cinx.io
