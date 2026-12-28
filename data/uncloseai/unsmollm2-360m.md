# uncloseai/unSmolLM2-360M

## Resumen

unSmolLM2-360M es una adaptación de profundidad recurrente (*depth-recurrent*, del tipo *looped transformer*) del modelo base HuggingFaceTB/SmolLM2-360M, publicada por el usuario uncloseai el 28 de diciembre de 2026. El modelo mantiene los 32 capas físicas originales y los 361.821.120 parámetros del SmolLM2-360M sin añadir ningún parámetro nuevo: la modificación consiste en adaptar las capas L12–L15 (4 capas) para lograr un refinamiento recurrente amortiguado que establezca inferencia con bucles en K = 2 y K = 3 sin degradar el comportamiento nativo con K = 1.

El problema que aborda es la inestabilidad típica de los transformers en bucle: cuando se reutilizan capas intermedias varias veces en tiempo de inferencia (test-time compute), el resultado empeora respecto a una sola pasada. La propuesta usa un factor de amortiguación α = 0,5 y una reentrada de anclaje β = 0,25 sobre las capas L12–L15, de modo que el recorrido recurrente queda controlado y la profundidad efectiva aumenta de 32L (K = 1) a 36L (K = 2) y 40L (K = 3).

Su relevancia es doble: por un lado, explora una vía de test-time compute sin coste de parámetros, y por otro, mantiene compatibilidad directa (*drop-in*) con el modelo base, por lo que puede cargarse con `AutoModelForCausalLM` de transformers sin utilidades adicionales si se usa el modo nativo K = 1. El modelo está orientado exclusivamente a inglés y se distribuye bajo licencia apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptación *looped* / *depth-recurrent* (capas L12–L15 recurrentes) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos están en safetensors; la cuantización dependería del runtime, no se documenta) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (arquitectura `llama` en transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2-360M, un transformer tipo `llama` con 32 capas físicas, sobre la que se introduce un mecanismo de procesamiento en bucle: en lugar de recorrer las capas una sola vez, las capas L12–L15 se reejecutan K veces (K = 2 o K = 3) con un refinamiento recurrente amortiguado. El mecanismo usa dos hiperparámetros documentados: α = 0,5 para amortiguar la actualización recurrente y β = 0,25 para la reentrada de anclaje, es decir, la mezcla de la señal original con la señal refinada en cada iteración. La profundidad efectiva resultante es de 36L con K = 2 y de 40L con K = 3, frente a las 32L del modelo base en K = 1. No se añaden parámetros ni módulos nuevos, por lo que el recuento de parámetros totales no cambia respecto a SmolLM2-360M.

El ajuste de las capas recurrentes se realizó únicamente con prosa educativa pública limpia procedente de `HuggingFaceFW/fineweb-edu`. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, la duración del ajuste, ni si se aplicó RLHF, DPO o supervisión humana; tampoco se documenta ninguna decodificación especulativa. La innovación técnica destacable es precisamente la preservación de compatibilidad con K = 1 (modo nativo, sin bucle) mientras se estabiliza K = 2 y K = 3, lo que permite evaluar el efecto del test-time compute con el mismo juego de pesos.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada de SmolLM2-360M.
- Razonamiento y respuesta a preguntas de conocimiento general en escala reducida (evaluado en ARC-Easy y ARC-Challenge).
- Razonamiento cotidiano y sentido común (evaluado en PIQA y HellaSwag).
- Inferencia en modo bucle (K = 2, K = 3) como forma de test-time compute sin parámetros adicionales.
- Inferencia nativa en modo K = 1, completamente compatible con la carga estándar de transformers.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte de agentes, flujos multi-paso ni *thinking mode*.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Experimentación académica con transformers en bucle: el modelo permite estudiar *depth-recurrent* y test-time compute sobre un modelo de 360M parámetros entrenable en un solo GPU de consumo, comparando K = 1, K = 2 y K = 3 con el mismo conjunto de pesos.
- Investigación educativa y docencia: sirve como ejemplo reproducible de cómo adaptar capas intermedias de un modelo publicado sin añadir parámetros, con un README y un código mínimo de `unloop_runtime`.
- Evaluación rápida en tareas de conocimiento general: para prototipos que necesiten responder preguntas tipo ARC o PIQA, el modelo ofrece resultados alrededor del 53–54 % crudo (58,1 % normalizado) en K = 1, útil como referencia de base en un conjunto de 1000 preguntas held-out.
- Medición de eficiencia de test-time compute: investigadores interesados en el compromiso entre profundidad efectiva (32L, 36L, 40L) y calidad por bit (BPB de prosa limpia) pueden usar el modelo para reproducir la curva reportada y comparar políticas de bucle.
- Generación de texto corto en inglés con bucle: con `generate_looped` y un prompt guiado (por ejemplo, "Question: ... Answer:"), el modelo puede generar respuestas de hasta 96 tokens nuevos usando K = 2 con aproximadamente 40 MB de coste en bfloat16, adecuado para entornos de laboratorio.
- Base para adaptaciones posteriores: al ser un *finetune* de SmolLM2-360M bajo apache-2.0, puede servir como punto de partida para proyectos que quieran aplicar la técnica de bucle a modelos pequeños sin cambiar la arquitectura.
- Comparación con el modelo base: usar el mismo prompt y los mismos parámetros (inner_start=12, inner_end=16, alpha=0.5, beta=0.25) para contrastar el rendimiento respecto a SmolLM2-360M con K = 1 y K = 2.

## Benchmarks y rendimiento

La model card proporciona resultados de evaluación held-out sobre n = 1000 preguntas nuevas de ARC-Easy, ARC-Challenge, PIQA y HellaSwag, además de bits-per-byte en prosa limpia held-out. No hay evaluación de código (HumanEval) ni de matemáticas (GSM8K) en la información disponible.

| Modelo | Política | Profundidad efectiva | 4 tareas crudo | 4 tareas normalizado | BPB prosa limpia Δ |
|---|---|---:|---:|---:|---:|
| HuggingFaceTB/SmolLM2-360M (base) | K = 1 | 32L | 53,50 % (535/1000) | 58,10 % (581/1000) | +0,00 % |
| HuggingFaceTB/SmolLM2-360M (bucle zero-shot) | K = 2 | 36L | 53,10 % (531/1000) | 56,80 % (568/1000) | +0,44 % |
| unSmolLM2-360M | K = 1 (nativo) | 32L | 53,90 % (539/1000) | 58,10 % (581/1000) | −0,03 % |
| unSmolLM2-360M | K = 2 (bucle) | 36L | 53,30 % (533/1000) | 57,20 % (572/1000) | +0,40 % |
| unSmolLM2-360M | K = 3 (bucle) | 40L | 52,40 % (524/1000) | 56,80 % (568/1000) | +0,79 % |

Lectura de los datos: en K = 1 el modelo adaptado está prácticamente al nivel del base (53,90 % frente a 53,50 % crudo; 58,10 % normalizado en ambos), lo que indica que la adaptación no degrada el modo nativo. En K = 2, el bucle zero-shot del base cae un 1,3 % en la métrica normalizada, mientras que unSmolLM2-360M cae menos (0,9 %); la diferencia es pequeña y no se han publicado intervalos de confianza ni desviación típica. No hay más benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por el tamaño del repo (0,7 GB), una copia en bfloat16 ocuparía aproximadamente 0,72 GB de pesos más estados de KV, adicionales no documentados.
- GPU recomendadas: el modelo es de 361,8 M de parámetros; no se especifican GPU oficiales. Cualquier GPU con al menos 2 GB úti­les de VRAM debería poder cargarlo en bfloat16 o half; se esperan compatibles tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, aunque no hay datos empíricos publicados.
- Cabe en GPU de consumo: sí, por tamaño; no se documenta el requisito mínimo exacto.
- Opciones de despliegue: la model card usa `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) junto con el paquete `unloop_runtime` para el modo bucle. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Únicamente consta que el ejemplo de código usa bfloat16 en CUDA y `max_new_tokens=96` para el modo loopedo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modo bucle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unSmolLM2-360M | 361.821.120 | No disponible | Sí (K = 1, 2, 3) | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M | 361.821.120 | No disponible | No (requiere bucle externo) | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7 B (no verificado en la información) | No disponible | No | Apache 2.0 | No disponible en la búsqueda |
| Modelos del mismo rango (p. ej., Qwen2.5-0.5B) | No disponible | No disponible | No | Licencias varias | No disponible |

No hay disponibles datos comparativos de rendimiento con otros modelos del mismo tamaño distintos del propio SmolLM2-360M; la únicacomparación documentada es la tabla de benchmarks anterior, que enfrenta al modelo base con sus propias variantes en K = 1 y K = 2.

## Limitaciones y advertencias

- Sesgo: no hay evaluación de sesgos ni de toxicidad; el ajuste se hizo sobre `HuggingFaceFW/fineweb-edu`, una fuente seleccionada por calidad educativa, pero no se documenta el posible sesgo de ese corpus.
- Alucinación: el modelo no está alineado con RLHF, DPO ni supervisión humana según la información disponible; no se han publicado evaluaciones de fidelidad, por lo que la generación en modo libre tiene riesgo de alucinación heredado, sin cuantificar.
- Limitaciones de contexto: la model card no documenta la longitud de contexto; hereda la del base SmolLM2-360M, que no se ha verificado aquí.
- Idioma: solo inglés (etiqueta `en`); no hay soporte documentado de castellano ni de otros idiomas.
- Licencia: apache-2.0, permetiva para uso comercial, con atribución; la model card indica que se debe consultar el archivo `NOTICE` del repo para la atribución. No hay restricciones adicionales documentadas.
- Caveats para producción: el bucle K = 2 y K = 3 requiere el módulo `unloop_runtime`, que no es estándar de transformers; el soporte de este módulo en servidores de inferencia (vLLM, TGI, Ollama) no está documentado. Además, los resultados publicados son de n = 1000 preguntas sin intervalos de confianza y las diferencias entre K = 1, K = 2 y K = 3 son pequeñas (menos de 1,5 puntos porcentuales), por lo que no debe asumirse una mejora estadísticamente robusta sin replicación.
- El estado del modelo en el Hub (0 descargas, 0 likes) indica que no hay validación comunitaria pública al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/uncloseai/unSmolLM2-360M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset de ajuste: HuggingFaceFW/fineweb-edu (referenciado en la model card)
- Paper, blog, repositorio de `unloop_runtime` y demos: no disponibles en la información proporcionada.
