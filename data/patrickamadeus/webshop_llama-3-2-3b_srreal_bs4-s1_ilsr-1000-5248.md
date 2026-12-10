# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.1000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.1000.5248 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación sobre el entorno WebShop, un benchmark de agentes que deben navegar una tienda online simulada para comprar productos que satisfagan una instrucción en lenguaje natural. El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct y la licencia Llama 3.2.

El checkpoint corresponde al paso 1.000 de un schedule de 5.248 pasos, dentro de una ejecución identificada como srrws_s1, brazo SRreal, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. Solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento y el directorio resume/ contiene la configuración exacta, los hashes del dataset y el commit de git. No hay model card descriptiva más allá de esa nota técnica, ni pipeline declarado, ni idiomas listados, ni métricas de evaluación.

Por su naturaleza, es un artefacto de reproducibilidad para un experimento concreto de aprendizaje por refuerzo o ajuste supervisado sobre tareas de agente, no un modelo listo para producción. Su relevancia es limitada fuera del contexto de ese experimento, pero resulta útil para quien quiera replicar o auditar la línea de trabajo imagined-experience.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y normalización RMSNorm, tal como se distribuye en el modelo base. El checkpoint no introduce cambios arquitectónicos conocidos; es un ajuste fino sobre esos pesos. El tamaño del repositorio (7,2 GB) es coherente con pesos en precisión bf16/fp16 para 3.606 millones de parámetros.

El entrenamiento se realizó sobre el entorno WebShop, según se deduce del nombre del modelo y de la referencia al repositorio imagined-experience. La nomenclatura indica un tamaño de batch de 4 (bs4), una semilla o ejecución s1 y un schedule de 5.248 pasos del que se publica el paso 1.000. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por refuerzo con recompensas del entorno. El directorio resume/ del repositorio contiene la configuración exacta y los hashes del dataset, pero su contenido no se ha proporcionado.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop: interpretar instrucciones de compra, navegar por un catálogo simulado y seleccionar productos.
- Formato de instrucciones tipo chat, propio del modelo Instruct del que deriva.
- Capacidades multilingües: no declaradas por el autor; las del modelo base no se confirman en esta ficha.
- Tool calling y function calling: no declarado explícitamente; el modelo base Llama 3.2 3B Instruct soporta llamadas a herramientas, pero el ajuste fino puede haber alterado ese comportamiento.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión o audio: no soportado (modelo solo de texto).

## Casos de uso

- Reproducción de experimentos de agentes: cargar el checkpoint en el paso 1.000 para comparar curvas de aprendizaje frente a otros pasos del mismo schedule en el entorno WebShop.
- Auditoría de investigación: verificar los hashes del dataset y la configuración de resume/ para validar la reproducibilidad del entrenamiento publicado en github.com/patrickamadeus/imagined-experience.
- Evaluación de ajuste fino sobre tareas de compra simulada: medir la tasa de éxito del agente en WebShop y contrastarla con el modelo base sin ajustar.
- Estudio de degradación por sobreajuste temprano: al ser un checkpoint intermedio (paso 1.000 de 5.248), sirve para analizar si el modelo ya ha perdido capacidades generales del base.
- Punto de partida para nuevos ajustes: continuar el entrenamiento desde este estado con otro schedule o brazo experimental, siempre que se respete la licencia Llama 3.2.
- Docencia y demostraciones: ilustrar cómo se publica un checkpoint intermedio con metadatos de reproducibilidad en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque el autor no publica versiones cuantizadas, pueden generarse con herramientas estándar).
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM o TGI; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura y en RTX 3080/4070 (10-12 GB) en cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers con accelerate.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.1000.5248 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (aproximado, según model card del base) | 128.000 tokens (según model card del base) | llama3.2 | Hugging Face, ampliamente distribuido |
| Qwen2.5-3B-Instruct | 3.090 millones (aproximado) | 32.768 tokens (según model card) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones (aproximado) | 128.000 tokens (según model card) | MIT | Hugging Face |

La comparación con alternativas de la misma categoría debe tomarse con cautela: este checkpoint es un artefacto de investigación sin evaluación publicada, mientras que los modelos de la tabla son lanzamientos oficiales con benchmarks y soporte. No se dispone de datos de rendimiento del checkpoint para comparar en tareas de agente o de lenguaje general.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.248): no representa el resultado final del entrenamiento y puede estar infraentrenado.
- No hay model card descriptiva, ni evaluación, ni ejemplos de uso; el comportamiento real del modelo es desconocido.
- Riesgo de sobreajuste al entorno WebShop y de degradación de capacidades generales del modelo base.
- Riesgo de alucinación inherente a los modelos de 3B, agravado por la falta de evaluación.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta, incluida la obligación de atribución y las restricciones de la política de uso aceptable.
- El estado del optimizador no se publica, por lo que la reanudación exacta del entrenamiento requiere reconstruirlo a partir de resume/.
- Sin garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.1000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
