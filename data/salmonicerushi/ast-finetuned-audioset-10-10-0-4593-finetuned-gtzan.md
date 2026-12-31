# salmonicerushi/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan

## Resumen

`ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan` es un modelo de clasificacion de audio derivado de MIT/ast-finetuned-audioset-10-10-0.4593, un Audio Spectrogram Transformer (AST) preentrenado en AudioSet, afinado por el usuario `salmonicerushi` sobre el conjunto GTZAN (10 generos musicales). El resultado es un clasificador de genero musical en 10 clases con 86,2 millones de parametros de pesos completos y una precision declarada de 0,89 sobre el conjunto de evaluacion.

El modelo resuelve una tarea acotada: etiquetar fragmentos de audio como pertenecientes a uno de los generos de GTZAN (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock). Su relevancia practica es limitada pero util como punto de partida para pipelines de etiquetado musical, prototipos de recomendacion o investigacion academica sobre clasificacion de audio con arquitecturas basadas en transformers de espectrogramas.

El repositorio se genero automaticamente con el `Trainer` de Transformers tras un afinado de 8 epocas; la model card no documenta descripcion del modelo, usos previstos ni limitaciones, y las descargas registradas son 0 con 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST) |
| Parametros totales | 86.196.490 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo; trabaja sobre espectrogramas de longitud fija segun la configuracion de AST) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors en precision completa; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | bsd-3-clause |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

AST es un transformer de vision aplicado a espec­trogramas: la senal de audio se transforma en mel-espectrogramas que se trocean en parches (16x16 por defecto en la implementacion original) y se tratan como una secuencia de tokens visuales. El modelo base `MIT/ast-finetuned-audioset-10-10-0.4593` se preentreno en AudioSet con recorte de 10 segundos y ventana de 10 segundos solapada, y este derivado mantiene esa arquitectura y cabecera de clasificacion reajustada a 10 clases.

El afinado sobre GTZAN se realizo con AdamW fused (betas 0,9 y 0,999, epsilon 1e-8), learning rate 5e-5, scheduler lineal con warmup ratio 0,1, batch de entrenamiento y evaluacion de 8, semilla 42, 8 epocas y precision mixta nativa (AMP). El entrenamiento recorrio 904 pasos (113 pasos por epoca) y la perdida de entrenamiento bajo de 0,8333 a 0,0002, mientras la perdida de validacion oscilo entre 0,4032 y 0,7694, lo que sugiere cierto sobreajuste en las ultimas epocas sin mejora clara de precision (0,88 en la epoca 6, 0,89 en las epocas 7 y 8). No se documenta uso de RLHF, DPO ni tecnicas de aumento de datos. Versiones declaradas: Transformers 4.57.6, PyTorch 2.14.1+cu130, Datasets 3.6.0 y Tokenizers 0.22.2.

## Capacidades

- Clasificacion de audio en 10 generos musicales del corpus GTZAN.
- Generacion de logits por clase mediante la cabecera `AutoModelForAudioClassification` de Transformers, apta para `pipeline("audio-classification")`.
- Extraccion de representaciones intermedias del encoder para tareas posteriores (embeddings de audio) si se usa sin la cabecera.
- Compatible con el ecosistema `transformers` y con endpoints de inferencia del Hub (`endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision ni audio-speech en sentido estricto (no es un modelo ASR).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Etiquetado automatico de catalogos musicales: clasificar pistas de 30 segundos en uno de los 10 generos de GTZAN para poblar metadatos en una base de datos de musica; el modelo consume espectrogramas y devuelve una etiqueta con distribucion de probabilidad.
- Prototipado de sistemas de recomendacion: usar las probabilidades por genero como caracteristicas de perfilado de usuario en un motor de recomendacion sencillo, antes de invertir en modelos mas grandes.
- Investigacion academica sobre clasificacion de audio: servir como linea base reproducible para comparar tecnicas de aumento de datos, congelacion de capas o fine-tuning parcial sobre GTZAN.
- Control de calidad de datasets: detectar etiquetas mal asignadas en un corpus musical propio comparando la etiqueta manual con la prediccion del modelo.
- Filtrado de contenido en plataformas de streaming: separar generos para aplicar reglas de curaduria o listas editoriales, siempre con revision humana por la tasa de error.
- Educacion y demostraciones: ejemplo didactico de fine-tuning con `Trainer` sobre un modelo de audio preentrenado, util en cursos de deep learning aplicado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| GTZAN (marsyas/gtzan) | train | Accuracy | 0,89 |

Evolucion durante el entrenamiento segun la model card:

| Epoca | Paso | Perdida de entrenamiento | Perdida de validacion | Precision |
|---:|---:|---:|---:|---:|
| 1 | 113 | 0,8333 | 0,4926 | 0,82 |
| 2 | 226 | 0,2846 | 0,7694 | 0,79 |
| 3 | 339 | 0,0666 | 0,4735 | 0,85 |
| 4 | 452 | 0,0121 | 0,4459 | 0,86 |
| 5 | 565 | 0,0052 | 0,6363 | 0,87 |
| 6 | 678 | 0,0047 | 0,4910 | 0,88 |
| 7 | 791 | 0,0034 | 0,4058 | 0,89 |
| 8 | 904 | 0,0002 | 0,4032 | 0,89 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; esos benchmarks no aplican a un modelo de clasificacion de audio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,35 GB de pesos (86,2 M de parametros) mas el buffer de activaciones del espectrograma, por lo que cabe holgadamente en cualquier GPU de consumo; en FP16 el peso baja a unos 0,17 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GB de VRAM (GTX 1050, RTX 3050 en adelante) es suficiente; para procesado por lotes en servidor, A100, H100, L4 o T4 son opciones sobredimensionadas pero validas.
- Cabe en GPU de consumo: si, incluidas GTX serie 10, RTX 20/30/40 y las integradas con al menos 4 GB de memoria compartida.
- Opciones de despliegue: `transformers` con `pipeline("audio-classification")`, servidores de inferencia de Hugging Face (endpoints compatibles), TorchServe o cualquier servidor que cargue safetensors; no se documentan conversiones a ONNX, GGUF ni soporte en llama.cpp u Ollama (estas herramientas no aplican a un AST sin adaptacion).
- Latencia y throughput: no disponibles; al ser un modelo de 86 M de parametros sobre espectrogramas de 10 segundos, se espera inferencia del orden de decenas de milisegundos por muestra en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Precision en GTZAN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `salmonicerushi/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan` | 86,2 M | Clasificacion de genero (10 clases) | 0,89 (declarada) | BSD-3-Clause | Hugging Face, 0 descargas |
| `MIT/ast-finetuned-audioset-10-10-0.4593` | ~87 M | Clasificacion de eventos de audio (AudioSet, 527 clases) | no aplica (otra tarea y otro dataset) | BSD-3-Clause | Hugging Face, ampliamente usado |
| Otros fine-tunings de AST sobre GTZAN presentes en el Hub | ~86-87 M | Clasificacion de genero | no disponible en esta ficha | variadas (BSD-3-Clause en la mayoria de derivados de MIT) | Hugging Face |

No se dispone de datos verificados de modelos comparables alternativos (por ejemplo, clasificadores CNN clasicos como VGGish o PANNs) en la informacion proporcionada, por lo que la comparativa se limita a los derivados directos de AST.

## Limitaciones y advertencias

- Model card practicamente vacia: el autor no documenta descripcion, usos previstos ni limitaciones; las secciones correspondientes dicen "More information needed".
- La metrica de precision (0,89) figura como no verificada (`verified: false`) y se evaluo sobre el split `train` de GTZAN segun el model-index, lo que impide confirmar que la cifra corresponda a una particion de evaluacion independiente y aumenta el riesgo de sobreajuste.
- GTZAN es un dataset pequeno (1000 pistas de 30 segundos, 100 por genero) con problemas conocidos de duplicados, artefactos y etiquetas ruidosas; los modelos afinados sobre el suelen generalizar mal fuera de ese corpus.
- El modelo distingue exclusivamente las 10 clases de GTZAN; cualquier audio fuera de ese espacio (voz, sonidos ambientales, generos no representados) se forzara a una de las 10 etiquetas con confianza potencialmente alta.
- La perdida de entrenamiento cae a 0,0002 mientras la de validacion se estabiliza alrededor de 0,40, lo que indica sobreajuste y sugiere que las epocas finales no aportan generalizacion.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso, pero conviene revisar tambien las condiciones de AudioSet y GTZAN para los datos subyacentes.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en produccion ni de validacion independiente por la comunidad.
- No se documenta el tamano de ventana de audio exacto ni los parametros de preprocesado (frecuencia de muestreo, numero de mel bins), por lo que la reproducibilidad depende de heredar la configuracion de MIT/ast-finetuned-audioset-10-10-0.4593.
- Uso en produccion: no apto como unico criterio de decision en sistemas de moderacion o curaduria sin revision humana; recomendable como modelo de linea base o primera fase de filtrado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/salmonicerushi/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN en el Hub: https://huggingface.co/datasets/marsyas/gtzan
- Paper original de AST (Yuan Gong et al., Interspeech 2021): https://arxiv.org/abs/2104.01778
- Repositorio oficial de AST: https://github.com/YuanGongND/ast
