# SLM-Records/veyra-ai__Veyra2-Mango-15M-Base

## Resumen

Veyra2-Mango-15M-Base es un modelo de lenguaje causal de tipo Llama, entrenado desde cero por SLM-Records (con referencias cruzadas al repositorio veyra-ai), con 15.735.168 parámetros y una ventana de contexto de 2048 tokens durante el entrenamiento. Se distribuye como modelo base sin ajuste de instrucciones, pensado para investigación, evaluación comparativa, preentrenamiento continuado y experimentación con modelos pequeños.

Su interés radica en ser un punto de partida compacto y reproducible: 8 capas, dimensión oculta 384, 6 cabezas de atención con 2 cabezas KV (GQA), vocabulario de 8192 tokens y unos 30.000 millones de tokens de preentrenamiento con precisión bfloat16. Al estar bajo licencia Apache 2.0 y en formatos safetensors y ONNX, es adecuado para validar metodologías de entrenamiento y para pruebas de despliegue en entornos de recursos muy limitados.

Las cifras declaradas por el autor en tareas de opción múltiple sitúan al modelo por encima del azar en varios conjuntos (SciQ, PIQA, BoolQ) y por debajo en otros (ARC-Challenge, HellaSwag, OpenBookQA), lo que es coherente con un modelo base de escala muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 15.735.168 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (usada en entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

Detalles adicionales declarados por el autor: 8 capas, hidden size 384, 6 cabezas de atención, 2 cabezas KV, head dim 64, tamaño intermedio 1024, vocabulario 8192, pesos de entrada y LM head compartidos (weight tying). Tamaño del repositorio en el Hub: 0,2 GB.

Tokens especiales del tokenizador: `<|endoftext|>` (0), `<|im_start|>` (1), `<|im_end|>` (2) y `<|pad|>` (3).

## Arquitectura y entrenamiento

Arquitectura transformer causal estilo Llama con 8 capas, atención por grupos (GQA) con 6 cabezas de consulta y 2 cabezas clave/valor, codificación posicional RoPE, normalización RMSNorm y activación SwiGLU/SiLU. El vocabulario es de 8192 tokens y la salida comparte pesos con las embeddings de entrada.

Preentrenamiento en tres fases sobre aproximadamente 30.000 millones de tokens en bfloat16 con optimizador AdamW, secuencia de 2048 tokens y 2.097.022 tokens por paso:

- Fase 1: 18.000 millones de tokens (180 fragmentos) con mezcla dclm_baseline 50 %, finephrase 20 %, cosmopedia_v2 10 %, finemath_4plus 10 %, ultrafineweb_multistyle 5 % y ultrafineweb_qa 5 %.
- Fase 1.5: 4.000 millones de tokens (40 fragmentos), transición lineal de la mezcla de la fase 1 a la de la fase 2.
- Fase 2: 8.000 millones de tokens (80 fragmentos) con finephrase 30 %, dclm_baseline 30 %, cosmopedia_v2 18 %, finemath_4plus 10 %, ultrafineweb_multistyle 5 %, ultrafineweb_qa 5 % y ultrachat 2 %.

No se documenta en la información disponible el uso de RLHF, DPO u otro ajuste de alineamiento; se indica explícitamente que es un modelo base sin ajuste de instrucciones.

## Capacidades

- Generación de texto causal en inglés a partir de un prompt; es un modelo base, no un asistente conversacional ajustado.
- Razonamiento básico y resolución de preguntas de opción múltiple de ciencias y sentido común, con resultados limitados según los benchmarks declarados.
- Aritmética elemental muy acotada: el autor reporta 28,08 % de exactitud en ArithMark-2.0 y 34,90 % en ArithMark-3.0.
- No se documenta soporte de tool calling, function calling ni uso en agentes.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües: no documentadas; el campo de idioma del modelo es únicamente inglés.

## Casos de uso

- Investigación sobre receta de preentrenamiento: reproducible como referencia para comparar mezclas de datos (dclm_baseline, finephrase, cosmopedia_v2, finemath_4plus) y programaciones de fases de entrenamiento con un presupuesto de 30.000 millones de tokens.
- Preentrenamiento continuado en dominio: al ser Apache 2.0 y con pesos en safetensors, se puede seguir entrenando con corpus específicos (por ejemplo técnicos o científicos) antes de un ajuste supervisado.
- Evaluación comparativa de modelos diminutos: útil como línea base negativa en campas de lm-evaluation-harness junto a modelos de 10-100 millones de parámetros para medir si una técnica de datos aporta mejoras.
- Ajuste supervisado (SFT) experimental: los tokens especiales `<|im_start|>` y `<|im_end|>` facilitan experimentos de formateo de diálogo con presupuesto de cálculo mínimo.
- Despliegue en dispositivos con memoria muy restringida: el repositorio ocupa 0,2 GB y dispone de pesos en ONNX, lo que permite pruebas de inferencia local en CPU o en GPUs de gama de entrada.
- Enseñanza y práctica de ingeniería de LLM: su tamaño (8 capas, 384 de dimensión) permite inspeccionar pesos, activaciones y cabezas de atención en un curso o taller con hardware convencional.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, según el model-index y la model card):

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| SciCloze-900 | Generacion de texto | Accuracy | 36,78 |
| SciQ | Opcion multiple | Accuracy | 65,40 |
| SciQ | Opcion multiple | Accuracy normalizada | 58,80 |
| PIQA | Opcion multiple | Accuracy normalizada | 58,00 |
| ARC-Easy | Opcion multiple | Accuracy normalizada | 37,16 |
| ARC-Challenge | Opcion multiple | Accuracy normalizada | 22,87 |
| HellaSwag | Opcion multiple | Accuracy normalizada | 27,73 |
| Winogrande | Opcion multiple | Accuracy | 50,99 |
| OpenBookQA | Opcion multiple | Accuracy | 14,20 |
| OpenBookQA | Opcion multiple | Accuracy normalizada | 26,20 |
| BoolQ | Preguntas y respuestas | Accuracy | 54,68 |
| ArithMark-2.0 (split train) | Opcion multiple | Accuracy | 28,08 |
| ArithMark-3.0 (split train) | Opcion multiple | Accuracy | 34,90 |

No hay en la información proporcionada resultados de MMLU, HumanEval, GSM8K ni comparaciones publicadas con otros modelos.

## Requisitos de hardware

- VRAM para inferencia en precisión original (bfloat16): aproximadamente 32 MB para los pesos (15,7 millones de parámetros, ~31,5 MB) más la memoria de activaciones y el caché KV, que es muy reducido por las 8 capas, 2 cabezas KV y contexto de 2048 tokens.
- Cabe en cualquier GPU de consumo, incluidas soluciones integradas con pocos gigabytes de memoria, así como en CPU; el tamaño del repositorio (0,2 GB) indica además pesos en ONNX.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño, cualquier A100, H100, L40S o RTX de cualquier generación sirve, aunque el modelo no aprovecha su capacidad.
- Opciones de despliegue: transformers (library_name declarado), text-generation-inference y endpoints compatibles según las etiquetas del Hub, y ejecución con ONNX Runtime en CPU o GPU. No se indica compatibilidad probada con vLLM, llama.cpp ni Ollama; la cuantización a GGUF no está documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con modelos de la misma categoría. Como referencia estructural sin datos de rendimiento del autor, los modelos de escala similar empleados habitualmente en este segmento serían los de la familia de 15 a 20 millones de parámetros (por ejemplo, TinyStories de 10-16M o SmolLM-135M como escalón inmediatamente superior), pero no se dispone de cifras propias que permitan una comparación rigurosa en parámetros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veyra2-Mango-15M-Base | 15,7 M | 2048 | Ver tabla de benchmarks | apache-2.0 | Hugging Face (safetensors, ONNX) |
| Alternativas de 10-20 M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no debe usarse como asistente conversacional sin un proceso de SFT posterior.
- Riesgo alto de alucinación y de texto incoherente por la escala de 15,7 millones de parámetros; los resultados en ARC-Challenge (22,87), HellaSwag (27,73) y OpenBookQA (14,20) están cerca o por debajo de niveles triviales.
- Sesgos: no se documenta análisis de sesgos ni composición demográfica del corpus; las mezclas incluyen datos web sin filtrado documentado más allá de la denominación de los conjuntos.
- Idioma: solo inglés; no se garantiza un comportamiento correcto en castellano.
- Contexto máximo de 2048 tokens; no se documenta entrenamiento con extensión de contexto.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales de uso aceptable.
- Los resultados de benchmarks son declarados localmente por el autor y figuran como "no verificados" en el model-index; dos de las evaluaciones (ArithMark-2.0 y ArithMark-3.0) emplean el split de entrenamiento del dataset, lo que invalida su interpretación como medida de generalización.
- La ficha del Hub tiene 0 descargas y 0 likes en la fecha de creación, y el autor figura como SLM-Records mientras que las fuentes de evaluación apuntan a veyra-ai; se recomienda verificar la procedencia antes de usarlo en producción.
- No se documentan cuantizaciones (INT4, INT8, GGUF) ni pruebas de despliegue en motores de alto rendimiento, por lo que serán necesarias validaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/veyra-ai__Veyra2-Mango-15M-Base
- Fuente de evaluacion citada en los benchmarks (autor): https://huggingface.co/veyra-ai/Veyra2-Mango-15M-Base
- Dataset SciCloze-900: https://huggingface.co/datasets/veyra-ai/SciCloze-900
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada.
