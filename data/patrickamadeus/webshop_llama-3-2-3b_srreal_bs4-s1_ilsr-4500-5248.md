# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.4500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.4500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento experimental: concretamente, los pesos correspondientes al paso 4.500 de un calendario de 5.248 pasos, dentro de una ejecución identificada como srrws_s1, brazo SRreal, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento sobre el entorno WebShop (un benchmark de compra online con agentes), aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros reales en safetensors, un transformer decoder-only denso con una ventana de contexto de 128.000 tokens (según las especificaciones del modelo base de Meta). El repositorio ocupa 7,2 GB, lo que corresponde a los pesos en precisión de 16 bits.

Su relevancia es principalmente de investigación: se publica como artefacto reproducible de un experimento de ajuste fino, con la configuración exacta de entrenamiento, hashes de dataset y commit de git incluidos en la carpeta resume/. No está pensado como modelo de producción ni cuenta con evaluación publicada, descargas o validación por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada en este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se han subido variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no los declara; el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante ajuste supervisado (SFT) y optimización directa de preferencias (DPO). El fine-tune aquí descrito no modifica la arquitectura, solo los pesos.

El entrenamiento de este checkpoint se realizó según la información de la model card con tamaño de batch 4 (bs4) y paso 1 (s1), dentro de una ejecución de 5.248 pasos de los cuales se publican los pesos del paso 4.500. El identificador ILSR y el nombre webshop apuntan a un ajuste orientado a tareas de agente en el entorno WebShop, pero la model card no detalla la composición del dataset, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO adicionales. La carpeta resume/ del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento. No se documenta ninguna innovación técnica propia más allá del procedimiento de ajuste fino estándar.

## Capacidades

- Generación de texto y razonamiento general, heredados del Llama-3.2-3B-Instruct base.
- Generación de código y resolución de problemas matemáticos básicos, capacidades propias del modelo instruct original.
- Soporte de tool calling y function calling, tal como lo implementa el modelo base de Meta.
- Capacidad de razonamiento multi-paso y uso como agente, presumiblemente reforzada por el ajuste sobre el entorno WebShop (no verificado).
- Capacidades multilingües heredadas del modelo base, aunque no declaradas en esta model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en este checkpoint.

## Casos de uso

- Investigación en agentes de compra online: el modelo puede emplearse para reproducir y comparar los resultados del experimento original en el entorno WebShop, ya que se publican los pesos del paso 4.500 junto con la configuración de entrenamiento.
- Reproducibilidad de experimentos de ajuste fino: la carpeta resume/ permite reanudar o replicar el entrenamiento desde el paso 4.500, útil para estudiar la dinámica de convergencia o el efecto de distintos brazos experimentales.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, puede servir como inicialización para experimentos que necesiten un modelo parcialmente adaptado a tareas de agente.
- Evaluación comparativa de checkpoints: permite medir la diferencia de rendimiento entre el paso 4.500 y el modelo base o el checkpoint final de 5.248 pasos en tareas de decisión secuencial.
- Prototipado de asistentes de compra con contexto largo: los 128.000 tokens de contexto heredados permiten mantener historiales de conversación o catálogos extensos en memoria, si bien la calidad en este fine-tune concreto no está validada.
- Docencia y experimentación con Llama 3.2: al ser un modelo de 3B parámetros, puede ejecutarse en hardware de consumo para prácticas de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de atención y caché KV; en la práctica, alrededor de 8-10 GB para contextos moderados.
- Cuantización a 8 bits: unos 3,6-4 GB de VRAM; a 4 bits: unos 2-2,5 GB, aunque este repositorio no incluye variantes cuantizadas y habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.) y en 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF), transformers con accelerate.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.4500.5248 | 3,6 B | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin evaluación publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, alineado con SFT y DPO, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 (128K en variantes ampliadas) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva y buenos resultados en código y matemáticas |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face | Modelo de Microsoft con licencia muy permisiva y rendimiento competitivo en razonamiento |

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.500 de 5.248, por lo que no representan el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo convergido.
- Sin evaluación publicada: no hay benchmarks, métricas ni validación por parte de la comunidad (0 descargas, 0 likes), lo que impide conocer su calidad real.
- Sesgos heredados: al derivar de Llama 3.2, arrastra los sesgos del corpus de entrenamiento de Meta; el fine-tune adicional puede introducir o amplificar sesgos específicos del dataset de WebShop.
- Riesgo de alucinación: propio de los modelos de 3B parámetros, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Idiomas no declarados: la model card no especifica qué idiomas conserva tras el ajuste; el entrenamiento específico de dominio puede haber degradado el multilingüismo del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, obligaciones de atribución ("Built with Llama") y restricciones para empresas con más de 700 millones de usuarios mensuales; es necesario revisar los términos antes de un despliegue en producción.
- Uso previsto limitado: está pensado como artefacto de reproducibilidad de un experimento académico, no como modelo listo para producción; no se garantiza su funcionamiento fuera del entorno WebShop.
- Contexto no verificado: aunque el modelo base soporta 128.000 tokens, no se ha confirmado que este fine-tune mantenga esa ventana tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.4500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
