# Pelarus/umay-100m

## Resumen

UMAY 100M es un modelo de lenguaje causal (decoder-only Transformer) de aproximadamente 100 millones de parámetros entrenado desde cero para turco por el desarrollador Pelarus. No utiliza pesos preentrenados ni vocabulario de terceros: tanto la arquitectura como el tokenizador BPE (29.584 piezas) y el bucle de entrenamiento se escribieron específicamente para este proyecto, con código publicado en GitHub.

El checkpoint disponible corresponde al paso 62.500 de la primera época (960 millones de tokens de un total previsto de 1.000 millones), con una pérdida de validación mixta de 3,196 nats/token. Es un modelo base sin ajuste por instrucciones (SFT), orientado a investigación y experimentación con modelos pequeños en turco, no a producción. Su relevancia radica en ser un ejercicio reproducible de entrenamiento desde cero en un único GPU NVIDIA L4 de Google Colab, con documentación detallada de datos, hiperparámetros y curvas de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: 8 capas, 14 cabezas, dimensión oculta 896, FF 3.264, GELU, pre-LayerNorm, embeddings posicionales aprendidos |
| Parametros totales | 100.000.000 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; el autor no documenta cuantizaciones) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 (los pesos; las condiciones de atribución de las fuentes de datos siguen vigentes) |
| Formato de pesos | safetensors (fp32, 400 MB), solo pesos; no usa clases de `transformers` |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only clásico de 8 capas con 14 cabezas de atención, dimensión oculta de 896 y capa feed-forward de 3.264 unidades con activación GELU, normalización pre-LayerNorm y embeddings posicionales aprendidos. El vocabulario es un BPE propio de 29.584 piezas entrenado sobre texto turco, con el token de fin de documento en el índice 0. Los embeddings de entrada y salida están atados (compartidos), lo que explica que el recuento total sea de 100 millones de parámetros.

El entrenamiento se realizó sobre 1.000 millones de tokens de entrenamiento y 4,8 millones de validación, con una distribución aproximada de web (FineWeb-2 turco) 41 %, conversación e instrucciones 20 %, textos de conocimiento (Wikipedia, DergiPark) 19 %, novela 13 %, relatos 7 % y cuentos, poesía y ensayo menos del 1 %. Se usó AdamW con AMP en fp16, clipping de gradientes, tasa de aprendizaje con decaimiento de raíz cuadrada inversa y lotes de 15 × 1.024 tokens por paso, a 2,61 pasos/s (unos 40.000 tokens/s) en una única NVIDIA L4 de Google Colab, con una época completa de unas 7 horas. La validación se ejecutó cada 500 pasos. En el paso 62.500 la pérdida de entrenamiento (3,24) está cerca de la de validación (3,196), sin señales claras de sobreajuste, y la tasa de repetición de 4-gramas en ejemplos de conversación es del 15,4 %. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto en turco en modo continuación y en formato de chat simple (`Kullanıcı: ...\nUMAY:`).
- Modelo base de preentrenamiento: no tiene ajuste por instrucciones, por lo que no sigue instrucciones de forma fiable.
- Capacidad limitada de respuesta a preguntas factuales simples, con errores frecuentes según el propio autor.
- Generación de texto creativo breve (cuentos, relatos, poemas) a partir de un prefijo.
- Muestreo configurable: temperatura 0,8 y top-k 40 por defecto en el script de ejemplo.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.
- Multilingüismo: solo turco; el vocabulario y los datos están orientados a `tr`.

## Casos de uso

- Investigación y docencia sobre entrenamiento desde cero: el repositorio incluye el bucle de entrenamiento, el tokenizador y las curvas de validación, lo que permite reproducir o modificar el pipeline en un GPU de gama media (L4 o similar) en menos de una jornada.
- Experimentos de tokenización en turco: el BPE de 29.584 piezas entrenado específicamente sobre turco sirve para comparar tasas de compresión y comportamiento morfológico frente a tokenizadores multilingües.
- Generación de texto creativo de dominio acotado: con prefijos bien elegidos puede producir relatos breves o continuaciones de cuentos, útil como banco de pruebas de decodificación (temperatura, top-k, penalizaciones de repetición).
- Estudio de repetición y alucinación en modelos pequeños: la tasa de 4-gramas repetidos (15,4 %) y las pérdidas por dominio publicadas permiten medir el efecto de cambios en datos o hiperparámetros.
- Base para ajuste fino posterior (SFT/DPO): al ser un checkpoint base con licencia Apache-2.0 y pesos en safetensors, se puede partir de él para experimentos de ajuste por instrucciones en turco con datasets propios.
- Evaluación de despliegue en CPU: con 100 millones de parámetros en fp32 (400 MB) es viable ejecutarlo en CPU para pruebas de latencia y prototipos de integración sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta pérdidas de validación por dominio en el paso 62.500:

| Dominio | Pérdida (nat/token) |
|---|---|
| Wikipedia | 3,176 |
| Wikipedia antigua | 3,304 |
| Conversación | 2,989 |
| Conversación extra | 2,914 |
| Conversación nueva | 2,424 |
| Texto extra | 3,718 |
| Mixta | 3,196 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 para los pesos, más overhead de activaciones y KV cache; en la práctica cabe en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU; el autor entrenó en una NVIDIA L4 de Google Colab.
- Cabe holgadamente en GPU consumer y en CPU; el script `uret.py` admite `cpu` o `cuda`.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI de forma directa; el autor proporciona `model.py` y `uret.py` con dependencias de `torch`, `tokenizers`, `safetensors` y `huggingface_hub`.
- Latencia y throughput: no se documentan cifras de inferencia; en entrenamiento se reportan 2,61 pasos/s y unos 40.000 tokens/s en una L4.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables (benchmarks) para este modelo ni de alternativas evaluadas en las mismas condiciones en la información proporcionada. A modo orientativo por tamaño y enfoque:

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UMAY 100M | 100 M | 1.024 | Turco | Apache-2.0 | Hugging Face + GitHub |
| Modelos tipo GPT-2 small | ~124 M | 1.024 | Inglés | MIT | Hugging Face |
| Modelos tipo TinyLlama | ~1,1 B | 2.048 | Multilingüe | Apache-2.0 | Hugging Face |

La comparación de rendimiento entre ellos no está disponible en la información consultada.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento sin SFT: no sigue instrucciones de forma fiable y produce errores factuales con frecuencia.
- Riesgo alto de repetición y bucles en la generación (tasa de 4-gramas repetidos del 15,4 % en conversación).
- Parte de los datos son traducciones o sintéticos; por ejemplo, los cuentos traducidos de TinyStories pueden introducir nombres en inglés como "Lily".
- Una de las fuentes de novelas lleva etiqueta de contenido adulto; los filtros por palabras clave no garantizan contenido seguro y los filtros de datos personales son limitados.
- Puede generar texto sesgado, incorrecto o inapropiado; el contenido producido no debe usarse sin verificación.
- Contexto muy corto (1.024 tokens) y soporte exclusivo de turco.
- Licencia Apache-2.0 para los pesos, pero las condiciones de atribución de las fuentes de datos siguen siendo aplicables.
- El checkpoint publicado es intermedio (paso 62.500); el autor indica que el checkpoint final se añadirá más adelante.

## Enlaces

- Hugging Face: https://huggingface.co/Pelarus/umay-100m
- Repositorio GitHub (código y proceso de entrenamiento): https://github.com/Pelarus/umay-llm
