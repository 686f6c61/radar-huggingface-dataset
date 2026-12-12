# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B-GGUF es un modelo de lenguaje de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) publicado por el usuario reaperdoesntknow en Hugging Face. Se distribuye exclusivamente en formato GGUF, lo que lo orienta a inferencia local mediante llama.cpp y herramientas compatibles. El nombre y las etiquetas del repositorio indican que está construido sobre la familia Qwen3 y que ha sido afinado para uso agéntico ("Agentic") y conversacional, con un proceso de fine-tuning y conversión realizado con Unsloth.

El modelo se ofrece en tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) y el repositorio completo ocupa 8,7 GB. La model card es extremadamente escueta: no documenta el proceso de entrenamiento, los datos utilizados, los idiomas soportados ni la licencia. Tampoco se ha publicado información sobre benchmarks, arquitectura interna más allá de la referencia a Qwen3, o limitaciones conocidas.

Su relevancia práctica radica en el tamaño reducido y el formato GGUF, que permiten ejecutarlo en hardware de consumo y en entornos con recursos limitados, así como su orientación declarada a flujos agénticos. No obstante, la ausencia de documentación técnica y de licencia explícita limita seriamente su uso en producción sin una evaluación previa por parte del integrador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, según etiquetas del repo); detalles no disponibles |
| Parámetros totales | 1.720.574.976 (~1,7 B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors en este repo |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Las etiquetas del repositorio apuntan a Qwen3 como modelo base, lo que sugiere un transformer decoder-only de la familia Qwen3, pero no se confirma la variante exacta ni si se han modificado componentes como la atención o las capas de normalización. El número de parámetros (1.720.574.976) es coherente con un modelo denso de escala ~1,7 B.

El proceso de entrenamiento documentado se limita a indicar que el fine-tuning y la conversión a GGUF se realizaron con Unsloth. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otras etapas de alineamiento, ni qué técnicas de optimización se aplicaron. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Orientación a uso agéntico ("Agentic" en el nombre), aunque no se detallan las capacidades concretas de planificación o ejecución multi-paso.
- Compatibilidad con llama.cpp mediante `llama-cli` y el flag `--jinja`, lo que permite aplicar plantillas de chat.
- Posible soporte multimodal inferido de la mención a `llama-mtmd-cli` en la model card, si bien no se confirma que el modelo tenga capacidades de visión o audio.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en local: al distribuirse en GGUF y con ~1,7 B de parámetros, puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada, lo que facilita iterar sobre prompts y plantillas de chat con `llama-cli --jinja`.
- Pruebas de flujos agénticos en entornos de desarrollo: su orientación "Agentic" permite experimentar con pipelines de múltiples pasos y orquestación de herramientas antes de migrar a modelos mayores, aunque la ausencia de benchmarks obliga a validar el comportamiento empíricamente.
- Inferencia en dispositivos con recursos limitados: las cuantizaciones Q4_K_M y Q6_K reducen el peso del modelo y permiten desplegarlo en Raspberry Pi, mini-PC o portátiles sin GPU, útil para demos offline.
- Evaluación comparativa de fine-tunes comunitarios: sirve como punto de referencia en estudios internos sobre modelos pequeños ajustados con Unsloth y su comportamiento en tareas conversacionales.
- Generación de texto embebida en aplicaciones de escritorio: mediante la librería llama.cpp o bindings (Python, Rust, etc.) puede integrarse en herramientas ofimáticas o asistentes locales que requieran privacidad y no dependan de la nube.
- Educación e investigación: adecuado para experimentar con cuantización GGUF, plantillas Jinja y despliegue local en cursos o talleres, dado su reducido tamaño y su formato estandarizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (valores aproximados según el tamaño de los ficheros GGUF):
  - Q4_K_M: en torno a 1,1-1,3 GB de pesos, más overhead de contexto.
  - Q6_K: en torno a 1,5-1,7 GB de pesos.
  - Q8_0: en torno a 1,9-2,1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU modernas, e incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (mediante importación del GGUF), bindings de llama.cpp para Python u otros lenguajes. No se confirma compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B-GGUF | ~1,7 B | No disponible | No disponible | GGUF | Hugging Face (repo comunitario) |
| Qwen3-1.7B (base probable) | ~1,7 B | No disponible en esta ficha | Según el modelo original de Qwen | Safetensors, GGUF (versiones oficiales) | Hugging Face (oficial) |
| Llama 3.2 1B | ~1,2 B | 128 K (según documentación oficial de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Hugging Face (oficial) |
| Gemma 3 1B | ~1 B | 32 K (según documentación oficial de Google) | Gemma Terms of Use | Safetensors, GGUF | Hugging Face (oficial) |

La comparación con modelos oficiales es orientativa: DualMind carece de documentación sobre contexto, licencia y rendimiento, por lo que la elección frente a alternativas oficiales debería basarse en pruebas propias.

## Limitaciones y advertencias

- Ausencia total de licencia documentada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o asumir riesgo legal antes de usarlo en producción.
- Model card mínima: no se documentan datos de entrenamiento, idiomas, sesgos ni limitaciones, lo que impide evaluar su idoneidad para casos sensibles.
- Riesgo de alucinación: al ser un modelo pequeño y sin benchmarks publicados, la fiabilidad factual no está verificada.
- Idiomas soportados desconocidos: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas sin medir previamente el comportamiento real.
- Repositorio comunitario con un solo "like" y sin pipeline declarado: la trazabilidad y el mantenimiento a largo plazo no están garantizados.
- El uso de `llama-mtmd-cli` en la model card sugiere una posible variante multimodal, pero no se confirma; conviene verificar antes de asumir capacidades de visión.
- Al derivar presumiblemente de Qwen3, podrían heredarse sesgos y limitaciones del modelo base, no documentados en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
