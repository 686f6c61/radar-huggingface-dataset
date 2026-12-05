# VillanovaAI/Villanova2-2B

## Resumen

Villanova2-2B es un modelo de lenguaje de 2.411 millones de parámetros (aproximadamente 2,4 mil millones) desarrollado por VillanovaAI, afinado a partir de su propio modelo base Villanova2-2B-Base. Se distribuye como un modelo de generación de texto orientado a chat y conversación, con soporte declarado de tool calling y un enfoque explícito en el mercado europeo ("european", "open" en sus etiquetas). La arquitectura se etiqueta como qwen3, lo que sugiere una familia derivada de Qwen3, aunque la información disponible no detalla la estructura interna más allá de esa referencia.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial amplio, si bien el acceso al repositorio está restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 10,3 GB en formato safetensors, un tamaño coherente con pesos en precisión alta (FP32 o BF16 con múltiples ficheros) para un modelo de este número de parámetros.

Por su tamaño, Villanova2-2B se posiciona en la categoría de modelos pequeños desplegables en hardware de consumo, pensados para inferencia local, asistentes conversacionales y pipelines de agentes con tool calling. La información pública disponible es escasa: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks, por lo que esta ficha marca explícitamente esos datos como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3 (según etiquetas del repositorio); detalles internos no disponibles |
| Parámetros totales | 2.411.190.272 (≈2,4 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | etiquetas indican en, it, de, es, fr; lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La única información arquitectónica disponible es la etiqueta "qwen3", que vincula el modelo a la familia Qwen3 de Alibaba. No se especifican en la información proporcionada el número de capas, la dimensión oculta, el tipo de atención, ni si emplea técnicas como atención lineal o decodificación especulativa. Tampoco se detalla si la arquitectura es un transformer denso convencional o alguna variante híbrida.

Respecto al entrenamiento, se sabe que es un fine-tune del modelo Villanova2-2B-Base, también de VillanovaAI. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. Las etiquetas mencionan dos referencias arXiv (2610.22086 y 2610.37058) que presumiblemente documentan el modelo o su metodología, pero su contenido no está incluido en los datos proporcionados.

## Capacidades

- Generación de texto y conversación multi-turno, orientada a casos de chat.
- Tool calling / function calling, según las etiquetas del repositorio.
- Soporte multilingüe declarado para inglés, italiano, alemán, español y francés.
- Orientación a despliegue con text-generation-inference y endpoints compatibles.
- Capacidades de razonamiento, código o matemáticas: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local: con 2,4 mil millones de parámetros, el modelo puede ejecutarse en una GPU de consumo y gestionar diálogos multi-turno en un equipo de sobremesa, útil para prototipos de atención al cliente sin depender de la nube.
- Agentes con tool calling: las etiquetas indican soporte de function calling, lo que permite conectarlo a APIs externas (calendarios, bases de datos, servicios web) en flujos de automatización.
- Procesamiento multilingüe europeo: al declarar soporte de inglés, italiano, alemán, español y francés, encaja en aplicaciones de soporte o documentación para mercados europeos.
- Clasificación y extracción de información: un modelo de este tamaño es adecuado para tareas de extracción estructurada y etiquetado sobre textos, donde el coste por token importa.
- Generación asistida en entornos con restricciones de privacidad: al poder desplegarse on-premise con pesos Apache 2.0, sirve para sectores que no pueden enviar datos a servicios externos.
- Integración en pipelines de CI/CD o herramientas de desarrollo: mediante tool calling y endpoints compatibles con TGI, puede incorporarse a flujos automatizados de generación de texto técnico o resúmenes de cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamaño, un modelo de 2,4 mil millones de parámetros en BF16 requiere aproximadamente 5 GB de VRAM solo para pesos, más memoria para KV cache y overhead; en cuantización de 8 bits bajaría a unos 2,5-3 GB y en 4 bits a unos 1,5-2 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar compatibilidad con GPUs de consumo como RTX 3060, 4060, 4070 o superiores, pero no hay confirmación oficial.
- Despliegue: las etiquetas mencionan transformers, text-generation-inference y endpoints compatibles. Soporte de vLLM, llama.cpp u Ollama no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Villanova2-2B | ≈2,4 mil millones | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen3 (variantes pequeñas) | no disponible en esta ficha | no disponible | no disponible | Público en Hugging Face |
| Otros modelos de ~2-3B de la familia Llama/Gemma | no disponible en esta ficha | no disponible | no disponible | Público en Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a la categoría por tamaño y licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar la integración en producción.
- Información técnica incompleta: no se publican longitud de contexto, composición del dataset ni resultados de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no hay documentación sobre mitigaciones específicas.
- Sesgos: no disponibles; al no detallarse el dataset de entrenamiento, no es posible evaluar sesgos conocidos.
- Idiomas: las etiquetas indican cinco idiomas europeos, pero no se especifica el nivel de competencia real en cada uno ni si hay idiomas adicionales.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones de acceso del repositorio gated.
- Caveat de producción: al ser un fine-tune de un modelo base propio y con escasa documentación pública, se recomienda validación empírica antes de desplegarlo en entornos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-2B
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-2B-Base
- Paper 1 (referencia arXiv): arXiv:2610.22086
- Paper 2 (referencia arXiv): arXiv:2610.37058
