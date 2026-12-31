# zapops/postagbodo

## Resumen
`zapops/postagbodo` es un repositorio con tres modelos de etiquetado morfosintactico (POS tagging) para la lengua bodo escrita en alfabeto devanagari, etiqueta de idioma ISO `brx`. El autor es `zapops` y cada variante asigna una de 35 etiquetas a cada token de una frase de entrada. Los modelos se entrenaron sobre 25.133 frases del corpus limpio `alayaran/bodo-pos-conll` y se evaluaron sobre 2.967 frases (39.139 tokens) pre-tokenizadas de validacion.

Las tres variantes comparten tarea pero difieren en arquitectura: una basada en XLM-RoBERTa base, otra que anade sobre XLM-RoBERTa una capa BiLSTM-CRF y una tercera chars-based con BiLSTM-CRF y vectores FastText. Las dos variantes neuronales de tipo transformer parten de `FacebookAI/xlm-roberta-base` y alcanzan precision de validacion de ~81,8 %, con macro F1 en torno a 52,8 %, lo que indica un desequilibrio fuerte entre clases frecuentes y etiquetas raras.

El interes actual es que se trata de un recurso especifico para una lengua de bajos recursos del noreste de la India, con un baseline reproducible y tres alternativas comparables sobre el mismo conjunto de evaluacion. El repo ocupa 3,5 GB y los pesos estan en `safetensors`, con codigo de inferencia incluido en cada carpeta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Tres variantes: XLM-RoBERTa base; XLM-RoBERTa base + BiLSTM-CRF; Char-BiLSTM-CRF con FastText |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de texto acotada por tokenizador de XLM-RoBERTa en las variantes transformer) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bodo (`brx`), en escritura devanagari |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (PyTorch) |
| Tarea / pipeline | `token-classification` (POS tagging, 35 etiquetas) |
| Dataset de entrenamiento | `alayaran/bodo-pos-conll` (25.133 frases) |
| Conjunto de evaluacion | 2.967 frases, 39.139 tokens pre-tokenizados |
| Repositorio | 3,5 GB, tres carpetas (`xlm`, `xlm-crf`, `char-crf`) |

## Arquitectura y entrenamiento
Las tres variantes se entrenaron sobre 25.133 frases del corpus limpio `alayaran/bodo-pos-conll`, con etiquetas POS en 35 clases. La variante `xlm` parte de XLM-RoBERTa base y realiza clasificacion token a token con una cabeza sobre las representaciones del encoder. La variante `xlm-crf` anade una capa BiLSTM seguida de una CRF para modelar dependencias entre etiquetas consecutivas. La variante `char-crf` es un modelo puramente de caracteres (Char-BiLSTM-CRF) inicializado con vectores FastText aprendidos sobre el texto de entrenamiento y sobre `IndicCorpV2 Bodo`.

La seleccion de la mejor epoca se hizo por precision de validacion, usando macro F1 como criterio de desempate. No se detalla en la informacion proporcionada si hubo tecnicas de regularizacion especificas, data augmentation, fine-tuning por etapas, RLHF/DPO ni preentrenamiento adicional especifico para bodo. El conjunto de validacion esta pre-tokenizado, de modo que el rendimiento sobre texto crudo depende de la tokenizacion aplicada en inferencia, segun advierte el propio autor.

## Capacidades
- Etiquetado morfosintactico (POS tagging) token a token para bodo en devanagari, con un inventario de 35 etiquetas.
- Clasificacion a nivel de token mediante pipeline `token-classification` de `transformers`.
- Inferencia local con codigo propio incluido en cada carpeta (`from bodo import Predictor`).
- Tres variantes comparables que permiten elegir entre encoder transformer puro, transformer con CRF y modelo basado en caracteres.
- Soporte de palabras no vistas en entrenamiento mediante preentrenamiento multilingue (XLM-RoBERTa) o subwords de caracteres + FastText.
- No dispone de tool calling, function calling, modo razonamiento, vision, audio ni capacidades de generacion de texto libre.
- No dispone de soporte multilingue generico: las etiquetas y los datos de entrenamiento son solo de bodo.

## Casos de uso
- Anotacion morfosintactica de corpus de bodo: el modelo etiqueta cada token con una de las 35 categorias POS, lo que permite automatizar parte del trabajo de anotacion de corpus linguisticos y reducir la carga manual.
- Lingustica computacional y estudio de una lengua de bajos recursos: proporciona un baseline reproducible con division de validacion documentada (2.967 frases) para comparar experimentos sobre bodo.
- Construccion de analizadores sintacticos posteriores: las etiquetas POS son la entrada tipica de parsers y chunkers; el modelo sirve como primera etapa del pipeline.
- Busqueda y recuperacion sobre corpus en bodo: las etiquetas POS permiten filtrar o ponderar por categoria gramatical (sustantivos, verbos, nombres propios) en indices de texto.
- Sistemas de formacion y ensenanza de la lengua: la salida de etiquetas permite generar ejercicios de identificacion de categorias gramaticales o resaltar errores de uso en textos de alumnos.
- Preservacion y digitalizacion de documentacion en bodo: procesamiento automatizado de textos administrativos, educativos o literarios en devanagari para enriquecerlos con metadatos linguisticos.
- Evaluacion comparativa de arquitecturas sobre lenguas de bajos recursos: el repo ofrece tres disenos (transformer, transformer+CRF, char+FastText) entrenados sobre los mismos datos con el mismo protocolo, lo que es util como referencia metodologica.

## Benchmarks y rendimiento
Datos de validacion publicados en la model card del autor (2.967 frases pre-tokenizadas, 39.139 tokens):

| Modelo | Precision de validacion | Macro F1 | Precision en palabras no vistas |
|---|---:|---:|---:|
| `xlm` (XLM-RoBERTa base) | 81,82 % | 52,83 % | 69,57 % |
| `xlm-crf` (XLM-RoBERTa + BiLSTM-CRF) | 81,72 % | 52,86 % | 69,78 % |
| `char-crf` (Char-BiLSTM-CRF + FastText) | 81,66 % | 48,00 % | 66,85 % |

Las tres variantes tienen una precision global muy similar (en torno al 81,7-81,8 %), mientras que la macro F1 se situa entre 48 y 53 puntos, lo que refleja que las etiquetas frecuentes dominan las metricas agregadas. No hay comparaciones publicadas en la informacion disponible frente a modelos externos (por ejemplo, otros sistemas POS para bodo). No se han publicado resultados de benchmarks estandarizados como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware
- Los modelos transformer parten de XLM-RoBERTa base (encode de ~278 M de parametros en la configuracion estandar de XLM-R), por lo que la inferencia en FP32 requiere del orden de 1-1,5 GB de VRAM y en FP16 o BF16 aproximadamente 0,6-1 GB. Esta cifra es orientativa: el autor no publica requisitos de hardware.
- Cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) puede ejecutar las variantes transformer para inferencia. En CPU tambien es viable para procesado por lotes.
- La variante `char-crf` es aun mas ligera y no necesita GPU, aunque depende de la carga de vectores FastText para bodo incluidos en el repo.
- El repo completo ocupa 3,5 GB en disco, lo que incluye los pesos de las tres variantes y los vectores FastText; solo es necesario descargar la carpeta de la variante que se vaya a usar.
- El autor proporciona un script de inferencia local (`bodo.py`) que importa con `Predictor(".")`, probado con Python 3.11, PyTorch, `safetensors` y `transformers` 4.57.6.
- No hay informacion sobre integracion con vLLM, llama.cpp, Ollama o TGI: al ser un modelo de clasificacion de tokens y no generativo, los servidores de texto libre no son directamente aplicables. La integracion natural es un pipeline de `transformers` (`token-classification`).
- Latencia y throughput no disponibles. El modelo del que parten (XLM-R base) es del orden de decenas de milisegundos por lote pequeno en GPU consumer, pero es una estimacion, no un dato publicado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Precision validacion | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `zapops/postagbodo` (xlm) | ~278 M (base XLM-R) | no disponible | 81,82 % | 52,83 % | no disponible | Hugging Face, repo publico |
| `zapops/postagbodo` (xlm-crf) | no disponible | no disponible | 81,72 % | 52,86 % | no disponible | Hugging Face, repo publico |
| `zapops/postagbodo` (char-crf) | no disponible | no disponible | 81,66 % | 48,00 % | no disponible | Hugging Face, repo publico |

No se dispone de informacion sobre otros modelos POS especificos para bodo publicados en Hugging Face que permitan una comparativa externa. Los tres modelos del repo sirven como comparacion interna: `xlm-crf` es el mejor en macro F1 y en palabras no vistas; `xlm` es el mejor en precision absoluta; `char-crf` es el mas ligero pero pierde ~4,8 puntos de macro F1 frente a los transformer.

## Limitaciones y advertencias
- La macro F1 es baja (48-53 %) pese a la precision global de ~81,8 %, porque las etiquetas frecuentes dominan y algunas etiquetas son raras, segun advierte el propio autor.
- La evaluacion se hizo sobre texto pre-tokenizado; el rendimiento sobre texto crudo depende del tokenizador y puede degradarse.
- La cobertura de idioma es exclusivamente bodo en devanagari: no se espera un buen rendimiento sobre texto en alfabeto latino ni sobre otras lenguas.
- La precision en palabras no vistas cae a 66-70 %, lo que afecta a entidades, neologismos y nombres propios.
- La licencia no esta declarada en la model card ni en los metadatos del repo, por lo que no se puede verificar permisos de uso comercial o redistribution.
- El repo es reciente (creado el 28 de diciembre de 2026) y tiene 0 descargas y 1 like, lo que dificulta verificar su comportamiento en produccion.
- El autor recomienda revisar el codigo de inferencia incluido antes de importarlo; no procede de un paquete publicado en PyPI.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus acotado el modelo heredara los sesgos de dicha anotacion.
- Riesgo de sobreajuste al esquema de etiquetas del corpus `alayaran/bodo-pos-conll`: las 35 etiquetas siguen dicho inventario y no se puede asumir compatibilidad con otros esquemas POS (por ejemplo, UD).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zapops/postagbodo
- Carpeta XLM-RoBERTa base: https://huggingface.co/zapops/postagbodo/tree/main/xlm
- Carpeta XLM-RoBERTa + BiLSTM-CRF: https://huggingface.co/zapops/postagbodo/tree/main/xlm-crf
- Carpeta Char-BiLSTM-CRF: https://huggingface.co/zapops/postagbodo/tree/main/char-crf
- Dataset de entrenamiento: https://huggingface.co/datasets/alayaran/bodo-pos-conll
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- IndicCorpV2 (corpus de bodo para FastText): https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
