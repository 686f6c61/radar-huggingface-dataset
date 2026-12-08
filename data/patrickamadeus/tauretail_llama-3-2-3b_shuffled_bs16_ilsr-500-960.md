# patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.500.960

## Resumen

tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.500.960 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo final entrenado hasta convergencia, sino de los pesos correspondientes al paso 500 de un calendario de 960 pasos, dentro de un experimento de investigación identificado con el nombre de ejecución NR_RUN=srrtaushuf, brazo "Shuffled", en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El modelo hereda la arquitectura y las capacidades del Llama-3.2-3B-Instruct original de Meta: un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros con 128.000 tokens de contexto y entrenamiento con RLHF para seguir instrucciones. El ajuste fino aplicado por el autor no está documentado en la model card más allá de la referencia al repositorio y a la configuración de entrenamiento guardada en la carpeta resume/.

La relevancia de esta ficha es limitada desde el punto de vista práctico: es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni descripción de la tarea de ajuste. Resulta útil como referencia para quienes sigan el experimento "imagined-experience" del autor, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser pesos safetensors en bf16/fp16, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponibles (el modelo base soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm, entrenado por Meta sobre aproximadamente 9 billones de tokens y posteriormente alineado con SFT y RLHF. El checkpoint aquí descrito conserva íntegramente esa arquitectura; solo cambian los pesos por el ajuste fino adicional.

Sobre el entrenamiento específico de este checkpoint, la model card indica únicamente que corresponde al paso 500 de un calendario de 960 pasos, con tamaño de batch 16 (bs16 en el nombre) y el brazo "Shuffled" del experimento. El estado del optimizador no se publica (se queda en la máquina de entrenamiento), y la configuración exacta, los hashes del dataset y el commit de git están en la carpeta resume/ del repositorio. No se especifican el número de tokens de entrenamiento, la composición del dataset, la técnica de alineación empleada ni ninguna innovación técnica adicional. El sufijo ILSR del nombre no está explicado en la información disponible.

## Capacidades

- Generación de texto y seguimiento de instrucciones, heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento y matemáticas básicas a nivel de un modelo de 3B parámetros.
- Generación de código y comprensión de lenguajes de programación comunes.
- Soporte de tool calling / function calling, según las capacidades documentadas del modelo base.
- Capacidades multilingües limitadas a los idiomas del modelo base; el ajuste fino podría haber alterado el equilibrio lingüístico, pero no hay datos al respecto.
- No se documentan capacidades especiales adicionales (modo thinking, visión, audio) en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite a otros investigadores reproducir o inspeccionar el estado intermedio del entrenamiento del experimento imagined-experience, cargando los pesos y comparándolos con el modelo base y con el checkpoint final.
- Análisis de dinámica de entrenamiento: al ser un checkpoint del paso 500 de 960, sirve para estudiar cómo evolucionan las capacidades del modelo a lo largo del ajuste fino (curvas de aprendizaje, olvido catastrófico, cambios en la distribución de salidas).
- Evaluación de técnicas de mezcla de datos ("Shuffled"): el brazo del experimento sugiere una comparación entre estrategias de ordenación o mezcla del dataset; este checkpoint permite medir el efecto de esa estrategia en un punto intermedio del entrenamiento.
- Fine-tuning posterior controlado: puede usarse como punto de partida para experimentos que comparen iniciar desde el modelo base frente a iniciar desde un checkpoint intermedio ya ajustado.
- Pruebas de infraestructura de despliegue: con 3,6B parámetros cabe en GPUs de consumo y sirve para validar pipelines de inferencia (vLLM, llama.cpp, TGI) antes de pasar a modelos mayores.
- Generación de texto asistida en entornos de baja latencia: al ser un modelo de 3B, puede desplegarse en hardware modesto para tareas de resumen, reescritura o clasificación generativa, siempre que se valide su calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV (del orden de 8-10 GB en total para contextos moderados).
- En cuantización de 8 bits: alrededor de 4 GB de VRAM; en 4 bits: alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues con contexto largo (128K tokens); RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contextos normales.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8/4 bits, y en 12-16 GB en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors al formato correspondiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.500.960 | 3,6B | 128K (heredado) | llama3.2 | Hugging Face, checkpoint de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | llama3.2 | Hugging Face, modelo oficial de Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32K (128K en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face |

El checkpoint aquí descrito comparte arquitectura y licencia con Llama-3.2-3B-Instruct, del que solo se diferencia por el ajuste fino adicional. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia: Llama 3.2 Community License impone restricciones de uso comercial y de denominación que las licencias Apache 2.0 y MIT no tienen.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 960), no un modelo final; su calidad puede ser inferior a la del modelo base o a la del checkpoint final del experimento.
- No hay benchmarks ni evaluación publicada que permita verificar su rendimiento en tareas concretas.
- El ajuste fino puede haber degradado capacidades del modelo base (olvido catastrófico), especialmente en idiomas distintos del inglés o en tareas no representadas en el dataset de ajuste.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, sin datos específicos sobre mitigación en este checkpoint.
- Sesgos potenciales heredados del modelo base y del dataset de ajuste, no documentados.
- La licencia llama3.2 (Llama 3.2 Community License) impone restricciones: obligación de incluir el aviso "Built with Llama", límite de 700 millones de usuarios mensuales para uso comercial sin licencia adicional y restricciones de uso aceptable.
- El estado del optimizador no está incluido, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin la configuración de resume/ y el estado guardado en la máquina del autor.
- No se documentan los datos de entrenamiento ni la tarea de ajuste, lo que impide evaluar riesgos de contaminación o de uso indebido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.500.960
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
