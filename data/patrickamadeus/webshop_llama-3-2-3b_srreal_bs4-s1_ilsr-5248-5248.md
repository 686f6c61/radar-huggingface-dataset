# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.5248.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.5248.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint entrenado sobre la tarea WebShop (un entorno de compra simulada orientado a agentes) dentro de un experimento de investigación cuyo código vive en el repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal. El checkpoint corresponde al paso 5.248 de un plan de entrenamiento de 5.248 pasos, es decir, el estado final del run.

El modelo hereda la arquitectura y el tamaño del Llama 3.2 3B Instruct original: un transformer denso de aproximadamente 3.607 millones de parámetros (3,6 mil millones), con una ventana de contexto de 128.000 tokens según las especificaciones publicadas por Meta para la familia Llama 3.2. El ajuste se ha realizado con un tamaño de batch de 4 (bs4) y la variante de entrenamiento identificada como SRreal, dentro de la rama de reproducción de un experimento sobre aprendizaje por experiencia imaginada.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación, no de un modelo listo para producción. No tiene descargas ni interacciones, no incluye model card descriptiva más allá de los metadatos de entrenamiento y no se han publicado resultados de evaluación. Su interés radica en documentar la reproducibilidad de un experimento de fine-tuning sobre Llama 3.2 3B para tareas agénticas de compra, y en servir como referencia para quien quiera replicar o auditar dicho experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), decoder-only |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct; no verificada en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (heredados del modelo base: principalmente ingles y multilingue limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Llama 3.2 3B Instruct, un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de 128.000 entradas, tal como lo publica Meta. No se ha modificado la arquitectura base: el checkpoint contiene únicamente los pesos ajustados, sin cambios estructurales documentados.

El entrenamiento se realizó durante 5.248 pasos con un batch de tamaño 4 (bs4), según el nombre del repositorio y la model card. La variante se denomina SRreal y pertenece a la rama repro/srreal del repositorio imagined-experience, orientada a reproducir un experimento de aprendizaje por experiencia imaginada sobre el entorno WebShop. La model card indica que los pesos se publican sin el estado del optimizador, y que el directorio resume/ contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación posterior. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y diálogo multi-turno, gracias al ajuste instructivo del modelo base.
- Capacidad de actuar como agente en entornos de compra simulada (WebShop), que es el dominio del ajuste fino.
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado tras el fine-tuning.
- Razonamiento multi-paso orientado a tareas agénticas, presumiblemente reforzado por el entrenamiento en WebShop.
- Capacidades multilingües limitadas, heredadas del modelo base; no se documentan idiomas adicionales.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en agentes de compra: el modelo puede utilizarse como política de decisión en entornos WebShop para reproducir los experimentos del repositorio imagined-experience, comparando el checkpoint final con el modelo base.
- Reproducibilidad de experimentos: sirve como artefacto de referencia para validar los resultados del run srrws_s1, ya que el repositorio incluye configuración, hashes de dataset y commit de git.
- Evaluación de fine-tuning sobre Llama 3.2 3B: útil para estudiar cómo un ajuste de 5.248 pasos con batch 4 afecta al comportamiento instructivo del modelo base en tareas de decisión secuencial.
- Generación de trayectorias sintéticas: el modelo puede generar secuencias de acciones en un entorno simulado de compra para aumentar datasets de entrenamiento de otros agentes.
- Prototipado de asistentes de compra: en un entorno controlado, puede emplearse para probar flujos de búsqueda y selección de productos, aunque sin garantías de calidad en producción.
- Docencia y experimentación académica: adecuado para cursos o talleres sobre fine-tuning de modelos pequeños y evaluación de agentes, dado su tamaño manejable y su licencia permisiva con restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento o inferencia con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un checkpoint safetensors de Llama 3.2, es compatible con el ecosistema estándar.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend, pero para un modelo de 3,6 mil millones de parámetros se esperan decenas de tokens por segundo en GPU de consumo y cientos en A100/H100 con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.5248.5248 | 3,6 mil millones | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 mil millones | 128.000 | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 mil millones | 32.768 | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,8 mil millones | 128.000 | MIT | Hugging Face, muy usado |

La comparación se limita a parámetros, contexto y licencia, ya que no hay benchmarks publicados para el checkpoint ajustado. Frente a Qwen2.5-3B y Phi-3.5-mini, el modelo herede la licencia Llama 3.2, más restrictiva que Apache 2.0 o MIT, y carece de evaluación pública que permita comparar rendimiento real.

## Limitaciones y advertencias

- No se han publicado evaluaciones ni benchmarks: se desconoce si el fine-tuning ha degradado las capacidades instructivas originales.
- Riesgo de alucinación y de sobreajuste al dominio WebShop, lo que puede reducir el rendimiento en tareas generales fuera del entorno de compra.
- Sesgos heredados del modelo base Llama 3.2 3B Instruct, no evaluados en este checkpoint.
- Idiomas soportados no documentados; se presume un rendimiento principalmente en inglés y limitado en castellano.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo como "Llama"), pero requiere revisión legal antes de producción.
- Artefacto de investigación sin mantenimiento: 0 descargas, 0 likes y sin model card descriptiva; no hay garantías de soporte ni de actualizaciones.
- El checkpoint no incluye el estado del optimizador; para reanudar el entrenamiento hay que consultar el directorio resume/ del repositorio de código.
- No se documenta pipeline de inferencia ni ejemplo de uso, lo que dificulta su integración directa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.5248.5248
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
