# unified-analytics/ops-coach-gemma-4-12b-MLX-4bit

## Resumen

`ops-coach-gemma-4-12b-MLX-4bit` es un ajuste fino (fine-tune) del modelo `google/gemma-4-12B-it` orientado a coaching operativo, liderazgo de equipos y mejora continua, publicado por Unified Analytics. El modelo está diseñado para actuar como asesor operativo en noruego bokmål (`nb`), sueco (`sv`) e inglés (`en`), con un enfoque de "escuchar primero y hacer preguntas de contexto" antes de proponer acciones, en lugar de volcar listas genéricas de recomendaciones.

La relevancia principal de esta versión concreta es su empaquetado nativo para Apple Silicon en formato MLX con cuantización mixta 4/8 bits (`mixed_4_8`, grupo 64, 5,41 bits por peso), lo que reduce el peso en disco a 7,6 GB y permite ejecutar el modelo completamente en local en un Mac con 16 GB o más de memoria unificada. Esto encaja con el caso de uso previsto: notas operativas internas, planes y conversaciones laborales sensibles no salen del equipo del usuario.

El modelo base declara una ventana de contexto nativa de 262.144 tokens y soporte nativo de modo de razonamiento (etiquetas think). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se indica licencia en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según modelo base `google/gemma-4-12B-it`); detalles internos no disponibles |
| Parámetros totales | No disponible (el nombre indica 12B, pero el recuento no está verificado) |
| Parámetros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (contexto nativo del modelo base) |
| Tipos de cuantización | MLX affine mixed 4/8-bit (`mixed_4_8`), group size 64, 5,41 bits por peso |
| Idiomas soportados | Noruego bokmål (`nb`), sueco (`sv`), inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | MLX (`safetensors`), librería `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `google/gemma-4-12B-it`, un modelo de la familia Gemma 4 con arquitectura transformer y soporte nativo de razonamiento (etiquetas think). El ajuste se ha especializado en dominios de coaching operativo, gestión de equipos, comunicación laboral y mejora continua, con datos y prompts orientados a un estilo conversacional "curiosity-first": preguntar antes de aconsejar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas del fine-tune más allá del empaquetado en cuantización mixta 4/8 bits para MLX, que combina precisión de 8 bits en capas sensibles con 4 bits en el resto para mantener calidad con menor huella de memoria. El modelo base declara soporte de modo de razonamiento, activable mediante `enable_thinking=True` en la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno en noruego bokmål, sueco e inglés.
- Razonamiento con modo de pensamiento activable (etiquetas think) para mejorar la memoria entre turnos y la disciplina de preguntas.
- Asesoramiento operativo: diagnóstico de problemas en turnos de trabajo, rutinas, calidad y comunicación de equipos.
- Formulación de preguntas de clarificación antes de proponer acciones (estilo "curiosity-first").
- Co-diseño de planes de mejora continua y pasos prácticos.
- Ejecución 100 % local en Apple Silicon mediante MLX, sin envío de datos a servicios externos.
- Servidor local compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Soporte de plantilla de chat con `apply_chat_template` y control de `enable_thinking`.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- **Coaching de supervisores de turno:** el modelo puede mantener conversaciones multi-turno sobre incidentes concretos (por ejemplo, desviaciones repetidas en caja) y guiar al supervisor con preguntas antes de proponer un plan de conversación con el empleado.
- **Análisis de problemas operativos internos:** un coordinador puede describir un problema de calidad (por ejemplo, errores de picking tras añadir un turno extra) y recibir un árbol de preguntas para diagnosticar la causa raíz sin exponer datos internos fuera del Mac.
- **Formación de mandos intermedios:** uso como sparring para ensayar conversaciones difíciles con empleados, con la ventaja de que el contenido sensible permanece local.
- **Mejora continua en equipos pequeños:** generación de borradores de rutinas, listas de verificación y planes de seguimiento adaptados al contexto real del día a día descrito por el usuario.
- **Asistencia multilingüe en organizaciones nórdicas:** atención en noruego bokmål y sueco dentro de la misma organización, con inglés como idioma puente, gracias al soporte declarado de los tres idiomas.
- **Despliegue en estaciones de trabajo locales:** integración mediante el servidor compatible con OpenAI de `mlx_vlm` para que otras herramientas internas del equipo consulten el modelo sin salir de la red local.
- **Documentación de reuniones y planes internos:** resumen y estructuración de notas operativas sensibles con contexto largo (hasta 262.144 tokens en el modelo base), manteniendo la confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Sí se publican métricas de rendimiento en hardware:

| Métrica | Resultado medido |
|---|---|
| Tamaño en disco | 7,6 GB |
| Cuantización | Affine mixed 4/8-bit (`mixed_4_8`, grupo 64, 5,41 bpw) |
| Memoria unificada recomendada | 16 GB o más |
| Velocidad de generación (Apple M5 Max, 128 GB) | ~47–53 tok/s |

Las mediciones se realizaron con `mlx-vlm 0.8.6` y `mlx 0.33.0`.

## Requisitos de hardware

- **VRAM / memoria unificada estimada:** 16 GB o más de memoria unificada en Apple Silicon para dejar margen a macOS y a contextos de 16K–32K tokens; el peso en disco es de 7,6 GB.
- **GPU recomendadas:** Apple Silicon (M-series) con 16 GB o más de memoria unificada; las pruebas se hicieron en un Apple M5 Max de 128 GB.
- **¿Cabe en GPU de consumo?** Sí, en Mac con Apple Silicon de 16 GB o más. Para GPUs NVIDIA/AMD o CPU se ofrecen versiones GGUF hermanas (`Q4_K_M` de 7,4 GB y `Q8_0` de 12,7 GB).
- **Opciones de despliegue:** `mlx-vlm` (CLI y Python), servidor local compatible con OpenAI (`python -m mlx_vlm.server --port 8080`), LM Studio con motor MLX. Para otras plataformas, las versiones GGUF con Ollama o `llama.cpp`.
- **Latencia y throughput:** ~47–53 tokens por segundo en Apple M5 Max con 128 GB de memoria unificada.
- **Ajustes recomendados:** temperatura 0,4–0,5, top-p 0,9–0,95, modo de razonamiento activado (`enable_thinking=True`) para mejor memoria multi-turno.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Hardware recomendado | Idiomas | Licencia |
|---|---|---|---|---|---|
| `ops-coach-gemma-4-12b-MLX-4bit` (este) | MLX 4-bit (`mixed_4_8`) | 7,6 GB | 16+ GB Apple Silicon | nb, sv, en | No disponible |
| `ops-coach-gemma-4-12b-MLX-8bit` | MLX 8-bit | 12,0 GB | 24+ GB Apple Silicon | nb, sv, en | No disponible |
| `ops-coach-gemma-4-31b-MLX-4bit` | MLX 4-bit (`mixed_4_6`) | 18,0 GB | 32+ GB Apple Silicon | 10 idiomas europeos | No disponible |
| `ops-coach-gemma-4-12b-GGUF` | GGUF (`Q4_K_M` / `Q8_0`) | 7,4 / 12,7 GB | Ollama / `llama.cpp` (NVIDIA, AMD, CPU, Mac) | nb, sv, en | No disponible |

No se dispone de datos de benchmarks comparativos entre estas variantes ni frente a modelos de otros proveedores.

## Limitaciones y advertencias

- **No es asesoramiento profesional:** el propio autor indica que no sustituye a asesoría legal certificada, atención médica o clínica, ni evaluaciones formales de salud ocupacional.
- **Licencia no especificada:** no se indica la licencia del modelo en la información disponible, lo que impide confirmar las condiciones de uso comercial; debe verificarse antes de producción.
- **Idiomas limitados:** solo noruego bokmål, sueco e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- **Riesgo de alucinación:** como modelo generativo, puede producir recomendaciones operativas o normativas inexactas; conviene validar las propuestas con fuentes internas.
- **Sesgos:** no se documentan sesgos conocidos del fine-tune; hereda los del modelo base, no analizados en la información disponible.
- **Plataforma:** esta variante está empaquetada para MLX y Apple Silicon; en otros entornos hay que usar las versiones GGUF hermanas.
- **Madurez del repositorio:** 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente (creado el 28 de diciembre de 2026) y no hay evidencia pública de uso en producción.
- **Capacidades no documentadas:** no se declara soporte de tool calling, agentes, visión ni audio; no asumirlos en integraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante MLX 8-bit: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-MLX-8bit
- Variante 31B MLX 4-bit: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-4bit
- Variante 31B MLX 8-bit: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-MLX-8bit
- Variante GGUF 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Variante GGUF 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Web del autor: https://unifiedanalytics.no
- Demo en vivo: https://coach.unifiedanalytics.no
- CINX: https://cinx.io
