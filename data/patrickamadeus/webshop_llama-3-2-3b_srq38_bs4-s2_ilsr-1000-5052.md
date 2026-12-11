# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.1000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.1000.5052 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio de un proceso de entrenamiento mas largo: concretamente, los pesos correspondientes al paso 1.000 de una schedule de 5.052 pasos, dentro de un experimento identificado como run NR_RUN=srrwsq38_s2, arm SRreal, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del repositorio sugiere que el ajuste esta orientado a tareas de tipo WebShop (entornos de compra simulada para agentes), aunque la model card no proporciona detalles sobre el dataset, la metodologia de entrenamiento ni los objetivos concretos. El modelo conserva la arquitectura subyacente de Llama 3.2 3B Instruct de Meta, con 3.606.752.256 parametros reales segun los tensores safetensors, y se distribuye bajo la licencia llama3.2.

Su relevancia es limitada: se trata de un artefacto de investigacion con 0 descargas y 0 likes, sin pipeline declarado ni resultados de evaluacion publicados. Resulta util unicamente como referencia reproducible de un experimento de ajuste fino sobre Llama 3.2 3B Instruct, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el ajuste no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.000 de 5.052 |
| Region declarada | us |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA, grouped-query attention), normalizacion RMSNorm y activacion SwiGLU, sin mezcla de expertos. El ajuste fino no modifica la topologia del modelo base; unicamente actualiza los pesos mediante un proceso de entrenamiento del que la model card no detalla el algoritmo (no se especifica si es SFT, DPO, RL o alguna variante de aprendizaje por refuerzo, aunque el nombre "ILSR" y el contexto de "imagined-experience" apuntan a un esquema de entrenamiento por refuerzo o imitacion).

El checkpoint corresponde al paso 1.000 de una schedule de 5.052 pasos, con un tamano de batch aparente de 4 y semilla 2 (bs4-s2 en el nombre). El repositorio incluye una carpeta `resume/` con la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se publican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El estado del optimizador no se incluye en el repositorio.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Instrucciones multi-turno y seguimiento de system prompts, al partir de una variante Instruct.
- Capacidad de tool calling y function calling potencial, segun lo que soporte el modelo base, aunque el ajuste no lo documenta.
- Razonamiento multi-paso y uso como agente en entornos simulados, presumiblemente el objetivo del experimento (WebShop), aunque sin confirmacion en la model card.
- Capacidades multilingues: no documentadas en este checkpoint; dependen del modelo base.
- No se declaran capacidades especiales adicionales (vision, audio, modo thinking explicito).

## Casos de uso

- Reproduccion de experimentos de ajuste fino: el repositorio incluye `resume/` con configuracion, hashes de dataset y commit, lo que permite replicar el entrenamiento y comparar el checkpoint del paso 1.000 con el modelo base.
- Investigacion en agentes para entornos WebShop: si el ajuste esta orientado a tareas de compra simulada, el modelo puede emplearse como baseline en experimentos de navegacion web y toma de decisiones secuencial.
- Analisis de checkpoints intermedios: util para estudiar la evolucion del rendimiento a lo largo de una schedule de 5.052 pasos comparando el paso 1.000 con estados posteriores.
- Fine-tuning adicional sobre un modelo ya ajustado: al ser un checkpoint de 3B parametros en safetensors, puede servir como punto de partida para nuevos ajustes con menor coste que el modelo base completo.
- Evaluacion comparativa de tecnicas de entrenamiento por refuerzo: el identificador "ILSR" y el contexto "imagined-experience" permiten usarlo como referencia en estudios sobre aprendizaje por refuerzo con experiencias imaginadas.
- Despliegue en entornos de bajo recursos para pruebas: con 3,6B parametros, cabe en GPUs de consumo tras cuantizacion, aunque el repositorio solo publica pesos en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV, lo que situa el requisito practico en torno a 10-12 GB.
- VRAM estimada tras cuantizacion a 8 bits: aproximadamente 4 GB de pesos; a 4 bits: aproximadamente 2 GB de pesos (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: NVIDIA A100 40 GB o H100 para entrenamiento o inferencia en precision completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en tarjetas de 8 GB tras cuantizacion (aunque el repositorio no incluye pesos GGUF).
- Opciones de despliegue: vLLM, TGI o transformers para pesos safetensors; llama.cpp u Ollama requeririan conversion previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.1000.5052 | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con evaluaciones publicadas por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa abierta con benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia permisiva |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.052), por lo que su rendimiento puede ser inferior al de un modelo entrenado hasta el final de la schedule.
- No se han publicado evaluaciones, benchmarks ni datos de calidad; no hay evidencia de que supere al modelo base en ninguna tarea.
- La model card no documenta el dataset de entrenamiento, los idiomas soportados ni el objetivo exacto del ajuste, lo que impide evaluar riesgos de sesgo o sobreajuste.
- Riesgo de alucinacion inherente a los modelos de 3B parametros y agravado por la falta de validacion del ajuste.
- Uso comercial permitido bajo la licencia llama3.2, pero sujeto a las condiciones de Meta para modelos derivados; conviene revisar los terminos de la licencia Llama 3.2 antes de desplegarlo.
- Solo se distribuyen pesos safetensors; no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware modesto sin conversion manual.
- Modelo con 0 descargas y 0 likes: sin comunidad que lo valide, sin issues resueltos y sin garantia de mantenimiento.
- No recomendado para produccion sin una evaluacion exhaustiva previa contra el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.1000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento (mencionado en la model card): https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
