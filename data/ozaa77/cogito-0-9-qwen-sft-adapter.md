# ozaa77/Cogito-0.9-qwen-sft-adapter

## Resumen

Cogito-0.9-qwen-sft-adapter es un adaptador de ajuste fino supervisado (SFT) publicado por el usuario ozaa77 en Hugging Face. Se ha entrenado sobre el modelo base DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark, una variante de 4.000 millones de parámetros derivada de la familia Qwen 3.5 y orientada a eliminar restricciones de contenido. El adaptador se ha generado con TRL 0.24.0 y Unsloth, y se distribuye en formato safetensors compatible con transformers.

El interés del modelo es limitado y de carácter experimental: se trata de un artefacto de entrenamiento con cero descargas en el momento de la consulta, sin model card descriptiva más allá de la plantilla automática de TRL y sin datos publicados sobre el dataset de SFT, el número de tokens de entrenamiento ni los hiperparámetros utilizados. No es un modelo listo para producción, sino un adaptador que requiere cargar el modelo base para funcionar.

La relevancia actual es baja frente a modelos consolidados de tamaño similar. Su principal valor es documental: ilustra el flujo de trabajo de fine-tuning con TRL y Unsloth sobre un modelo base de la familia Qwen, y sirve como ejemplo de adaptadores publicados sin evaluación ni documentación técnica asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5; detalles no disponibles) |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización estándar de la familia Qwen, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors (adaptador SFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer de 4.000 millones de parámetros de la familia Qwen 3.5, en una variante "uncensored" publicada por DreamFast. La model card no especifica la arquitectura interna del modelo base (número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora atención lineal o decodificación especulativa). Tampoco se documenta si el adaptador modifica todas las capas o solo un subconjunto mediante LoRA, aunque el uso de Unsloth y el tamaño del repositorio (23,1 GB) sugieren que se distribuyen pesos completos o un adaptador de gran tamaño, no un LoRA ligero.

El entrenamiento se realizó con SFT mediante TRL 0.24.0, sobre Transformers 5.5.0, PyTorch 2.11.0+cu128, Datasets 4.3.0 y Tokenizers 0.22.2. No se publica información sobre el dataset de entrenamiento (composición, número de ejemplos, número de tokens), la función de pérdida, los hiperparámetros (learning rate, batch size, épocas) ni si hubo etapas posteriores de RLHF o DPO. No se documenta ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el fine-tuning.

## Capacidades

- Generación de texto conversacional: el ejemplo de la model card muestra uso como pipeline de text-generation con mensajes en formato chat.
- Razonamiento y respuesta a preguntas abiertas: el ejemplo incluido plantea una pregunta hipotética de razonamiento, aunque no hay evaluación que confirme la calidad de las respuestas.
- Herencia de capacidades del modelo base: al ser un adaptador SFT sobre Qwen 3.5, se espera que conserve las capacidades del modelo base (código, matemáticas, multilingüismo), pero no hay documentación que lo confirme.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible. No se mencionan etiquetas think ni capacidades multimodales.

## Casos de uso

- Experimentación con fine-tuning SFT: el adaptador sirve como referencia para reproducir un pipeline de TRL + Unsloth sobre un modelo Qwen de 4B, útil en entornos de investigación que quieran comparar configuraciones de entrenamiento.
- Evaluación de adaptadores sobre modelos "uncensored": permite estudiar cómo el SFT modifica el comportamiento de un modelo base sin restricciones de contenido, en contextos de investigación sobre alineamiento y seguridad.
- Pruebas de integración con transformers: al ser compatible con la librería transformers y el pipeline de text-generation, se puede usar para validar flujos de carga de adaptadores en entornos de desarrollo.
- Generación de texto creativo sin filtros: el modelo base está orientado a eliminar restricciones, por lo que puede emplearse en experimentos de escritura creativa o roleplay, siempre con las advertencias de contenido.
- Docencia y demostraciones: sirve para ilustrar en clase o talleres cómo se publica un adaptador SFT en Hugging Face y cómo se carga junto con su modelo base.
- Base para futuros fine-tunes: al estar publicado en safetensors y con licencia no especificada, puede servir como punto de partida para experimentos posteriores, previa verificación de la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4.000 millones de parámetros, en FP16 se necesitan aproximadamente 8-9 GB solo para los pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. Estas cifras son estimaciones basadas en el tamaño, no datos publicados.
- GPU recomendadas: para FP16, una RTX 4090 (24 GB) o A100/H100; para cuantización 4 bits, una RTX 3060 de 12 GB o superior podría ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, usando cuantización; sin confirmar por el autor.
- Opciones de despliegue: transformers (pipeline de text-generation), y potencialmente vLLM, llama.cpp u Ollama si se generan pesos GGUF a partir del modelo fusionado; no hay artefactos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cogito-0.9-qwen-sft-adapter | 4B (base) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador SFT experimental sin evaluación |
| Qwen2.5-3B / Qwen3-4B (oficiales) | 3-4B | 32K-128K según versión | Apache 2.0 (según versión) | Hugging Face, ampliamente usado | Modelos oficiales con benchmarks publicados |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente usado | Alternativa consolidada con evaluación pública |
| Phi-3.5-mini | 3,8B | 128K | MIT | Hugging Face, ampliamente usado | Modelo pequeño con buenos resultados en razonamiento |

La comparación es aproximada: no hay datos de rendimiento del adaptador que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de documentación: no se especifican dataset, hiperparámetros, evaluación ni idiomas, lo que impide validar la calidad del ajuste.
- Licencia no disponible: la model card indica "licence: license" sin concretar; no se puede garantizar el uso comercial ni la redistribución.
- Modelo base "uncensored": el modelo subyacente está diseñado para eliminar restricciones de contenido, lo que implica riesgo de generar contenido inapropiado, ofensivo o dañino.
- Riesgo de alucinación: sin evaluación publicada, no hay garantías sobre la fiabilidad factual de las respuestas.
- Sesgos desconocidos: al no documentarse el dataset de SFT, no se pueden identificar sesgos introducidos durante el entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; se desconoce si el adaptador conserva la ventana de contexto del modelo base.
- Requiere el modelo base: el adaptador no funciona de forma autónoma; hay que cargar DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark, cuya licencia y condiciones también deben verificarse.
- Cero descargas y un solo "like": no hay evidencia de uso en la comunidad ni de validación por terceros.
- No apto para producción sin evaluación previa: la falta de benchmarks y de pruebas de robustez desaconseja su uso en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/ozaa77/Cogito-0.9-qwen-sft-adapter
- Modelo base: https://huggingface.co/DreamFast/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Documentación de Transformers: https://huggingface.co/docs/transformers
