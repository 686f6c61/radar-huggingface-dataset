# nightmedia/Qwen3.5-9B-Brainwaves-DeepThought-STEM-OneJev1.6

## Resumen

Qwen3.5-9B-Brainwaves-DeepThought-STEM-OneJev1.6 es un modelo de lenguaje experimental de 9.443 millones de parametros (9,44 B) obtenido mediante la fusion con mergekit de tres modelos derivados de Qwen3.5: nightmedia/Qwen3.5-9B-Brainwaves, xtools-at/Qwen3.5-9B-DeepThought-STEM y OmniJev/OneJev1.6-9B. Lo desarrolla Nightmedia, un laboratorio independiente con sede en Montana (EE. UU.) que se describe a si mismo como un equipo con un MacBook Pro de 128 GB y varias tarjetas de memoria. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para experimentacion, no para produccion.

El objetivo de la fusion es combinar tres ejes de capacidades: el rendimiento general y la estabilidad de cuantizacion de Brainwaves, el razonamiento cientifico y matematico de tipo chain-of-thought de DeepThought-STEM, y las capacidades conversacionales y creativas de OneJev1.6. El pipeline declarado es image-text-to-text, aunque la model card no documenta ninguna torre de vision ni evaluacion multimodal, por lo que esa etiqueta debe tratarse con cautela.

La relevancia del modelo es acotada y de nicho: es un merge experimental con muy pocas descargas (158) y pocos likes (5) en el momento de la consulta, publicado en noviembre de 2026. Su interes tecnico esta en la tabla de evaluacion de los componentes (ARC, BoolQ, HellaSwag, OpenBookQA, PIQA, WinoGrande) y en las mediciones de perplejidad, memoria pico y velocidad por tipo de cuantizacion, no en un rendimiento de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3.5 (tags `qwen3_5`, `transformers`); detalles de capas y atencion no disponibles |
| Parametros totales | 9.443.368.176 (9,44 B) segun safetensors |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no confirmada; los tags mencionan "1M context" y "256k context", sin especificacion oficial en la model card |
| Tipos de cuantizacion | bf16, mxfp8, q8-hi, q6-hi, mxfp4 (evaluados en el componente Brainwaves) |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); tamano del repo 22,8 GB |
| Pipeline declarado | image-text-to-text (sin documentacion multimodal) |
| Metodo de construccion | merge con mergekit de tres modelos base |

## Arquitectura y entrenamiento

El modelo es una fusion (merge) de pesos, no un entrenamiento desde cero. Combina nightmedia/Qwen3.5-9B-Brainwaves, xtools-at/Qwen3.5-9B-DeepThought-STEM y OmniJev/OneJev1.6-9B, todos ellos derivados de Qwen3.5-9B Instruct. La model card no detalla la receta de merge (metodo, pesos por capa, hiperparametros de mergekit), ni el numero de tokens de entrenamiento, ni si hubo RLHF o DPO en los componentes. La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5; no se documentan innovaciones propias como atencion lineal o SSM hibrido.

Los tags mencionan distillation, coder-flash, claude, polaris, multi-token-prediction y speculative-decoding, pero la model card no aporta evidencia tecnica de estas capacidades mas alla de las etiquetas. La unica informacion cuantitativa de entrenamiento y evaluacion disponible son las tablas de benchmarks y de cuantizacion del componente Brainwaves, que se reproducen en la seccion de benchmarks.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino, japones y espanol.
- Razonamiento de tipo chain-of-thought y long-cot (etiquetas think), segun los tags del modelo.
- Razonamiento matematico y cientifico (STEM), heredado del componente DeepThought-STEM.
- Generacion de codigo, con el tag coder-flash, aunque sin evaluacion publicada en la model card.
- Escritura creativa: ficcion, generacion de trama y subtrama, continuacion de escenas, narracion y prosa vivida.
- Roleplaying y escritura de ficcion en todos los generos, incluida ciencia ficcion.
- Capacidades multilingues limitadas a en, zh, ja y es.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Vision: el pipeline declara image-text-to-text, pero no hay ninguna descripcion de torre visual ni evaluacion multimodal.
- Decodificacion especulativa y multi-token-prediction: mencionadas solo como tags.

## Casos de uso

- Prototipado de asistentes conversacionales multilingues: el modelo cubre en, zh, ja y es, por lo que sirve para validar flujos de chat multi-turno en un MacBook Pro de 128 GB con cuantizacion q6-hi o mxfp4 antes de invertir en infraestructura mayor.
- Generacion de ficcion y continuacion de escenas: los tags de escritura creativa y roleplaying indican que el merge esta orientado a narrativa; se usaria para generar tramas, subtramas y prosa en talleres de escritura o herramientas de autor.
- Razonamiento STEM asistido: para resolver problemas de matematicas y fisica con trazas de razonamiento largas, aprovechando la herencia de DeepThought-STEM, siempre con verificacion humana por el riesgo de alucinacion.
- Experimentacion academica con merges: el modelo es util como caso de estudio de mergekit y de estabilidad de cuantizacion (bf16 frente a mxfp8, q8-hi, q6-hi y mxfp4), con datos de perplejidad y memoria pico ya publicados.
- Evaluacion comparativa de tecnicas de cuantizacion: las tablas de ARC, BoolQ, HellaSwag, OpenBookQA, PIQA y WinoGrande por cuantizacion permiten reproducir el impacto de la cuantizacion en tareas de sentido comun.
- Base para fine-tuning de nicho: al ser Apache 2.0 y de 9,44 B, se puede ajustar en una sola GPU de 80 GB para dominios concretos (por ejemplo, divulgacion cientifica o escritura tecnica) sin restricciones de licencia comercial.
- Chat local sin conexion: con mxfp4 (11,55 GB de memoria pico) cabe en GPUs de consumo de 16 GB o en un Mac unificado de 32 GB, lo que permite desplegarlo en entornos aislados.

## Benchmarks y rendimiento

Resultados publicados en la model card para el componente Qwen3.5-9B-Brainwaves (no se publican resultados propios del merge final):

| Cuantizacion | ARC | ARC-e | BoolQ | HellaSwag | OpenBookQA | PIQA | WinoGrande |
|---|---|---|---|---|---|---|---|
| bf16 | 0,686 | 0,860 | 0,903 | 0,768 | 0,516 | 0,800 | 0,713 |
| mxfp8 | 0,678 | 0,856 | 0,904 | 0,763 | 0,502 | 0,800 | 0,702 |
| q8-hi | 0,687 | 0,860 | 0,904 | 0,768 | 0,518 | 0,797 | 0,715 |
| q6-hi | 0,686 | 0,857 | 0,903 | 0,766 | 0,520 | 0,797 | 0,710 |
| mxfp4 | 0,669 | 0,855 | 0,894 | 0,762 | 0,488 | 0,800 | 0,696 |

Comparativa con el modelo base Qwen3.5-9B Instruct:

| Cuantizacion | ARC | ARC-e | BoolQ | HellaSwag | OpenBookQA | PIQA | WinoGrande |
|---|---|---|---|---|---|---|---|
| mxfp8 | 0,571 | 0,719 | 0,895 | 0,683 | 0,426 | 0,770 | 0,671 |
| q8-hi | 0,561 | 0,708 | 0,892 | 0,690 | 0,448 | 0,764 | 0,685 |
| q8 | 0,564 | 0,713 | 0,892 | 0,690 | 0,442 | 0,766 | 0,687 |

Coste de cuantizacion del componente Brainwaves:

| Cuantizacion | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| bf16 | 4,157 ± 0,027 | 24,69 GB | 767 |
| mxfp8 | 4,292 ± 0,028 | 16,02 GB | 624 |
| q8-hi | 4,156 ± 0,027 | 16,86 GB | 652 |
| q6-hi | 4,160 ± 0,027 | 14,62 GB | 597 |
| mxfp4 | 4,501 ± 0,030 | 11,55 GB | 635 |

No se han publicado resultados de benchmarks del merge final en la informacion disponible. Los datos de DeepThought-STEM se limitan a ARC con q8-hi (0,570).

## Requisitos de hardware

- VRAM en bf16: aproximadamente 24,69 GB de memoria pico segun la medicion del componente Brainwaves; el repo completo ocupa 22,8 GB.
- VRAM con q8-hi: 16,86 GB; con mxfp8: 16,02 GB; con q6-hi: 14,62 GB; con mxfp4: 11,55 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin compromisos; RTX 4090 (24 GB) para bf16 ajustado o q8-hi; RTX 4080/4070 Ti Super (16 GB) para mxfp4 o q6-hi.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con mxfp4 o q6-hi; en 12 GB requiere cuantizaciones mas agresivas no documentadas.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama mediante conversion a GGUF (no se distribuyen pesos GGUF en el repo) y vLLM/TGI para servir a mayor escala (sin configuracion publicada).
- Throughput medido: 767 tokens/s en bf16, 652 en q8-hi, 635 en mxfp4, 624 en mxfp8 y 597 en q6-hi (mediciones del componente Brainwaves, hardware no especificado).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-DeepThought-STEM-OneJev1.6 | 9,44 B | no confirmada (tags 256k/1M) | Apache 2.0 | Hugging Face, 158 descargas | Merge experimental de tres modelos |
| Qwen3.5-9B Instruct (base) | ~9 B | no disponible | Apache 2.0 | Hugging Face | Base de los tres componentes; resultados inferiores en ARC/ARC-e segun la tabla |
| nightmedia/Qwen3.5-9B-Brainwaves | ~9 B | no disponible | Apache 2.0 | Hugging Face | Componente con la evaluacion mas completa |
| xtools-at/Qwen3.5-9B-DeepThought-STEM | ~9 B | no disponible | no disponible | Hugging Face | Componente orientado a STEM; solo ARC q8-hi (0,570) publicado |

No se dispone de datos de benchmarks del merge final frente a alternativas externas, por lo que la comparativa se limita a parametros, licencia y los resultados de los componentes.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental; no hay garantias de calidad ni evaluacion del merge final.
- Riesgo de alucinacion: al ser un merge de modelos de 9 B sin verificacion factual documentada, puede inventar referencias, datos y resultados, especialmente en dominios STEM.
- Contexto no confirmado: los tags mencionan 256k y 1M tokens, pero la model card no especifica la ventana real ni su comportamiento en contextos largos.
- Capacidad multimodal no demostrada: el pipeline image-text-to-text no se acompana de documentacion, pesos de vision ni evaluaciones; no debe asumirse soporte de imagenes.
- Idiomas limitados: solo en, zh, ja y es; el rendimiento en espanol no esta evaluado.
- Sin datos de sesgos: no se publica ninguna evaluacion de sesgo, toxicidad o seguridad.
- Tool calling y agentes no documentados: no hay evidencia de soporte de function calling ni de razonamiento multi-paso fiable.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones de los modelos base y de los componentes del merge.
- Madurez y soporte: 158 descargas y 5 likes; el autor es un laboratorio independiente con recursos limitados, sin garantia de mantenimiento.
- Etiquetas no verificadas: distillation, claude, polaris, speculative-decoding y multi-token-prediction aparecen solo como tags, sin respaldo tecnico en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-DeepThought-STEM-OneJev1.6
- Componente Brainwaves: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves
- Componente DeepThought-STEM: https://huggingface.co/xtools-at/Qwen3.5-9B-DeepThought-STEM
- Componente OneJev1.6: https://huggingface.co/OmniJev/OneJev1.6-9B
- Imagen de cabecera de la model card: https://cdn-uploads.huggingface.co/production/uploads/67b0caceb06805a4370c44c5/bbo7wKlPMiC3vNbpf9Lyg.png
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
