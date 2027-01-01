# rubararda2/nursing-assistant-sl

## Resumen

Nursing Assistant: Sl es un modelo de lenguaje bilingüe (turco e inglés) de aproximadamente 101,5 millones de parámetros, entrenado desde cero por el usuario de Hugging Face rubararda2 para la aplicación Wear OS homónima. Su propósito es funcionar completamente en local y sin conexión en relojes inteligentes, ofreciendo respuestas de teoría de enfermería educativa en un entorno con recursos muy limitados.

El repositorio contiene únicamente archivos GGUF compatibles con llama.cpp, con cuatro niveles de cuantización (Q4_K_M, Q8_0, F16 y F32) que van desde 66 MB hasta 406,8 MB, lo que permite desplegarlo en dispositivos Wear OS. La arquitectura, etiquetada como `qwen3` en llama.cpp, emplea 12 capas con dimensión oculta de 768, ventana de contexto de 1024 tokens y un tokenizador BPE byte-level de 24.576 tokens.

Es relevante para desarrolladores que necesitan modelos pequeños, de dominio específico y ejecutables en dispositivos, aunque su licencia aún no está definida y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3` (Pre-RMSNorm, GQA 12/4 cabezas, QK-Norm, SwiGLU, embeddings atados) |
| Parametros totales | 101.470.464 (~101,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16, F32 |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | other (según el autor, licencia aún no decidida) |
| Formato de pesos | GGUF (llama.cpp); sin safetensors publicados |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 12 capas, dimensión de modelo 768 y dimensión feed-forward 2304, con normalización Pre-RMSNorm, atención con GQA de 12 cabezas de consulta y 4 de clave/valor, QK-Norm, activación SwiGLU y embeddings atados. Según la model card, se entrenó desde cero ("trained from scratch") con una plantilla de chat delimitada por los tokens `<|system|>`, `<|user|>`, `<|assistant|>` y `<|eos|>`, integrada en el propio GGUF.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, procesos de ajuste (SFT, RLHF o DPO) ni innovaciones de decoding. La versión publicada es v4 (SFT), y el autor indica que futuras iteraciones se añadirán en carpetas `vX1/`, `vX2/`, etc.

## Capacidades

- Generación de texto conversacional en turco e inglés sobre teoría de enfermería (equipamiento, procedimientos, conceptos de cuidado).
- Conversación multiturno dentro del límite de contexto de 1024 tokens, gestionado mediante una plantilla de chat específica.
- Funcionamiento completamente offline: pensado para ejecutarse en dispositivos sin conexión a red.
- Ejecución en dispositivo (on-device) con llama.cpp y despliegue orientado a Wear OS.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades de código ni de matemáticas.

## Casos de uso

- Aplicación Wear OS de consulta rápida: integrada en la app del autor para responder preguntas básicas de enfermería desde el reloj, funcionando sin internet gracias a los GGUF de 66–108 MB.
- Asistente educativo en dispositivos sin conectividad: en aulas, clínicas rurales o entornos con red restringida, el modelo responde sobre conceptos de enfermería usando llama.cpp local.
- Apoyo a estudiantes de enfermería: repaso de conceptos básicos mediante preguntas y respuestas cortas dentro de la ventana de 1024 tokens.
- Demos de LLM en dispositivos muy limitados: sirve como ejemplo reproducible de un modelo de ~101 M parámetros entrenado desde cero y cuantizado para ejecutarse en hardware tipo reloj.
- Prototipado de asistentes de dominio específico: base para adaptar el pipeline GGUF y la plantilla de chat a otros dominios bilingües.
- Evaluación de cuantización en entornos de hardware restringido: comparar Q4_K_M, Q8_0, F16 y F32 en calidad y tamaño para dispositivos de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB con Q4_K_M (66 MB de pesos más overhead de contexto) y en torno a 1 GB con Q8_0 (108,8 MB de pesos más overhead). F16 (203,9 MB) y F32 (406,8 MB) requieren más memoria pero siguen siendo ligeros.
- GPU recomendadas: no hay recomendaciones específicas publicadas; dado el tamaño (101,5 M de parámetros) el modelo cabe en cualquier GPU de consumo moderna (RTX 4090/4080/3060, e incluso tarjetas de gama baja y dispositivos SoC tipo Wear OS).
- GPU de consumo: sí, cabe ampliamente; el caso objetivo es ejecutarse en un reloj Wear OS, por lo que también cabe en CPU y en dispositivos embebidos.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), con soporte de `llama-completion`; también podría ejecutarse en frontends compatibles con GGUF como Ollama o LM Studio, aunque no están documentados oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información detallada de modelos comparables en la misma categoría (asistentes de enfermería bilingües pequeño en GGUF). Como referencia genérica de modelos pequeños desplegables en llama.cpp:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nursing Assistant: Sl v4 | ~101,5 M | 1024 | tr, en | other (sin definir) | GGUF en Hugging Face |
| SmolLM2-135M | 135 M | 8192 | en (principal) | Apache 2.0 | safetensors y GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingüe | Apache 2.0 | safetensors y GGUF |

La comparativa se ofrece como contexto orientativo; no se han publicado evaluaciones comparativas del modelo frente a estas alternativas.

## Limitaciones y advertencias

- Uso exclusivamente educativo según la model card: no debe emplearse para diagnóstico, tratamiento ni dosificación personal.
- Licencia sin definir (`other`): el autor indica que la licencia todavía no está decidida, lo que supone un riesgo para uso comercial o redistribución en producción.
- Ventana de contexto muy corta (1024 tokens), lo que limita conversaciones largas y documentos extensos.
- Cobertura lingüística limitada a turco e inglés; no se garantiza calidad en otros idiomas.
- Modelo muy pequeño (~101,5 M) entrenado desde cero, con alta probabilidad de alucinaciones y errores factuales en temas médicos o especializados.
- No hay benchmarks ni evaluación publicada; se desconoce su precisión real en tareas de enfermería.
- No se documentan sesgos específicos, pero al ser un modelo bilingüe entrenado por un autor individual y con datos desconocidos, puede heredar sesgos de la fuente de entrenamiento.
- No se documenta soporte de tool calling ni integración con agentes; su uso en producción debe limitarse a respuestas informativas cortas.
- Riesgo de reproducción de contenido incorrecto en contextos clínicos: debe acompañarse siempre de avisos de no uso clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rubararda2/nursing-assistant-sl
- Descarga directa Q4_K_M: https://huggingface.co/rubararda2/nursing-assistant-sl/resolve/main/v4/nursing-assistant-sl-v4-q4_k_m.gguf
- Descarga directa Q8_0: https://huggingface.co/rubararda2/nursing-assistant-sl/resolve/main/v4/nursing-assistant-sl-v4-q8_0.gguf
- Descarga directa F16: https://huggingface.co/rubararda2/nursing-assistant-sl/resolve/main/v4/nursing-assistant-sl-v4-f16.gguf
- Descarga directa F32: https://huggingface.co/rubararda2/nursing-assistant-sl/resolve/main/v4/nursing-assistant-sl-v4-f32.gguf
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
