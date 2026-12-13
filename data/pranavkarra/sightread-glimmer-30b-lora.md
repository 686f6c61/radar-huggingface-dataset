# pranavkarra/sightread-glimmer-30b-lora

## Resumen

ScoreLens es un adaptador LoRA de investigación desarrollado por pranavkarra sobre el modelo multimodal Muse-Glimmer-30B. Su propósito es la lectura óptica de partituras musicales (optical music recognition, OMR): recibe la imagen de un pentagrama doble recortado de piano y genera MusicXML linealizado (LMX), que después puede verificarse y convertirse a MIDI para su reproducción. El modelo aborda un problema clásico de la transcripción musical, donde un solo pulso omitido desplaza todas las notas posteriores y arruina la interpretación.

El adaptador se entrenó con 10.926 filas durante una época (683 pasos) sobre un único B200 de Modal en 2 horas y 26 minutos, con LoRA de rango 64 y alpha 128 aplicado a siete proyecciones de cada una de las 52 capas de lenguaje y a tres capas de proyección visual. La relevancia actual reside en que demuestra que un adaptador de bajo coste sobre un VLM de 30B puede multiplicar por casi 30 la F1 de eventos de nota respecto al modelo base en escaneos no vistos (de 0.0235 a 0.6798).

Es un checkpoint de investigación: los datos de entrenamiento están retenidos a la espera de verificar los derechos de redistribución de las ediciones de partituras, y los resultados proceden de una única evaluación por modelo. La licencia del adaptador es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre un transformer multimodal (Muse-Glimmer-30B); vision encoder más 52 capas de lenguaje |
| Parametros totales | No disponible (adaptador de 0.8 GB en BF16; el modelo base es de 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (evaluación con hasta 1.536 tokens generados) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_config.json` y `adapter_model.safetensors`, 734 tensores BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 128 y dropout 0.05, inyectado en siete proyecciones de cada una de las 52 capas de lenguaje del modelo base y en tres capas de proyección del codificador visual. El entrenamiento utilizó el pipeline nativo Halo VLM SFT con 10.926 filas, una época, 683 pasos y un batch efectivo de 16, sobre un único B200 durante 2 h 26 min. El checkpoint seleccionado es `checkpoint-683`, elegido sobre 20 obras de desarrollo reservadas. El conjunto de entrenamiento incluye 1.500 ejemplos de GrandStaff con distorsiones sintéticas.

La innovación principal no está en la arquitectura, sino en la formulación de la tarea: salida de MusicXML linealizado (LMX) en lugar de notación simbólica intermedia, con un verificador posterior que comprueba la transcripción y la convierte a MIDI. El SHA-256 del adaptador es `30748e8a3626ad6e6d0e992381e714a0e49bf45d9a260b9fa906f7fd455bfbe2` y la receta de entrenamiento está en `sightread/configs/gate2_sft_vlm.yaml`.

## Capacidades

- Lectura óptica de partituras: transcribe un pentagrama doble de piano recortado a MusicXML linealizado.
- Generación de notas con tono, onset y duración, fusionando ligaduras.
- Conversión a MIDI mediante el verificador incluido para escucha y validación.
- Capacidades heredadas del modelo base multimodal: respuesta a preguntas sobre documentos (DocVQA) y razonamiento matemático (GSM8K), aunque el adaptador degrada ligeramente esta última.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio adicionales: no disponible.

## Casos de uso

- Digitalización de archivos de partituras: escanear pentagramas de piano y obtener MusicXML editable para su publicación o archivo, aprovechando la F1 media de 0.6798 en escaneos no vistos.
- Corrección y edición musical asistida: el verificador detecta medidas y compases mal transcritos antes de la interpretación, lo que permite revisar compases concretos en lugar de reescribir la pieza entera.
- Generación de MIDI para preescucha: convertir la transcripción en audio MIDI para que compositores e intérpretes comparen rápidamente con la partitura original.
- Investigación en OMR: servir de referencia reproducible con el script `sightread/reproduce.sh`, que evalúa base y adaptador sobre los mismos 32 sistemas.
- Creación de datasets musicales estructurados: transformar colecciones de imágenes en corpus LMX para entrenar modelos de generación musical.
- Evaluación comparativa de VLMs en dominios especializados: medir la adaptación de un modelo generalista de 30B a una tarea de percepción fina con un presupuesto de entrenamiento reducido (menos de 3 horas en una B200).
- Prototipado en educación musical: extraer notas de ejercicios escaneados para generar retroalimentación automática, siempre con verificación humana por las limitaciones en captura con móvil.

## Benchmarks y rendimiento

| Fuente | Sistemas | F1 media · base → ajustado | Error de tokens · base → ajustado |
|---|---:|---:|---:|
| OLiMPiC, escaneos retenidos para evaluación | 1.293 | 0.0235 → 0.6798 | 156.22% → 16.62% |
| Subconjunto sin motivos de entrenamiento marcados | 1.125 | 0.0236 → 0.6905 | 154.37% → 15.89% |
| OLiMPiC incluyendo 200 sistemas piloto | 1.493 | 0.0228 → 0.6752 | 154.58% → 16.88% |
| GrandStaff distorsionado | 100 | 0.0148 → 0.4352 | 150.51% → 26.76% |

En los 1.293 escaneos retenidos la F1 mediana fue 0.8252, con intervalo del 95% agrupado por obra de 0.6350–0.7204 sobre 100 obras. En las 168 obras de test con motivos coincidentes con el entrenamiento la F1 fue 0.6080. En la comprobación pareada de 32 sistemas, la F1 pasó de 0.0204 a 0.6823 en 4,83 minutos con un B200. El adaptador también modificó capacidades generales: DocVQA ANLS subió de 0.8954 a 0.9081 y GSM8K bajó de 0.97 a 0.95.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 30B, por lo que en BF16 requiere del orden de 60 GB solo para pesos, más caché KV y activaciones.
- GPU recomendadas: una B200 es la configuración validada por el autor (imagen Halo Blackwell 1.3.1). Para el modelo base de 30B se necesitan GPUs de datacenter tipo A100 80 GB o H100.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en BF16; requeriría cuantización del modelo base, no documentada para este adaptador.
- Despliegue: el autor proporciona el script `sightread/reproduce.sh` con la CLI de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 4,83 minutos para 32 sistemas en una B200 con pesos en caché (aproximadamente 9 segundos por sistema), con generación greedy, semilla 42 y hasta 1.536 tokens. No se ha medido una descarga en frío ni una repetición completa en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 OMR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScoreLens (este adaptador) | 30B base + LoRA | No disponible | 0.6798 (OLiMPiC retenido) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | No disponible | 0.0235 | No disponible en la información | Hugging Face |
| Otros sistemas OMR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros sistemas OMR en la información proporcionada.

## Limitaciones y advertencias

- Requiere recortar un único sistema antes de la inferencia; no procesa páginas completas.
- Los datos de entrenamiento están retenidos y no se garantiza su redistribución; la reproducibilidad completa depende de la disponibilidad del modelo base.
- Los resultados provienen de una única evaluación por modelo con una sola ejecución greedy; no se han publicado repeticiones independientes.
- El conjunto de test contiene 168 sistemas (10 obras) con motivos coincidentes con el entrenamiento, donde la F1 cae a 0.6080.
- La captura con teléfono móvil no se ha probado; el entrenamiento usó distorsiones sintéticas.
- En 16 de 17 ejemplos de GrandStaff sin compás impreso ambos modelos inventaron una indicación de compás.
- El adaptador degrada GSM8K (de 0.97 a 0.95), por lo que no es adecuado como sustituto de un modelo generalista.
- Riesgo de alucinación en pasajes densos o con símbolos poco frecuentes; se recomienda verificar compases y tiempos antes de interpretar.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias no documentadas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavkarra/sightread-glimmer-30b-lora
- Ejemplos y writeup: https://huggingface.co/spaces/pranavkarra/sightread-glimmer-writeup
- Writeup completo: https://huggingface.co/spaces/pranavkarra/sightread-glimmer-writeup/blob/main/WRITEUP.md
- Código y ficheros: https://huggingface.co/pranavkarra/sightread-glimmer-30b-lora/tree/main
- Auditoría de procedencia: ./PROVENANCE.md
- Cobertura de trazas: ./AGENT_TRACES.md
- Sesiones redactadas: ft-meta-sessions.tar.gz
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
