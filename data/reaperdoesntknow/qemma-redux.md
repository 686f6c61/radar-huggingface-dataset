# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de lenguaje de tipo híbrido desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) que fusiona a nivel de pesos dos arquitecturas distintas: el cuerpo y la MLP de Gemma-3 (1B) y el mecanismo de atención de Qwen-3 (0.6B). No se trata de un ensamblaje mediante adaptadores, sino de una combinación directa de tensores proyectados y alineados a la dimensión oculta de Gemma. Sobre esa base híbrida se aplica un ajuste fino supervisado (SFT) orientado a razonamiento paso a paso.

Esta variante "Redux" añade un segundo merge entre el modelo previo Qemma-sft y Qwen3-0.6B, e incorpora escalado de RoPE basado en YaRN con una ratio 1:1 respecto a `max_position_embeddings`. El resultado es un modelo de aproximadamente 1B parámetros, con 26 capas, dimensión oculta de 1152 y MLP de 6912, entrenado exclusivamente en inglés y publicado bajo licencia OSL-3.0.

Su relevancia es fundamentalmente experimental: explora la viabilidad de combinar topologías de pesos de dos familias de modelos distintas para obtener un híbrido nativo de Hugging Face, sin depender de adaptadores ni de destilación explícita. Está pensado para investigación, ajuste fino posterior y experimentación con arquitecturas híbridas, no como un modelo de producción de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: cuerpo/MLP de Gemma-3 (1B) + atención estilo Qwen-3 (0.6B), alineado a dimensión oculta de Gemma |
| Parametros totales | ~1B (derivado de Gemma-3 1B como base; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (usa YaRN RoPE scaling 1:1 sobre `max_position_embeddings`; valor numérico no especificado) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (repo de 12.0 GB, biblioteca transformers) |

## Arquitectura y entrenamiento

La arquitectura combina el backbone de Gemma-3 (26 capas, hidden 1152, MLP 6912) con la atención de Qwen-3, reagrupada a la configuración de 4×256 cabezas de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. La variante Redux realiza un merge adicional entre Qemma-sft y Qwen3-0.6B e introduce escalado de RoPE tipo YaRN con ratio 1:1 respecto a `max_position_embeddings`, lo que en teoría permite extrapolar contexto más allá del entrenado, aunque no se especifica la ventana resultante.

El entrenamiento se organiza en cuatro fases: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos adicionales de preentrenamiento sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. No se documenta el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. El modelo se enmarca en el marco teórico "Discrepancy Calculus" del autor, una aproximación de teoría de la medida al análisis de singularidades de entrenamiento, sin que se aporten métricas que respalden su eficacia.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Razonamiento paso a paso (stepwise reasoning) gracias al SFT sobre datos de tipo O1 y STEM.
- Asistencia en código y análisis básico, según la model card ("code/help, analysis").
- Soporte de tool calling / function calling: no disponible (no se menciona en la documentación).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el SFT apunta a razonamiento por pasos, pero sin infraestructura de agentes documentada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación sobre arquitecturas híbridas: sirve como banco de pruebas para estudiar cómo se comporta la combinación de atención de Qwen-3 con el cuerpo de Gemma-3 a nivel de pesos, y para analizar los efectos del merge en la coherencia del modelo.
- Ajuste fino posterior (SFT/RLHF): al ser un modelo pequeño y nativo de transformers, es adecuado como base para experimentos de ajuste con TRL sobre dominios concretos en inglés.
- Generación de razonamiento paso a paso en dominios STEM: el SFT sobre gpt-oss-120b-reasoning-STEM-5K lo orienta a problemas matemáticos y científicos sencillos, útil para prototipos de tutores o asistentes educativos.
- Experimentación con escalado de contexto: la inclusión de YaRN RoPE permite probar la extrapolación de ventana en un modelo de ~1B, comparando el comportamiento antes y después del escalado.
- Prototipado rápido en local: con ~1B parámetros y pesos en bfloat16 (repo de 12 GB), puede ejecutarse en GPU de consumo para validar ideas antes de escalar a modelos mayores.
- Evaluación comparativa de metodologías de merge: útil para investigadores que quieran reproducir o contrastar la técnica de fusión de pesos entre familias de modelos distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 2-3 GB de pesos más overhead de activaciones y caché KV; en la práctica, 4-6 GB según longitud de contexto y lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: transformers (biblioteca nativa documentada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documentan pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-redux | ~1B | no disponible (YaRN 1:1) | OSL-3.0 | Hugging Face, transformers | Híbrido Gemma-3 + Qwen-3, solo inglés |
| Gemma-3 1B | ~1B | 32K (modelo original) | Gemma Terms | Hugging Face, amplia adopción | Modelo base del cuerpo; multilingüe |
| Qwen3-0.6B | 0.6B | 32K (modelo original) | Apache 2.0 | Hugging Face, amplia adopción | Modelo base de la atención; multilingüe |
| Qwen3-1.7B | 1.7B | 32K (modelo original) | Apache 2.0 | Hugging Face, amplia adopción | Alternativa de tamaño similar con mejor soporte |

Los datos de contexto y licencia de Gemma-3 1B y Qwen3 corresponden a los modelos originales; no se dispone de benchmarks comparativos publicados para Qemma-redux.

## Limitaciones y advertencias

- Riesgo de alucinación: la propia model card advierte que el modelo puede alucinar.
- No apto para decisiones críticas: el autor lo desaconseja explícitamente para usos médicos, legales, financieros o de seguridad crítica.
- Idioma: entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: aunque incorpora YaRN, no se especifica la ventana efectiva ni se han publicado evaluaciones de extrapolación.
- Licencia OSL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede condicionar el uso comercial; conviene revisar los términos antes de integrarlo en productos.
- Procedencia experimental: el modelo surge de un merge de pesos entre dos arquitecturas distintas y de un SFT breve (en torno a 1.150 pasos totales), por lo que su robustez y coherencia no están validadas con benchmarks públicos.
- Ecosistema limitado: sin variantes GGUF ni cuantizaciones publicadas, y con cero "likes" en Hugging Face, el soporte comunitario es mínimo.
- Marco teórico no validado: las referencias a "Discrepancy Calculus" no vienen acompañadas de métricas reproducibles en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset O1-OPEN/OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
