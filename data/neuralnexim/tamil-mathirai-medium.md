# NeuralNexim/tamil-mathirai-medium

## Resumen

tamil-mathirai-medium es un modelo de lenguaje nativo de tamil desarrollado por NeuralNexim, con 121.845.504 parametros y entrenado desde cero sobre texto en tamil, sin reutilizar pesos de Llama ni de modelos multilingues. Emplea una arquitectura decoder de estilo Llama (12 capas, hidden size 768, 12 cabezas, SwiGLU de 2.048, RoPE y embeddings atados) y un tokenizador Unigram propio de 48.036 tokens disenado para no partir letras tamil (akshara) entre tokens, con una fertilidad media de 1,61 tokens por palabra.

Es relevante para desarrolladores e investigadores que necesitan un modelo pequeno, inspeccionable y ejecutable en CPU o en una unica GPU de consumo, pensado para adaptacion a dominios tamil, puntuacion de texto, clasificacion o investigacion sobre el comportamiento de modelos pequenos en lenguas de bajos recursos. Fue entrenado durante dos epocas (unos 4,9 mil millones de tokens) sobre el mismo corpus tamil que tamil-mathirai-small, y obtiene un 5,4 % menos de bits por caracter que el modelo small en texto reservado.

Es un modelo base, no un asistente: continua texto y no sigue instrucciones. Su contexto es de 1.024 tokens y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de estilo Llama: 12 capas, hidden size 768, 12 cabezas, SwiGLU (2.048), RoPE, embeddings atados |
| Parametros totales | 121.845.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors y GGUF; no se detallan las variantes de cuantizacion) |
| Idiomas soportados | Tamil (ta) e ingles (en); el entrenamiento es principalmente en tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

Datos adicionales: tokenizador Unigram de 48.036 tokens (`hf_pua`), compartido con tamil-mathirai-small; fertilidad en tamil de 1,61 tokens por palabra; token de fin de texto y separador de documento id 3 (`[SEP]`); token de padding id 0 (`[PAD]`); pesos en float32 de 487 MB; tamano del repositorio de 1,0 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de tipo Llama, con 12 capas, dimension oculta de 768, 12 cabezas de atencion, activacion SwiGLU con dimension intermedia de 2.048, embeddings posicionales rotatorios (RoPE) y embeddings de entrada y salida atados. Fue entrenado desde cero, sin inicializar desde pesos de Llama ni de otro modelo multilingue, lo que implica que toda su representacion lingueistica proviene del corpus tamil utilizado.

El entrenamiento se realizo durante dos epocas sobre aproximadamente 4.900 millones de tokens procedentes del conjunto `ai4bharat/sangraha`, con separacion de documentos mediante el token `[SEP]` (id 3). No se menciona el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base. La principal innovacion tecnica declarada es el tokenizador nativo, que nunca divide una letra tamil entre tokens y reduce el consumo de contexto por palabra, de modo que mas texto tamil cabe en la ventana de 1.024 tokens. En la card no se detallan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion y continuacion de texto en tamil, especialmente solida en noticias, notas de prensa y prosa web; mas debil en relatos y dialogo.
- Modelado de lenguaje y puntuacion de texto (bits por caracter, probabilidad de secuencias) sobre texto tamil.
- Coherencia morfosintactica en tamil: selecciona la frase correcta en el 97,97 % de 3.000 pares minimos tamil que evaluan orden de palabras, terminaciones de caso y ortografia.
- Capacidad limitada en ingles: el entrenamiento es principalmente tamil y la card desaconseja su uso para ingles.
- No soporta instrucciones ni conversacion multi-turno (es un modelo base).
- No dispone de soporte declarado de tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento explicito ni de capacidades de vision o audio.
- Control de repeticion integrado en `generation_config.json`: muestreo con temperatura 0,7, top-p 0,9, top-k 40, `repetition_penalty` 1,15, `no_repeat_ngram_size` 4 y `max_new_tokens` 256 por defecto.

## Casos de uso

- Continuacion y autocompletado de noticias en tamil: el modelo genera texto coherente con el estilo de boletines y notas de prensa, por lo que puede emplearse en redaccion asistida o generacion de borradores en medios tamil, siempre con revision humana.
- Puntuacion y filtrado de texto tamil: al estar entrenado como modelo de lenguaje, permite calcular la verosimilitud de frases tamil y usarlo como componente de clasificacion o de deteccion de texto anomalo en pipelines de datos.
- Adaptacion a dominio mediante fine-tuning: con 122M de parametros cabe en una unica GPU de consumo, lo que lo hace adecuado para ajustar clasificadores de noticias, analisis de sentimiento o etiquetado en dominios tamil especificos.
- Investigacion sobre modelos pequenos en lenguas de bajos recursos: su tokenizador nativo, sus pesos abiertos y sus numeros de evaluacion sobre texto no visto lo convierten en una base reproducible para estudiar el efecto del tokenizador y del escalado en tamil.
- Generacion de texto de relleno o sintetico en tamil para aumento de datos: puede producir parrafos estilo web o prensa que sirvan como corpus adicional, con la advertencia de que el contenido es inventado y debe marcarse como sintetico.
- Evaluacion de infraestructura de inferencia en entornos sin GPU: al ejecutarse en CPU con `transformers` y pesar 487 MB en float32, sirve para probar despliegues ligeros, cuantizacion GGUF y latencias en hardware modesto.
- Experimentos de continuacion de texto literario o administrativo tamil: aunque es mas debil en relatos, puede usarse para explorar generacion de prosa formal y documentos con estilo burocratico.

## Benchmarks y rendimiento

| Metrica | tamil-mathirai-medium | tamil-mathirai-small |
|---|---|---|
| Bits por caracter en texto reservado | 5,4 % menos que small | Referencia |
| Pares minimos tamil (3.000 casos) | 97,97 % de seleccion correcta | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La card indica explicitamente que el modelo no se ha comparado con modelos distintos de tamil-mathirai-small.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 (487 MB de pesos) mas la memoria de activaciones y KV cache para 1.024 tokens; en cuantizacion de 8 bits o 4 bits el peso baja a unos 120-250 MB, aunque no se detallan las variantes GGUF publicadas.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 2 GB o mas de VRAM es suficiente, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores. Tambien es viable en A100 o H100, aunque no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y en GPUs integradas con memoria suficiente.
- Ejecucion en CPU: si, con `transformers`; la card muestra un ejemplo generado en CPU con torch 2.14 y transformers 5.18.
- Opciones de despliegue: `transformers`, text-generation-inference (tag `text-generation-inference`), endpoints compatibles del Hub y llama.cpp/Ollama a traves del formato GGUF incluido en el repositorio.
- Latencia y throughput estimados: no disponible; no se publican cifras de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| tamil-mathirai-medium | 121.845.504 | 1.024 tokens | Tamil | Apache-2.0 | 5,4 % menos de bits por caracter que tamil-mathirai-small |
| tamil-mathirai-small | No disponible | No disponible | Tamil | Apache-2.0 (mismo autor) | Referencia de comparacion en la card |
| Otros modelos tamil de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion publicada es con tamil-mathirai-small, del mismo autor, que comparte tokenizador y corpus de entrenamiento. No hay datos de comparacion con modelos multilingues como Llama, Qwen o Gemma en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; no debe presentarse como asistente.
- Sin ajuste de seguridad: no rechaza peticiones daninas y puede generar texto autolesivo, abusivo o sexual; cualquier aplicacion publica necesita un filtro delante.
- Riesgo de alucinacion: el ejemplo de la card genera un boletin meteorologico inventado; los hechos producidos no son fiables.
- Ventana de contexto corta: 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Desempeno desigual por genero: fuerte en noticias, notas de prensa y prosa web; debil en relatos y dialogo.
- Ingles limitado: el entrenamiento es principalmente tamil y la card recomienda otro modelo si se necesita buen ingles.
- Repeticiones: pueden aparecer frases repetidas, como se observa en el ejemplo de salida de la card, aunque el control de repeticion esta activado por defecto.
- Licencia Apache-2.0: permite uso comercial, pero las licencias de las fuentes de entrenamiento deben revisarse segun la propia card (seccion Training data).
- Tokenizador y formato: es necesario usar el tokenizador del repositorio y respetar los ids especiales (3 para `[SEP]`, 0 para `[PAD]`); usar otro tokenizador degrada el rendimiento.
- Compatibilidad de librerias: la card advierte de problemas con versiones antiguas de `sympy` en Colab al importar `LlamaConfig`; se recomienda actualizar `transformers` y `sympy`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNexim/tamil-mathirai-medium
- Modelo tamil-mathirai-small: https://huggingface.co/NeuralNexim/tamil-mathirai-small
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/sangraha
- Paper referenciado en los tags (arXiv:2403.06350): https://arxiv.org/abs/2403.06350
