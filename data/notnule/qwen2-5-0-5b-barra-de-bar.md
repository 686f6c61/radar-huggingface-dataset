# notnule/qwen2.5-0.5b-barra-de-bar

## Resumen

Qwen2.5-0.5B — Barra de Bar es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario notnule (referenciado como merkav en el ejemplo de uso de la model card). Su propósito es acotado y explícito: hacer que un modelo conversacional muy pequeno adopte un registro coloquial espanol de taberna, con humor y palabrotas amistosas. Se entrenó con 578 pares pregunta-respuesta escritos a mano, en formato conversacional, durante 3 épocas sobre una única GPU A10G en unos 10 minutos.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 494.032.768 parámetros (aproximadamente 0,5 mil millones), lo que lo sitúa en la gama de modelos que caben holgadamente en cualquier GPU de consumo e incluso en CPU. No introduce innovaciones arquitectónicas: es un adaptador LoRA fusionado o distribuido sobre el modelo base, con r=16, alpha=32 y aplicación a todos los módulos lineales.

Su relevancia es fundamentalmente educativa y demostrativa: sirve como ejemplo reproducible de un pipeline SFT con TRL y LoRA para personalidad y estilo, y como banco de pruebas para experimentar con tono, seguridad y filtrado en modelos pequenos. El propio autor advierte que no debe usarse en producción ni para tareas serias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA sobre Qwen2.5-0.5B-Instruct |
| Parámetros totales | 494.032.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantización | No disponible en la información proporcionada (formato safetensors; el modelo base admite cuantizaciones estándar de la familia Qwen2.5) |
| Idiomas soportados | No disponible como lista formal; el ajuste fino está orientado a español coloquial |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre él se aplicó un ajuste fino supervisado (SFT) con la librería TRL y un adaptador LoRA con r=16, alpha=32, aplicado a todos los módulos lineales, durante 3 épocas con tasa de aprendizaje 1e-4. El entrenamiento se ejecutó en una sola GPU A10G en aproximadamente 10 minutos, lo que refleja el bajo coste computacional del experimento.

El dataset de entrenamiento consta de 578 pares (pregunta, respuesta) escritos manualmente, en formato conversacional `{"messages": [...]}`. No se documenta composición adicional del corpus, número de tokens de entrenamiento, ni fases de RLHF o DPO. La innovación técnica es nula por diseño: el interés está en la metodología reproducible de personalización estilística con recursos mínimos.

## Capacidades

- Generación de texto conversacional en español con registro coloquial de barra de bar.
- Reproducción de humor de taberna y palabrotas amistosas suaves, según la descripción del autor.
- Conversación multi-turno en formato de chat (roles user/assistant), heredada del modelo base.
- Capacidades generales del modelo base Qwen2.5-0.5B-Instruct (razonamiento básico, respuesta a instrucciones), aunque degradadas o reorientadas por el ajuste fino.
- Soporte de tool calling: no documentado en la información proporcionada para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable a este tamaño y con este ajuste.
- Capacidades multilingües: no documentadas; el ajuste está orientado al español.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Demostración educativa de SFT con LoRA: reproducir el pipeline completo (dataset conversacional, TRL, LoRA r=16/alpha=32) para aprender a personalizar el estilo de un LLM pequeño con una sola GPU.
- Pruebas de personajes y tono en prototipos de chatbot: usar el modelo como banco de pruebas para evaluar cómo un ajuste fino mínimo altera la personalidad y el registro de un modelo base.
- Investigación sobre seguridad y moderación: analizar cómo un dataset pequeno de lenguaje coloquial ofensivo suave afecta a las respuestas del modelo y calibrar filtros de contenido.
- Generación de contenido humorístico controlado en entornos de ocio: integrarlo en demos lúdicas o bots de entretenimiento donde el tono de taberna es el objetivo y no hay requisitos de precisión.
- Evaluación comparativa de ajustes finos: contrastar el comportamiento de este adaptador frente al modelo base y a otros ajustes de estilo con el mismo presupuesto de entrenamiento.
- Docencia y talleres de IA: ilustrar de forma tangible el impacto de 578 ejemplos y 3 épocas en un modelo de 0,5B, con coste y tiempos medibles (A10G, ~10 minutos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en fp16 para los 494 millones de parámetros, más overhead de activaciones y contexto; viable en GPU de consumo muy modestas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una A10G, y la inferencia funciona en RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en CPU con cuantización.
- Opciones de despliegue: transformers (pipeline de text-generation, como en la model card), llama.cpp, Ollama, vLLM y TGI, siempre que se disponga de pesos compatibles; el repo publica safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia será baja en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B — Barra de Bar (este) | 494 M | No disponible | Ajuste LoRA de estilo coloquial español | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5 B | No disponible en esta ficha | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| Ajustes de estilo comparables de 0,5B | ~0,5 B | No disponible | Personalización de tono con SFT/LoRA | Variable | No disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia y enfoque.

## Limitaciones y advertencias

- Modelo de demostración educativa: el autor advierte explícitamente que no debe usarse para nada serio ni en producción.
- Tamaño muy reducido (0,5B) y dataset mínimo (578 ejemplos): alta probabilidad de respuestas incoherentes, repetitivas o fuera de tono.
- Lenguaje coloquial ofensivo suave (palabrotas amistosas): inadecuado para entornos profesionales, menores o aplicaciones públicas sin moderación.
- Riesgo elevado de alucinación, acentuado por el ajuste fino sobre un corpus pequeno y específico.
- Sesgos conocidos: no documentados formalmente; el registro de taberna puede reforzar estereotipos de género o culturales.
- Limitaciones de idioma y contexto: no se documentan idiomas soportados ni longitud de contexto para este ajuste; el foco es el español coloquial.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero las advertencias del autor y la calidad del modelo desaconsejan cualquier despliegue productivo.
- La model card cita el identificador `merkav/qwen2.5-0.5b-barra-de-bar` en el ejemplo, mientras que el repo es `notnule/qwen2.5-0.5b-barra-de-bar`; conviene verificar la ruta correcta antes de cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/notnule/qwen2.5-0.5b-barra-de-bar
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- ML Intern (entorno de creación): https://hf.co/chat?mode=ml-intern
