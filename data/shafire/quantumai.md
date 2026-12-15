# shafire/QuantumAI

## Resumen

QuantumAI es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario shafire sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No se trata de un modelo independiente, sino de un conjunto de pesos de ajuste fino de rango 16 y alpha 32 que debe aplicarse sobre la arquitectura Llama-3.1-8B-Instruct para funcionar. El autor lo presenta como un experimento de entrenamiento conversacional mediante AutoTrain orientado a "matemáticas cuánticas" y a lo que denomina "Probability of Goodness", sin que se aporten métricas independientes que respalden esas afirmaciones.

El repositorio incluye tanto los pesos PEFT originales en safetensors como una conversión del adaptador a formato GGUF (F16) para su uso con llama.cpp, además de cuatro shards de safetensors que, según la propia model card, son idénticos por SHA-256 a los del modelo base original y no contienen el ajuste fino. El modelo está etiquetado únicamente para inglés, con licencia "other" heredada de Llama 3.1, y no presenta descargas ni validación comunitaria significativa.

Su relevancia es limitada: se trata de un proyecto personal de bajo perfil, útil únicamente como ejemplo de empaquetado de adaptadores LoRA en GGUF y de verificación de integridad de shards, no como un modelo recomendable para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), con adaptador LoRA de rango 16 y alpha 32 |
| Parametros totales | No disponible de forma verificada (el recuento del repositorio no está verificado; el modelo base Llama-3.1-8B-Instruct tiene 8,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base soporta hasta 128K tokens) |
| Tipos de cuantizacion | El adaptador se distribuye en F16 (GGUF) y safetensors; el modelo base admite cuantizaciones GGUF estándar (Q4_K_M, etc.) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (heredada de Llama 3.1 Community License) |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador F16), shards safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only con atención por ventanas deslizantes y RoPE. El adaptador se distribuye como pesos PEFT independientes que deben combinarse con el modelo base en tiempo de carga; no puede ejecutarse por sí solo. La conversión a GGUF (Llama-QuantumAI-LoRA-F16.gguf) conserva los 448 tensores convertidos con coincidencia verificada tras redondeo a F16 y reordenación de query y key de llama.cpp.

El entrenamiento se realizó, según las notas del autor, mediante AutoTrain con datos conversacionales generados por los proyectos TalkToAI y ResearchForum.Online, con una pérdida de entrenamiento reportada de 1,74. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor indica explícitamente que no existe una prueba independiente de calidad ética ni de ventaja cuántica. Los cuatro shards de safetensors incluidos en el repositorio son idénticos a los del modelo base original y no contienen el ajuste fino; el adaptador debe aplicarse por separado.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama-3.1-8B-Instruct.
- Razonamiento y matemáticas básicas, aunque el ajuste fino se orienta a un dominio muy específico ("matemáticas cuánticas") sin validación externa.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el ajuste).
- Capacidad multilingüe limitada: la model card declara únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- El adaptador no añade capacidades nuevas verificables más allá de las del modelo base.

## Casos de uso

- Experimentación con adaptadores LoRA en llama.cpp: el repositorio sirve como ejemplo funcional de cómo cargar un adaptador PEFT convertido a GGUF junto a un modelo base cuantizado, útil para desarrolladores que quieran replicar el flujo de conversión y verificación.
- Verificación de integridad de checkpoints: los archivos shard-check.json y gguf-test.json documentan hashes SHA-256 y comprobaciones de formas de tensores, lo que resulta útil como referencia para pipelines de auditoría de modelos.
- Pruebas de ajuste fino conversacional de bajo coste: el adaptador demuestra el uso de AutoTrain sobre Llama 3.1 8B con un dataset pequeño, como caso de estudio de ajuste fino eficiente en parámetros.
- Evaluación educativa de licencias: al heredar la Llama 3.1 Community License, el repositorio puede usarse como ejemplo práctico de cómo se propagan las restricciones de licencia a adaptadores derivados.
- Desarrollo de prototipos de chat en inglés sobre Llama 3.1 8B: si se aplica el adaptador sobre el base, se obtiene un asistente conversacional en inglés para pruebas locales con llama.cpp o Transformers.
- Análisis de riesgos de modelos comunitarios: el caso ilustra cómo un repositorio con afirmaciones no verificadas ("quantum advantage", "Probability of Goodness") puede auditarse mediante hashes y comparación con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye una única comprobación de ejecución (el modelo completa "Berlin is the capital of" con "Germany") y señala explícitamente que esta prueba no establece ninguna ventaja de precisión.

## Requisitos de hardware

- VRAM estimada para el adaptador LoRA: menos de 1 GB en F16 (rango 16 sobre un modelo de 8B).
- VRAM estimada para el modelo base Llama-3.1-8B-Instruct: aproximadamente 16 GB en F16/BF16, unos 5-6 GB en cuantización Q4_K_M, y unos 8-9 GB en Q8_0.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en F16; RTX 3090, RTX 4070 Ti o superiores para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF Q4_K_M o Q5_K_M en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp (con flag --lora), Ollama (si se empaqueta el adaptador), Transformers con PeftModel.from_pretrained, vLLM (soporte de LoRA con configuración adicional), TGI (soporte de adaptadores LoRA).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shafire/QuantumAI (adaptador LoRA) | Base 8B + LoRA r16 | No disponible (base 128K) | other (Llama 3.1) | Hugging Face, 0 descargas | Ajuste conversacional sin validación externa |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 Community License | Hugging Face, ampliamente usado | Modelo base oficial de Meta |
| bartowski/Meta-Llama-3.1-8B-Instruct-GGUF | 8,03B | 128K | Llama 3.1 Community License | Hugging Face | Cuantizaciones GGUF del base, sin adaptador |
| Adaptadores LoRA comunitarios sobre Llama 3.1 8B | Variable | 128K | Variable | Hugging Face | Ecosistema amplio; la mayoría con métricas publicadas |

## Limitaciones y advertencias

- El adaptador no puede ejecutarse por sí solo: requiere el modelo base Llama-3.1-8B-Instruct y la arquitectura exacta.
- Los cuatro shards de safetensors incluidos son idénticos al modelo base y no contienen el ajuste fino; cargarlos directamente da el modelo sin ajustar.
- Las afirmaciones sobre "matemáticas cuánticas" y "Probability of Goodness" no están respaldadas por métricas independientes; el propio autor lo reconoce.
- La pérdida de entrenamiento de 1,74 no es un indicador fiable de calidad en producción ni de ausencia de sobreajuste.
- Riesgo de alucinación heredado del modelo base, potencialmente amplificado por un ajuste fino sobre un dataset pequeño y no documentado.
- Idiomas soportados limitados al inglés según la model card.
- La licencia "other" implica respetar la Llama 3.1 Community License y su política de uso aceptable; el uso comercial está sujeto a esas condiciones.
- Sin descargas ni validación comunitaria: no hay evidencia de uso en producción ni de robustez en escenarios reales.
- El repositorio ocupa 16,3 GB, en su mayoría por los shards del modelo base duplicados, lo que puede confundir a quien espere encontrar ahí el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/QuantumAI
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- GGUF base recomendado (bartowski): https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF/blob/bf5b95e96dac0462e2a09145ec66cae9a3f12067/Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf
- Pesos PEFT originales: https://huggingface.co/shafire/QuantumAI/blob/b7da83707afa32023d4412dacf2faa3fb53f02a3/adapter_model.safetensors
- Model card anterior: https://huggingface.co/shafire/QuantumAI/blob/b7da83707afa32023d4412dacf2faa3fb53f02a3/README.md
- Checkpoint relacionado: https://huggingface.co/shafire/talktoaiZERO/tree/7e4ebb2f9d6306361c728ab1a2a88e586fe7c501
- Licencia Llama 3.1: LLAMA-3.1-LICENSE.txt (en el repositorio)
- Registro de prueba GGUF: gguf-test.json (en el repositorio)
- Verificación de shards: shard-check.json (en el repositorio)
