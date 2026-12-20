# NeuralNexim/tamil-mathirai-small

## Resumen

tamil-mathirai-small es un modelo de lenguaje base de 62,3 millones de parametros desarrollado por NeuralNexim, disenado especificamente para tamil. Se trata de un modelo decoder-only de estilo Llama entrenado desde cero sobre 2.450 millones de tokens de texto en tamil, con un tokenizador Unigram de 48.036 tokens optimizado para ese idioma (fertilidad de 1,61 tokens por palabra en tamil). Su ventana de contexto es de 1.024 tokens.

El modelo es una continuacion de texto pura (raw completion), sin ajuste por instrucciones ni plantilla de chat. Su interes radica en que es un modelo nativo de tamil, no traducido, con pesos Apache-2.0 completamente inspeccionables y lo suficientemente pequeno para ejecutarse en CPU con llama.cpp (el GGUF q8_0 ocupa 76 MB) o para ajustarse en una unica GPU de consumo.

Es relevante ahora porque cubre un nicho poco atendido: modelos de lenguaje pequenos, abiertos y de calidad para idiomas de bajos recursos como el tamil, con trazabilidad completa de las fuentes de entrenamiento y evaluacion sobre texto que el modelo no vio durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama: 12 capas, hidden size 512, 8 cabezas, SwiGLU (1.365), RoPE, embeddings atados |
| Parametros totales | 62.349.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF q8_0 (76 MB), f16 (127 MB) |
| Idiomas soportados | Tamil (ta), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de inspiracion Llama, con 12 capas, dimension oculta de 512, 8 cabezas de atencion, activacion SwiGLU con dimension intermedia de 1.365, embeddings rotatorios (RoPE) y embeddings de entrada y salida atados. El tokenizador es un Unigram de 48.036 tokens (variante `hf_pua`) disenado para no partir nunca una letra tamil (akshara) entre tokens, lo que reduce el desperdicio de contexto en ese idioma.

El entrenamiento se realizo desde cero sobre 2.450 millones de tokens de texto en tamil, mayoritariamente noticias y web, procedentes del dataset ai4bharat/sangraha. El texto se normalizo en NFC y se convirtio cada salto de linea en un espacio, separando documentos con el token `[SEP]` (id 3). No se aplico ajuste por instrucciones ni RLHF; es un modelo base de completado. La configuracion de generacion incorpora por defecto `repetition_penalty` 1.2 y `no_repeat_ngram_size` 4, necesarios para evitar bucles en decodificacion greedy (sin ellos, el 88% de las secuencias de 4 tokens se repetian en pruebas internas).

## Capacidades

- Generacion de texto en tamil con estilo periodistico y de web, su dominio mas fuerte.
- Capacidad de completado de texto libre (raw completion), sin soporte de instrucciones ni chat.
- Discriminacion gramatical: selecciona la oracion correcta en el 98,03% de 3.000 pares minimos en tamil (orden de palabras, terminaciones de caso, ortografia).
- Capacidad multilingue limitada: tamil como idioma principal, con algo de ingles en los datos.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio.
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de texto periodistico en tamil: el modelo produce prose informativa coherente (por ejemplo, informes meteorologicos) gracias a que el corpus de entrenamiento procede mayoritariamente de noticias y web, lo que lo hace adecuado para prototipos de generacion de contenidos informativos.
- Puntuacion y clasificacion de texto tamil: al ser un modelo base pequeno (62M), puede ajustarse en una sola GPU de consumo para tareas de clasificacion o scoring de textos en tamil.
- Adaptacion de dominio: con un coste de fine-tuning bajo, sirve como punto de partida para dominios especificos en tamil (legal, sanitario, educativo) donde no existen modelos nativos pequenos.
- Investigacion sobre modelos de lenguaje de bajos recursos: su tamano reducido y trazabilidad completa de datos permiten estudiar el comportamiento de modelos pequenos en tamil y reproducir experimentos en CPU.
- Generacion offline en entornos sin GPU: el GGUF q8_0 de 76 MB se ejecuta en llama.cpp sobre una CPU ordinaria, sin API key ni red, adecuado para despliegues embebidos o aislados.
- Evaluacion de calidad linguistica: sus pruebas de pares minimos (98,03% de acierto) lo convierten en una referencia para medir coherencia gramatical en tamil en pipelines de evaluacion.
- Prototipado de completado de texto en aplicaciones tamil: para autocompletado o sugerencias de texto en entornos de bajos recursos computacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no ha comparado el modelo con otros modelos. El unico dato de evaluacion disponible es el de pares minimos en tamil: 98,03% de acierto sobre 3.000 pares (orden de palabras, terminaciones de caso, ortografia), medido sobre texto que el modelo no vio durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en f16 (127 MB de pesos) y aproximadamente 76 MB en GGUF q8_0.
- GPU recomendadas: cualquier GPU de consumo; el modelo cabe en GPUs integradas y en RTX 3060 o superiores sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, y tambien en CPU.
- Opciones de despliegue: llama.cpp (validado en CPU con GGUF), transformers, text-generation-inference y endpoints compatibles con la Hub.
- Latencia y throughput estimados: no disponibles. El autor indica que la generacion de ejemplo se ejecuto en CPU, pero no publica cifras de latencia ni throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El autor no ha benchmarkeado el modelo frente a alternativas. Como referencia estructural, se trata de un modelo base de 62M parametros con contexto de 1.024 tokens y licencia Apache-2.0, orientado exclusivamente al tamil; no se dispone de datos comparativos de rendimiento frente a otros modelos de tamano o tarea similares.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene conversaciones; solo completa texto.
- Riesgo de alucinacion: el ejemplo de la model card inventa nombres y detalles de un funcionario meteorologico; no es fiable para hechos.
- Contexto muy limitado: 1.024 tokens restringen tareas que requieran documentos largos o dialogos extensos.
- Ingles debil: el autor recomienda usar un modelo multilingue ajustado por instrucciones si se necesita buen ingles.
- Repeticion: sin `repetition_penalty` y `no_repeat_ngram_size`, la decodificacion greedy entra en bucles (88% de secuencias de 4 tokens repetidas en pruebas internas).
- Contaminacion de corpus: el modelo puede reproducir pies de pagina promocionales de sitios de noticias que sobrevivieron a la limpieza del corpus.
- Formato de entrada: el texto de entrenamiento se normalizo en NFC con saltos de linea convertidos en espacios; las entradas deben respetar ese formato.
- Licencia: Apache-2.0 para los pesos, pero las licencias de las fuentes de datos de entrenamiento deben revisarse por separado (el autor remite a la seccion de datos de entrenamiento).
- Sin datos de sesgo: no se han publicado analisis de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNexim/tamil-mathirai-small
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/sangraha
- Paper de referencia (arxiv:2403.06350): https://arxiv.org/abs/2403.06350
