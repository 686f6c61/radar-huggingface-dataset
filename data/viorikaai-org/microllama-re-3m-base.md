# ViorikaAI-org/microllama-re-3m-base

## Resumen

microllama-re-3m-base es un modelo de lenguaje causal en ingles de 3,15 millones de parametros, entrenado desde cero por ViorikaAI-org. Se trata del checkpoint de preentrenamiento del que derivara la version `microllama-re-3m-1t`, y su proposito es servir como linea base reproducible de una pipeline de entrenamiento completa, no como asistente general. Su relevancia es didactica y de ingenieria: permite validar tokenizador, empaquetado de secuencias, regimen de optimizacion y generacion en un modelo que cabe en cualquier GPU consumer.

Arquitectura `LlamaForCausalLM` convencional (transformer decoder-only) con 6 capas, `hidden_size` de 192, 6 cabezas de atencion y 2 cabezas clave-valor (GQA), vocabulario propio de 4096 tokens BPE ByteLevel y embeddings atados. La longitud de contexto es de solo 256 tokens, coherente con el corpus empleado.

El entrenamiento se limita a unos 63 millones de tokens del dataset `roneneldan/TinyStories` (ingles, narrativa infantil sintetica), con una perdida final registrada de 2,348 a los 62,3 millones de tokens. El resultado es un modelo que produce continuaciones narrativas sencillas en ingles y que carece de capacidad conversacional o de recuperacion fiable de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`) |
| Parametros totales | 3.148.224 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; al ser un modelo de 3M de parametros la cuantizacion aporta poco) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |
| Vocabulario | 4096 tokens, BPE ByteLevel propio |
| `hidden_size` | 192 |
| `intermediate_size` | 512 |
| Capas | 6 |
| Cabezas de atencion | 6 (2 cabezas KV, GQA) |
| Embeddings atados | si (`tie_word_embeddings: true`) |
| Tokens especiales | `<|pad|>`, `<|u|>`, `<|a|>`, `<|end|>` (reservados, no entrenados como turnos de chat) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atencion multi-cabeza con consultas agrupadas (6 cabezas de consulta y 2 de clave-valor), normalizacion y MLP de tipo Llama, con `intermediate_size` de 512 y embeddings de entrada y salida compartidos. El tokenizador es un BPE ByteLevel entrenado especificamente para este proyecto con 4096 entradas, lo que reduce el coste de la capa de embeddings en un modelo de este tamano.

El preentrenamiento cubre aproximadamente 63 millones de tokens (unas 20 veces el numero de parametros) sobre `roneneldan/TinyStories`, con empaquetado de secuencias a longitud 256. Se uso AdamW con `lr=1.5e-3`, `betas=(0.9, 0.95)` y `weight_decay=0.1`, con planificador coseno. La perdida de batch registrada al final del entrenamiento (62,3M tokens) fue de 2,348. No se documenta fase de instruccion, RLHF ni DPO; los tokens de rol (`<|u|>`, `<|a|>`) estan reservados en el vocabulario pero no se entrenaron como turnos conversacionales en este checkpoint.

## Capacidades

- Generacion de texto narrativo breve en ingles, con estilo de cuento infantil heredado del corpus.
- Continuacion de prompts a partir de una frase inicial ("Once upon a time", etc.).
- Generacion con muestreo configurable (temperatura, top-p, penalizacion de repeticion).
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- Sin soporte de tool calling ni de function calling.
- Sin capacidades de agente ni de razonamiento multi-paso.
- Sin vision ni audio.
- Multilingue: no; solo ingles.
- Sin memoria multi-turno ni recuperacion fiable de hechos.

## Casos de uso

- Validacion de pipelines de entrenamiento: sirve como checkpoint de referencia para comprobar que tokenizador, empaquetado a 256 tokens, planificador y guardado de pesos funcionan antes de escalar a modelos mayores.
- Pruebas de integracion con `transformers` y text-generation-inference: al ser un modelo de 3M de parametros, permite verificar extremo a extremo el flujo de carga, generacion y decodificacion en entornos de CI sin coste de GPU relevante.
- Docencia y experimentacion: util para explicar el efecto del vocabulario, el atado de embeddings y la longitud de contexto en un modelo que se entrena en minutos.
- Generacion de cuentos sinteticos cortos en ingles para pruebas de interfaces o de sistemas de texto a voz en fase de prototipo.
- Benchmark de infraestructura: medir latencia y throughput de frameworks (vLLM, TGI, llama.cpp) con una carga minima y aislar el coste fijo del servidor.
- Pruebas de cuantizacion y de exportacion de formatos: convertir pesos safetensors a GGUF u otros formatos para validar herramientas de conversion con un modelo diminuto.
- Baseline de comparacion: punto de partida cuantitativo (perdida 2,348) frente a variantes posteriores del mismo proyecto, como `microllama-re-3m-1t`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de batch final de 2,348 a los 62,3 millones de tokens durante el preentrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (3,15M parametros, aproximadamente 12,6 MB de pesos) incluyendo cache KV para contexto de 256 tokens; en la practica el consumo lo domina el runtime de PyTorch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en entornos integrados.
- Opciones de despliegue: `transformers` (via `AutoModelForCausalLM`), text-generation-inference (el repo declara compatibilidad con endpoints), y conversion a GGUF para llama.cpp u Ollama si se desea.
- Latencia y throughput: no disponibles de forma publicada; por el tamano del modelo, la generacion en GPU es practicamente instantanea y el cuello de botella es el overhead de Python y del tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Corpus | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microllama-re-3m-base | 3,15M | 256 | TinyStories (ingles) | MIT | Hugging Face |
| Modelos TinyStories de referencia (p. ej. variantes de 1M-10M) | 1M-10M | 256-512 | TinyStories | variable | Hugging Face |
| GPT-2 small | 124M | 1024 | WebText | MIT | Hugging Face |
| SmolLM-135M | 135M | 2048 | FineWeb-Edu y otros | Apache 2.0 | Hugging Face |

La comparacion con GPT-2 small o SmolLM-135M es solo orientativa por categoria (modelos pequenos de generacion de texto): microllama-re-3m-base es dos ordenes de magnitud menor en parametros y esta especializado en narrativa sintetica, por lo que no es un sustituto funcional de esos modelos. No se dispone de benchmarks comparativos publicados para este checkpoint.

## Limitaciones y advertencias

- Sesgo narrativo: el corpus TinyStories produce un estilo de cuento infantil; el modelo no genera ingles conversacional ni tecnico de forma fiable.
- No hay recuperacion fiable de hechos; el riesgo de alucinacion es alto en cualquier consulta factual.
- Sin memoria multi-turno: no mantiene contexto conversacional aunque los tokens de rol existan en el vocabulario.
- Contexto muy limitado (256 tokens), insuficiente para documentos o dialogos largos.
- Solo ingles; no soporta castellano ni otros idiomas.
- Los tokens `<|u|>`, `<|a|>` y `<|end|>` estan reservados pero no entrenados como turnos; usarlos como plantilla de chat no producira un comportamiento conversacional.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo no es adecuado para produccion como asistente general.
- No debe usarse como base para filtros de seguridad, moderacion ni decisiones automatizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViorikaAI-org/microllama-re-3m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Organizacion del autor: https://huggingface.co/ViorikaAI-org
- Documentacion de `LlamaForCausalLM`: https://huggingface.co/docs/transformers/model_doc/llama
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
