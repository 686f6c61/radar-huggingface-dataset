# rasikarsw/Sinhala-NanoLlama-250M-Instruct-GGUF

## Resumen

Sinhala-NanoLlama-250M-Instruct es un modelo de lenguaje conversacional de 243,4 millones de parámetros desarrollado íntegramente desde cero por el autor independiente rasikarsw (Sri Lanka), orientado exclusivamente al idioma cingalés (sinhala, código `si`). Se trata de un transformer con arquitectura estilo Llama-3 (RMSNorm, SwiGLU, GQA con 14 cabezas de consulta y 7 de clave/valor, RoPE intercalado) preentrenado sobre 1,57 mil millones de tokens y ajustado con instrucciones en dos fases. Su relevancia radica en que cubre una laguna real: el cingalés es un idioma de bajos recursos con escasa representación en los grandes modelos multilingües, y este proyecto demuestra que es posible construir un asistente funcional desde cero con un presupuesto de cómputo mínimo.

La versión publicada en este repositorio es la exportación GGUF en F16 (488 MB, sin pérdida de precisión), con plantilla ChatML y token de fin de secuencia `<|im_end|>` embebidos en el propio archivo, de modo que funciona directamente en LM Studio y `llama.cpp` sin configuración manual de plantillas. La ventana de contexto es de 2048 tokens y el tokenizador es un BPE de 32 000 entradas específico para cingalés que preserva el carácter ZWJ (zero-width joiner), crítico en la escritura cingalesa.

El modelo está pensado para investigación en PLN de bajos recursos, experimentación en dispositivos de borde y demostración educativa de un pipeline completo de ingeniería de LLM (tokenizador, preentrenamiento, SFT y cuantización). No compite con asistentes de propósito general: su escala de 250M impone límites claros de conocimiento factual y coherencia en conversaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama-3 (RMSNorm, SwiGLU, GQA 14Q/7KV, RoPE intercalado) |
| Parametros totales | 243.411.840 (243,4M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | F16 (sin pérdida, 16 bits); el repositorio solo distribuye F16, aunque al ser GGUF es convertible a otras cuantizaciones con `llama.cpp` |
| Idiomas soportados | Cingalés (`si`) principalmente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, 488 MB); el modelo base y el instruct en PyTorch (`.pt`) están en repositorios separados |
| Tokenizador | BPE de 32 000 entradas específico para cingalés, preserva ZWJ, ~1,15 tokens por palabra |
| Plantilla de chat | ChatML embebida en el GGUF, EOS `<|im_end|>` |
| Arquitectura en llama.cpp | `LLM_ARCH_LLAMA` nativa |

## Arquitectura y entrenamiento

El modelo sigue el diseño de Llama-3 a pequeña escala: normalización RMSNorm en lugar de LayerNorm, activación SwiGLU en las capas feed-forward, atención con grouped-query attention (14 cabezas de consulta frente a 7 de clave/valor) y embeddings rotatorios intercalados. Esta elección supone una actualización sustancial respecto a la V1 del proyecto (NanoGPT-98M), que usaba una arquitectura GPT-2 con LayerNorm, GELU y atención multi-cabeza clásica. El tokenizador se amplió de 16K a 32K entradas y se rediseñó para preservar el ZWJ, un detalle relevante porque en cingalés muchas secuencias de consonantes se escriben con joiners y un tokenizador que los elimine degrada la calidad del texto generado.

El preentrenamiento consumió 1,57 mil millones de tokens sobre FineWeb-2 (con reparación de ZWJ) y cuatro pasadas sobre Wikipedia, alcanzando una pérdida de validación de 3,496 y una perplejidad de 33,0. El ajuste de instrucciones se hizo en dos etapas con SFT completo (no LoRA): primero 56 017 pares generales, con pérdida de validación de 2,431, y después 652 pares curados del dominio de Sri Lanka. Los conjuntos de datos declarados son HuggingFaceFW/fineweb-2, wikimedia/wikipedia, CohereForAI/aya_dataset y Chamaka8/Serendip-sft-sinhala. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno en cingalés con plantilla ChatML.
- Respuesta a preguntas factuales sobre Sri Lanka (geografía, cultura, datos locales), el punto más cuidado del ajuste fino.
- Razonamiento básico y explicaciones breves de conceptos generales, con calidad limitada por la escala.
- Conversación con instrucciones de sistema en cingalés mediante el rol `system` de ChatML.
- Ejecución local en CPU y GPU de gama baja gracias al formato GGUF y a los 488 MB en F16.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidad multilingüe prácticamente nula: el entrenamiento se centra en `si`.

## Casos de uso

- Asistente educativo local en cingalés: desplegado en un portátil con LM Studio, puede responder preguntas de cultura general y geografía de Sri Lanka sin conexión, útil en escuelas con conectividad limitada.
- Prototipado rápido de interfaces conversacionales: al caber en 488 MB y cargarse en `llama.cpp`, sirve para validar flujos de chat y plantillas ChatML antes de invertir en un modelo mayor.
- Investigación en PLN de bajos recursos: punto de partida reproducible para estudiar el efecto del tokenizador con ZWJ, la composición del corpus o las estrategias de SFT en cingalés.
- Base para ajuste fino específico de dominio: los pesos base en PyTorch permiten aplicar LoRA o SFT completo sobre vocabulario jurídico, agrícola o sanitario con presupuestos pequeños.
- Generación de texto asistida en aplicaciones de borde: integrable en dispositivos con poca memoria (Raspberry Pi, móviles de gama alta) para autocompletar o resumir textos breves en cingalés.
- Demostración docente de ingeniería de LLM: el proyecto documenta el ciclo completo (tokenizador, preentrenamiento, SFT en dos etapas, exportación GGUF), lo que lo convierte en material didáctico para cursos de aprendizaje automático.
- Filtrado y clasificación de texto cingalés: con ajuste ligero puede adaptarse a tareas de etiquetado o moderación de contenido en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento: pérdida de validación de 3,496 y perplejidad de 33,0 en preentrenamiento, y pérdida de validación de 2,431 tras la primera fase de SFT. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones específicas en cingalés.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para el archivo F16 de 488 MB; en la práctica, unos 0,5-1 GB incluyendo el contexto de 2048 tokens y las estructuras de inferencia de `llama.cpp`.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; no requiere A100 ni H100. Funciona en GTX 1050, RTX 3050, RTX 4090 y similares sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo e incluso en CPU pura: la inferencia en CPU es viable con velocidades interactivas.
- Opciones de despliegue: LM Studio (recomendado por el autor), `llama.cpp` (CLI con `llama-cli`), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI.
- Ajustes de inferencia recomendados por el autor: temperatura 0,3-0,5, repeat penalty 1,12-1,15 y contexto de 2048.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sinhala-NanoLlama-250M-Instruct | 243,4M | 2048 | Cingalés | Apache 2.0 | GGUF F16, PyTorch |
| Sinhala-NanoLlama-250M-Base (mismo autor) | 243,4M | 2048 | Cingalés | Apache 2.0 | GGUF F16, PyTorch |
| NanoGPT-98M V1 (mismo autor) | 97,7M | 512 | Cingalés | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con otras alternativas. Frente a modelos multilingües de propósito general de tamaño similar, la diferencia esperable es una mayor fluidez en cingalés a costa de conocimiento factual y capacidades de razonamiento mucho más limitadas; no obstante, esta afirmación no está respaldada por mediciones publicadas en la información disponible.

## Limitaciones y advertencias

- Escala muy reducida (243,4M): puede cometer errores factuales en temas poco frecuentes y no debe usarse como única fuente de verdad en contextos médicos, legales o académicos.
- Alucinaciones documentadas por el propio autor en temas oscuros.
- La mayoría de los datos SFT públicos en cingalés son de un solo turno, por lo que el modelo se degrada al cambiar de tema dentro de una misma conversación; el autor recomienda abrir un chat nuevo al pasar a un asunto no relacionado.
- Ventana de contexto de solo 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado casi exclusivamente en cingalés: no es fiable en inglés ni en otros idiomas.
- Sin datos publicados sobre sesgos; cabe esperar los sesgos presentes en FineWeb-2, Wikipedia y los conjuntos SFT utilizados.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor lo describe como modelo experimental y educativo, sin garantías de calidad para producción.
- No soporta tool calling ni agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Instruct-GGUF
- Modelo base en PyTorch: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Base
- Modelo base en GGUF: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Base-GGUF
- Modelo instruct en PyTorch: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Instruct
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset Serendip SFT sinhala: https://huggingface.co/datasets/Chamaka8/Serendip-sft-sinhala
