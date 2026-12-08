# richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code-GGUF

## Resumen

Qwen2.5-Coder-14B-Instruct-heretic1x-code-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code, a su vez un derivado del Qwen2.5-Coder-14B-Instruct de Alibaba. El autor, richardyoung, aplica una técnica de "abliteration" (eliminación de las direcciones de rechazo en el espacio de activaciones) sobre el modelo instructivo original, orientada a reducir las negativas del modelo ante peticiones que el alineamiento original bloquearía. El resultado se distribuye en múltiples niveles de cuantización GGUF para su uso con llama.cpp y Ollama.

El modelo conserva la arquitectura transformer densa de Qwen2.5-Coder-14B, con 14.770.033.664 parámetros reales, y está especializado en generación de código, razonamiento técnico y matemáticas. La relevancia de esta ficha radica en que combina un modelo de código de referencia con una modificación de alineamiento poco convencional, lo que lo hace útil para investigación sobre comportamiento de modelos, pero arriesgado para producción. El repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

La información disponible es limitada: la model card no detalla el proceso de abliteration ni los datos de entrenamiento del derivado. Esta ficha se apoya en las especificaciones conocidas de Qwen2.5-Coder-14B-Instruct y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5), decoder-only |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen2.5-Coder-14B-Instruct soporta 32.768 tokens nativos, ampliables a 131.072 con RoPE scaling) |
| Tipos de cuantizacion | GGUF en varios niveles (el repo ocupa 35,2 GB; niveles concretos no detallados en la informacion disponible) |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5-Coder es multilingue en codigo |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-14B-Instruct: un transformer decoder-only denso con atención de causalidad estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo original se entrenó con un corpus masivo de código y texto, seguido de una fase de instrucción supervisada y optimización por preferencias (DPO). Sobre esa base, el autor aplica una modificación de tipo "heretic" / "abliterated": se identifican las direcciones de activación asociadas al rechazo y se proyectan fuera de los pesos, de modo que el modelo pierde parte de su comportamiento de negativa ante ciertas peticiones.

No se dispone en la información proporcionada de detalles sobre cuántos tokens adicionales se usaron en el proceso de abliteration, ni sobre la composición exacta del dataset de ajuste, ni sobre si se aplicó un fine-tuning posterior en código (el sufijo "code" sugiere un ajuste específico, pero no está documentado). El repositorio incluye la etiqueta "imatrix", lo que indica que las cuantizaciones GGUF se generaron con matrices de importancia (importance matrix) para preservar calidad en los niveles bajos de bits.

## Capacidades

- Generación de código en múltiples lenguajes de programación (herencia de Qwen2.5-Coder), incluyendo completado, explicación y refactorización.
- Razonamiento técnico y matemáticas de nivel medio-alto, propio de un modelo de 14B especializado.
- Generación de texto conversacional multi-turno.
- Soporte de tool calling / function calling heredado del formato instructivo de Qwen2.5 (formato ChatML con herramientas).
- Capacidad de seguir instrucciones estructuradas y plantillas de chat.
- Comportamiento de rechazo reducido (abliterated): responde a peticiones que el modelo original rechazaría, lo que es relevante para investigación de alineamiento y para pruebas de robustez.
- Capacidades multilingües en código; el texto natural se declara solo en inglés en la model card.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y abliteration: comparar las respuestas del modelo heretic con las del Qwen2.5-Coder-14B-Instruct original para estudiar qué comportamientos se eliminan y qué efectos colaterales aparecen en calidad y coherencia.
- Generación de código en local con Ollama: el formato GGUF permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, usando cuantizaciones Q4_K_M o Q5_K_M para completado de código y explicaciones.
- Red teaming y pruebas de robustez: evaluar cómo un modelo sin rechazo maneja prompts adversarios, útil para construir filtros externos y políticas de seguridad en pipelines propios.
- Asistente de programación en entornos controlados: integrado en editores o CLI mediante llama.cpp, para autocompletado y generación de tests en proyectos internos donde el contenido generado se revisa antes de fusionar.
- Generación de documentación técnica y comentarios de código: el modelo puede producir docstrings y explicaciones a partir de fragmentos de código, con la ventaja de ejecutarse en hardware de consumo.
- Prototipado de agentes de código: con tool calling y contexto moderado, se puede usar para cadenas de razonamiento multi-paso en tareas de refactorización acotadas, siempre con validación humana.
- Experimentos de destilación o evaluación comparativa: servir como modelo "sin censura" de referencia en estudios que miden la degradación de capacidades tras la abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 14,77B parámetros, una cuantización Q4_K_M ronda los 9-10 GB; Q5_K_M en torno a 11-12 GB; Q8_0 cerca de 16 GB; F16 aproximadamente 30 GB. Los valores exactos dependen de los niveles incluidos en el repo (35,2 GB en total para todas las variantes).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o Q5_K_M con contexto amplio; RTX 3090/4080 (16-24 GB) para Q4/Q5; A100 40/80 GB o H100 para F16 y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con Q4_K_M y contexto moderado; en GPUs de 8 GB solo con cuantizaciones agresivas (Q3/Q2) y pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama en el repo), servidores compatibles con endpoints (etiqueta endpoints_compatible), y potencialmente vLLM si se convierte a safetensors (no incluido en este repo).
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del nivel de cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code-GGUF | 14,77B | no disponible (base: 32.768) | apache-2.0 | GGUF, gated | Abliterated, solo inglés declarado |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14,77B | 32.768 (131.072 con RoPE scaling) | apache-2.0 | safetensors, GGUF oficiales | Modelo de referencia, alineado |
| Qwen/Qwen2.5-Coder-7B-Instruct | ~7,6B | 32.768 | apache-2.0 | safetensors, GGUF | Menor huella, menor rendimiento en código |
| deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct | 15,7B (2,4B activos, MoE) | 128.000 | licencia propia | safetensors | MoE, más eficiente en inferencia |

## Limitaciones y advertencias

- La abliteration elimina parte del comportamiento de rechazo, lo que puede producir contenido inapropiado, inseguro o legalmente problemático; no es apto para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación inherente a los modelos de 14B, especialmente en matemáticas complejas y en APIs poco documentadas.
- El proceso de abliteration puede degradar capacidades del modelo original; no hay benchmarks publicados que cuantifiquen esa pérdida.
- La model card declara solo inglés como idioma; el soporte multilingüe en texto natural no está garantizado.
- El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para uso automatizado o en CI/CD.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; la responsabilidad legal del contenido generado recae en el desplegador.
- Solo se distribuye en GGUF; no hay safetensors en este repo, lo que limita el uso con frameworks que no soporten GGUF (vLLM, TGI) sin conversión.
- El contexto efectivo en cuantizaciones GGUF puede ser menor que el del modelo original según la configuración de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code-GGUF
- Modelo base del derivado: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
