# psychometrics-ai/seedling-124m-llama-seed2012-training

## Resumen

seedling-124m-llama-seed2012-training es un modelo de generación de texto de la suite Seedling, publicado por el usuario psychometrics-ai en Hugging Face. Por el identificador y los metadatos disponibles, se trata de un transformer tipo Llama de aproximadamente 124 millones de parámetros, entrenado con la semilla 2012 y enmarcado en una iniciativa de entrenamiento todavía en curso. El modelo está orientado a inglés, usa la librería transformers y se distribuye bajo licencia MIT.

El repositorio se creó el 26 de diciembre de 2026 y ocupa 1,5 GB, un tamaño coherente con pesos en precisión alta (por ejemplo, fp32) para un modelo de 124M de parámetros, aunque no se detalla el formato exacto de los ficheros. La model card indica explícitamente que el entrenamiento está en progreso y que la documentación se añadirá al finalizar, por lo que no hay información sobre datos de entrenamiento, hiperparámetros ni resultados.

Su relevancia actual es limitada: no registra descargas ni likes, y no hay benchmarks ni notas técnicas publicadas. Resulta útil principalmente como referencia de una ejecución de entrenamiento reproducible con semilla fija dentro de la suite Seedling, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (inferida del identificador; no detallada en la model card) |
| Parámetros totales | 124M (según el identificador del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repositorio ocupa 1,5 GB; no se especifica el formato) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (compatible con transformers; no se indica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

La única información disponible es la del identificador y los metadatos: un modelo de 124M de parámetros con arquitectura tipo Llama, entrenado en inglés y publicado con la etiqueta `seed2012`, lo que sugiere una ejecución con semilla fija para reproducibilidad dentro de la suite Seedling. No se detalla el número de capas, dimensiones de atención, número de cabezas, tamaño de vocabulario ni uso de atención con ventana deslizante o RoPE.

No hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card avisa de que el entrenamiento sigue en progreso y que la documentación se publicará al terminar, por lo que cualquier característica técnica adicional queda pendiente de confirmación.

## Capacidades

- Generación de texto en inglés, como tarea declarada en el pipeline (`text-generation`).
- Compatibilidad con la librería transformers y con la etiqueta `endpoints_compatible`, lo que indica que puede servirse mediante la infraestructura de inference endpoints de Hugging Face.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido.
- No se documenta soporte multilingüe más allá del inglés.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Experimentación académica con semillas de entrenamiento: el modelo permite reproducir una ejecución con semilla 2012 y compararla con otras semillas de la suite Seedling para estudiar la varianza entre inicializaciones.
- Pruebas de integración con transformers: un checkpoint de 124M es manejable para validar pipelines de carga, tokenización y generación en entornos de desarrollo.
- Investigación sobre modelos pequeños: sirve como punto de partida para analizar el comportamiento de transformers de escala reducida en inglés.
- Validación de infraestructura de despliegue: por su tamaño, puede usarse para probar servidores de inferencia (endpoints, contenedores) antes de pasar a modelos mayores.
- Docencia sobre entrenamiento de LLM: al estar en la suite Seedling y usar semilla fija, encaja en ejercicios sobre reproducibilidad de entrenamientos.
- Comparación de checkpoints intermedios: al tratarse de un entrenamiento en curso, permite documentar cómo evoluciona el modelo entre revisiones del repositorio.

En todos estos casos debe tenerse en cuenta que no hay benchmarks publicados ni garantías de calidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay datos oficiales. Para un modelo de 124M de parámetros, una estimación orientativa en fp16 ronda los 0,25-0,3 GB de pesos, y en fp32 alrededor de 0,5 GB; habría que sumar la memoria de activaciones y caché del contexto.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente en fp16 para inferencia con lotes pequeños.
- GPU de consumo: cabe previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores; no hay pruebas publicadas que lo confirmen.
- Opciones de despliegue: transformers (declarado en los metadatos) y endpoints compatibles de Hugging Face. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo ni comparativas publicadas. Como referencia de categoría (transformers tipo Llama de ~100-150M de parámetros), las alternativas habituales serían modelos como LLM360 K2 Mini (1.3B), SmolLM-135M o similares, pero no se dispone de ninguna comparación oficial con este checkpoint, y el entrenamiento está en progreso.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-124m-llama-seed2012-training | 124M | No disponible | MIT | Público en HF, sin descargas |
| Alternativas de ~100-150M | No disponible para esta ficha | No disponible | Varía según modelo | No disponible como comparativa oficial |

## Limitaciones y advertencias

- Entrenamiento en progreso: la model card indica que el modelo no está finalizado y que la documentación se añadirá al terminar, por lo que el estado actual puede no reflejar su comportamiento final.
- Ausencia de benchmarks: no hay evidencia publicada sobre calidad de generación, razonamiento o seguimiento de instrucciones.
- Solo inglés: la etiqueta de idioma es `en`; no se garantiza soporte para castellano ni otros idiomas.
- Riesgo de alucinación: no evaluado, pero esperable en un modelo de 124M sin documentación de alineación.
- Sin datos sobre contexto: se desconoce la longitud máxima de secuencia soportada.
- Licencia MIT: permite uso comercial, pero el estado de entrenamiento inacabado desaconseja su uso en producción.
- Repositorio sin descargas ni likes: no existe validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2012-training
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
