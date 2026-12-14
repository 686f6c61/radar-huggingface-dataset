# TSC-pretrain/1.3B-en-fr-tsc

## Resumen

El modelo `TSC-pretrain/1.3B-en-fr-tsc` es un checkpoint de la serie TSC-pretrain 1.3B, publicado por el autor TSC-pretrain en Hugging Face. Se trata de un modelo de generacion de texto basado en la arquitectura Llama (`LlamaForCausalLM`) con 1.244.760.064 parametros (incluyendo embeddings y cabeza de salida), entrenado para el par de idiomas ingles–frances. La revision principal corresponde al paso de entrenamiento 140.000, y el repositorio conserva checkpoints intermedios etiquetados cada 10.000 pasos desde `iter_0010000` hasta `iter_0140000`.

El modelo emplea el tokenizador de Llama 2 con un vocabulario de 32.000 tokens y una longitud de contexto de 2.048 tokens. Su relevancia radica en que forma parte de una comparativa controlada de variantes (Baseline, TSC y No Prepend) sobre distintos pares de idiomas, lo que lo hace util como referencia experimental en investigacion sobre entrenamiento y preentrenamiento multilingue. El repositorio tiene un tamano de 34,9 GB, lo que sugiere la presencia de multiples revisiones y pesos en BF16 SafeTensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.244.760.064 (incluyendo embeddings y cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 SafeTensors) |
| Idiomas soportados | ingles (en) y frances (fr) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |

Datos adicionales de arquitectura: 24 capas y vocabulario de 32.000 tokens (tokenizador Llama 2).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama (`LlamaForCausalLM`), un transformer decoder-only con 24 capas y un vocabulario de 32.000 tokens heredado del tokenizador de Llama 2. Los pesos se distribuyen en BF16 en formato SafeTensors. El checkpoint principal corresponde al paso de entrenamiento 140.000, y el repositorio expone revisiones intermedias cada 10.000 pasos (`iter_0010000` a `iter_0140000`), lo que permite analizar la evolucion del entrenamiento.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes posteriores. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card indica que el tokenizador depende del par de idiomas en las tres variantes de la serie (Baseline, TSC y No Prepend), y que los tokenizadores de distintos pares usan IDs de token diferentes, por lo que debe cargarse el tokenizador incluido en cada checkpoint y tokenizar la entrada por separado para cada familia de tokenizador.

## Capacidades

- Generacion de texto autoregresiva en ingles y frances.
- Modelo base de preentrenamiento (no se documenta ajuste por instrucciones ni modo de razonamiento explicito).
- Soporte multilingue limitado al par en–fr.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo thinking.
- Capacidad de continuacion de texto y modelado de lenguaje condicionado por prompt.

## Casos de uso

- Investigacion sobre preentrenamiento multilingue: el checkpoint permite estudiar el comportamiento de la serie TSC frente a las variantes Baseline y No Prepend para el par en–fr, comparando checkpoints intermedios (`iter_0010000` a `iter_0140000`) para analizar la curva de aprendizaje.
- Experimentos de continuacion de texto en ingles y frances: util como modelo base para tareas de generacion libre y evaluacion de perplejidad en corpus bilingues.
- Base para ajuste fino supervisado (SFT): al ser un modelo de 1.3B con pesos abiertos en SafeTensors, puede adaptarse a tareas especificas de dominio en ingles o frances mediante fine-tuning con `transformers`.
- Evaluacion de tokenizadores: permite comparar el efecto del tokenizador Llama 2 (32.000 tokens) frente a tokenizadores de mayor vocabulario (Llama 3.2, 128.256 tokens) en pares de idiomas distintos.
- Prototipado de pipelines de generacion de texto con `text-generation-inference` y endpoints compatibles, dado que el modelo esta etiquetado como `endpoints_compatible`.
- Analisis de sesgos y comportamiento linguistico en modelos pequenos bilingues, aprovechando la disponibilidad de multiples checkpoints de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB solo para pesos (1,24B parametros x 2 bytes), mas memoria para el contexto (2.048 tokens) y overhead de activaciones; en la practica, alrededor de 3-4 GB en BF16.
- En cuantizacion de 8 bits: aproximadamente 1,3-1,5 GB de pesos; en 4 bits: aproximadamente 0,7-0,9 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar el modelo en BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son opciones validas. Cabe en GPU consumer.
- Opciones de despliegue: `transformers` (soporte nativo documentado), `text-generation-inference` (etiqueta `text-generation-inference`), y por formato SafeTensors es compatible con frameworks que carguen pesos Llama; no se documenta soporte explicito de GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-fr-tsc | 1,24B | 2.048 | en, fr | no disponible | Hugging Face |
| Variantes TSC-pretrain 1.3B (Baseline, No Prepend) | 1,24B (serie 1.3B) | no disponible | en–bn, en–hi, en–ja, en–swh, en–fr | no disponible | Hugging Face (misma serie) |
| Llama 3.2 3B (referencia de tokenizador) | 3B | no disponible | multilingue | licencia Llama | Hugging Face (meta-llama) |
| Llama 2 7B (referencia de tokenizador) | 7B | no disponible | multilingue | licencia Llama 2 | Hugging Face (meta-llama) |

La comparativa directa con modelos de la misma categoria (1.3B bilingues) no esta disponible en la informacion proporcionada. Los modelos Llama 3.2 3B y Llama 2 7B se incluyen unicamente como referencia de los tokenizadores citados en la model card, no como alternativas equivalentes.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de usarlo en produccion.
- Modelo base de preentrenamiento: no esta ajustado por instrucciones, por lo que su comportamiento en tareas de seguimiento de instrucciones sera limitado.
- Contexto reducido: 2.048 tokens, insuficiente para tareas que requieran ventanas largas.
- Cobertura linguistica restringida a ingles y frances; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 1.3B sin ajuste posterior; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Tokenizador Llama 2 con vocabulario de 32.000 tokens: puede ser menos eficiente en frances que tokenizadores mas recientes de mayor vocabulario.
- Los tokenizadores de distintos pares de idiomas de la serie usan IDs de token diferentes; mezclar tokenizadores entre checkpoints producira resultados incorrectos.
- Repositorio de 34,9 GB: la descarga completa incluye multiples revisiones; debe seleccionarse la revision concreta para evitar descargas innecesarias.
- Sin datos de benchmarks publicados: no es posible comparar su rendimiento de forma objetiva con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-fr-tsc
- Revisiones del repositorio: https://huggingface.co/TSC-pretrain/1.3B-en-fr-tsc/tree/main
- Tokenizador Llama 3.2 (referencia): https://huggingface.co/meta-llama/Llama-3.2-3B
- Tokenizador Llama 2 (referencia): https://huggingface.co/meta-llama/Llama-2-7b-hf
