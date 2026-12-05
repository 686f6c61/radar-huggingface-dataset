# suresh-bandaru/qwen-3-transformers-8b-base-v1

## Resumen

Qwen3-8B-Base es un modelo de lenguaje causal de tipo transformer denso desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a la reproducción publicada por el usuario suresh-bandaru en Hugging Face bajo el identificador `suresh-bandaru/qwen-3-transformers-8b-base-v1`, que empaqueta los pesos del modelo base de Qwen3 en formato transformers y safetensors. Se trata de un modelo de preentrenamiento puro, sin ajuste por instrucciones ni alineamiento por preferencias, pensado como base para fine-tuning posterior.

El modelo resuelve la necesidad de una base de 8.000 millones de parámetros con contexto nativo de 32.768 tokens y cobertura multilingüe amplia, orientada a tareas de continuación de texto, modelado de lenguaje y como punto de partida para especialización mediante ajuste supervisado. Su relevancia actual radica en que la familia Qwen3 introdujo un corpus de preentrenamiento de 36 billones de tokens en 119 idiomas, triplicando la cobertura lingüística de Qwen2.5, y refinamientos arquitectónicos como qk layernorm y un preentrenamiento en tres etapas.

Con 8.190.735.360 parámetros totales (6.950 millones sin contar embeddings), 36 capas y atención con grouped query attention (32 cabezas para consultas y 8 para claves/valores), se posiciona en el segmento de modelos densos de gama media que caben en una sola GPU de 80 GB en precisión completa y en GPUs de consumo con cuantización. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA y qk layernorm |
| Parametros totales | 8.190.735.360 (8,2 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Parametros sin embeddings | 6.950 millones |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato nativo safetensors en BF16/FP16 presumiblemente; cuantizaciones GGUF/AWQ no publicadas por este repositorio) |
| Idiomas soportados | 119 idiomas segun la model card de Qwen3 (no se detalla la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 36 |
| Cabezas de atencion | 32 para Q (queries), 8 para KV (keys/values) |
| Etapa de entrenamiento | Preentrenamiento (base, sin instrucciones) |
| Tamano del repositorio | 16,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only denso de 36 capas con grouped query attention, en el que las consultas se reparten en 32 cabezas mientras que claves y valores comparten 8 cabezas, lo que reduce el coste de memoria del KV cache durante la inferencia. Qwen3 incorpora qk layernorm en todas las capas para mejorar la estabilidad del entrenamiento, y en los modelos MoE de la familia añade una pérdida de balanceo de carga por lote global; en este modelo denso esa innovación no aplica.

El preentrenamiento se realizó sobre 36 billones de tokens en 119 idiomas, con una mezcla enriquecida de datos de código, STEM, razonamiento, libros, multilingüe y datos sintéticos. El proceso se estructuró en tres etapas: la primera centrada en modelado de lenguaje general y adquisición de conocimiento; la segunda orientada a reforzar razonamiento en STEM, código y lógica; y la tercera dedicada a comprensión de contexto largo, extendiendo las secuencias de entrenamiento hasta 32.000 tokens. Los hiperparámetros críticos, como el scheduler de learning rate y el tamaño de lote, se ajustaron mediante estudios de scaling law diferenciados para modelos densos y MoE. No se indica en la información disponible si hubo fases de RLHF o DPO, lo que es coherente con su naturaleza de modelo base.

## Capacidades

- Generacion de texto y modelado de lenguaje: al ser un modelo base, su función principal es la continuación de texto y la estimación de probabilidad del siguiente token, no el seguimiento de instrucciones.
- Razonamiento y conocimiento general: el corpus de preentrenamiento incluye datos de STEM, lógica y conocimiento enciclopédico, lo que proporciona una base sólida para tareas de razonamiento tras fine-tuning.
- Generación de código: la mezcla de datos incluye código, por lo que el modelo puede completar y generar fragmentos de código, aunque sin alineamiento para instrucciones.
- Matemáticas y razonamiento lógico: reforzados en la segunda etapa de preentrenamiento.
- Capacidades multilingües: cobertura de 119 idiomas según la model card de la familia.
- Contexto largo: ventana nativa de 32.768 tokens, entrenada explícitamente en la tercera etapa.
- No soporta de forma nativa tool calling ni function calling: al ser un modelo base sin ajuste por instrucciones, no se documenta soporte de herramientas.
- No se documenta modo de razonamiento explícito (thinking mode) ni capacidades de visión o audio en esta variante base.
- Compatible con text-generation-inference y endpoints compatible según los tags del repositorio.

## Casos de uso

- Fine-tuning supervisado para asistentes especializados: al ser un modelo base, es el punto de partida adecuado para aplicar SFT y DPO sobre dominios concretos (legal, médico, atención al cliente) sin arrastrar sesgos de alineamiento previo.
- Generación de código en pipelines internos: puede completar funciones y fragmentos en un IDE o en un sistema de autocompletado, aprovechando los datos de código del preentrenamiento y su contexto de 32.000 tokens para incluir varios ficheros como referencia.
- Modelado de lenguaje para evaluación y perplejidad: útil como referencia en investigación para medir la calidad de corpus o comparar técnicas de tokenización y arquitectura.
- Continuación de texto largo y resumen extractivo: con 32.768 tokens de contexto puede procesar documentos extensos y generar continuaciones coherentes, útil en tareas de aumentación de datos.
- Base para investigación en alineamiento: permite estudiar el efecto de distintas técnicas de RLHF o DPO partiendo de un modelo sin alinear, controlando la variable de partida.
- Generación de datos sintéticos: puede emplearse para producir corpus sintéticos multilingües que alimenten el entrenamiento de modelos más pequeños o especializados.
- Experimentación con cuantización y despliegue: su tamaño de 8B lo hace idóneo para probar técnicas de cuantización (GPTQ, AWQ, GGUF) y medir el impacto en calidad antes de aplicar la receta a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen3 para los resultados detallados de evaluación, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,4 GB solo para los pesos, más el KV cache; se recomienda un mínimo de 20-24 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB para pesos, más overhead, lo que permite ejecución en GPUs de consumo.
- GPUs recomendadas para precisión completa: A100 40 GB, A100 80 GB, H100 80 GB; también válidas L40S o RTX 6000 Ada con 48 GB.
- GPUs de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado, y en RTX 3090, RTX 4080 o RTX 4070 Ti Super con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (versión 4.51.0 o superior, obligatoria para evitar el error `KeyError: 'qwen3'`), text-generation-inference, vLLM, llama.cpp y Ollama previa conversión a GGUF, y SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B-Base (esta ficha) | 8,2B (6,95B sin embeddings) | 32.768 | Apache 2.0 | Modelo base denso, 36 capas, GQA 32/8 |
| Llama 3.1 8B | 8,0B | 128.000 | Llama 3.1 Community License | Contexto mayor, licencia con restricciones de uso comercial por encima de 700M usuarios |
| Mistral 7B v0.3 | 7,2B | 32.768 | Apache 2.0 | Alternativa densa de tamano similar y licencia permisiva |
| Gemma 2 9B | 9,2B | 8.192 | Gemma Terms of Use | Contexto menor, licencia con condiciones de uso |

La comparación se basa en características públicas de cada familia; no se dispone de resultados de benchmarks de esta reproducción concreta para comparar rendimiento empírico.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones de forma fiable y puede generar contenido inapropiado, sesgado o factualmente incorrecto si se usa directamente en producción sin fine-tuning.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar hechos, citas o referencias; en tareas de recuperación de conocimiento requiere verificación externa.
- Sesgos: el corpus de 36 billones de tokens puede contener sesgos de género, raza, idioma y cultura; no se documentan medidas específicas de mitigación en esta variante base.
- Cobertura lingüística desigual: aunque se declaran 119 idiomas, el rendimiento varía notablemente entre idiomas de altos recursos y de bajos recursos; no se detalla la lista ni la distribución.
- Contexto limitado a 32.768 tokens: aunque entrenado en la tercera etapa para contexto largo, no alcanza las ventanas de 128.000 tokens de algunos competidores.
- Requisito de versión de transformers: con versiones anteriores a 4.51.0 se produce un error `KeyError: 'qwen3'`, lo que puede romper pipelines existentes.
- Repositorio de terceros: esta reproducción la publica el usuario suresh-bandaru, no el equipo oficial de Qwen; conviene verificar la integridad de los pesos frente al repositorio oficial Qwen/Qwen3-8B-Base.
- Licencia Apache 2.0: permisiva para uso comercial, pero no exime del cumplimiento de las normativas aplicables en sectores regulados.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/suresh-bandaru/qwen-3-transformers-8b-base-v1
- Blog oficial de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
