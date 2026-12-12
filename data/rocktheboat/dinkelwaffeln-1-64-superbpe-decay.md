# RockTheBoat/dinkelwaffeln-1-64-superbpe-decay

## Resumen

Dinkelwaffeln-1-64-superbpe-decay es un modelo de lenguaje de tipo base (no instruido ni alineado) desarrollado por el usuario RockTheBoat, orientado a la comparación de tokenizadores para polaco, inglés y código. Se trata de un modelo transformer de tipo Llama con 63.578.624 parámetros totales, de los cuales 30.024.192 quedan fuera de las capas de embedding, y un vocabulario de 65.536 tokens basado en SuperBPE. Su contexto de entrenamiento es de 2048 tokens.

El modelo forma parte de un experimento de tokenización: la model card lo describe explícitamente como un modelo base para comparar cómo distintos esquemas de tokenización afectan al rendimiento en polaco, inglés y código. No es, por tanto, un modelo pensado para uso en producción ni para tareas de instrucción, sino una pieza de un estudio comparativo más amplio.

Es relevante ahora por su enfoque en la evaluación de tokenizadores con una métrica poco habitual, bits por byte (BPB), y por emplear optimizadores Muon y Adam en su entrenamiento. No obstante, su escasa difusión (0 descargas, 0 likes en el momento de la consulta) y la ausencia de benchmarks estándar lo sitúan como un artefacto de investigación más que como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Llama (según el tag `llama` de Hugging Face) |
| Parametros totales | 63.578.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (contexto de entrenamiento); validación con ventanas de hasta 1024 bytes y paso de 512 bytes |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Llama con 63,6 millones de parámetros totales, de los cuales 30,0 millones corresponden a capas no de embedding, y un vocabulario de 65.536 tokens construido con SuperBPE. El contexto de entrenamiento es de 2048 tokens. La model card no detalla el número de capas, dimensiones ocultas ni cabezas de atención.

El entrenamiento se realizó en dos fases. Tras 667 actualizaciones con tasa de aprendizaje constante, se inició una segunda etapa desde los pesos finales con optimizadores Muon y Adam reiniciados. En esta etapa, las primeras 30 actualizaciones elevaron linealmente la tasa de aprendizaje hasta 0,001, las siguientes 30 la mantuvieron y las últimas 140 la redujeron según la función `1 − √p` hasta 0,00005. Cada actualización procesó 4 millones de bytes, con un total adicional de 800.000.000 bytes leídos. El dataset de entrenamiento combina polaco, inglés, código y matemáticas al 25% cada uno, con textos de tipo agente evaluados por separado. La validación se midió en bits por byte (BPB), con una mejora de 1,2998 a 1,2309, sobre una única semilla.

## Capacidades

- Generación de texto autoregresiva en polaco e inglés.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable sin fine-tuning adicional.
- Capacidad de modelado de código y matemáticas, según la composición del dataset de entrenamiento (25% cada dominio).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), visión ni audio.
- Multilingüismo limitado a polaco e inglés.

## Casos de uso

- Investigación sobre tokenización: el modelo sirve como referencia para medir el impacto de SuperBPE frente a otros tokenizadores en polaco, inglés y código, comparando la métrica BPB entre configuraciones.
- Evaluación de esquemas de entrenamiento con optimizadores Muon y Adam: permite reproducir y comparar la curva de aprendizaje descrita en la model card.
- Estudio de mezclas de datos por dominio: al entrenarse con proporciones fijas de polaco, inglés, código y matemáticas, puede usarse para analizar cómo afecta esa mezcla al modelado de cada dominio.
- Fine-tuning experimental en tareas de generación de texto en polaco: como modelo base pequeño (63,6 M de parámetros), es asequible para experimentos de ajuste en una sola GPU.
- Generación de texto de bajo coste en entornos de prueba: su tamaño reducido permite desplegarlo en hardware modesto para prototipos internos, siempre con la advertencia de que no está alineado.
- Comparación de tokenizadores en pipelines de NLP para lenguas eslavas: útil para decidir qué vocabulario conviene a un proyecto que mezcle polaco e inglés con código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la pérdida de validación en bits por byte (BPB), que pasó de 1,2998 a 1,2309 tras la segunda etapa de entrenamiento, medida sobre una única semilla y con ventanas de validación de hasta 1024 bytes con paso de 512 bytes.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,25 GB de pesos (63,6 M de parámetros); en fp16, unos 0,13 GB. El repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (RTX 3060, RTX 4060, RTX 4090, e incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: transformers (según la model card), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su disponibilidad. El tag `text-generation-inference` sugiere compatibilidad con TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Dinkelwaffeln-1-64-superbpe-decay | 63,6 M | 2048 | pl, en | No disponible | Modelo base experimental, sin benchmarks estándar |
| GPT-2 small | 124 M | 1024 | en | MIT | Referencia clásica de modelo pequeño; solo inglés |
| Pythia-70M | 70 M | 2048 | en | Apache 2.0 | Suite de investigación con checkpoints intermedios |
| TinyLlama-1.1B | 1,1 B | 2048 | en (multilingüe parcial) | Apache 2.0 | Mayor tamaño y ampliamente evaluado |

La comparación es aproximada: no se dispone de benchmarks del modelo de RockTheBoat frente a estas alternativas, por lo que la tabla solo contrasta especificaciones publicadas.

## Limitaciones y advertencias

- Modelo base sin alineación: no sigue instrucciones de forma fiable y puede generar contenido incoherente o inapropiado.
- Riesgo elevado de alucinación por su tamaño reducido y su falta de ajuste por preferencias (RLHF/DPO no documentados).
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a polaco e inglés; no se garantiza un comportamiento adecuado en castellano.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Resultados de validación basados en una única semilla, sin intervalos de confianza ni evaluación en benchmarks estándar.
- Sin descargas ni validación por parte de la comunidad en el momento de la consulta; madurez y robustez no verificadas.
- El vocabulario SuperBPE de 65.536 tokens puede requerir pasos adicionales de compatibilidad con herramientas que asumen tokenizadores Llama estándar.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/dinkelwaffeln-1-64-superbpe-decay
- Repositorio de comparación de modelos y código de entrenamiento: https://github.com/adamo1139/tokenizer-pl-en-4b
- Resultados de evaluación por dominio (referenciado en la model card): eval_results.json (en el repositorio de Hugging Face)
