# reah74/Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt-16GB

## Resumen
Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt-16GB es un empaquetado cuantizado de un solo archivo creado por el usuario reah74 sobre el checkpoint Blackfrost-Research/Hy4.1-flash-DERISKED (revisión 7b551c3bd6fea8db2df37846b3c4be3c26a1dd17), derivado a su vez del modelo base tencent/Hy4.1-flash. Se trata de una cuantización selectiva de los 41 bloques MoE con 512 expertos enrutados cada uno, con una media efectiva de 2,504573 bits por peso (bpw) en los expertos y un total de empaquetado de 113,3433 GiB (121,701 GB). El formato es Basalt v2 STQ-Trellis (PAIR1, W16), orientado a ejecutar el modelo en una GPU de 16 GB de VRAM.

La arquitectura subyacente es hy4flash (HYV4FlashForConditionalGeneration): 42 capas (1 densa y 41 MoE), 512 expertos enrutados con top-16 más un experto compartido, ancho latente de 1536, 12 capas de atención MLA dispersa y 30 de ventana deslizante (SWA), contexto de 1M tokens, 4 capas Engram, torre de visión SigLIP2 y borrador DFly2.1 para decodificación especulativa. El modelo es multimodal de entrada imagen-texto, soporta inglés, coreano, chino y multilingüe, y se distribuye bajo la Tencent Hy License 1.0.

Su relevancia actual radica en demostrar una cuantización extrema (2,5 bpw de media en los expertos) sobre un modelo de 220,26B parámetros preservando el tronco denso en Q8_0/BF16 y la torre de visión en BF16, de modo que la calidad de las partes sensibles no se degrada. Además aplica una asignación por capas inspirada en RCO y un refinamiento por experto (±2 bpw) basado en el perfil de ranking de enrutamiento, todo validado en una RTX 5080 de 16 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | hy4flash (HYV4FlashForConditionalGeneration); 42 capas (1 densa + 41 MoE), 512 expertos enrutados top-16 + 1 compartido, ancho latente 1536, 12 MLA + 30 SWA, 4 capas Engram, torre SigLIP2, drafter DFly2.1 |
| Parametros totales | 220,26B (checkpoint fuente BF16, 410,29 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Expertos enrutados: STQ-Trellis PAIR1 W16 (tipos 192..212, n=34..52, 2,125–3,25 bpw; media 2,504573 bpw). Tronco denso/atención: Q8_0 y BF16. Embeddings: Q8_0. Output head: BF16 en archivo, Q8_0 al cargar. Engram: F8_E4M3_RAW. Visión: BF16. Drafter: BF16 en disco, Q4_0/Q8_0 al cargar |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh), multilingüe |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | Basalt v2 STQ-Trellis single-file; librería basalt; pipeline image-text-to-text |

## Arquitectura y entrenamiento
El modelo fuente sigue la arquitectura hy4flash de Tencent: 42 capas donde una es densa y 41 son módulos de mezcla de expertos (MoE) con 512 expertos enrutados, selección top-16 y un experto compartido adicional. La parte de atención combina 12 capas de atención multi-cabecera latente (MLA) dispersa con 30 capas de atención de ventana deslizante (SWA), manteniendo un ancho latente de 1536. Incorpora además una tabla denominada Engram distribuida en cuatro capas (1, 11, 21 y 31), una torre de visión SigLIP2 para entradas de imagen y un borrador DFly2.1 que habilita decodificación especulativa. El contexto nativo alcanza 1M tokens.

La cuantización se realizó únicamente sobre los expertos enrutados (gate_up_proj y down_proj), cuantizados directamente desde los safetensors BF16 de DERISKED. Se empleó la media de los valores bpw que las builds IQ2_XXS e IQ2_S de ISTA-DASLab asignaron a cada tensor como señal de importancia relativa, mapeada de forma monótona con la fórmula m = clip(0,75 × score + 0,7035, 2,125, 3,25) y redondeada a la rejilla de 0,125 bpw, con n par entre 34 y 52. Después, dentro de cada capa, el 25% de expertos más calientes según el perfil de ranking de Basalt se sube a n+2 y el 25% más fríos baja a n−2 (siempre que la tasa base no esté en el límite de 34). No se ha reimplementado GSQ ni RCO y el paquete no contiene pesos GGUF de ISTA-DASLab ni STQ de florian862-art. El tronco denso, la tabla Engram, la torre SigLIP2 y el drafter se mantienen en las rutas estándar hy4flash de Basalt. El autor señala que DERISKED solo modificó 50 de 1.968 tensores y que dejó intactos routers y expertos enrutados, razón por la cual el perfil de enrutamiento sigue siendo válido.

## Capacidades
- Generación de texto y razonamiento de propósito general, con contexto de hasta 1M tokens.
- Comprensión de imágenes (entrada imagen-texto) mediante torre SigLIP2; no soporta entrada de vídeo según indica el autor.
- Decodificación especulativa con borrador DFly2.1 verificada en la build de Basalt empleada.
- Soporte multilingüe: inglés, coreano, chino y cobertura multilingüe declarada en etiquetas.
- Ejecución con la librería Basalt v0.11.0 (commit b561e055e8), build con BASALT_MODELS=hy4flash;qwen4exp;gemma4;museglimmer.
- Carga de la tabla Engram en modo lectura directa por filas (--ple-io direct), sin consumo de RAM adicional.
- No se documentan en la información disponible capacidades de tool calling, function calling ni modo thinking.

## Casos de uso
- Evaluación de modelos MoE de gran escala en hardware de consumo: cargar el paquete completo en una GPU de 16 GB permite experimentar con un modelo de 220B parámetros cuantizado a 2,5 bpw en los expertos sin depender de clusters.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar contratos, expedientes o bases de código extensas en una sola pasada con menor fragmentación de contexto.
- Análisis de imágenes con descripción textual: la torre SigLIP2 permite tareas de imagen-texto como etiquetado automático, descripción de capturas o extracción de información de documentos escaneados.
- Investigación en cuantización de MoE: el paquete incluye referencias a un control de asignación uniforme por capa y a un refinamiento por experto, útiles para comparar estrategias de asignación de bits por experto.
- Desarrollo con decodificación especulativa: integrar el drafter DFly2.1 en pipelines de generación para reducir latencia en producción con GPUs de gama media-alta.
- Generación de texto multilingüe (en, ko, zh) en contextos de atención al cliente o localización de contenidos donde se requiere cobertura de estos idiomas.
- Laboratorio de benchmarking reproducible: el paquete publica SHA-256 y tamaños exactos, lo que facilita validar reproducibilidad de la cuantización en distintos equipos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño total del paquete: 113,3433 GiB (121,701 GB) en disco; la sección de expertos STQ ocupa 43,3213 GiB y la tabla Engram 59,009 GiB.
- VRAM para el paquete completo: el autor etiqueta el paquete como apto para 16 GB de VRAM; validado en una RTX 5080 16 GB.
- Equipo de referencia: RTX 5080 16 GB + Ryzen 9 7900 + 64 GB RAM, Windows 11, build de Basalt v0.11.0 sin parches.
- Borrador DFly2.1: 1,587 GiB BF16 en disco y aproximadamente 0,87 GiB de VRAM tras redondear a Q4_0/Q8_0 al cargar.
- Torre de visión: 0,973 GiB en BF16.
- Opciones de despliegue: binario Basalt v0.11.0 con soporte hy4flash (BASALT_MODELS=hy4flash;qwen4exp;gemma4;museglimmer); el formato STQ-Trellis Basalt v2 no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reah74/Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt-16GB | 220,26B (checkpoint fuente) | 1M tokens | STQ-Trellis PAIR1 W16, 2,504573 bpw expertos | Tencent Hy License 1.0 | Hugging Face, formato Basalt v2 |
| Blackfrost-Research/Hy4.1-flash-DERISKED | 220,26B | 1M tokens | BF16 nativo | Tencent Hy License 1.0 (derivada) | Hugging Face, safetensors |
| tencent/Hy4.1-flash | no disponible | 1M tokens | BF16 | Tencent Hy License 1.0 | Modelo original de Tencent |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- La licencia Tencent Hy License 1.0 impone condiciones específicas de uso comercial; es necesario revisar el fichero LICENSE antes de cualquier despliegue en producción.
- El paquete es una cuantización no oficial de un modelo derivado (DERISKED), por lo que no cuenta con validación del proveedor original.
- El formato STQ-Trellis Basalt v2 está restringido a la librería Basalt v0.11.0 con soporte hy4flash; no hay compatibilidad declarada con otros runtimes.
- La lista exacta de los 50 tensores modificados por DERISKED no está publicada, por lo que el paquete protege preventivamente toda la clase residual-writer.
- La conversión a E4M3 de la tabla Engram conserva solo un 6,24% de valores exactos, con un error RMS relativo del 2,658%.
- No hay datos de benchmarks publicados; no se puede garantizar el nivel de degradación de calidad frente al modelo BF16.
- El modelo no admite entrada de vídeo en la implementación hy4flash de Basalt.
- Riesgo de alucinación habitual en modelos de lenguaje; se recomienda validar salidas en aplicaciones críticas.
- Los sesgos específicos del modelo fuente no están documentados en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/reah74/Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt-16GB
- Modelo base (cuantizado desde): Blackfrost-Research/Hy4.1-flash-DERISKED (revisión 7b551c3bd6fea8db2df37846b3c4be3c26a1dd17)
- Modelo original upstream: tencent/Hy4.1-flash (revisión principal e0835510…)
- Repositorio de Basalt v0.11.0: commit b561e055e8482b75277ef93afef30b124ce93482 (sin URL directa en la información disponible)
- Perfil de enrutamiento hy4flash-42x512.prof y tablas GSQ-RCO de ISTA-DASLab: publicados por el autor, sin URL directa disponible en la información suministrada
- SHA-256 del paquete: e4dac2eaad0797d7506df7c9c71f6ecd28d0062e65b459a9f6aaeacf3a0a4f95
