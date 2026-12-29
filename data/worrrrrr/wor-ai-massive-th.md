# worrrrrr/wor-ai-massive-th

## Resumen

wor-ai massive-th es un clasificador de intenciones a nivel de carácter (char-level) entrenado desde cero sobre el benchmark NLU MASSIVE 1.1 en tailandés (th-TH). Lo desarrolla el usuario worrrrrr y se publica bajo licencia MIT con un peso total de apenas 578.668 parámetros, lo que lo convierte en un modelo extremadamente ligero orientado a tareas de clasificación de intenciones en contextos con recursos computacionales mínimos.

El modelo emplea una arquitectura decoder-only Transformer de tipo CharGPT (128 dimensiones, 4 capas, 4 cabezas de atención) que procesa la entrada con el formato `U:<utterance>→` y genera como salida la etiqueta `I=<intent>`. Está entrenado sobre las particiones estándar de MASSIVE 1.1 Thai: 11.514 ejemplos de entrenamiento, 2.033 de desarrollo y 2.974 de test, cubriendo 60 intenciones.

Su relevancia radica en demostrar que un modelo de menos de 600.000 parámetros puede alcanzar una precisión de intención de 0,6745 en test (0,6763 en dev) en tailandés, un idioma de bajos recursos, sin depender de tokenizadores subword ni de frameworks pesados: la inferencia puede ejecutarse directamente con PyTorch y safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only char-level (CharGPT) |
| Parámetros totales | 578.668 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (generación limitada a 32 tokens nuevos en el ejemplo de la model card) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Tailandés (th-TH) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CharGPT, un Transformer decoder-only a nivel de carácter con 128 dimensiones de embedding, 4 capas y 4 cabezas de atención, sumando 578.668 parámetros. No utiliza un tokenizador subword: el vocabulario está definido en `config.json` como una lista `itos` de caracteres, con tokens especiales `<eos>` y `<unk>`. La entrada se construye como la cadena `U:<utterance>→` y el objetivo de entrenamiento es la cadena `I=<intent>`, de modo que la clasificación se realiza mediante generación autoregresiva con `argmax` sobre los logits hasta emitir `<eos>` o alcanzar `max_new=32`.

El entrenamiento se realizó desde cero sobre el benchmark MASSIVE 1.1 en tailandés (th-TH), con 60 intenciones y particiones de 11.514 ejemplos de entrenamiento, 2.033 de desarrollo y 2.974 de test. La model card no documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de intenciones en tailandés sobre el esquema de 60 intenciones de MASSIVE 1.1.
- Generación autoregresiva a nivel de carácter con formato fijo de prompt `U:<utterance>→` y salida `I=<intent>`.
- Inferencia en PyTorch puro con `safetensors`, sin necesidad de la librería `transformers`.
- Ejecución en CPU o GPU de gama muy baja gracias al tamaño reducido del modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de intenciones en asistentes de voz o chat en tailandés: el modelo recibe la transcripción del usuario y devuelve la intención en el esquema de 60 clases de MASSIVE, con una precisión de test de 0,6745, adecuada para enrutamiento de bajo riesgo.
- Enrutamiento previo en pipelines NLU: al ser un modelo de 578.668 parámetros, puede ejecutarse como primera etapa para descartar o agrupar intenciones antes de invocar un modelo mayor, reduciendo coste por consulta.
- Despliegue en dispositivos embebidos o móviles: el tamaño del repositorio (0,0 GB) y la ausencia de dependencias de `transformers` permiten integrarlo en aplicaciones con memoria muy limitada.
- Experimentación académica en modelos char-level para idiomas de bajos recursos: sirve como línea base reproducible en tailandés con particiones estándar de MASSIVE 1.1.
- Prototipado rápido de clasificadores de intención: la carga se reduce a `json.load` de `config.json`, `load_file("model.safetensors")` y la clase `CharGPT` incluida en el repositorio.
- Validación de técnicas de entrenamiento desde cero en datasets pequeños: con 11.514 ejemplos de entrenamiento y 60 clases, es un banco de pruebas económico para estudiar el efecto de arquitecturas char-level en NLU.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Precisión de intención en dev | 0,6763 |
| Precisión de intención en test (n=2974) | 0,6745 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado que el modelo tiene 578.668 parámetros (aproximadamente 2,3 MB en fp32 y 1,2 MB en fp16).
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente. Modelos como RTX 4090, A100 o H100 son sobredimensionados para este caso.
- Cabe en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `safetensors` según el código de la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores de intenciones en tailandés ni con modelos char-level equivalentes.

## Limitaciones y advertencias

- Precisión moderada: 0,6745 en test sobre 60 intenciones implica una tasa de error de aproximadamente el 32,5 %, insuficiente para aplicaciones donde un fallo de clasificación tenga consecuencias críticas.
- Solo cubre tailandés (th-TH) y el esquema fijo de 60 intenciones de MASSIVE 1.1; no generaliza a otros idiomas ni a esquemas de intenciones distintos.
- El formato de prompt es rígido (`U:<utterance>→`) y la salida debe interpretarse como `I=<intent>`; desviaciones del formato pueden degradar el resultado.
- Modelo a nivel de carácter: entradas con caracteres fuera del vocabulario se mapean a `<unk>`, lo que puede afectar a la precisión con ruido, emojis o errores ortográficos.
- Longitud de contexto no documentada; el ejemplo de la model card limita la generación a 32 tokens nuevos, lo que restringe la longitud de las etiquetas de salida.
- Riesgo de alucinación en la salida: al ser generativo, puede emitir secuencias que no correspondan a ninguna intención válida del conjunto de 60 clases.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, siempre que se conserve el aviso de copyright.
- No se documentan sesgos conocidos ni evaluación de robustez frente a entradas adversariales.

## Enlaces

- Hugging Face: https://huggingface.co/worrrrrr/wor-ai-massive-th
