# Sorihon/Radiant-Dawn-26B-A4B

## Resumen

Radiant-Dawn-26B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) obtenido mediante la fusión de dos modelos preentrenados, llevada a cabo por el usuario Sorihon con la herramienta mergekit. El modelo parte de la arquitectura gemma4 (según las etiquetas del repositorio) y cuenta con 26.544.133.710 parámetros totales, de los cuales solo una fracción se activa por token, dado el sufijo A4B (aproximadamente 4 mil millones de parámetros activos). Su pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

El modelo se construye a partir de Naphula/Erebus-RP-Engine-26B-A4B y Sorihon/Gloomy-Dusk-26B-A4B, ambos orientados presumiblemente a roleplay y conversación, mediante el método de fusión Karcher Mean (referenciado con el arXiv 2603.04972). No se trata de un modelo entrenado desde cero, sino de una combinación de pesos que busca agregar las capacidades de sus progenitores.

Es relevante para quienes exploran técnicas de model merging aplicadas a arquitecturas MoE multimodales, así como para experimentación en conversación y roleplay. La información pública es escasa: no se detallan idiomas, licencia, datos de entrenamiento ni resultados de benchmarks, lo que limita su evaluación rigurosa antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta gemma4), multimodal image-text-to-text |
| Parametros totales | 26.544.133.710 |
| Parametros activos | Aproximadamente 4B (por el sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el merge; se pueden derivar GGUF/AWQ de forma externa) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos, no de un entrenamiento adicional. Se emplea el método Karcher Mean, una generalización del promedio de pesos en variedades riemannianas que busca un punto central entre los modelos fusionados, tal como se describe en el paper referenciado (arXiv 2603.04972). La configuración del merge es mínima: dos modelos de entrada y dtype bfloat16, sin indicación de densificación, passthrough de capas ni ajustes de coeficientes.

La arquitectura subyacente corresponde a la familia gemma4 en variante MoE, con capacidades multimodales (image-text-to-text). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si los modelos base incorporaron RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del propio método de fusión.

## Capacidades

- Generación de texto conversacional y multi-turno, orientada a roleplay según los modelos base.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo hereda de sus bases un enfoque de motor de roleplay (Erebus-RP-Engine), adecuado para personajes coherentes en conversaciones largas, siempre que se valide la ventana de contexto real.
- Prototipado de asistentes conversacionales multimodales: al aceptar entrada de imagen y texto, puede emplearse en demos que combinen descripción de imágenes con diálogo.
- Experimentación en model merging: sirve como caso de estudio para investigar el efecto del Karcher Mean sobre modelos MoE multimodales, comparando con los modelos base.
- Generación de descripciones de imagen en contextos creativos: útil para tareas de captioning estilizado o narrativo, no para aplicaciones críticas de accesibilidad sin validación.
- Investigación en evaluación de modelos fusionados: al no haber benchmarks publicados, es un candidato para que el propio equipo realice evaluaciones comparativas frente a Erebus-RP-Engine y Gloomy-Dusk.
- Despliegue en entornos con restricciones de VRAM: al ser MoE con ~4B activos, puede ofrecer un coste de inferencia menor que un denso de 26B, aunque requiere verificar el soporte de la arquitectura gemma4 MoE en el runtime elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en bfloat16 ocupan aproximadamente 53 GB (tamaño del repo), por lo que la inferencia en precisión completa requiere al menos 60-70 GB de VRAM considerando caché KV y overhead.
- En cuantización de 8 bits, la huella se reduce a unos 27 GB; en 4 bits, a unos 14-16 GB, aunque no se confirma soporte oficial de cuantización para esta arquitectura.
- GPU recomendadas: A100 80GB, H100 80GB o múltiples GPUs para bfloat16; para cuantización 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090, sujeto a soporte del runtime.
- Opciones de despliegue: transformers (soporte declarado); vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura MoE multimodal concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Radiant-Dawn-26B-A4B | 26,5B totales / ~4B activos | no disponible | no disponible | Fusión Karcher de dos modelos RP |
| Naphula/Erebus-RP-Engine-26B-A4B | ~26B / ~4B activos | no disponible | no disponible | Modelo base orientado a roleplay |
| Sorihon/Gloomy-Dusk-26B-A4B | ~26B / ~4B activos | no disponible | no disponible | Modelo base del mismo autor |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Al ser una fusión de pesos sin entrenamiento adicional, puede heredar y amplificar los sesgos de ambos modelos base.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks no es posible cuantificarlo.
- Longitud de contexto e idiomas no documentados: no se debe asumir soporte multilingüe ni ventanas largas sin verificación empírica.
- Licencia no declarada: no se puede confirmar el uso comercial; es imprescindible contactar con el autor o revisar las licencias de los modelos base antes de cualquier despliegue productivo.
- La model card no documenta el pipeline de evaluación ni instrucciones de uso, lo que dificulta la reproducibilidad.
- El soporte de la arquitectura gemma4 MoE multimodal en herramientas de inferencia (vLLM, llama.cpp) no está confirmado; puede requerir transformers con versión específica.
- El modelo referencia una ruta local (/home/sorihon/Documents/R9/) en lugar de un identificador de Hugging Face para uno de los modelos fusionados, lo que reduce la trazabilidad del merge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sorihon/Radiant-Dawn-26B-A4B
- Modelo base Erebus-RP-Engine: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Modelo base Gloomy-Dusk: https://huggingface.co/Sorihon/Gloomy-Dusk-26B-A4B
- Repositorio de mergekit: https://github.com/cg123/mergekit
- Paper del método Karcher Mean: https://arxiv.org/abs/2603.04972
