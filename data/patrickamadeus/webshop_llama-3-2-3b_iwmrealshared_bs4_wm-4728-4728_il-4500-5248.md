# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4500.5248

## Resumen

webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre del repositorio codifica el experimento: se trata de un checkpoint intermedio del paso 4.500 de un entrenamiento programado para 5.248 pasos, realizado sobre el entorno WebShop (un benchmark de compra online simulada) y asociado a la rama de trabajo repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El identificador "IWM" (imagined world model) y el sufijo "WM" sugieren que el entrenamiento incorpora un modelo del mundo imaginado como parte del proceso de aprendizaje.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only de 3.606.752.256 parámetros reales según los pesos en safetensors. No es un modelo de propósito general pensado para producción, sino un artefacto de investigación que documenta un estado intermedio de un experimento de aprendizaje por refuerzo o imitación sobre tareas de agente en WebShop. El repositorio contiene únicamente los pesos (7,2 GB), no el estado del optimizador, y la carpeta resume/ guarda la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto del experimento: no hay model card descriptiva, no se declaran idiomas, pipeline ni resultados de benchmarks, y el número de descargas y likes es cero. Resulta útil para quien quiera reproducir o auditar el entrenamiento concreto de imagined-experience, pero no como modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct: 128.000 tokens, segun el modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos (GQA), activaciones SwiGLU y normalización RMSNorm, sin mezcla de expertos. El fine-tune no modifica la topología: el checkpoint conserva los 3.606.752.256 parámetros del modelo base y se publica en safetensors.

El entrenamiento corresponde al paso 4.500 de un schedule de 5.248 pasos, con tamaño de batch 4 (bs4 en el nombre), ejecutado en la rama repro/srreal del repositorio imagined-experience bajo el identificador de run NR_RUN=srrwsabreal y el brazo experimental IWM (imagined world model). El nombre incluye los rangos WM.4728.4728 e IL.4500.5248, que parecen delimitar ventanas de pasos para el modelo del mundo y para el aprendizaje por imitación, respectivamente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por imitación puro; la carpeta resume/ del repositorio contiene los hashes del dataset y la configuración exacta, pero no se detalla su contenido en la model card.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop (búsqueda de productos, selección de atributos, compra simulada), que es el dominio del fine-tune.
- Soporte de instrucciones en formato chat, al derivar de una variante Instruct.
- Capacidades multilingües: no documentadas en este checkpoint; se heredan potencialmente del modelo base, pero no se declaran idiomas.
- Tool calling y function calling: no documentados de forma específica para este fine-tune.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Visión y audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de agente en WebShop: cargar el checkpoint en el paso 4.500 para comparar curvas de aprendizaje frente a otros brazos del run srreal y validar la hipótesis del modelo del mundo imaginado.
- Auditoría de entrenamiento: inspeccionar junto con resume/ la configuración, los hashes del dataset y el commit de git para verificar la trazabilidad del experimento.
- Investigación en aprendizaje por imitación y planificación: usar el modelo como política intermedia en tareas de compra simulada y medir la tasa de éxito por episodio.
- Estudio de checkpoints intermedios: analizar cómo evoluciona la política entre el paso 4.500 y el 5.248 para detectar sobreajuste o degradación.
- Base para nuevos fine-tunes en dominios de agente: partir de este checkpoint si el dominio objetivo comparte estructura de acciones discretas y observaciones textuales.
- Docencia y experimentación con Llama 3.2 3B: servir como ejemplo de fine-tune de bajo coste sobre una GPU de consumo, dado el tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contexto corto.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits, alrededor de 2 GB, aunque no se publican artefactos cuantizados en el repositorio.
- GPU recomendadas: A100 o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8 GB si se cuantiza a 4 bits (requiere convertir los pesos, no incluidos).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los safetensors a GGUF; el repositorio solo distribuye safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWM (este) | 3.606.752.256 | no disponible (base: 128.000) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 | llama3.2 | Hugging Face, safetensors y GGUF |
| meta-llama/Llama-3.2-1B-Instruct | 1.240.000.000 aprox. | 128.000 | llama3.2 | Hugging Face, safetensors y GGUF |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 | Apache 2.0 | Hugging Face, safetensors y GGUF |

La comparación con el modelo base es la más relevante: este checkpoint añade el fine-tune de WebShop pero carece de la documentación, cuantizaciones y garantías de soporte de Llama-3.2-3B-Instruct. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0) y el contexto, mayor en Llama 3.2. No hay datos de rendimiento comparables para este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4.500 de 5.248, por lo que no es el estado final del entrenamiento y puede estar infraentrenado.
- Sin model card sustantiva: no se documentan idiomas, pipeline, datos de entrenamiento ni evaluación, lo que dificulta su uso fuera del experimento original.
- Dominio restringido: el fine-tune está orientado a WebShop; su comportamiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación: inherente a los modelos de 3B, agravado por la falta de evaluación publicada.
- Sesgos: no evaluados ni documentados; se heredan los del modelo base y los del dataset de WebShop.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); conviene revisar los términos antes de cualquier despliegue en producción.
- Sin cuantizaciones oficiales: requiere conversión manual a GGUF u otros formatos para despliegue en hardware limitado.
- Repositorio de 7,2 GB sin estado del optimizador: no permite reanudar el entrenamiento tal cual; solo inferencia o fine-tune adicional.
- Cero descargas y likes: no hay evidencia de uso ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- WebShop (benchmark): no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
