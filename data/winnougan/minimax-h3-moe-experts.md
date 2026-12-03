# Winnougan/MiniMax-H3-MoE-Experts

## Resumen

MiniMax-H3 MoE Experts es una colección de ficheros de pesos preconstruidos para el nodo de ComfyUI `H3 MoE`, que sustituye la red feed-forward densa de los bloques 15 a 34 del modelo generativo MiniMax-H3 por una variante de mezcla de expertos (MoE). La conversión la publica el usuario Winnougan y se apoya en el trabajo previo de Agnes-AI, que aportó la partición de neuronas (`init.json`), el router y un LoRA de rango 64 entrenados sobre los pesos FFN originales de MiniMax-H3 FL2VA. El modelo base MiniMax-H3 es obra de MiniMax.

Cada token atraviesa un experto compartido siempre activo de 3.072 neuronas y uno de ocho expertos privados de 6.144 neuronas cada uno, seleccionado por un router aprendido. Esto da 9.216 neuronas activas por token frente a las 14.336 de la FFN densa original, lo que reduce el cómputo por token a costa de mantener los parámetros totales en el mismo orden de magnitud.

Los ficheros están cuantizados a int8 con rotación de Hadamard (convrot, grupo 256 y escala por fila), pesan unos 15,7 GB cada uno y solo funcionan con el modelo base concreto a partir del cual se construyeron. El repositorio completo ocupa 118,7 GB y acumula más de 4.600 descargas, lo que refleja un interés práctico en reducir el coste de inferencia de MiniMax-H3 en entornos de generación con ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con FFN sustituida por MoE en bloques 15-34 (experto compartido + 8 expertos enrutados) |
| Parámetros totales | no disponible |
| Parámetros activos | 9.216 neuronas activas por token (3.072 compartidas + 6.144 de un experto privado) frente a 14.336 en la FFN densa |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 convrot (rotación de Hadamard, grupo 256, escala por fila) |
| Idiomas soportados | no disponible |
| Licencia | other (derivada: Apache 2.0 de Agnes-AI + licencia de MiniMax-H3 + términos de los finetunes comunitarios) |
| Formato de pesos | safetensors (ficheros de expertos, ~15,7 GB cada uno) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un modelo generativo de MiniMax con variantes FL2VA y REF2VA. Sobre él, Agnes-AI diseñó una conversión MoE que actúa exclusivamente sobre la FFN de los bloques 15 a 34: divide las neuronas de la FFN densa en un experto compartido de 3.072 neuronas y ocho expertos privados de 6.144 neuronas, cada uno seleccionado por un router aprendido. El router y un LoRA de rango 64 se entrenaron sobre los pesos FFN originales de FL2VA y se publicaron bajo Apache 2.0.

El proceso de construcción que aplica Winnougan consiste en extraer las porciones de neuronas de la FFN densa correspondientes a cada experto, fusionar el LoRA de rango 64 y recuantizar el resultado a int8 con rotación de Hadamard (grupo 256, escala por fila). No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el modelo base. La innovación técnica principal es la reducción de neuronas activas por token (de 14.336 a 9.216) manteniendo el router entrenado sobre los pesos originales.

## Capacidades

- Generación de imágenes y contenido visual a través de las variantes FL2VA y REF2VA de MiniMax-H3, integradas en el ecosistema ComfyUI.
- Sustitución de la FFN densa por una capa MoE en los bloques 15-34, con enrutamiento aprendido por token.
- Compatibilidad con finetunes y merges comunitarios (Sulphur3, 10Eros Max, Singularity y sus combinaciones) siempre que el fichero de expertos se haya construido a partir de ese mismo base.
- Cuantización int8 con rotación de Hadamard para reducir el peso de los ficheros a ~15,7 GB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, al tratarse de un modelo de generación visual y no de un LLM conversacional.
- No se documentan modos de pensamiento, visión o audio más allá de la generación de imágenes propia del modelo base.

## Casos de uso

- Generación de imágenes en ComfyUI con menor coste por token: al reducir las neuronas activas de 14.336 a 9.216, el modelo permite iterar más rápido en flujos de trabajo de difusión sin cambiar el pipeline.
- Prototipado de variantes estilísticas: los ficheros basados en merges como Singularity x 10Eros Max PRISM permiten probar estilos concretos (realismo, ilustración) sobre el mismo nodo sin reentrenar.
- Despliegue en estaciones de trabajo con GPU de consumo: los ficheros int8 de ~15,7 GB y los ~17 GB de RAM de sistema requeridos hacen viable la inferencia en equipos de gama alta no profesional.
- Investigación sobre arquitecturas MoE en modelos generativos: permite comparar el comportamiento del router aprendido frente a la FFN densa en los bloques 15-34 con el mismo base.
- Integración en pipelines de generación por lotes: la reducción de cómputo por token facilita procesar grandes volúmenes de imágenes en servidores con ComfyUI.
- Experimentación con finetunes comunitarios: el nodo Build permite generar ficheros de expertos a partir de nuevos merges, y los preconstruidos sirven como referencia de calidad (el PRISM se marca como el mejor resultado).
- Evaluación de calidad frente al modelo denso: útil para medir artefactos introducidos por la conversión antes de adoptarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha publicado ningún benchmark de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los ficheros de expertos pesan ~15,7 GB en int8, por lo que se requiere al menos esa cantidad de VRAM más la del modelo base.
- RAM de sistema: aproximadamente 17 GB retenidos mientras los expertos están en uso, según la model card.
- GPU recomendadas: no disponible. Por el tamaño de los ficheros, se necesitan GPU con al menos 24 GB de VRAM para el conjunto base más expertos, aunque el dato exacto no está publicado.
- ¿Cabe en GPU de consumo? No confirmado; los ficheros de 15,7 GB más el base sugieren que solo las GPU de gama alta (RTX 4090 o superior) podrían albergarlo, pero no hay confirmación oficial.
- Opciones de despliegue: ComfyUI con el node pack `ComfyUI-H3-MoE` (registro `h3-moe`), usando los nodos `H3 MoE Apply` y `H3 MoE Build`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que no se ha publicado benchmark de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Neuronas activas por token | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 MoE Experts (este) | MoE sobre FFN de bloques 15-34 | 9.216 | int8 convrot | other (derivada) | Hugging Face + ComfyUI Registry |
| MiniMax-H3 FL2VA denso | Transformer denso | 14.336 (FFN) | según base | licencia de MiniMax | base original |
| MiniMax-H3 REF2VA denso | Transformer denso | 14.336 (FFN) | según base | licencia de MiniMax | base original |
| Finetunes comunitarios (Sulphur3, 10Eros Max, Singularity) | Transformer denso | 14.336 (FFN) | según autor | términos del autor | según autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo entre estas variantes.

## Limitaciones y advertencias

- El router y el LoRA se entrenaron sobre los pesos FFN originales de FL2VA; los modelos base fusionados o afinados pueden mostrar artefactos. Debe compararse siempre contra el modelo denso.
- Los LoRA que parchean la FFN de los bloques 15-34 no se aplican sobre estos ficheros de expertos.
- Cada fichero de expertos solo funciona con el modelo base exacto a partir del cual se construyó; no puede cargarse con `Load Diffusion Model`, solo mediante el nodo `H3 MoE Apply`.
- Se retienen aproximadamente 17 GB de RAM de sistema mientras los expertos están en uso.
- No hay benchmark de velocidad publicado, por lo que no puede afirmarse una mejora de latencia frente al denso.
- La licencia es compuesta: Apache 2.0 para las partes de Agnes-AI, la licencia propia de MiniMax-H3 (con límites territoriales) para los pesos base y los términos de cada autor de finetune. El uso comercial y la redistribución están sujetos a todas ellas simultáneamente.
- No está afiliado ni a Agnes-AI ni a MiniMax.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas; al ser un modelo de generación visual, los riesgos se refieren a sesgos en las imágenes generadas, no evaluados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Winnougan/MiniMax-H3-MoE-Experts
- Node pack en GitHub: https://github.com/Winnougan/ComfyUI-H3-MoE
- Registro de ComfyUI (`h3-moe`): disponible a través del ComfyUI Registry
- Licencia Apache 2.0 (partes de Agnes-AI): https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de Agnes-AI (origen de `init.json` y `step-60.safetensors`): no disponible como URL directa en la información proporcionada
