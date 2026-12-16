# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de lenguaje de tipo híbrido desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos arquitecturas distintas: el cuerpo MLP y el backbone de Gemma-3 (1B) con la atención y la cabeza de Qwen-3 (0.6B). El resultado se proyecta y alinea a la dimensión oculta de Gemma y se somete a un ajuste supervisado (SFT) orientado a razonamiento paso a paso. Esta variante "redux" añade una segunda fusión con Qwen3-0.6B y escalado de posición RoPE de tipo YaRN.

El modelo está pensado para investigación, seguimiento de instrucciones y razonamiento secuencial en inglés. Con 26 capas, dimensión oculta de 1152 y MLP de 6912, se posiciona en la gama de modelos pequeños (sub-2B) que pueden ejecutarse en hardware modesto, lo que lo hace relevante para experimentación con arquitecturas híbridas y para despliegues en entornos con recursos limitados.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; no se han publicado resultados de benchmarks ni datos detallados de entrenamiento más allá de la secuencia de pasos SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atención estilo Qwen reagrupada a 4×256 cabezas; fusión a nivel de pesos |
| Parametros totales | no disponible (el repo ocupa 12.0 GB, coherente con pesos en bfloat16 de un modelo de ~1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (usa RoPE scaling tipo YaRN con ratio 1:1 respecto a max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos publicados en transformers/bfloat16; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (librería transformers, PyTorch) |

## Arquitectura y entrenamiento

Qemma-redux es un modelo híbrido construido mediante fusión a nivel de pesos (sin adaptadores) entre Gemma-3 (1B) y Qwen-3 (0.6B). El diseño combina el cuerpo MLP y el backbone de Gemma-3 con la atención y la cabeza de Qwen-3, proyectadas y alineadas a la dimensión oculta de Gemma. La atención se reagrupa al esquema de 4×256 cabezas de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. Esta variante "redux" incorpora una fusión adicional entre Qemma-sft y Qwen3-0.6B, más escalado de posición RoPE basado en YaRN con ratio 1:1 respecto a max_position_embeddings.

El entrenamiento se realizó por fases de SFT: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. No se documenta el número total de tokens ni la composición exacta del dataset más allá de esos identificadores. El modelo se desarrolla bajo el marco teórico Discrepancy Calculus (DISC) del autor, un enfoque de teoría de la medida sobre la brecha entre comportamiento esperado y observado.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones.
- Razonamiento paso a paso (stepwise reasoning) reforzado mediante SFT sobre datos de razonamiento STEM.
- Capacidad de análisis y ayuda en código, según la sección de uso previsto de la model card.
- Plantilla de chat conversacional (chat_template.jinja de Gemma-3).
- Compatible con text-generation-inference y endpoints_compatible según los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo permite estudiar el efecto de fusionar atención de Qwen con MLP de Gemma a nivel de pesos, útil para experimentos académicos sobre transferencia de capacidades entre arquitecturas.
- Prototipado de asistentes conversacionales en inglés: gracias a la plantilla de chat de Gemma-3 y a su tamaño reducido, puede desplegarse en entornos de desarrollo para validar flujos conversacionales antes de escalar a modelos mayores.
- Generación de explicaciones paso a paso en problemas STEM: el SFT sobre datos de razonamiento científico-técnico lo hace adecuado para producir cadenas de razonamiento en ejercicios de matemáticas y ciencias a nivel educativo.
- Base para SFT/RLHF adicional: la model card lo indica explícitamente como uso previsto, por lo que sirve como punto de partida para ajustes específicos de dominio con datasets propios.
- Experimentación con escalado de contexto: la inclusión de RoPE scaling tipo YaRN permite estudiar el comportamiento del modelo al extender la ventana de contexto más allá de la longitud original de entrenamiento.
- Evaluación comparativa de fusiones de pesos: al existir la variante previa Qemma-sft, este modelo redux permite comparar el impacto de una segunda fusión con Qwen3-0.6B sobre las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 12.0 GB, coherente con pesos en bfloat16 de un modelo de aproximadamente 1B de parámetros; en bfloat16 se estiman unos 2-3 GB de VRAM para los pesos, más overhead de activaciones y KV cache. No se proporcionan cifras oficiales.
- GPU recomendadas: por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores; también en A100/H100 para experimentación a mayor escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en bfloat16, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags; no se listan GGUF, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-redux | ~1B (no confirmado) | no disponible (RoPE YaRN) | sin benchmarks publicados | OSL-3.0 | Hugging Face, transformers |
| Gemma-3 1B | ~1B | no disponible en esta ficha | benchmarks públicos del modelo original | licencia Gemma | Hugging Face |
| Qwen-3 0.6B | ~0.6B | no disponible en esta ficha | benchmarks públicos del modelo original | licencia Qwen | Hugging Face |
| Qemma-sft (modelo base) | ~1B (no confirmado) | no disponible | sin benchmarks publicados | OSL-3.0 | Hugging Face |

La comparación se limita a los modelos que componen la fusión y al modelo base declarado; no se dispone de datos de rendimiento comparativos publicados para Qemma-redux.

## Limitaciones y advertencias

- Riesgo de alucinación reconocido explícitamente por el autor en la model card.
- No apto para decisiones críticas de seguridad, médicas, legales o financieras, según la propia model card.
- Soporte únicamente en inglés; no se documentan capacidades multilingües.
- La licencia OSL-3.0 impone condiciones específicas de uso comercial y distribución que deben revisarse antes de producción.
- La fusión a nivel de pesos entre arquitecturas distintas puede introducir comportamientos impredecibles no cubiertos por benchmarks; no hay evaluación publicada.
- El modelo se enmarca en un marco teórico propio del autor (Discrepancy Calculus) sin validación externa documentada en la información disponible.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia populares como llama.cpp u Ollama.
- El tamaño exacto de parámetros y la longitud de contexto efectiva no están confirmados en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
