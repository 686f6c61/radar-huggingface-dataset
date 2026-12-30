# skypro1111/modern-liberta-large-uk-stressor

## Resumen

Modern-LiBERTa-Large Ukrainian Lexical Stress Teacher (v22) es un modelo de clasificacion de tokens basado en `Goader/modern-liberta-large` (arquitectura ModernBERT, 410,1 M de parametros) afinado por el usuario skypro1111 para la prediccion de la posicion del acento lexico en ucraniano. Incluye una cabeza personalizada denominada `VowelStressHead` con `head_dim=384`, disenada para asignar acentos a nivel de caracter sobre las vocales del texto.

El modelo aborda un problema clasico del procesamiento del ucraniano: la desambiguacion de homografos (palabras con la misma grafia pero distinto acento y significado) y la acentuacion correcta en contextos de discurso multi-frase, palabras fuera de vocabulario, neologismos y texto ruidoso. La version v22 se entreno sobre el conjunto limpio `v22_clean` (1.347.914 frases, 14.031 formas unicas de homografos, 42.014 pares contrastivos entre frases y sin fuga de datos), con aumento ALL-CAPS a `p=0.06`.

Es relevante dentro de su nicho porque actua como profesor (teacher) en un ecosistema de modelos de acentuacion ucraniana: se usa con peso 0,65 en un ensemble que alcanza el 99,00 % en UK-StressBench y sirve para destilar modelos compactos orientados a CPU (`lilstressor-uk` y `lilstressor-uk-discdepth`). Sus aplicaciones principales son la sintesis de voz (TTS) con pronunciacion correcta y el procesamiento linguistico en ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza personalizada `VowelStressHead` (`head_dim=384`) |
| Parametros totales | 410.063.362 (410,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona ejecucion en GPU con `bf16`) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 1,6 GB |
| Modelo base | `Goader/modern-liberta-large` |
| Tarea | token-classification (acentuacion lexica) |

## Arquitectura y entrenamiento

El modelo parte de `Goader/modern-liberta-large`, un encoder de la familia ModernBERT con 410,1 M de parametros, y anade una cabeza de clasificacion a nivel de caracter/vocal llamada `VowelStressHead` (`head_dim=384`) que predice la posicion del acento sobre las vocales de cada palabra. Esta formulacion permite tratar la acentuacion como etiquetado de tokens y resolver de forma conjunta palabras ambiguas dentro de su contexto.

El entrenamiento se realizo sobre el dataset `skypro1111/uk-stress-dataset` en su version limpia `v22_clean`: 1.347.914 frases, 14.031 formas unicas de homografos y 42.014 pares contrastivos entre frases, con 0 fugas de datos declaradas y aumento de datos ALL-CAPS con probabilidad 0,06. No se detallan en la informacion disponible el numero total de tokens vistos, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un encoder de clasificacion). El modelo se emplea como profesor principal (peso 0,65) en un ensemble con `roberta-wechsel-large-uk-stressor` (peso 0,35) para la destilacion de modelos compactos.

## Capacidades

- Prediccion de la posicion del acento lexico en palabras ucranianas a nivel de token.
- Desambiguacion de homografos frecuentes y de cola larga (homografos con distinto acento segun el contexto).
- Resolucion de acentos dependientes del discurso entre frases (pares contrastivos entre oraciones).
- Manejo de palabras fuera de vocabulario (OOV), nombres propios, neologismos y slang.
- Robustez ante texto ruidoso o con ruido inyectado.
- Acentuacion de frases cortas y de texto en mayusculas (aumento ALL-CAPS).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ucraniano.

## Casos de uso

- Sintesis de voz (TTS) en ucraniano: el modelo proporciona la posicion del acento por palabra para que el motor TTS pronuncie correctamente homografos y palabras poco frecuentes, mejorando la naturalidad y la inteligibilidad de la voz generada.
- Desambiguacion de homografos en pipelines de texto: en tareas de normalizacion o analisis linguistico se usa para asignar el acento correcto segun el contexto de la frase, algo critico en ucraniano donde el acento cambia el significado.
- Preprocesado para reconocimiento de voz (ASR) y correccion: sirve para enriquecer transcripciones con marcas de acento que alimenten modelos posteriores de pronunciacion o evaluacion.
- Generacion de datos de entrenamiento por destilacion: al ser un modelo profesor, se usa para etiquetar grandes volumenes de texto y entrenar modelos compactos (`lilstressor-uk`) desplegables en CPU.
- Ensembles de alta precision: combinado con `roberta-wechsel-large-uk-stressor` (pesos 0,65/0,35) alcanza el 99,00 % en UK-StressBench, adecuado para evaluaciones o entornos donde prima la exactitud sobre la latencia.
- Investigacion linguistica y creacion de diccionarios acentuados: permite acentuar corpus masivos para estudios de prosodia, lexicografia o ensenanza del ucraniano.
- Procesamiento de texto ruidoso o de redes sociales: su robustez ante ruido (99,16 % en el conjunto de robustez) lo hace util para acentuar texto informal con mayusculas, errores o neologismos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Conjunto | Metrica | Valor |
|---|---|---|
| UK-StressBench v1.0.2 | Composite Score | 98,88 |
| UK-StressBench v1.0.2 | Head Homographs Macro-F1 | 100,00 |
| UK-StressBench v1.0.2 | Longtail Homographs Macro-F1 | 99,27 |
| UK-StressBench v1.0.2 | Short Phrases Accuracy | 100,00 |
| UK-StressBench v1.0.2 | Discourse Cross-Sentence Strict Pair | 94,55 |
| UK-StressBench v1.0.2 | Unambiguous Word Accuracy | 99,96 |
| UK-StressBench v1.0.2 | OOV & Names Accuracy | 99,32 |
| UK-StressBench v1.0.2 | Robustness (Noise) Accuracy | 99,16 |
| UNLP 2025 Ukrainian Word Stress | Official Macro-F1 (Heteronyms) | 82,41 |
| UNLP 2025 Ukrainian Word Stress | Heteronym Accuracy | 94,00 |
| UNLP 2025 Ukrainian Word Stress | Unambiguous Word Accuracy | 99,61 |

El autor indica que v22 mejora en +0,60 pp a `v20_final` en Composite y en +2,43 pp en pares estrictos entre frases, con 151/151 homografos frecuentes correctos (302/302 pares) y 323/323 frases cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,8-1,0 GB en `bf16` para los 410 M de parametros (sin contar overhead de activaciones); en `fp32` aproximadamente 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor indica ejecucion en GPU con `bf16`. Funciona en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es pequeno y no aprovecha GPUs de gran escala.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante con 4 GB o mas).
- Opciones de despliegue: `transformers` (libreria declarada); el ecosistema del autor menciona exportacion ONNX para los modelos destilados, pero para este modelo concreto no se detallan despliegues en vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput: no disponibles para este modelo; los modelos destilados del mismo autor reportan 24,5/12,4 ms en CPU Xeon (1T/4T), pero no aplican a este modelo de 410 M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite UK-StressBench | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `modern-liberta-large-uk-stressor` (v22) | 410,1 M | no disponible | 98,88 % | MIT | Hugging Face |
| `roberta-wechsel-large-uk-stressor` (v22) | 356,7 M | no disponible | 98,44 % | no disponible | Hugging Face |
| Ensemble v22 (0,65 + 0,35) | 766,8 M | no disponible | 99,00 % | MIT (componentes) | Hugging Face |
| `lilstressor-uk` (v22_pure) | 22,61 M | no disponible | 96,37 % | no disponible | Hugging Face / GitHub |
| `lilstressor-uk-discdepth` (12L) | 23,28 M | no disponible | 96,36 % | no disponible | Hugging Face / GitHub |

El modelo v22 lidera en homografos frecuentes (100,00 %) y frases cortas (100,00 %), mientras que `roberta-wechsel-large-uk-stressor` supera en homografos de cola larga (99,58 % frente a 99,27 %) y robustez (100,00 % frente a 99,16 %). Los modelos destilados sacrifican entre 2,5 y 3 puntos de Composite a cambio de un tamano 18 veces menor y ejecucion en CPU.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El modelo solo cubre ucraniano; no es multilingue ni generativo.
- La precision cae notablemente en homografos del conjunto UNLP 2025 (Macro-F1 oficial 82,41), muy por debajo del resto de metricas, lo que indica dificultad en casos de heteronimos complejos.
- El rendimiento en pares estrictos entre frases (94,55 %) es el punto mas debil del conjunto UK-StressBench, por lo que contextos discursivos largos pueden degradar la precision.
- Riesgo de errores en palabras OOV, nombres propios y neologismos (99,32 %), aunque el autor declara buena robustez.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base `Goader/modern-liberta-large`.
- No se dispone de informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones independientes.
- No es adecuado para tareas de generacion, razonamiento o agentes; su uso debe limitarse a etiquetado de acento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Modelo base: https://huggingface.co/Goader/modern-liberta-large
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Benchmark UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
- Modelo profesor complementario: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
- Modelo destilado principal: https://huggingface.co/skypro1111/lilstressor-uk
- Repositorio GitHub de `lilstressor-uk`: https://github.com/skypro1111/lilstressor-uk
- Modelo destilado de investigacion: https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Repositorio GitHub de `lilstressor-uk-discdepth`: https://github.com/skypro1111/lilstressor-uk-discdepth
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/skypro1111/lilstressor-uk
