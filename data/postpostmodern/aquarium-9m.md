# postpostmodern/aquarium-9M

## Resumen

Aquarium v6 (publicado como `postpostmodern/aquarium-9M`) es un modelo de lenguaje de 9.070.080 parametros entrenado desde cero por el desarrollador postpostmodern. Su proposito es interpretar a una criatura marina (un guppy, un pulpo, un delfin o cualquiera de las 19 especies disponibles) en un chat de rol, respondiendo en frases cortas, en minusculas y con un estilo deliberadamente divagante e inventado. No es un modelo de proposito general: es una pieza de caracterizacion conversacional y una demostracion de que se puede entrenar un transformer pequeno y funcional con recursos minimos.

Tecnicamente es un transformer decoder-only de 6 capas, 6 cabezas de atencion, `d_model` 384, FFN ReLU de 768, pre-LayerNorm, posiciones aprendidas y embeddings de entrada/salida atados. La version 6 duplica la longitud de contexto respecto a v5.2, pasando de 512 a 1.024 tokens, y anade datos de conversaciones largas para que el modelo pueda recordar el nombre del visitante a lo largo de un chat extenso.

Es relevante ahora como ejemplo reproducible de entrenamiento from-scratch de un modelo conversacional diminuto: el repositorio incluye el script de chat completo (unas 150 lineas), el tokenizador, las 19 personas y los datos de entrenamiento publicados, y el modelo se ejecuta en el navegador mediante un Web Worker con JavaScript plano. Su licencia MIT y su tamano de 0,1 GB lo hacen accesible para experimentacion sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: 6 capas, 6 cabezas, d_model 384, FFN ReLU 768, pre-LayerNorm, posiciones aprendidas, embeddings de entrada/salida atados |
| Parametros totales | 9.070.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles unicamente |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizador | BPE a nivel de byte, 4.096 tokens (`tokenizer.json`, sin cambios desde v5) |
| Tokens especiales | `0` pad, `1` etiqueta im_start, `2` etiqueta im_end |
| Formato de prompt | ChatML-style, con system prompt y turnos en minusculas |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico de escala diminuta: seis capas, seis cabezas de atencion, dimension de modelo 384, feed-forward ReLU de 768 y pre-LayerNorm. Usa posiciones aprendidas y ata los embeddings de entrada y salida, lo que reduce el recuento de parametros. El tokenizador es un BPE a nivel de byte de 4.096 tokens, reutilizado sin cambios desde la version 5. El formato de conversacion es de estilo ChatML con los tokens especiales `im_start` e `im_end`, y todo el texto de entrenamiento esta en minusculas, por lo que el modelo espera system prompt y turnos en minusculas.

El entrenamiento se realizo en tres etapas, todas con longitud de secuencia de 1.024 tokens. La primera fue un preentrenamiento sobre TinyStoriesV2-GPT4 durante 15.000 pasos con batch 16, con el mismo presupuesto de tokens que el preentrenamiento a 512 tokens de v5. La segunda fue un calentamiento conversacional de 2.000 pasos sobre TinyDialogues y conversaciones oceanicas sinteticas. La tercera, el ajuste de chat de criaturas marinas, se prolongo hasta 15.000 pasos con batch 32 y tasa de aprendizaje 2e-4 sobre 133.847 filas de dialogo en minusculas, con ventanas de TinyStories como 15% de los ejemplos; la release publicada es el checkpoint del paso 14.000, el de menor perdida de desarrollo (1,8265).

Los datos de chat incluyen 588 conversaciones largas de 8 a 12 intercambios escritas por Claude Haiku, en las que el visitante da un nombre y un detalle al principio y los pide cerca del final, con respuestas de recuerdo situadas a mas de 432 tokens del hecho original. Tambien se anadio un delfin como decimonovena criatura (160 conversaciones con un profesor visitante) y conversaciones familiares generadas solo por Qwen3-1.7B. El lado del visitante en las conversaciones largas y del delfin lo escribio "The Reader In Cultural Theory", un fine-tune local de Qwen2.5-7B con licencia Apache-2.0; el resto de datos generados proviene de Claude (mayoritariamente Haiku), modelos Qwen3 via Ollama y talkie-1930. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional de rol: interpreta a una de 19 criaturas marinas (guppy, pulpo, delfin, narval, mantis shrimp, etc.) con especie, habitat y rasgos definidos en `personas.json`.
- Memoria de nombre a contexto largo: recuerda el nombre del visitante de forma fiable hasta aproximadamente 850 tokens atras, segun la sonda del autor.
- Conversacion multi-turno dentro de una ventana de 1.024 tokens, con gestion de truncado que conserva el system prompt y descarta los intercambios mas antiguos.
- Estilo controlado: respuestas cortas, en minusculas, con deriva y fabricacion deliberada de detalles como parte del personaje.
- Capacidad de generalizacion limitada a personas no vistas: `narwhal` y `mantis_shrimp` se reservaron fuera del entrenamiento de chat como personas no vistas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explicito.
- No tiene capacidades multimodales (ni vision, ni audio).
- Multilingue: no; solo ingles.

## Casos de uso

- Demo interactiva en navegador: el modelo se ejecuta en un Web Worker con JavaScript plano en la pagina del Acuario, lo que permite ofrecer una experiencia conversacional sin backend ni GPU, gracias a sus 9 millones de parametros y 0,1 GB de pesos.
- Prototipado de personajes conversacionales: util para disenar y validar plantillas de personalidad, formato de prompt y estrategias de muestreo antes de invertir en modelos mayores; `personas.json` sirve como base editable.
- Educacion y divulgacion sobre LLM: el script `chat.py` de unas 150 lineas contiene el modelo, el formato de prompt y el muestreador, lo que lo convierte en un material didactico completo para explicar como funciona un transformer generativo de principio a fin.
- Experimentacion con memoria a contexto largo en modelos diminutos: la sonda de recuerdo de nombres a 850 tokens permite estudiar como escala la retencion de informacion con la ventana de contexto en modelos de juguete.
- Generacion de dialogos sinteticos para videojuegos o instalaciones: respuestas breves y con personalidad fija encajan en NPCs de bajo coste computacional que no requieren coherencia factual.
- Investigacion sobre entrenamiento from-scratch: el dataset `postpostmodern/aquarium-chat` y las notas de release permiten reproducir el pipeline completo (preentrenamiento, calentamiento, ajuste de chat) con presupuestos de computo minimos.
- Pruebas de despliegue en entornos restringidos: al caber en CPU y en navegador, sirve para validar integraciones de inferencia en dispositivos sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que el modelo fue evaluado leyendo conversaciones muestreadas y mediante sondas pequenas, no con un benchmark.

La unica evaluacion cuantitativa publicada es una sonda de eleccion forzada sobre personas reservadas, con el hecho dado al principio y turnos de relleno entre medias:

| Tarea de sonda | Resultado | Referencia |
|---|---|---|
| Recuerdo de nombre hasta ~850 tokens atras | 100% con margen plano | — |
| Recuerdo de otro detalle (un color) | ~30% | 12,5% por azar |
| Misma receta sin conversaciones largas (detalle) | ~18% | 12,5% por azar |

El autor advierte que se uso una sola semilla por ejecucion, por lo que diferencias de pocos puntos son ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (9,07 M de parametros en safetensors, repo de 0,1 GB); en la practica cabe en CPU.
- GPU recomendadas: ninguna en particular; funciona en cualquier GPU consumer, e incluso en CPU, por su tamano.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB libres (RTX 3060, RTX 4090, integradas, etc.).
- Despliegue: el repo incluye `chat.py` con PyTorch, `tokenizers` y `safetensors`; la pagina del Acuario lo ejecuta en un Web Worker con JavaScript plano. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni variantes GGUF.
- Latencia y throughput: no disponibles. El autor no publica mediciones; por el tamano del modelo, la latencia esperada es muy baja en CPU y practicamente instantanea en GPU, pero no hay cifras oficiales.
- Muestreo recomendado: temperatura 0,7, top-k 40, parada en el token `im_end` o tras 80 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aquarium v6 (este modelo) | 9,07 M | 1.024 | Chat de rol de criaturas marinas, from-scratch | MIT | Hugging Face, repo de 0,1 GB |
| GuppyLM (arman-bd) | no disponible en la informacion | 512 (v5.2, predecesor) | Chat de pez, from-scratch | no disponible en la informacion | GitHub y Hugging Face |
| TinyStories-based models | del orden de millones | variable | Generacion de cuentos infantiles | variable | Hugging Face |

El predecesor directo es GuppyLM de arman-bd, del que Aquarium hereda el transformer pequeno y amplia el contexto a 1.024 tokens. No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de juguete: no tiene conocimiento del mundo mas alla de un vocabulario de cuentos infantiles y de su propio acuario.
- Recuerda el nombre del visitante, pero normalmente no el resto de detalles que se le cuentan, y se contradice.
- A veces escribe mal su propio nombre, especialmente con nombres reservados poco frecuentes.
- Solo habla ingles y solo en minusculas; la entrada con mayusculas mixtas funciona mal si no se normaliza a minusculas.
- No fue evaluado con benchmarks estandar, solo con lectura de conversaciones y sondas pequenas.
- Riesgo alto de alucinacion por diseno: el personaje inventa detalles deliberadamente.
- No soporta tool calling, agentes, vision ni audio; no es adecuado para tareas de produccion que requieran precision factual.
- La licencia MIT permite uso comercial, pero el modelo no ofrece garantias de calidad ni de exactitud; cualquier despliegue en produccion deberia tratar sus salidas como contenido generado de ficcion.
- El contexto de 1.024 tokens es muy limitado para conversaciones largas reales; el truncado descarta los intercambios mas antiguos conservando solo el system prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/postpostmodern/aquarium-9M
- Dataset de entrenamiento: https://huggingface.co/datasets/postpostmodern/aquarium-chat
- Repositorio de codigo y notas de release v6: https://github.com/eaglstun/guppylm
- Pagina del Acuario en vivo: https://eaglstun.github.io/guppylm/
- Proyecto original GuppyLM: https://github.com/arman-bd/guppylm
