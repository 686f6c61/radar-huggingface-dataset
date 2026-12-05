# thiennhat/ALLIE.1.0-2b-FP16

## Resumen

ALLIE.1.0-2b-FP16 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-2B, publicado por el usuario thiennhat bajo licencia Apache 2.0. Se trata de un modelo conversacional de 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) que incorpora un adaptador LoRA ya fusionado en los pesos publicados, concretamente el adaptador "Round 8" desde el checkpoint 64. El resultado es un checkpoint listo para usar con Transformers o con llama.cpp/Ollama a través del archivo GGUF Q8_0 incluido.

La relevancia de este modelo radica en su tamaño compacto, que lo hace desplegable en hardware de consumo, y en su herencia directa de la familia Qwen3.5, lo que le aporta la arquitectura y el tokenizador del modelo base. Sin embargo, la model card es extremadamente escueta: no documenta la composición del dataset de ajuste, el número de tokens de entrenamiento, el contexto máximo soportado ni los idiomas cubiertos, y el propio autor advierte que la calidad de las respuestas posteriores al ajuste y la inferencia de imagen y vídeo "permanecen sin verificar" en esta versión.

El repositorio ocupa 6,5 GB e incluye dos formatos de pesos: safetensors en FP16 (4,43 GB) y GGUF Q8_0 (2,01 GB). La ficha de Hugging Face registra 210 descargas y ningún "like" en el momento de la consulta, lo que sugiere un modelo de nicho o experimental más que una publicación consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); tag de libreria `qwen3_5` |
| Parametros totales | 2.213.241.664 (~2,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (safetensors) y Q8_0 (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-2B, por lo que hereda la arquitectura transformer del modelo base de Qwen, etiquetada en Hugging Face con la librería `qwen3_5`. El ajuste se realizó mediante LoRA y el adaptador correspondiente al "Round 8" desde el checkpoint 64 ya está fusionado en los pesos publicados, de modo que no es necesario cargar un adaptador separado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas del ajuste.

La model card no documenta ninguna innovación arquitectónica propia ni cambios respecto al modelo base más allá de la fusión del adaptador. Tampoco especifica la longitud de contexto efectiva tras el ajuste, dato que habría que contrastar con la documentación oficial de Qwen3.5-2B. El autor indica que el checkpoint FP16 fusionado se recargó y superó una prueba básica de generación de texto, pero que la calidad de las respuestas posteriores y la inferencia de imagen y vídeo no han sido verificadas en esta versión.

## Capacidades

- Generación de texto conversacional, al estar etiquetado como modelo `conversational` y derivar de un modelo base de la familia Qwen3.5.
- Herencia de las capacidades del modelo base Qwen3.5-2B (razonamiento, código, matemáticas, multilingüismo), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): la model card menciona inferencia de imagen y vídeo como no verificada, lo que sugiere que el modelo base podría tener componentes multimodales, pero no se confirma ni se detalla su funcionamiento en este ajuste.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse mediante los endpoints compatibles de Hugging Face.

## Casos de uso

- Prototipado conversacional en local: con 2,2 mil millones de parámetros y una versión GGUF Q8_0 de 2,01 GB, el modelo puede ejecutarse en un portátil con Ollama o llama.cpp para probar flujos de chat sin depender de la nube.
- Asistentes de texto para tareas acotadas: generación de resúmenes, reescritura o respuestas breves en aplicaciones donde el coste por inferencia debe ser mínimo y la latencia baja.
- Experimentación con fine-tuning sobre Qwen3.5: al estar publicado el adaptador ya fusionado, sirve como punto de partida o referencia para quienes investigan flujos LoRA sobre la familia Qwen3.5.
- Despliegue en entornos con GPU de gama media: el tamaño FP16 de 4,43 GB permite cargar el modelo en GPUs consumer con 8 GB o más de VRAM, útil para demos y entornos de desarrollo.
- Evaluación comparativa de ajustes pequeños: útil como caso de estudio de cómo un ajuste LoRA sobre un modelo de 2B afecta al comportamiento conversacional, siempre que se validen las respuestas de forma independiente.
- Integración en pipelines de CI para pruebas de regresión de modelos: su reducido tamaño permite ejecutar comprobaciones automáticas de generación de texto en cada iteración sin grandes costes de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 4,5-5 GB solo para los pesos, más memoria para el runtime y el contexto de entrada; el autor advierte explícitamente que la cifra de 4,43 GB corresponde únicamente al archivo de pesos.
- VRAM estimada para GGUF Q8_0: aproximadamente 2-3 GB para los pesos, más overhead del runtime y del contexto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM, aunque el fabricante no lo confirma.
- ¿Cabe en GPU consumer? Sí, por el tamaño de los pesos, aunque no hay validación oficial del autor sobre modelos concretos.
- Opciones de despliegue: Transformers (formato safetensors FP16), llama.cpp y Ollama (formato GGUF Q8_0), y endpoints compatibles según la etiqueta de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ALLIE.1.0-2b-FP16 | ~2,2 B | no disponible | Apache 2.0 | safetensors, GGUF Q8_0 | Fine-tune de Qwen3.5-2B con LoRA fusionado; benchmarks no publicados |
| Qwen/Qwen3.5-2B (modelo base) | ~2 B (según denominación) | no disponible en la información | no disponible en la información | no disponible | Modelo original del que deriva ALLIE; referencia para comparar el efecto del ajuste |
| Alternativas de ~2B de otras familias | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada para establecer una comparación numérica |

La comparación cuantitativa con alternativas de la misma categoría no está disponible: la model card no publica benchmarks ni especifica contexto o idiomas, por lo que cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen3.5-2B, hereda los sesgos del modelo base y los del dataset de ajuste, que no se describe.
- Riesgo de alucinación inherente a un modelo de 2,2 B: su capacidad de razonamiento y su fiabilidad factual son limitadas en comparación con modelos de mayor tamaño.
- El autor advierte que la calidad de las respuestas posteriores al ajuste y la inferencia de imagen y vídeo "permanecen sin verificar" en esta versión; solo se validó una prueba básica de generación de texto.
- No se especifican la longitud de contexto ni los idiomas soportados, lo que impide garantizar un comportamiento correcto en contextos largos o en idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y de los datos de ajuste, no documentados.
- El repositorio mezcla pesos FP16 y GGUF en el mismo espacio (6,5 GB); el enlace directo al safetensors descarga solo los pesos, por lo que hay que obtener también el tokenizador y la configuración para usar Transformers.
- Con 210 descargas y ningún "like", se trata de una publicación de nicho sin validación comunitaria amplia; no se recomienda para producción sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thiennhat/ALLIE.1.0-2b-FP16
- Pesos FP16 (safetensors): https://huggingface.co/thiennhat/ALLIE.1.0-2b-FP16/resolve/main/model.safetensors?download=true
- GGUF Q8_0: https://huggingface.co/thiennhat/ALLIE.1.0-2b-FP16/resolve/main/ALLIE.1.0-2b-Q8_0.gguf?download=true
- Archivos y versiones: https://huggingface.co/thiennhat/ALLIE.1.0-2b-FP16/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
