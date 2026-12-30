# RockTheBoat/DataDecide-300M-OPRD-D50-A-1000

## Resumen
DataDecide-300M-OPRD-D50-A-1000 es un modelo de lenguaje de tipo Llama, de aproximadamente 371 millones de parámetros, publicado por el usuario RockTheBoat como experimento de destilación de conocimiento (OPRD, online policy/on-policy distillation, según las etiquetas de la model card). Parte del modelo base allenai/DataDecide-dolma1_7-300M, un transformer de 300M entrenado por AI2 sobre el corpus Dolma 1.7 dentro del proyecto DataDecide. El experimento aplica un esquema de destilación d50_a_channels_head_norm a partir del checkpoint step42500-seed-default, con un profesor step45787-seed-default, y los pesos se convierten a la arquitectura Llama para su carga con librerías estándar.

Su relevancia es estrictamente experimental: el propio autor lo etiqueta como "experimental" y reporta una mejora marginal de NLL en held-out Dolma (2.3559318 frente a 2.3606719 del modelo de partida, una reducción de 0.0047 nats). No es un modelo destinado a producción, sino una pieza de investigación reproducible para estudiar recetas de destilación sobre modelos pequeños y de dominio de datos controlado, con código de entrenamiento público en el repositorio OPRD-Link.

Los datos disponibles sobre licencia, idiomas, contexto y benchmarks son mínimos: la model card no los especifica y los metadatos del Hub no los completan, por lo que muchas especificaciones quedan como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (weights convertidos a Llama desde el modelo base allenai/DataDecide-dolma1_7-300M) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admitiría GGUF/AWQ/BnB por conversión, pero no se documenta) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (0.7 GB en el repositorio) |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only en el estilo Llama, heredada del DataDecide-dolma1_7-300M (una familia de modelos de 300M de AI2 entrenados para evaluar elecciones de datos y recetas de preentrenamiento sobre Dolma 1.7). El checkpoint publicado convierte los pesos a la arquitectura Llama para compatibilidad con implementaciones estándar. No se documentan detalles como tipo de atención, RoPE, activaciones o normalización más allá de la variante nombrada en la model card ("d50_a_channels_head_norm"), que describe el esquema de destilación aplicado.

El entrenamiento es una destilación de conocimiento experimental contra el checkpoint step45787-seed-default del mismo modelo base, partiendo de step42500-seed-default con seed por defecto. Se usó batch de 64 y un learning rate máximo de 2e-05. La evaluación final sobre held-out Dolma arroja NLL 2.3559318 frente a 2.3606719 del modelo inicial (mejora de ~0,0047 nats). No se documenta si hubo RLHF, DPO ni instrucción supervisada: los tags confirman que es un modelo base (no instruct). El código de entrenamiento está en el repositorio OPRD-Link (carpeta olimicro).

## Capacidades
- Generación de texto autoregresiva en modo base (no instrucción): completa texto, pero no sigue instrucciones conversacionales sin fine-tuning.
- Modelado de lenguaje sobre distribución Dolma: útil para medir NLL y perplejidad en experimentos de datos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- No se documentan capacidades de visión, audio, thinking mode u otras modalidades.

## Casos de uso
- Investigación en destilación de conocimiento: servir como punto de medición de la receta OPRD d50_a_channels_head_norm frente a su línea base, replicando NLL en held-out Dolma para validar ahorro de cómputo o mejora de receta.
- Estudio de evaluación de datos (DataDecide): permitir comparar cómo distintas decisiones de datos afectan a un modelo de 300M, útil para metodologías de selección de datos de preentrenamiento.
- Reproducibilidad de experimentos: el modelo incluye hyperparámetros (batch 64, LR 2e-05, checkpoint maestro step45787) y código público, adecuado para reproducir pedagogía o cursos sobre destilación.
- Modelos base para fine-tuning académico: por su tamaño (371M) puede alojarse en una GPU accesible para experimentar con instrucción ligera o tareas específicas de dominio.
- Prototipado de evaluación de corpus: usar el modelo para medir perplejidad / NLL de nuevos datasets y comprobar si se alinean con las conclusiones de DataDecide.
- Línea base en estudios de escalado: compara arquitecturas y recetas alternativas contra este checkpoint como referencia experimental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la NLL en held-out Dolma:

| Metrica | Valor |
|---|---|
| NLL held-out Dolma (modelo final) | 2.3559318 |
| NLL held-out Dolma (modelo de partida, step42500-seed-default) | 2.3606719 |
| Diferencia | -0.0047401 |

No hay resultados de MMLU, HumanEval, GSM8K ni similares publicados para esta versión.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: ~0,75 GB para pesos (0.7 GB en safetensors) más activaciones y KV cache; en la práctica, cómodo en 2-4 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB VRAM para FP16; RTX 3060/4060/4090 sobran; A100/H100 innecesarias salvo para experimentos de entrenamiento o throughput masivo.
- Cabe en GPU consumer: sí, en modelos como RTX 3050/3060/4060, laptops con 6-8 GB, e incluso en CPU con llama.cpp en cuantización baja.
- Opciones de despliegue: al ser pesos en safetensors con arquitectura Llama, es convertible a GGUF para llama.cpp/Ollama; transformers/PyTorch para inferencia directa; vLLM/TGI posibles aunque sin documentar; cuantización int8/4bit viable por tamaño.
- Latencia y throughput: no disponibles; por el tamaño (371M), se esperan decenas a cientos de tokens/s en GPU consumer, pero es una estimación no publicada.

## Comparativa con modelos similares
No se han publicado comparativas específicas en la información disponible. A modo de referencia de categoría, se mencionan alternativas del mismo tamaño que pueden servir como contraste:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D50-A-1000 | 371.491.840 | no disponible | no disponible | Hugging Face, experimental |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M | no disponible | no disponible | Hugging Face |
| Modelos de ~350M tipo Pythia-410M / SmolLM-360M | ~360-410M | 2k a 2k+ (varía) | Apache-2.0 (Pythia/SmolLM) | Hugging Face |

No hay en la información proporcionada datos de benchmarks que permitan comparar el rendimiento real con esos modelos.

## Limitaciones y advertencias
- Etiquetado por el propio autor como experimental: no se recomienda su uso en producción.
- Es un modelo base sin alineación ni instrucción: puede generar contenido sesgado, incoherente o inapropiado y no debe tratarse como asistente.
- Riesgo de alucinación alto en tareas de conocimiento factual por su tamaño (371M) y su entrenamiento sobre Dolma sin post-training específico.
- Licencia no declarada: no se puede asumir permiso de uso comercial; conviene contactar con el autor o consultar la licencia del modelo base DataDecide de AI2 antes de cualquier uso.
- Idiomas no documentados: probablemente entrenado mayoritariamente en inglés (Dolma); el rendimiento en castellano es incierto y no hay evaluación.
- Longitud de contexto no disponible: no se puede asumir más allá de la ventana estándar del modelo base; conviene verificarla en la configuración.
- Resultado muy marginal en NLL (-0,0047 nats): la mejora de la destilación puede no ser estadísticamente significativa ni generalizar fuera de Dolma.
- No se documentan procedimientos de seguridad, filtrado ni evaluación de sesgos.

## Enlaces
- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-A-1000
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
