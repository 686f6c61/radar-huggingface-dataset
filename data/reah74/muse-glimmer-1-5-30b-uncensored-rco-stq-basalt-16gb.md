# reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB es un paquete de cuantizacion de un solo fichero en formato Basalt v2 (STQ-Trellis PAIR1) del modelo Muse Glimmer 1.5 30B en su variante sin censura, publicado por el usuario reah74. Su objetivo es permitir la inferencia de un modelo multimodal de 30.000 millones de parametros en una unica GPU de 16 GB de VRAM, manteniendo una ventana de contexto de 128K en modo texto mediante KV cache en INT8 y decodificacion especulativa DFlash2.

El paquete se distribuye en tres variantes con precision mixta: dos inspiradas en asignacion de tasas RCO (IQ3_S e IQ3_XXS, nombres que hacen referencia a las tablas de asignacion de origen y no al formato de pesos almacenado) y una tercera con un esquema STQ de mayor precision (3,00 bpw con proyecciones de atencion a 3,50 bpw). Los pesos STQ se codifican directamente desde los Safetensors BF16 del modelo sin censura, no desde tensores GGUF.

Es relevante porque demuestra una via practica para ejecutar modelos de 30B con vision y contexto largo en hardware de consumo, algo historicamente reservado a GPUs de 24 GB o superiores. El modelo base es una variante sin censura de Meta Muse Glimmer 1.5 30B, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30B (segun nombre del modelo; no se detalla desglose por componente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K en texto; 64K en vision con decodificacion especulativa en GPU de 16 GB |
| Tipos de cuantizacion | STQ-Trellis PAIR1 (Hadamard/trellis), precision mixta: 2,53311 bpw (variante B), 2,76505 bpw (variante A), 3,09155 bpw (variante C); KV cache INT8 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, PAIR1 single-file); componentes no STQ en GGUF (embeddings NVFP4, output head, norms, encoder de vision) |

## Arquitectura y entrenamiento

El modelo subyacente es Muse Glimmer 1.5 30B, un transformer denso multimodal de Meta con encoder de vision y capacidad image-text-to-text. La variante utilizada como base es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una version sin censura de la que este repositorio no documenta el proceso de entrenamiento ni de ajuste (no hay datos sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO).

La innovacion tecnica de este paquete reside en la cuantizacion y el motor de inferencia. Las 260 proyecciones densas STQ (52 capas, con atencion Q/gate/K/V fusionadas, salida de atencion y FFN gate/up/down) se codifican con STQ PAIR1 mediante transformadas Hadamard/trellis directamente desde BF16. Las variantes A y B emplean asignaciones de tasas RCO como senal de importancia, mapeadas a tasas STQ discretas en pasos de 0,125 bpw, con pendiente 0,75, offsets de 0,36/0,34 y tasa minima de 2,125 bpw para evitar un "acantilado" de calidad de PAIR1. La variante C reproduce el esquema de tasas de un pack STQ de referencia (3,00 bpw-Attn3,50). El paquete incluye un drafter DFlash2 cuantizado de forma independiente desde el asistente BF16 original de Meta, que habilita decodificacion especulativa. No se requirio fork ni parche del motor Basalt.

## Capacidades

- Generacion de texto y razonamiento en ingles y coreano.
- Comprension de imagenes (pipeline image-text-to-text) mediante el encoder de vision incluido en el paquete.
- Decodificacion especulativa DFlash2 para acelerar la generacion.
- Contexto largo de 128K tokens en texto con KV cache INT8.
- Capacidad de agentes y razonamiento multi-paso: no confirmada en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion disponible.
- El modelo base es una variante sin censura, por lo que no aplica un filtro de rechazo estandar a solicitudes sensibles.

## Casos de uso

- Procesamiento de documentos largos en una GPU de 16 GB: la ventana de 128K en texto permite analizar contratos, informes o repositorios completos sin truncar, con un pico de VRAM de 12,7-14,4 GiB segun variante.
- Analisis de imagenes con contexto moderado: el encoder de vision funciona hasta 64K de contexto con decodificacion especulativa en 16 GB; util para extraccion de informacion de capturas, diagramas o documentos escaneados.
- Asistencia conversacional multilingue en ingles y coreano: el soporte de ambos idiomas permite atender usuarios coreanos sin traduccion intermedia.
- Generacion de codigo asistida en entornos con VRAM limitada: la variante B (2,53 bpw) deja margen de memoria para el contexto y ofrece hasta 192,4 tok/s a 128K.
- Investigacion sobre cuantizacion extrema: el repositorio documenta tasas bpw, NMSE de dequantizacion y asignaciones RCO, lo que lo hace util como referencia reproducible para estudiar el compromiso precision-memoria.
- Despliegue en estaciones de trabajo con RTX 4080/4090 o similares de 16 GB: permite ejecutar un modelo de 30B multimodal sin recurrir a offloading a CPU.
- Evaluacion de modelos sin censura en investigacion de seguridad: la variante Uncensored permite estudiar comportamientos sin filtros en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de VRAM y velocidad para una carga de texto a 128K con el drafter nuevo:

| Variante | bpw STQ real | Tamano fichero | VRAM pico 128K | Decode 128K | Vision dinamica + spec 16 GB |
|---|---:|---:|---:|---:|---|
| B — RCO-IQ3_XXS | 2,53311 | 12,222 GiB | 12,71 GiB | 192,4 tok/s | 128K superado |
| A — RCO-IQ3_S | 2,76505 | 12,902 GiB | 13,38 GiB | 125,5 tok/s | 128K superado |
| C — STQ 3,00bpw-Attn3,50 | 3,09155 | 13,857 GiB | 14,37 GiB | 148,6 tok/s | 64K superado; 128K fallido |

El autor advierte que son mediciones de una sola ejecucion, no velocidades garantizadas ni rankings de inteligencia. El NMSE mediano de dequantizacion frente a BF16 sin censura (25 tensores muestreados) es 0,01806 (A), 0,02977 (B) y 0,01292 (C); un NMSE menor indica reconstruccion mas fiel de los pesos, no necesariamente mejor rendimiento en tareas.

## Requisitos de hardware

- VRAM: 12,71 GiB (variante B), 13,38 GiB (A) y 14,37 GiB (C) de pico con contexto de 128K en texto.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM; el autor valida en una GPU de 16 GB sin especificar modelo.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como RTX 4080, RTX 4060 Ti 16GB o RTX 4090 (con margen amplio en esta ultima).
- Despliegue: motor Basalt v2 (MIT) con soporte de formato PAIR1; no se mencionan otros motores compatibles (vLLM, llama.cpp, Ollama, TGI no confirmados).
- Latencia y throughput: 192,4 tok/s (B), 125,5 tok/s (A) y 148,6 tok/s (C) en decode a 128K en el entorno probado.
- Vision: con decodificacion especulativa y contexto dinamico, 128K no cabe en 16 GB; usar 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB (este) | 30B | 128K texto / 64K vision en 16 GB | STQ PAIR1 Basalt v2, 2,53-3,09 bpw | Apache-2.0 | Hugging Face, 8 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | no disponible | BF16 Safetensors | Apache-2.0 | Hugging Face |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B | no disponible | GSQ-RCO GGUF | Apache-2.0 | Hugging Face |
| florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt | 30B | no disponible | STQ Basalt | Apache-2.0 | Hugging Face |

Las alternativas comparables son otras cuantizaciones del mismo modelo base; no se dispone de datos de rendimiento de esas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante sin censura: puede generar contenido sensible, ofensivo o inseguro; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas limitados a ingles y coreano; no hay soporte documentado de espanol.
- Contexto de vision reducido a 64K en GPU de 16 GB con decodificacion especulativa; 128K falla en ese escenario.
- Las variantes A y B no son ficheros GSQ-RCO GGUF ni implementaciones exactas de GSQ-RCO; IQ3_S e IQ3_XXS solo designan las tablas de asignacion de origen.
- El NMSE menor de la variante C no garantiza mejor rendimiento en tareas.
- Las cifras de velocidad y VRAM provienen de una unica ejecucion y no son garantizadas.
- El repositorio ocupa 68,8 GB aunque cada fichero individual pesa 12,2-13,9 GiB; hay que descargar solo el fichero deseado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base sin censura puede conllevar obligaciones adicionales segun el caso de uso.
- El autor no documenta el proceso de entrenamiento ni de des-censura del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt-16GB
- Variante A (RCO-IQ3_S-STQ-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_S-STQ-DFlashBF16.basalt
- Variante B (RCO-IQ3_XXS-STQ-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_XXS-STQ-DFlashBF16.basalt
- Variante C (STQ-3.00bpw-Attn3.50-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-STQ-3.00bpw-Attn3.50-DFlashBF16.basalt
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Referencia de asignacion RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main/tensor-allocation
- Pack STQ de referencia: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Formato PAIR1 y codebook (Sushi): https://github.com/beamivalice/sushi
- Atribucion trellis (ExLlamaV3): https://github.com/turboderp-org/exllamav3
