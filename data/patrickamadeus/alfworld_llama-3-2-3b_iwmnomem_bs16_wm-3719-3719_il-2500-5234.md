# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` sobre el benchmark ALFWorld, publicado por el usuario `patrickamadeus` en el marco del proyecto `imagined-experience`. El modelo corresponde al paso 2.500 de un plan de 5.234 actualizaciones del optimizador dentro de la segunda etapa de entrenamiento (`IL.2500.5234`), tras completar una primera etapa de modelado del mundo (`WM.3719.3719`) sobre 59.495 filas de transiciones (estado, acción) -> siguiente observación.

Su relevancia radica en que es un artefacto de investigación reproducible: el nombre codifica el benchmark, la arquitectura base, el brazo experimental (`IWMnomem`), el tamaño de lote efectivo (16) y el estado exacto de cada etapa, y el repositorio incluye `resume/` con la configuración de entrenamiento, hashes del dataset y commit de git. No es un modelo de propósito general, sino una pieza de un estudio de ablación sobre memoria en agentes que operan en entornos de texto.

El modelo base tiene 3.606.752.256 parámetros (3,6 B) y una ventana de contexto de 4.096 tokens según la configuración de entrenamiento. La licencia es `llama3.2`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo card no declara idiomas; hereda los del modelo base) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3.2, con 3,6 B de parámetros. El entrenamiento se realizó con LlamaFactory en modalidad SFT de ajuste fino completo, con tasa de aprendizaje 1e-5, planificador coseno con un 3 % de calentamiento por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. No se aplicó RLHF ni DPO en las etapas documentadas.

El proceso consta de dos etapas secuenciales. La primera (`WM.3719.3719`) entrenó un modelo del mundo sobre 59.495 filas que mapean (estado, acción) a la siguiente observación, combinando transiciones expertas con observaciones reales y alternativas generadas por el propio Llama-3.2-3B-Instruct con el simulador sin memoria (`MEMOSIM_MEMORY=none`); se completó una época exacta (3.719 pasos de 3.719). La segunda etapa (`IL.2500.5234`) parte de esos pesos y entrena sobre 21.335 filas expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint publicado es una instantánea en el paso 2.500 de 5.234, es decir, 1,87 épocas sobre ese conjunto. El estado del optimizador no se publica, solo los pesos.

## Capacidades

- Generación de texto en el dominio de tareas de ALFWorld (entornos domésticos de TextWorld).
- Modelado del mundo: predicción de la siguiente observación a partir de un estado y una acción, gracias a la primera etapa de entrenamiento.
- Ejecución de tareas secuenciales de agente en entornos de texto, con hasta 50 pasos por episodio según la evaluación publicada.
- Ajuste fino sobre instrucciones (hereda el formato instruct del modelo base).
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling, function calling, visión, audio o modo de razonamiento explícito: no disponible en la documentación del modelo.

## Casos de uso

- Investigación en agentes de texto: el checkpoint sirve como punto de comparación en ablaciones sobre memoria y modelado del mundo, ya que el nombre y el directorio `resume/` documentan exactamente el brazo experimental, el número de pasos y los hashes de datos.
- Reproducción de experimentos: al publicarse la configuración de entrenamiento, los hashes del dataset y el commit de git, se puede reentrenar la misma trayectoria desde `meta-llama/Llama-3.2-3B-Instruct` y verificar el resultado en el split visto de ALFWorld.
- Evaluación de políticas de agente en entornos domésticos simulados: con 67,2 de éxito en 128 episodios del split visto, el modelo puede usarse como línea base para comparar políticas entrenadas con memoria frente a políticas sin memoria (`IWMnomem`).
- Generación de transiciones sintéticas para aumento de datos: la etapa de modelado del mundo permite producir observaciones plausibles para estados y acciones dados, útiles para preentrenar otros agentes.
- Estudio de degradación por sobreentrenamiento: al ser una instantánea en el paso 2.500 de 5.234, permite analizar la curva de aprendizaje intermedia frente al checkpoint final.
- Prototipado de pipelines de evaluación con `verl-agent`: el modelo se evaluó con la validación de ese framework (semillas 1000+, temperatura 0,4, 50 pasos), por lo que encaja directamente en ese flujo de trabajo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Contexto |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de éxito | 67,2 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 2.500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más memoria para la caché KV y activaciones; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican variantes cuantizadas oficiales, habría que generarlas).
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes; en consumer, RTX 4090, RTX 4080 o RTX 3090 manejan el modelo en bf16 sin problemas.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 6 GB o más si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y transformers con safetensors.
- Latencia y throughput: no disponibles en la documentación del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2500.5234` | 3,6 B | 4.096 | 67,2 de éxito (128 episodios, split visto) | llama3.2 | Hugging Face, 30 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6 B | 128.000 (modelo base) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints del mismo proyecto `imagined-experience` | 3,6 B | 4.096 | no disponible | llama3.2 | Hugging Face (repositorio del autor) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.234), no el modelo final de la etapa; su rendimiento puede diferir del checkpoint completo.
- El entrenamiento se limita a 4.096 tokens de contexto, muy por debajo de los 128.000 tokens del modelo base; usarlo con contextos más largos puede degradar el rendimiento.
- El dominio de entrenamiento es ALFWorld (tareas domésticas en TextWorld); fuera de ese dominio el comportamiento no está caracterizado y es probable que sea inferior al del modelo base.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad; el modelo hereda los sesgos de Llama 3.2 sin mitigaciones adicionales documentadas.
- La licencia `llama3.2` impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos antes de usarlo en producción.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- El modelo no está pensado para uso en producción generalista: su propósito es la investigación reproducible en agentes de texto.
- El número de descargas (30) y de likes (0) indica que es un artefacto de investigación poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
