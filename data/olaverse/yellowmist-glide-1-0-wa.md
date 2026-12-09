# olaverse/YellowMIST-Glide-1.0-WA

## Resumen

YellowMIST-Glide-1.0-WA es un modelo de prediccion de la siguiente palabra (autocompletado) disenado especificamente para teclados y cajas de texto en dispositivos, orientado a lenguas africanas occidentales que los teclados de movil suelen atender mal. Lo desarrolla Olaverse Labs y forma parte de la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escritura; esta variante corresponde a `latn-africa-west` y cubre 25 idiomas. Es relevante porque aborda un nicho desatendido por los grandes modelos: autocompletado ligero, multilingue y ejecutable en el propio dispositivo sin conexion.

Tecnicamente es un decoder estilo GPT-2 con 8 capas, dimension 320, 5 cabezas de atencion y una longitud de contexto de 512 tokens. Con unos 15,16 millones de parametros, se distribuye como ONNX int8 de aproximadamente 20 MB y ofrece una latencia de unos 20 ms por sugerencia. El modelo no esta pensado para generacion libre de texto, sino para completar palabras y predecir el siguiente token con un sesgo claro hacia la utilidad practica en teclados.

El modelo se ha movido al repositorio `olaverse/YellowMIST-Glide-1.0` (carpeta `WA/`), y este repositorio se mantiene por compatibilidad con versiones antiguas de la libreria `yellowmist`. Para la mayoria de idiomas ya existe una version mas reciente, `olaverse/YellowMIST-Glide-1.1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX), checkpoint PyTorch |
| Idiomas soportados | 25: bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.onnx`), PyTorch (`next.pt`), tokenizer JSON |
| Capas | 8 |
| Dimension del modelo | 320 |
| Cabezas de atencion | 5 |
| Vocabulario | 16.384 tokens (BPE byte-level) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion, con un contexto maximo de 512 tokens. El tokenizador es un BPE byte-level con un vocabulario de 16.384 tokens. El modelo se condiciona mediante un token de idioma que se antepone al texto ya escrito (por ejemplo, `yor_Latn`), lo que permite que un unico conjunto de pesos atienda los 25 idiomas del grupo. La salida son logits sobre el vocabulario, de los que se toma la ultima posicion para predecir el siguiente token.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que la libreria `yellowmist` complementa al modelo con una busqueda en haz sobre las piezas que componen la palabra a medio escribir, una lista de palabras de respaldo (`bigram/<label>.tsv.gz`) y ajustes de calibracion por idioma (`calibration.json`). Tambien se ofrece un cuaderno de fine-tuning para continuar el preentrenamiento y ajustar el modelo a texto propio.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado en teclados y cajas de texto.
- Finalizacion de palabras a medio escribir mediante busqueda en haz sobre las piezas del tokenizador.
- Generacion de texto a nivel de token (logits sobre vocabulario), aunque no esta optimizado para generacion libre.
- Soporte multilingue para 25 lenguas africanas occidentales en escritura latina, con token de idioma explicito.
- Ejecucion en dispositivo (on-device) mediante ONNX Runtime en CPU.
- Control de "eagerness" (0-1) para mostrar mas o menos sugerencias segun la confianza calibrada.
- Fallback a lista de palabras y bigramas cuando el modelo no alcanza el umbral de confianza.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Teclados moviles para lenguas africanas occidentales: el modelo se integra en el teclado para sugerir la siguiente palabra en idiomas como yoruba, hausa o ibo, donde los teclados comerciales ofrecen poca cobertura; sus 20 MB y 20 ms de latencia lo hacen viable en dispositivo.
- Autocompletado en cajas de texto de aplicaciones: integrado via la libreria `yellowmist`, completa palabras a medio escribir y ofrece sugerencias con un control de eagerness ajustable por idioma.
- Aplicaciones sin conexion: al ejecutarse con ONNX Runtime en CPU y pesar unos 20 MB en int8, funciona en entornos sin red o con conectividad limitada.
- Correccion y aceleracion de escritura en dispositivos de gama baja: la huella de memoria reducida permite desplegarlo en moviles y equipos con recursos limitados.
- Procesamiento de texto en lenguas de bajos recursos: sirve como componente de normalizacion o asistencia de escritura en pipelines de datos para idiomas como fon, tiv o kri.
- Investigacion y fine-tuning: el checkpoint PyTorch (`next.pt`) y el cuaderno de ajuste permiten adaptar el modelo a vocabulario o dominios especificos de una comunidad linguistica.
- Evaluacion comparativa de autocompletado: el arnes YellowMIST-Bench permite medir el ahorro de pulsaciones frente a una linea base de bigramas.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (pista de siguiente palabra) sobre texto reservado. "Default" es Glide con umbral fijo de 0,4; "calibrado" son los ajustes de `calibration.json`; "bigram" es la linea base de lista de palabras mas bigramas. Se mide el porcentaje de pulsaciones ahorradas con Tab.

| Idioma | Default ahorrado | Calibrado ahorrado | Calibrado correcto | Bigram ahorrado | Uso |
|---|---|---|---|---|---|
| eng_Latn | 31,9% | 35,5% | 55,2% | 3,6% | glide + fallback bigram |
| hau_Latn | 10,3% | 11,9% | 43,2% | 1,9% | glide + fallback bigram |
| yor_Latn | 2,5% | 4,3% | 45,1% | 1,9% | glide + fallback bigram |
| ibo_Latn | 3,2% | 4,4% | 46,9% | 1,5% | glide + fallback bigram |
| ewe_Latn | 2,1% | 3,8% | 44,0% | 1,5% | glide + fallback bigram |
| kab_Latn | 0,6% | 0,7% | 38,2% | 0,4% | solo glide |
| wol_Latn | 0,3% | 2,3% | 39,7% | 1,7% | glide + fallback bigram |
| tiv_Latn | 0,2% | 0,5% | 19,7% | 0,2% | glide + fallback bigram |
| kea_Latn | 0,2% | 0,4% | 38,1% | 0,9% | solo glide |
| fon_Latn | 0,2% | 0,7% | 23,2% | 0,3% | glide + fallback bigram |
| nzi_Latn | 0,1% | 1,5% | 27,1% | 1,1% | glide + fallback bigram |
| pcm_Latn | 0,8% | 2,9% | 42,0% | 1,6% | glide + fallback bigram |
| twi_Latn | 1,0% | 1,7% | 52,5% | 1,1% | solo glide |
| bam_Latn | 1,2% | 2,2% | 49,5% | 1,2% | glide + fallback bigram |
| kri_Latn | 0,1% | 0,4% | 12,9% | 0,2% | glide + fallback bigram |
| dag_Latn | 1,0% | 2,7% | 34,6% | 1,5% | glide + fallback bigram |
| mos_Latn | 0,3% | 0,8% | 15,9% | 0,2% | glide + fallback bigram |
| fuf_Latn | 0,6% | 0,9% | 36,0% | 0,9% | glide + fallback bigram |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo corre en CPU con ONNX Runtime y ocupa unos 20 MB en int8 y algo mas en fp32 (del orden de decenas de MB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU moderna (A100, H100, RTX 4090) lo ejecutaria con holgura, pero no es su objetivo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (CPU), libreria `yellowmist` (Python y npm), uso directo del tokenizer y sesion ONNX.
- Latencia estimada: unos 20 ms por sugerencia en dispositivo, segun la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-WA | 15,16 M | 512 | Autocompletado multilingue africano on-device | Apache 2.0 | Hugging Face (ONNX, PyTorch) |
| YellowMIST-Glide-1.1 | no disponible | no disponible | Version mas reciente de la familia Glide | no disponible en la informacion | Hugging Face |
| Linea base bigram (YellowMIST-Bench) | no aplica | no aplica | Lista de palabras + bigramas | no disponible | Incluida como fallback |

No se dispone en la informacion proporcionada de otros modelos comparables de autocompletado on-device para estas lenguas con especificaciones detalladas.

## Limitaciones y advertencias

- Modelo de muy baja capacidad (15 M de parametros): no es adecuado para generacion libre de texto, razonamiento, codigo ni matematicas.
- Rendimiento desigual por idioma: el ahorro calibrado va del 35,5% en ingles al 0,4% en kri o kea, y la tasa de acierto calibrada cae al 12,9% en kri o al 15,9% en mos.
- Riesgo de sugerencias poco fiables en lenguas con pocos datos de entrenamiento; la libreria mitiga esto con umbrales de confianza y fallback a bigramas.
- Contexto limitado a 512 tokens, suficiente para autocompletado pero no para documentos largos.
- No se documentan sesgos especificos, pero al entrenarse en textos web y de Wikipedia puede reflejar sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento, no detalladas.
- El repositorio esta marcado como movido; para nuevas integraciones debe usarse `olaverse/YellowMIST-Glide-1.0` (carpeta `WA/`) o la version 1.1.
- No soporta tool calling, agentes, vision ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-WA
- Repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0
- Carpeta WA del repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0/tree/main/WA
- Version 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
