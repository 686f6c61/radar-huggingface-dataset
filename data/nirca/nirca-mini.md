# nirca/nirca-mini

## Resumen

Nirca Mini es un modelo de lenguaje conversacional de aproximadamente 109 millones de parámetros, entrenado desde cero por el autor independiente nirca. Su rasgo más distintivo es que sus capas lineales usan pesos ternarios (-1, 0, +1) aprendidos mediante entrenamiento consciente de cuantización desde fases muy tempranas del entrenamiento, no cuantizados a posteriori. Además, opera directamente sobre bytes (265 tokens: 256 valores de byte más 9 tokens especiales), por lo que no necesita tokenizador.

La arquitectura es un transformer decoder-only con recurrencia latente y mezcla de expertos: un bloque recurrente se ejecuta entre 1 y 24 veces con una cabeza de halting aprendida (inspirada en PonderNet), y cada pasada enruta hacia un pool compartido de 32 expertos, de los cuales 8 están activos por token. El contexto es de 2.048 bytes y el ancho del modelo es 512 con 8 cabezas de atención y embeddings posicionales rotatorios.

El modelo se publica de forma continua: cada nuevo checkpoint reemplaza el directorio `latest/`, y el checkpoint descrito corresponde al paso 123.009, con 4.612.237.558 tokens (bytes) vistos. Está pensado para investigación y experimentación con modelos pequeños, ternarios y recurrentes, así como para ejecución de chat en navegador vía WebGPU. Su relevancia actual radica en explorar formatos de pesos extremadamente compactos (2 bits por peso) y arquitecturas recurrentes con cómputo adaptativo en un tamaño que cabe en dispositivos muy modestos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con recurrencia latente, mezcla de expertos y cabeza de halting (PonderNet) |
| Parámetros totales | ~109 millones |
| Parámetros activos | 8 expertos de 32 activos por token (no se especifica el reparto exacto de parámetros) |
| Longitud de contexto | 2.048 bytes |
| Tipos de cuantización | Pesos ternarios (-1, 0, +1) con escala y sesgo por bloque de 128 (layout afín de 2 bits de MLX); normas y algunas capas pequeñas en coma flotante |
| Idiomas soportados | Inglés |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos ternarios empaquetados) |
| Ancho del modelo | 512 |
| Cabezas de atención | 8 |
| Embeddings posicionales | Rotatorios (RoPE) |
| Vocabulario | 265 tokens (256 bytes + 9 especiales) |
| Formato de chat | ChatML |
| Pasadas recurrentes | 1 a 24 (media de 8 en entrenamiento) |

## Arquitectura y entrenamiento

El modelo conserva de mini-AGI varios elementos: lectura y escritura a nivel de byte sin tokenizador, recurrencia latente, un pool compartido de expertos al que enruta cada pasada y una cabeza de halting. Las dos capas densas se ejecutan una sola vez; después, el bloque recurrente se repite, enrutando cada pasada hacia el mismo pool de 32 expertos, y la cabeza de halting decide por byte cuándo otra pasada no cambiaría la respuesta. La predicción de cada pasada se pondera por la probabilidad de detenerse en ella. Respecto a mini-AGI, Nirca cambia los pesos a ternarios, el ajuste a chats, el formato a ChatML y fija el pool de expertos en 32 en lugar de crecerlo y podarlo dinámicamente.

El entrenamiento abarca 123.009 pasos y 4.612.237.558 tokens (un token equivale a un byte), con objetivo de predicción del siguiente byte y pérdida calculada solo sobre los turnos del asistente desde el paso 61.181. La cuantización consciente en ternario se aplica desde el paso 14.655 (29.497.375 tokens), es decir, durante el 99% de los tokens vistos. Los datos incluyen un corpus abierto de preentrenamiento, datasets abiertos de chat, un dataset abierto de razonamiento, chats sintéticos de modelos de pesos abiertos, un pequeño conjunto de chats privados anonimizados con placeholders y cuatro datasets aún no públicos. El flujo de datos aplica renderizado en ChatML, partición por contenido para evitar fugas entre splits, filtro de longitud a 2.048 bytes, anonimización, comprobación de identificadores, descontaminación con solapamiento de 8-gramas (test de PaLM) y pérdida solo en turnos del asistente.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Procesamiento a nivel de byte: no requiere tokenizador y puede leer y escribir cualquier secuencia de bytes.
- Razonamiento multi-paso mediante recurrencia latente con cómputo adaptativo (1 a 24 pasadas según la cabeza de halting).
- Mezcla de expertos con 8 expertos activos de 32 por token, lo que reduce el cómputo efectivo.
- Ajuste a chats con pérdida en turnos del asistente.
- Entrenamiento parcial sobre un dataset abierto de razonamiento (OpenThoughts-114k), lo que sugiere cierta capacidad de razonamiento, aunque no se documentan resultados.
- Ejecución en navegador mediante WebGPU, con demo pública.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación sobre pesos ternarios: el modelo permite estudiar cómo se comporta un transformer con pesos de -1, 0 y +1 aprendidos mediante QAT desde fases tempranas, comparando con variantes cuantizadas a posteriori en términos de pérdida de validación y estabilidad.
- Experimentación con recurrencia latente y halting adaptativo: sirve para analizar el reparto de pasadas por token y el efecto de la cabeza de halting en calidad y coste computacional, dado que el número de pasadas varía entre 1 y 24.
- Chat en navegador sin backend: la demo WebGPU carga el checkpoint por URL y ejecuta la inferencia en el cliente, útil para prototipos de asistentes embebidos en páginas web sin infraestructura de servidor.
- Estudio de modelos sin tokenizador: al operar sobre bytes, permite investigar tokenización implícita, robustez ante entradas arbitrarias y comportamiento multilingüe emergente (aunque solo se declara inglés).
- Evaluación de mezcla de expertos en modelos pequeños: con 32 expertos y 8 activos por token, es un banco de pruebas para medir especialización de expertos y eficiencia de enrutamiento en un modelo de ~109M de parámetros.
- Despliegue en hardware muy limitado: el tamaño del repo (0,2 GB) y los pesos de 2 bits permiten ejecutar el modelo en dispositivos con poca memoria, útil para demos educativas o entornos sin GPU dedicada.
- Reproducción de pipelines de datos: la model card documenta en detalle el flujo (descontaminación por 8-gramas, anonimización, partición por contenido), lo que facilita replicar el proceso en otros proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que aún no hay resultados de evaluación publicados y que durante el entrenamiento solo se mide la pérdida de validación sobre conversaciones retenidas que nunca salen de la máquina que las puntúa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~109M de parámetros en 2 bits, el peso de los pesos ronda las decenas de MB, y el repo completo ocupa 0,2 GB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU con soporte WebGPU o MLX debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna e incluso en iGPU con WebGPU; no se detallan modelos concretos.
- Opciones de despliegue: demo WebGPU oficial; el modelo se publica en formato MLX (layout afín de 2 bits) y safetensors, por lo que el soporte en vLLM, llama.cpp, Ollama o TGI no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nirca Mini | ~109M | 2.048 bytes | Ternarios (2 bits) | no disponible | Hugging Face, demo WebGPU |
| mini-AGI | no disponible | no disponible | no disponible | no disponible | Repositorio GitHub |
| Modelos pequeños tipo SmolLM | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. El único pariente arquitectónico documentado es mini-AGI, del que Nirca deriva, pero no se ofrecen sus especificaciones numéricas para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el comportamiento en otros idiomas no está documentado.
- Contexto muy corto: 2.048 bytes, insuficiente para conversaciones largas o documentos extensos.
- No hay resultados de benchmarks publicados, por lo que no se puede evaluar su calidad frente a alternativas.
- Riesgo de alucinación inherente a un modelo pequeño entrenado con datos sintéticos y chats de modelos abiertos; no se documentan mitigaciones.
- Sesgos conocidos: no documentados explícitamente; los datos incluyen chats privados anonimizados y textos bajo CC BY 4.0 y CC BY-NC-SA 4.0, lo que puede introducir sesgos de dominio y estilo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, los datos de entrenamiento incluyen material CC BY-NC-SA 4.0 (no comercial), lo que puede condicionar el uso comercial del modelo.
- El modelo se publica de forma continua y cada checkpoint reemplaza `latest/`, por lo que la reproducibilidad exacta de una versión concreta requiere fijar el checkpoint por tokens vistos.
- Cuatro datasets de entrenamiento no son públicos, lo que limita la reproducibilidad completa.
- El formato de pesos ternarios empaquetados y el layout MLX pueden no ser compatibles con runtimes de inferencia convencionales; el soporte fuera de la demo WebGPU no está documentado.
- La model card está escrita por programa a partir del registro del checkpoint, y el propio autor marca como fuera de alcance cualquier uso donde se requiera fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirca/nirca-mini
- Demo WebGPU: https://tg-techie-agents.github.io/nirca-mini-webgpu/mini/
- Repositorio mini-AGI (inspiración arquitectónica): https://github.com/volotat/mini-AGI
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset open-thoughts/OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Paper de PonderNet (Banino et al., 2021): no disponible en la información proporcionada
- Paper del test de solapamiento de 8-gramas de PaLM: no disponible en la información proporcionada
