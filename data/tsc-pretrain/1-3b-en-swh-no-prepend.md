# TSC-pretrain/1.3B-en-swh-no-prepend

## Resumen

El modelo `TSC-pretrain/1.3B-en-swh-no-prepend` es un checkpoint de la serie TSC-pretrain 1.3B, desarrollado por el grupo TSC-pretrain, orientado a generacion de texto en pares de idiomas ingles–swahili (en–swh). Se trata de un modelo causal de tipo Llama (`LlamaForCausalLM`) con 1.244.760.064 parametros, 24 capas, vocabulario de 32.000 tokens y una longitud de contexto de 2.048 tokens. La revision publicada en la rama principal corresponde al paso de entrenamiento 140.000.

El modelo forma parte de una comparativa de tres variantes (Baseline, TSC y No Prepend) para distintos pares de idiomas, y esta variante concreta usa el tokenizador de Llama 2 (32.000 tokens), a diferencia de los pares en-bn y en-hi que emplean el tokenizador de Llama 3.2 (128.256 tokens). Su relevancia radica en servir como checkpoint de investigacion para estudiar el efecto de la estrategia "no prepend" en el preentrenamiento bilingue y en la transferencia entre ingles y swahili.

El repositorio ocupa 34,9 GB e incluye multiples checkpoints etiquetados por paso de entrenamiento (`iter_0010000` a `iter_0140000`, en incrementos de 10.000). Los pesos se distribuyen en formato BF16 SafeTensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parametros totales | 1.244.760.064 (incluyendo embeddings y cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 SafeTensors) |
| Idiomas soportados | Ingles (en) y swahili (sw) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 32.000 |
| Tokenizador | Llama 2 |
| Paso de entrenamiento (rama principal) | 140.000 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama de tipo decoder-only con atencion causal, 24 capas y un vocabulario de 32.000 tokens heredado del tokenizador de Llama 2. El total de parametros, incluyendo embeddings y cabeza de salida, es de 1.244.760.064. La ventana de contexto es de 2.048 tokens, un valor reducido en comparacion con modelos contemporaneos de mayor contexto.

El checkpoint pertenece a la serie TSC-pretrain 1.3B y representa la variante "No Prepend" para el par ingles–swahili. El autor no detalla en la model card el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La unica informacion de entrenamiento disponible es el paso alcanzado (140.000) y la existencia de checkpoints intermedios cada 10.000 pasos, lo que sugiere un proceso de preentrenamiento continuo y reproducible por revisiones.

La innovacion metodologica implicita es la variante "No Prepend", que presumiblemente contrasta con la estrategia "Baseline" y "TSC" en la forma de concatenar o preparar las secuencias bilingues durante el preentrenamiento; el autor no describe en detalle el mecanismo en la model card proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles y swahili.
- Modelado de lenguaje causal (preentrenamiento base, sin instrucciones ni alineamiento documentado).
- Soporte de inferencia mediante `transformers` y compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidad multilingue limitada a los dos idiomas declarados (en, sw).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Al ser un checkpoint de preentrenamiento, no se garantiza comportamiento de chat ni seguimiento de instrucciones.

## Casos de uso

- Investigacion sobre preentrenamiento bilingue: el checkpoint permite comparar la variante "No Prepend" frente a "Baseline" y "TSC" en el mismo par de idiomas y con el mismo tokenizador, aislando el efecto de la estrategia de preparacion de datos.
- Evaluacion de transferencia ingles–swahili: util para medir perplejidad y calidad de generacion en swahili tras preentrenamiento conjunto con ingles, un idioma de bajos recursos.
- Punto de partida para fine-tuning supervisado (SFT): al ser un modelo base de 1.3B, puede adaptarse con datasets etiquetados para tareas concretas en ingles o swahili con coste computacional moderado.
- Experimentos de tokenizacion: al usar el tokenizador de Llama 2 con 32.000 tokens, sirve para estudiar el impacto de la eleccion de tokenizador en idiomas de bajos recursos frente a tokenizadores de mayor vocabulario como el de Llama 3.2.
- Reproduccion de curvas de entrenamiento: los checkpoints intermedios (`iter_0010000` a `iter_0140000`) permiten analizar la evolucion del modelo paso a paso en tareas de evaluacion.
- Generacion de texto de dominio general en swahili para prototipos de investigacion, siempre que se aplique fine-tuning posterior para uso en produccion.
- Base para destilacion o comparativas de eficiencia: su tamano de 1.3B facilita ejecutar experimentos en una sola GPU consumer con cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB de pesos (1,24B parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB para contexto completo de 2.048 tokens.
- VRAM estimada con cuantizacion a 8 bits: alrededor de 1,5–2 GB; con cuantizacion a 4 bits (si se genera con herramientas externas como llama.cpp o bitsandbytes): alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (documentado por el autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; tambien es viable convertir a GGUF para llama.cpp u Ollama, aunque el autor no lo documenta.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-swh-no-prepend | 1,24B | 2.048 | en, sw | no disponible | Hugging Face |
| TSC-pretrain 1.3B (variantes Baseline y TSC) | 1,24B | 2.048 | en, sw (y otros pares) | no disponible | Hugging Face |
| Llama 2 7B | 6,7B | 4.096 | multilingue | Llama 2 License | Hugging Face (Meta) |
| TinyLlama 1.1B | 1,1B | 2.048 | en (principalmente) | Apache 2.0 | Hugging Face |

La comparativa directa mas relevante es con las otras variantes de la misma serie TSC-pretrain 1.3B (Baseline y TSC), que comparten arquitectura, tamano y tokenizador pero difieren en la estrategia de preparacion de datos. Frente a TinyLlama 1.1B, este modelo anade cobertura de swahili pero carece de licencia declarada y de datos de benchmarks publicados. Frente a Llama 2 7B, es mucho mas pequeno y con menor contexto, aunque su enfoque bilingue especifico en en–swh es una diferencia funcional.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Es un checkpoint de preentrenamiento: no ha pasado por fases de instruccion ni alineamiento, por lo que no sigue instrucciones de forma fiable y puede generar contenido incoherente o repetitivo.
- Riesgo de alucinacion alto en tareas factuales, propio de modelos base de 1.3B sin fine-tuning.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura linguistica restringida a ingles y swahili; no se garantiza calidad en otros idiomas.
- Tokenizador de Llama 2 (32.000 tokens) con menor eficiencia en swahili que tokenizadores de mayor vocabulario, lo que puede aumentar el numero de tokens por palabra.
- Sin datos de benchmarks publicados, no es posible evaluar su rendimiento frente a alternativas de forma objetiva.
- El repositorio ocupa 34,9 GB por incluir multiples checkpoints; debe seleccionarse la revision concreta para evitar descargas innecesarias.
- No se documentan sesgos conocidos, pero al entrenarse en en–swh hereda los sesgos presentes en los corpus de ambos idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-swh-no-prepend
- Arbol de revisiones y checkpoints: https://huggingface.co/TSC-pretrain/1.3B-en-swh-no-prepend/tree/main
- Tokenizador Llama 2 (referencia): https://huggingface.co/meta-llama/Llama-2-7b-hf
- Tokenizador Llama 3.2 (referencia para otros pares de la serie): https://huggingface.co/meta-llama/Llama-3.2-3B
