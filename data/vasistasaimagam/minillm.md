# vasistasaimagam/minillm

## Resumen

minillm es un modelo de generacion de texto de 36 millones de parametros desarrollado por el usuario vasistasaimagam (repositorio asociado: tobi6903/Minillm-From-Scratch). Se trata de un transformer decoder-only escrito en PyTorch puro, con 10 capas, anchura 512, 8 cabezas de atencion y una ventana de contexto de 512 tokens, entrenado desde cero sobre el corpus TinyStories y ajustado posteriormente con instrucciones (TinyStoriesInstruct) y DPO. Su proposito es generar cuentos infantiles sencillos en ingles, sirviendo como proyecto educativo y de referencia para entender el ciclo completo de entrenamiento (tokenizador BPE a nivel de bytes con vocabulario de 8192, preentrenamiento, SFT y DPO).

El interes del modelo es metodologico mas que de producto: documenta un pipeline completo reproducible con pesos intermedios para cada etapa. No obstante, no es compatible con `transformers` y requiere cargar los pesos con el codigo del repositorio del autor. La licencia del modelo no esta especificada y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (PyTorch puro) |
| Parametros totales | 36M (36 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en `.pt` de PyTorch; no se distribuyen versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch). No compatible con `transformers` |

Dimensiones de arquitectura segun la model card: anchura 512, 10 capas, 8 cabezas de atencion, vocabulario de 8192 tokens con tokenizador byte-level BPE.

## Arquitectura y entrenamiento

Transformer decoder-only denso implementado en PyTorch puro, con 10 capas, dimension de modelo 512 y 8 cabezas de atencion. Usa un tokenizador byte-level BPE propio (vocabulario de 8192) y una ventana de contexto de 512 tokens. El entrenamiento se realizo en tres fases documentadas con recuperacion de puntos de control: preentrenamiento sobre TinyStories (524M tokens procesados), ajuste por instrucciones sobre TinyStoriesInstruct (SFT) y una fase final de DPO con beta 0.1 para alinear las preferencias.

La model card detalla bifurcaciones de validacion (0.4145 bits per byte tras el preentrenamiento) y una evaluacion con puntuacion de rubrica sobre 7 (SFT: 6.14; DPO: 6.89). Es importante senalar que las preferencias de DPO provienen de una funcion de puntuacion basada en reglas, no de anotadores humanos, y esas mismas reglas se usaron para evaluar, por lo que la mejora numerica no implica necesariamente una mejor calidad narrativa. El repositorio publica los pesos de las tres fases: `pretrain.pt`, `sft.pt` y `dpo.pt`, junto con `tokenizer.json`.

## Capacidades

- Generacion de texto en ingles orientada a cuentos infantiles sencillos.
- Ajuste por instrucciones (SFT) sobre TinyStoriesInstruct, lo que permite guiar la generacion con indicaciones tematicas (por ejemplo, palabras clave como "rabbit,moon,kind").
- Alineacion mediante DPO con puntuacion basada en reglas.
- No dispone de soporte de tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (solo texto).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de cuentos infantiles breves en ingles: el modelo esta disenado en torno a TinyStories y produce narraciones simples de vocabulario basicos aptas para experimentos de narrativa corta.
- Material didactico para ensenar el ciclo completo de entrenamiento: los pesos de cada fase (`pretrain.pt`, `sft.pt`, `dpo.pt`) permiten estudiar el efecto de SFT y DPO comparando salidas en cada etapa.
- Practicas de investigacion en alineacion: el caso de DPO con puntuacion basada en reglas sirve de ejemplo practico (y de advertencia sobre sesgos de evaluacion) para estudiar metodos de preferencia sin anotacion humana.
- Prototipado de tokenizadores BPE en modelos pequenos: el tokenizador byte-level BPE de 8192 tokens con tokenizador `tokenizer.json` exportado puede reutilizarse como referencia.
- Pruebas educativas de arquitecturas transformer en entornos sin GPU de gama alta: con 36M parametros y contexto de 512, cabe en cualquier equipo y permite ejecutar experimentos completos sin infraestructura significativa.
- Demostraciones de inferencia con interfaz CLI: el script `scripts/chat.py` permite ejecutar generaciones condicionadas por palabras clave en entornos locales para docencia o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas propias del proyecto:

| Modelo | Puntuacion de rubrica (max. 7) |
|---|---|
| SFT | 6.14 |
| DPO | 6.89 |

Validacion de preentrenamiento: 0.4145 bits per byte.

Nota: la puntuacion de rubrica se calculo con reglas automaticas que tambien se usaron como fuente de preferencias para DPO, por lo que estas cifras no deben compararse directamente con evaluaciones humanas o de terceros.

## Requisitos de hardware

- Con 36M parametros en precision FP32, el modelo ocupa aproximadamente 144 MB; en FP16/BF16, unos 72 MB. El repositorio completo pesa 0.4 GB.
- Cabe sin dificultad en GPU de consumo (RTX 3060, RTX 4090, GTX 1650 o inferiores) y en CPU.
- Opciones de despliegue: no es compatible con `transformers`, vLLM ni TGI tal cual; debe ejecutarse con el codigo del repositorio `tobi6903/Minillm-From-Scratch` (script `scripts/chat.py`). No se distribuyen pesos GGUF para llama.cpp ni Ollama.
- Con contexto de 512 tokens y 36M parametros, la latencia en GPU de consumo es del orden de decenas de milisegundos por token, aunque no se han publicado mediciones oficiales de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Compatibilidad |
|---|---|---|---|---|---|---|
| minillm | 36M | 512 | en | No disponible | `.pt` (PyTorch) | Requiere codigo propio; no compatible con `transformers` |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se aporta informacion sobre modelos comparables de la misma categoria en el material disponible.

## Limitaciones y advertencias

- Solo escribe cuentos infantiles sencillos, y la propia model card advierte que muchos no tienen sentido.
- Las preferencias usadas en DPO proceden de una puntuacion basada en reglas, no de anotadores humanos, y las mismas reglas se usaron para evaluar: una puntuacion mayor no implica una historia mejor.
- Licencia no especificada: se desconoce si el uso comercial esta permitido.
- Los datos de entrenamiento (TinyStories y TinyStoriesInstruct) se publican bajo CDLA-Sharing-1.0, lo que condiciona el uso derivado de los pesos.
- Compatibilidad: los archivos no se pueden cargar con `transformers`; obliga a usar el codigo del autor.
- Sin soporte para tool calling, agentes ni multi-paso, lo que limita su uso en aplicaciones empresariales.
- Ventana de contexto muy corta (512 tokens) y un unico idioma (ingles).
- Riesgo de alucinacion alto y coherencia narrativa limitada incluso dentro del dominio de cuentos.

## Enlaces

- Hugging Face: https://huggingface.co/vasistasaimagam/minillm
- Repositorio de codigo, logs y reporte: https://github.com/tobi6903/Minillm-From-Scratch
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset TinyStoriesInstruct: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
