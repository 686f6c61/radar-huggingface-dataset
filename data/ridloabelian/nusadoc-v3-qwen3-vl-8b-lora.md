# ridloabelian/nusadoc-v3-qwen3-vl-8b-lora

## Resumen

NusaDoc v3.0 es un adaptador LoRA sobre el modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por el usuario ridloabelian en el marco del ecosistema NusaStack. Su proposito es la extraccion estructurada de informacion de documentos visuales indonesios, cubriendo 12 generos visuales: 9 de ambito financiero y administrativo, mas 3 generos nuevos (formularios manuscritos, informes de laboratorio medico y graficos infograficos de la agencia estadistica BPS). El modelo resuelve el problema del OCR y la comprension documental en un dominio linguistico y visual poco cubierto por los modelos genericos.

El adaptador se entrena sobre la base Qwen3-VL-8B-Instruct, un transformer multimodal de 8.000 millones de parametros con licencia Apache-2.0. El resultado es un adaptador PEFT de aproximadamente 0,4 GB que se aplica sobre los pesos del modelo base, por lo que hereda la arquitectura, el contexto y las capacidades del modelo original. Los idiomas declarados son indonesio (id) e ingles (en).

La relevancia actual reside en su enfoque de dominio: frente a modelos generalistas que rinden de forma irregular en documentos administrativos indonesios, NusaDoc v3.0 reporta una mejora de exactitud de coincidencia exacta del 3,01% al 95,14% en un conjunto de evaluacion de 432 documentos. El autor publica ademas una version GGUF independiente con cuantizacion Q4_K_M y un benchmark de acceso abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (adaptador LoRA sobre Qwen3-VL-8B-Instruct) |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de ~0,4 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | Q4_K_M con mmproj-f16 en la version GGUF publicada; el adaptador original en safetensors |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF (version independiente) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango r=32 y alpha=64 aplicado sobre Qwen3-VL-8B-Instruct, un transformer multimodal con capacidad de procesamiento imagen-texto. El entrenamiento se realizo en una GPU NVIDIA A100-SXM4 de 40 GB (39,5 GB de VRAM util) en precision nativa bf16 (native_bf16_lora, torch.bfloat16), durante 2 epocas, con 270 pasos de optimizador, tamano de lote efectivo de 16 y tasa de aprendizaje de 0,0001. La perdida de validacion final reportada es de 0,0007.

El conjunto de datos de entrenamiento cubre 12 generos visuales indonesios, con especial enfasis en documentos financieros y administrativos, formularios manuscritos, informes de laboratorio medico e infografias estadisticas de BPS. El autor no detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de la cobertura por genero. La evaluacion se realizo sobre un conjunto unseen de 432 documentos con 3 condiciones visuales, publicado como benchmark clean-room con hash de verificacion test_sha256.

## Capacidades

- Extraccion estructurada de informacion de documentos visuales: campos, importes, lineas de detalle y datos tabulares.
- OCR sobre documentos financieros y administrativos indonesios (9 generos).
- Reconocimiento de escritura manuscrita en formularios (formulir_tulisan_tangan).
- Interpretacion de informes de laboratorio medico (hasil_lab_medis).
- Lectura de graficos e infografias estadisticas de BPS (grafik_infografis_bps).
- Generacion de texto conversacional en modalidad image-text-to-text.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a indonesio e ingles.
- Modo thinking, vision o audio adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y documentos financieros indonesios: el adaptador extrae campos estructurados (importes, fechas, lineas de detalle) de documentos administrativos con una exactitud de campo reportada del 99,52%, adecuado para pipelines de contabilidad automatizada.
- Procesamiento de formularios manuscritos: el modelo reconoce escritura manual en formularios indonesios, lo que permite convertir solicitudes y registros en papel a datos estructurados sin transcripcion manual.
- Extraccion de resultados de laboratorio medico: interpreta informes de analisis clinicos y devuelve los valores y parametros en formato estructurado, util para integrarlos en historiales electronicos.
- Lectura de infografias estadisticas de BPS: convierte graficos y tablas de publicaciones estadisticas oficiales en datos explotables para analisis economico o periodismo de datos.
- Automatizacion de back-office administrativo: al heredar la ventana de contexto del modelo base, puede procesar documentos completos y mantener conversaciones multi-turno para aclarar o corregir extracciones.
- Despliegue en entornos con recursos limitados: la version GGUF Q4_K_M con mmproj-f16 permite ejecutar el modelo en infraestructura sin GPU de datacenter, manteniendo las capacidades de extraccion documental.
- Evaluacion y benchmarking de sistemas OCR: el benchmark clean-room de 12 generos y 432 documentos permite comparar pipelines de document AI en dominio indonesio con un conjunto verificable por hash.

## Benchmarks y rendimiento

Evaluacion sobre conjunto unseen de 432 documentos, 12 generos y 3 condiciones visuales:

| Cobertura de prueba | Muestras | Base exacta | NusaDoc v3.0 exacta | Base precision de campo | NusaDoc v3.0 precision de campo | Base line items | NusaDoc v3.0 line items |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global (12 generos) | 432 | 3,01% | 95,14% (+92,13 pp) | 70,91% | 99,52% | 92,82% | 99,31% |
| 9 generos compartidos | 324 | 2,78% | 94,44% | 69,85% | 99,44% | 96,60% | 99,07% |
| 3 generos nuevos | 108 | 3,70% | 97,22% (+93,52 pp) | 74,11% | 99,73% | 81,48% | 100,00% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8.000 millones de parametros en bf16 requiere aproximadamente 16 GB de VRAM; en cuantizacion Q4_K_M se reduce a un rango aproximado de 5-6 GB para los pesos, mas el proyector multimodal mmproj-f16.
- GPU recomendadas: NVIDIA A100-SXM4-40GB para el entrenamiento reportado; para inferencia, A100, H100 o RTX 4090 son suficientes en bf16.
- Compatibilidad con GPU de consumo: si, en cuantizacion Q4_K_M cabe en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo RTX 3070/4060 en adelante), siempre que se use la version GGUF.
- Opciones de despliegue: llama.cpp y Ollama mediante la version GGUF Q4_K_M; vLLM o TGI para el modelo base con el adaptador PEFT en precision completa.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NusaDoc v3.0 (este modelo) | 8.000 M (LoRA) | no disponible | Apache-2.0 | Document AI indonesio, 12 generos |
| Qwen3-VL-8B-Instruct (base) | 8.000 M | no disponible | Apache-2.0 | Vision-lenguaje generalista |
| Alternativas de document AI indonesio | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos de document AI en indonesio. La comparacion mas directa disponible es contra el modelo base, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo esta especializado en documentos indonesios; su rendimiento fuera de ese dominio linguistico y visual no esta documentado y probablemente sea inferior al del modelo base.
- Solo declara soporte de indonesio e ingles; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion en campos no presentes en el documento: aunque la precision de campo reportada es alta (99,52%), no se documentan tasas de falsos positivos en campos ausentes.
- El adaptador se distribuye como LoRA: requiere cargar el modelo base Qwen3-VL-8B-Instruct, lo que anade complejidad de despliegue frente a un modelo independiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento, no detalladas en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a documentos degradados o manipulados.
- La longitud de contexto efectiva no se especifica en la model card; depende del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Version GGUF: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Benchmark: https://huggingface.co/datasets/ridloabelian/nusadoc-v3-bench
- Playground: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusadoc
- Ecosistema NusaStack: https://github.com/ridloabelian/nusastack
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
