# ukisai/Swift-Qwen4-35B-A3B-MLX-4bit

## Resumen

Swift Qwen4-35B-A3B-MLX-4bit es una cuantizacion en formato nativo MLX de 4 bits (affine, tamano de grupo 64) del modelo Swift Qwen4-35B-A3B, desarrollado por UkisAI como derivado del Qwen4-35B-A3B de Qwen. El modelo base es una variante de razonamiento "eficiente en tokens": segun la model card, reduce el numero de tokens de pensamiento en un 54,2% (mediana en Terminal-Bench 2.1; 48,2% de reduccion en la media) mientras mejora al modelo original en tareas de codigo, matematicas, seguimiento de instrucciones y agentes.

La arquitectura es un transformer MoE con atencion hibrida (hybrid-attention MoE), segun se describe en la model card. El repositorio declara 56.823.261.843 parametros totales en safetensors, aunque el nombre comercial indica 35B-A3B (35B totales, 3B activos), una discrepancia que conviene tener en cuenta. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen y texto.

Esta ficha cubre la version cuantizada a 4 bits para MLX, pensada para ejecucion en hardware Apple Silicon. La licencia es Apache 2.0 y el repositorio esta marcado como gated (acceso restringido). Es relevante para desarrolladores que quieran desplegar un modelo de razonamiento con capacidad agentica en Macs con memoria unificada, a cambio de la perdida de precision propia de la cuantizacion 4-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (hybrid-attention MoE) |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX); el repo tambien incluye safetensors y tag gguf |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tag gguf presente en el repo |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion hibrida, segun la model card. El entrenamiento de Swift Qwen4-35B-A3B combina dos tecnicas descritas en sendos articulos: destilacion on-policy contextual (arXiv:2608.07935) y "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente. El objetivo declarado es identificar tokens de alta entropia asociados a sobrepensamiento patologico y penalizarlos, sin recompensar directamente una longitud de razonamiento mas corta.

Ademas, UkisAI introduce una destilacion on-policy con modulos desacoplados adaptada a la arquitectura MoE de atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y mejoras en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar la precision agentica de horizonte largo. La model card indica que los resultados principales se reportan en BF16 y que las puntuaciones de un solo turno son medias de cinco semillas (0-4). No se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La version de este repositorio aplica cuantizacion 4-bit affine con group size 64 sobre los pesos del modelo base, en formato nativo MLX.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con reduccion declarada de tokens de razonamiento frente al base.
- Codigo: mejoras declaradas de +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1 frente al modelo base.
- Matematicas: +1,3 pp en AIME 2026 segun la model card.
- Razonamiento agentico y de multiples pasos: +7,0 pp en Terminal-Bench 2.1.
- Seguimiento de instrucciones (declarado como mejora, sin cifra concreta en la informacion disponible).
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo declara mejoras en Terminal-Bench 2.1, por lo que encaja en tareas de ejecucion de comandos, edicion de ficheros y resolucion de incidencias en entornos de linea de comandos.
- Asistencia de codigo en local sobre Mac: al estar en formato MLX 4-bit, permite ejecutar un modelo de razonamiento con capacidad de codigo en equipos Apple Silicon con memoria unificada, sin depender de la nube.
- Resolucion de problemas matematicos con presupuesto de tokens ajustado: la reduccion de tokens de pensamiento (48,2% de media) abarata el coste por consulta en tareas tipo AIME.
- Pipelines de CI/CD con revision de parches: el modelo puede integrarse como revisor o generador de cambios en flujos automatizados, aprovechando sus mejoras en LiveCodeBench y DeepSWE.
- Analisis de capturas o diagramas tecnicos: gracias a la entrada image-text-to-text, puede procesar imagenes junto con texto para describir, diagnosticar o documentar interfaces y diagramas.
- Prototipado de agentes multi-paso en investigacion: util para experimentar con tecnicas de razonamiento eficiente y comparar contra el modelo base en entornos controlados.
- Educacion y tutoria tecnica: generacion de explicaciones paso a paso con razonamiento visible, controlando el coste mediante la reduccion de tokens.

## Benchmarks y rendimiento

Resultados reportados en la model card (BF16, medias de cinco semillas en tareas de un solo turno). La tabla original esta incompleta en la informacion disponible; se recogen los deltas declarados:

| Benchmark | Base | Swift | Cambio |
|---|---|---|---|
| Terminal-Bench 2.1 | no disponible | no disponible | +7,0 pp |
| LiveCodeBench | no disponible | no disponible | +7,1 pp |
| AIME 2026 | no disponible | no disponible | +1,3 pp |
| DeepSWE v1.1 | no disponible | no disponible | +1,2 pp |

Reduccion de tokens de pensamiento: 54,2% en mediana (Terminal-Bench 2.1) y 48,2% en media. No se han publicado en la informacion disponible los valores absolutos de cada benchmark ni resultados especificos de la version MLX 4-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 68,6 GB; en 4-bit affine con group size 64, la inferencia requiere del orden de 20-30 GB de memoria unificada, aunque la cifra exacta no esta disponible.
- GPU recomendadas: hardware Apple Silicon con MLX (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). El modelo no esta pensado para GPUs NVIDIA en este formato.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (orientativo: 32 GB o mas); no aplicable a GPUs consumer NVIDIA en formato MLX.
- Opciones de despliegue: MLX (libreria nativa), con posible conversion a GGUF (el repo incluye tag gguf) para llama.cpp u Ollama; vLLM y TGI no soportan MLX de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B-MLX-4bit | 56,8B totales (3B activos, segun nombre) | no disponible | Apache 2.0 | Hugging Face (gated) |
| Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | no disponible | Hugging Face |
| Swift Qwen4-35B-A3B (BF16) | 56,8B totales | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de terceros ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede degradar la precision respecto al modelo base en BF16; los benchmarks reportados corresponden a BF16, no a esta version cuantizada.
- Existe una discrepancia entre los 56,8B parametros totales declarados en safetensors y el nombre comercial 35B-A3B; conviene verificar el recuento real antes de dimensionar hardware.
- El repositorio esta marcado como gated: es necesario solicitar acceso en Hugging Face.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera de los idiomas del entrenamiento.
- Longitud de contexto: no disponible, lo que limita la planificacion de casos de uso con documentos largos.
- El formato MLX restringe el despliegue a hardware Apple; para otros entornos habria que convertir a GGUF u otro formato.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene revisar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-4bit
- Modelo base (safetensors): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de UkisAI: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Articulo de destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Articulo de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-4bit/blob/main/LICENSE
