# talzoomanzoo/ttrl-uid-conj-qwen3-1_7b

## Resumen

`talzoomanzoo/ttrl-uid-conj-qwen3-1_7b` es un adaptador LoRA sin fusionar publicado por el usuario talzoomanzoo sobre el modelo base Qwen/Qwen3-1.7B, desarrollado originalmente por Alibaba Qwen. Se trata de un experimento de adaptación en tiempo de test (test-time reinforcement learning, TTRL) con una variante de entrenamiento denominada UID-Conj, entrenado sobre el conjunto AIME2026-TTT. El resultado es un adaptador PEFT que debe cargarse encima del modelo base y no un modelo independiente.

El repositorio contiene únicamente los pesos del adaptador (3,5 GB en FP32, rango 16 y alpha 32 sobre todas las capas lineales) generados tras dos pasos de entrenamiento y dos épocas con semilla 42. La precisión de validación registrada en AIME2026-TTT es de 0,35 en `mean@4`, aunque el propio autor advierte de que se trata de una métrica de adaptación en test y no de una evaluación independiente de generalización.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de un pipeline TTRL aplicado a un modelo de 1,7B de parámetros, con configuración LoRA completa en todas las capas lineales y pesos en FP32. No está pensado como un modelo listo para producción, sino como un artefacto de investigación sobre adaptación test-time en tareas de razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA PEFT |
| Parametros totales | 1,7 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible; el adaptador se publica en FP32 y el modelo base en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen3-1.7B en safetensors |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros con atención causal. La adaptación se realiza mediante LoRA de rango 16 y alpha 32, aplicada a todas las capas lineales del modelo base. Los pesos del adaptador se almacenan en FP32 y el repositorio ocupa 3,5 GB, coherente con un adaptador sin fusionar cargado sobre un base en bfloat16. La revisión del base fijada en el entrenamiento es `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`.

El entrenamiento sigue TTRL (test-time reinforcement learning) con la variante UID-Conj sobre el dataset AIME2026-TTT, ejecutado durante 2 pasos y 2 épocas con semilla 42, partiendo de un checkpoint `global_step_2` con nombre de ejecución `aime2026-lora16-seed42-ttrl-qt1-20261230-134238-uid_conj`. No consta en la información disponible el detalle del conjunto de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. La precisión final registrada de validación `mean@4` es 0,35, y el autor recalca que no debe interpretarse como una medida de generalización fuera del conjunto de test-time adaptation.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base Qwen3-1.7B, con foco experimental en razonamiento matemático.
- Razonamiento de tipo cadena de pensamiento implícita en Qwen3, incluyendo etiquetas think si el base las expone.
- Resolución de problemas matemáticos de competición: el entrenamiento se apoya en AIME2026-TTT.
- Conversación multi-turno gracias al pipeline `text-generation` y `conversational` del base.
- Integración con PEFT: el adaptador puede cargarse dinámicamente sobre el base sin fusionar.
- Compatibilidad con las capacidades del base Qwen3-1.7B: tool calling, código y multilingüismo, aunque el adaptador no las refuerza específicamente.
- No dispone de visión, audio ni otras modalidades según la información disponible.

## Casos de uso

- Investigación en test-time reinforcement learning: reproduce o compara la variante UID-Conj frente a otras formulaciones de TTRL sobre un modelo pequeño de 1,7B, útil para validar metodologías antes de escalar a modelos de mayor tamaño.
- Experimentación con LoRA de rango 16 sobre todas las capas lineales: permite estudiar el efecto de parámetros alpha y rango en tareas de razonamiento matemático con un coste de cómputo reducido.
- Evaluación de benchmarks matemáticos AIME: el adaptador está ajustado sobre AIME2026-TTT y sirve como baseline para medir mejoras en `mean@4` frente al base sin adaptar.
- Desarrollo de pipelines de adaptación continua: al ser un adaptador PEFT sin fusionar, se puede mantener un base único en producción y cargar adaptadores específicos por tarea.
- Fine-tuning de bajo coste en entornos académicos con una sola GPU consumer: el adaptador y el base de 1,7B caben en GPUs con 16 GB de VRAM en cuantización de 8 bits o 4 bits.
- Reproducción de experimentos de RL sobre modelos pequeños: semilla fija 42 y configuración documentada facilitan la replicación del entrenamiento.
- Referencia para fusionar y cuantizar: se puede fusionar el adaptador con el base y exportar a GGUF para su uso en llama.cpp o Ollama en prototipos locales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Observaciones |
|---|---|---|
| AIME2026-TTT (validacion, mean@4) | 0,35 | Métrica registrada por el autor tras 2 pasos y 2 épocas; test-time adaptation, no generalización independiente |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: al ser FP32, los pesos del adaptador ocupan 3,5 GB; el base Qwen3-1.7B en bfloat16 requiere aproximadamente 3,4 GB adicionales, por lo que la inferencia conjunta necesita en torno a 7-8 GB de VRAM en FP16/BF16.
- En cuantización 4 bits del base (por ejemplo, con bitsandbytes), el adaptador puede cargarse manteniendo el base cuantizado, reduciendo el total a unos 4-5 GB.
- GPU recomendadas: A100, H100, L40S para entrenamiento o inferencia de mayor throughput; RTX 4090, RTX 3090 y RTX 4070 Ti SUPER para inferencia con holgura.
- Cabe en GPU consumer con 12 GB o más en BF16; con 8 GB es necesario cuantizar el base a 8 o 4 bits.
- Opciones de despliegue: Hugging Face Transformers + PEFT (cargando el adaptador sin fusionar), vLLM (previa fusión y conversión), llama.cpp u Ollama (previa fusión y exportación a GGUF), TGI con soporte LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño total del repo: 3,5 GB; descargas y likes nulos en el momento de la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AIME2026-TTT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| talzoomanzoo/ttrl-uid-conj-qwen3-1_7b | 1,7B base + LoRA | No disponible (heredado del base) | 0,35 mean@4 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7B | El del Qwen3 (no citado en la info) | No reportado en esta ficha | Apache 2.0 | Hugging Face oficial |
| Otros adaptadores LoRA sobre Qwen3-1.7B (TTRL o RL) | 1,7B base + LoRA | No disponible | No disponible | Variable (habitualmente Apache 2.0) | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa detallada frente a alternativas concretas; el adaptador solo reporta la métrica interna de AIME2026-TTT.

## Limitaciones y advertencias

- Es un adaptador sin fusionar: para usarlo en despliegues que no soporten PEFT, debe fusionarse con el modelo base antes de exportar a GGUF o servir con vLLM.
- La métrica de validación (0,35 en AIME2026-TTT) proviene de adaptación en test y el autor explícitamente advierte de que no debe interpretarse como generalización independiente.
- Entrenamiento muy corto (2 pasos, 2 épocas): no hay garantías de convergencia ni de mejora sistemática sobre el base en otros conjuntos.
- Riesgo de alucinación: heredado de Qwen3-1.7B, un modelo pequeño con capacidad limitada para razonamiento matemático complejo; la adaptación no corrige este problema de forma general.
- Sesgos conocidos: no documentados en la información disponible; los sesgos del base Qwen3-1.7B (idioma, contexto cultural) se mantienen.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar la licencia del base Qwen3-1.7B y de sus dependencias al redistribuir.
- Repositorio con 0 descargas y 0 likes: sin evidencia comunitaria de calidad ni de reproducibilidad independiente.
- No se documentan idiomas soportados específicos ni contexto máximo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/talzoomanzoo/ttrl-uid-conj-qwen3-1_7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revisión del base usada en entrenamiento: `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`
- PEFT (librería): https://github.com/huggingface/peft
