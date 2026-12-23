# NeuralNexim/tamil-mathirai-small

## Resumen

tamil-mathirai-small es un modelo de lenguaje base de 62 millones de parametros disenado especificamente para tamil, desarrollado por NeuralNexim y publicado bajo licencia Apache-2.0. Se trata de un modelo entrenado desde cero sobre 2.450 millones de tokens de texto en tamil (principalmente noticias y web, procedente del dataset ai4bharat/sangraha), con una arquitectura decoder estilo Llama de 12 capas, tamano oculto 512, 8 cabezas de atencion, SwiGLU y embeddings compartidos.

Su relevancia radica en que es un modelo nativo de tamil, no una adaptacion de un modelo multilingue: el tokenizador Unigram de 48.036 tokens nunca divide una letra tamil (akshara) entre tokens y promedia 1,61 tokens por palabra en tamil, lo que maximiza el aprovechamiento de la ventana de contexto de 1.024 tokens. Con solo 76 MB en cuantizacion q8_0 GGUF, puede ejecutarse en CPU mediante llama.cpp sin GPU ni conexion de red, lo que lo convierte en una opcion de bajo coste para investigacion, fine-tuning y tareas de procesamiento de texto en tamil.

Es importante senalar que se trata de un modelo de completado puro (base model), sin ajuste por instrucciones ni plantilla de chat, por lo que no debe esperarse de el comportamiento conversacional ni fiabilidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 12 capas, hidden size 512, 8 cabezas, SwiGLU (1.365), RoPE, embeddings compartidos |
| Parametros totales | 62.349.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF (q8_0, f16); safetensors en el repo |
| Idiomas soportados | Tamil (ta), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales del tokenizador: Unigram de 48.036 tokens (`hf_pua`), fertilidad de 1,61 tokens por palabra en tamil. Tamano del repo: 1,1 GB. El fichero GGUF q8_0 ocupa 76 MB y el f16 127 MB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de tipo Llama con 12 capas, dimension oculta de 512, 8 cabezas de atencion, activacion SwiGLU con dimension intermedia de 1.365, codificacion posicional rotatoria (RoPE) y embeddings de entrada y salida compartidos. El tokenizador es un Unigram de 48.036 tokens disenado para no fragmentar letras tamil (akshara), con una fertilidad media de 1,61 tokens por palabra en tamil.

El entrenamiento se realizo desde cero sobre 2.450 millones de tokens de texto en tamil, procedentes mayoritariamente de noticias y web, usando el dataset ai4bharat/sangraha. El texto se normalizo en NFC y se convirtio cada salto de linea en un espacio, de modo que cada documento ocupa una sola linea. Los documentos se separaron con el token `[SEP]` (id 3), y el padding usa id 0 (`[PAD]`). No se menciona en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; el autor indica explicitamente que es un modelo base sin instruction tuning. La configuracion de generacion incluye controles de repeticion integrados (`repetition_penalty` 1,15 y `no_repeat_ngram_size` 4) que, segun el autor, reducen las secuencias repetidas del 88% al 0% en sus pruebas.

## Capacidades

- Generacion de texto en tamil con estilo de prosa periodistica; el autor lo describe como mas fuerte en noticias y texto web.
- Completado de texto puro (raw completion): continua el texto proporcionado, sin plantilla de chat ni ajuste por instrucciones.
- Discriminacion linguistica en tamil: segun el autor, elige la oracion correcta en el 98,03% de 3.000 pares minimos en tamil (orden de palabras, terminaciones de caso, ortografia).
- Capacidad limitada en ingles; el autor recomienda modelos mas grandes y ajustados por instrucciones para tareas en ingles.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No dispone de capacidades multilingues mas alla de tamil e ingles.

## Casos de uso

- Generacion de texto periodistico en tamil: el modelo produce prosa coherente con estilo de noticia (el ejemplo de la model card genera un parte meteorologico en tamil), adecuado para prototipos de generacion de contenido o aumentacion de datos en ese dominio.
- Evaluacion y puntuacion de texto en tamil: al ser un modelo base pequeno y abierto, puede usarse para calcular perplejidad o puntuar fluidez de candidatos en tareas de seleccion o correccion ortografica, aprovechando su tokenizador nativo.
- Fine-tuning en una sola GPU de consumo: con 62M de parametros, es viable ajustarlo para clasificacion de texto en tamil, adaptacion de dominio o tareas especificas en una GPU consumer, segun indica el autor.
- Investigacion sobre modelos pequenos en tamil: sirve como punto de partida reproducible (pesos Apache-2.0, fuentes de entrenamiento listadas con licencia y evaluacion en `eval/`) para estudiar el comportamiento de modelos de bajo parametraje en lenguas de bajos recursos.
- Ejecucion local sin GPU ni red: con el GGUF q8_0 de 76 MB puede desplegarse en llama.cpp sobre CPU para completado de texto offline, por ejemplo en entornos sin acceso a internet o con hardware limitado.
- Aumentacion de datos sinteticos en tamil: puede generar continuaciones de texto en tamil para ampliar corpus de entrenamiento o evaluacion en dominios de noticias y web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que aun no ha comparado el modelo con otros modelos.

El unico dato de evaluacion proporcionado es la tasa de acierto en pares minimos en tamil: 98,03% sobre 3.000 pares (orden de palabras, terminaciones de caso, ortografia), con evidencia en el directorio `eval/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos, el f16 (127 MB) y el q8_0 (76 MB) caben holgadamente en cualquier GPU consumer, y el autor indica que el GGUF se valido en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer es suficiente por el tamano del modelo.
- Cabe en GPU consumer: si, con amplio margen (pesos de 76-127 MB).
- Opciones de despliegue: llama.cpp (validado por el autor con el GGUF), transformers (probado con torch 2.16, transformers 5.27 y sympy 1.14), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El autor no ha publicado comparativas con otros modelos, y en la informacion proporcionada no se incluyen modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni plantilla de chat: no debe usarse como asistente conversacional ni para seguir instrucciones.
- Riesgo de alucinacion: el ejemplo de la model card inventa el nombre de un responsable del departamento meteorologico y detalles del parte; el autor advierte que no es fiable para hechos.
- Repeticion de texto: el autor senala que con decodificacion greedy y sin controles de repeticion el modelo entra en bucles (88% de secuencias de 4 tokens repetidas en sus pruebas); los controles de `generation_config.json` lo mitigan.
- Contaminacion de corpus: el autor advierte que el modelo puede reproducir pies de pagina promocionales de sitios web de noticias que sobrevivieron a la limpieza del corpus.
- Ventana de contexto corta: 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Ingles debil: el autor recomienda usar otro modelo para tareas en ingles.
- Formato de entrada: el texto de entrenamiento se normalizo en NFC con saltos de linea convertidos en espacios (un documento por linea); las entradas deben respetar ese formato.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor remite a la seccion de datos de entrenamiento para las licencias de las fuentes; conviene revisarlas antes de uso comercial.
- No hay benchmarks publicados frente a otros modelos, por lo que el rendimiento relativo es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNexim/tamil-mathirai-small
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/sangraha
- Paper referenciado en los tags: https://arxiv.org/abs/2403.06350
- Evidencia de evaluacion: directorio `eval/` del repositorio en Hugging Face
