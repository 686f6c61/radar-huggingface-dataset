# TSC-pretrain/1.3B-en-bn-no-prepend

## Resumen

El modelo TSC-pretrain/1.3B-en-bn-no-prepend es un checkpoint de la serie TSC-pretrain 1.3B desarrollado por el usuario TSC-pretrain, orientado a la generación de texto en inglés y bengalí. Se trata de una variante experimental ("No Prepend") de un modelo de lenguaje causal basado en la arquitectura Llama, con 1.639.024.640 parámetros totales y una longitud de contexto de 2.048 tokens. El checkpoint publicado corresponde al paso de entrenamiento 140.000 de una serie que va de `iter_0010000` a `iter_0140000`.

El modelo utiliza el tokenizador de Llama 3.2 con un vocabulario de 128.256 tokens, compartido entre las variantes Baseline, TSC y No Prepend para el par de idiomas inglés-bengalí. La relevancia de este checkpoint es principalmente de investigación: se trata de un modelo de preentrenamiento de tamaño medio (1,3B) en formato BF16 SafeTensors, pensado para experimentación con técnicas de entrenamiento bilingües y comparación entre variantes de preprocesado ("prepend" frente a "no prepend").

No se dispone de información sobre licencia, datos de entrenamiento, benchmarks ni detalles del proceso de alineación, por lo que su uso en producción debe considerarse con cautela y sujeto a verificación adicional por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) |
| Parámetros totales | 1.639.024.640 (incluyendo embeddings y cabeza de salida) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16; cuantizaciones GGUF/INT8 no publicadas por el autor) |
| Idiomas soportados | inglés (en), bengalí (bn) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamaño de vocabulario | 128.256 (tokenizador Llama 3.2) |
| Paso de entrenamiento | 140.000 (checkpoint `iter_0140000`) |
| Tamaño del repositorio | 45,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM, un transformer causal estándar con 24 capas y 1.639.024.640 parámetros contando embeddings y cabeza de salida. El vocabulario de 128.256 tokens proviene del tokenizador de Llama 3.2, que según la model card depende del par de idiomas: inglés-bengalí e inglés-hindi usan Llama 3.2 (128.256 tokens), mientras que inglés-francés, inglés-japonés e inglés-suajili usan Llama 2 (32.000 tokens). Esta diferencia de IDs de token obliga a cargar el tokenizador empaquetado con cada checkpoint y a tokenizar por separado según la familia de tokenizador.

El checkpoint corresponde al paso 140.000 de una serie de entrenamiento con checkpoints etiquetados desde `iter_0010000` hasta `iter_0140000` en intervalos de 10.000 pasos. La variante "No Prepend" se refiere a una configuración de preprocesado del entrenamiento bilingüe, pero la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otra técnica de alineación. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés y bengalí.
- Modelo de lenguaje base de preentrenamiento: no hay evidencia documentada de ajuste por instrucciones, RLHF o DPO.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües limitadas a inglés y bengalí según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatible con text-generation-inference y endpoints según los tags del Hub.

## Casos de uso

- Investigación en preentrenamiento bilingüe inglés-bengalí: el modelo sirve como punto de comparación entre variantes Baseline, TSC y No Prepend para estudiar el efecto de técnicas de preprocesado en modelos de 1,3B.
- Experimentación académica con checkpoints intermedios: al publicarse tags desde `iter_0010000` hasta `iter_0140000`, permite analizar la evolución del entrenamiento y la dinámica de aprendizaje paso a paso.
- Generación de texto en bengalí para prototipos: con 128.256 tokens de vocabulario, el tokenizador Llama 3.2 ofrece una cobertura razonable del bengalí para tareas de generación exploratoria.
- Evaluación de tokenizadores multilingües: el modelo permite comparar el comportamiento de Llama 3.2 (128.256) frente a Llama 2 (32.000) en pares de idiomas, útil para estudios de eficiencia de tokenización.
- Fine-tuning posterior para tareas específicas en inglés o bengalí: al ser un modelo base de 1,3B en BF16, es un punto de partida asequible para ajuste supervisado en dominios concretos.
- Despliegue en entornos con recursos moderados: 1,3B parámetros permiten inferencia en GPU de consumo con cuantización, adecuado para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,3 GB solo para pesos (1,639B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización INT8: aproximadamente 1,7 GB para pesos; en INT4, alrededor de 0,9 GB (cuantizaciones no publicadas por el autor, requerirían conversión propia).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto completo; RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 son opciones válidas.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en BF16, y en tarjetas de 4 GB con cuantización INT4.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (según tags), endpoints compatibles; llama.cpp, Ollama y vLLM no están documentados explícitamente pero son compatibles tras conversión a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-bn-no-prepend | 1,639B | 2.048 | en, bn | no disponible | Hugging Face (0 descargas) |
| Llama 3.2 1B | ~1,24B | 128K | multilingüe | Llama 3.2 Community License | Hugging Face (oficial Meta) |
| Qwen2.5 1.5B | ~1,54B | 32.768 | multilingüe (29 idiomas) | Apache 2.0 (mayoría de variantes) | Hugging Face (oficial Alibaba) |
| SmolLM2 1.7B | ~1,7B | 8.192 | inglés principalmente | Apache 2.0 | Hugging Face (HuggingFaceTB) |

La comparativa se basa en datos públicos de los modelos alternativos; el modelo TSC-pretrain no tiene benchmarks publicados, por lo que la comparación de rendimiento no es posible. Su principal diferencia es el enfoque específico en el par inglés-bengalí y la publicación de checkpoints intermedios de entrenamiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de cualquier uso en producción.
- Modelo de preentrenamiento sin alineación documentada: no hay evidencia de RLHF, DPO o ajuste por instrucciones, por lo que puede producir texto incoherente o no seguir instrucciones.
- Riesgo de alucinación: al ser un modelo base de 1,3B sin datos de evaluación publicados, la fidelidad factual no está garantizada.
- Contexto limitado a 2.048 tokens: insuficiente para tareas que requieran ventanas largas (documentos extensos, conversaciones multi-turno prolongadas).
- Idiomas restringidos a inglés y bengalí: no hay soporte documentado para castellano ni otros idiomas.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas de tamaño similar.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente o experimental, sin validación comunitaria.
- Tamaño del repositorio de 45,9 GB: incluye múltiples checkpoints intermedios; descargar solo el checkpoint deseado mediante `revision`.
- Dependencia del tokenizador correcto: usar un tokenizador distinto al empaquetado con el checkpoint produce IDs incorrectos y resultados inválidos.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-bn-no-prepend
- Archivos y versiones (tags de checkpoints): https://huggingface.co/TSC-pretrain/1.3B-en-bn-no-prepend/tree/main
- Tokenizador Llama 3.2 (referencia): https://huggingface.co/meta-llama/Llama-3.2-3B
- Tokenizador Llama 2 (referencia): https://huggingface.co/meta-llama/Llama-2-7b-hf
