# precisit/Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD

## Resumen
Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD es una cuantización mixta de precisión del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit para su uso en Apple Silicon con la librería MLX. El modelo mantiene la torre de visión en BF16 sin tocar y aplica una asignación de bits sensible por módulo mediante el método SegKGB, con un tamaño efectivo en memoria de 6,85 bits por parámetro. Es relevante porque demuestra que es posible ejecutar un modelo MoE multimodal de aproximadamente 35.000 millones de parámetros en Macs de 48 GB o más, usando streaming desde SSD para las tablas de n-gramas.

Según la model card, la cuantización logra una divergencia KL de 0,02780 frente a 0,05013 de la versión 4-bit de Unsloth, con un 93,63 % de acuerdo top-1 frente al BF16 completo. El checkpoint incluye 35,48B parámetros cargados en lenguaje y visión, y un total de 56,82B si se incluyen la tabla de n-gramas en SSD (20,48B) y los pesos MTP (0,86B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE cuantizado en MLX, con torre de visión BF16, DeltaNet y atención dispersa |
| Parametros totales | 35,48B cargados en LM y visión; 56,82B totales si se incluye la tabla SSD y MTP |
| Parametros activos | 3B (según el nombre del modelo base, Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 128K tokens (probado en M5 Max con 38,1 tok/s y PASS) |
| Tipos de cuantizacion | Mezcla de 5@64, 6@32, 6@64, 8@32 y 8@64; media de 6,85 bpw en memoria |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (10 shards), formato MLX |

## Arquitectura y entrenamiento
La arquitectura subyacente es un modelo MoE multimodal (pipeline `image-text-to-text`) con torre de visión y mecanismos de atención eficiente que incluyen DeltaNet y atención dispersa. La cuantización se realizó con SegKGB, un método de asignación de precisión mixta que aplica optimización minimax RDO sobre ejes múltiples de inglés, código y matemáticas, con ponderación por margen de decisión (β = 1,0). Se mantienen sin cuantizar los 162 pesos de `hyper_connection` de 4 streams, la torre de visión completa (333 tensores, 446,6M parámetros), los routers MoE y gates de expertos compartidos, las proyecciones `in_proj_a`/`in_proj_b` de DeltaNet, el indexador de atención dispersa, las normas y los `conv1d`.

La tabla de n-gramas PLE se almacena en SSD con formato affine 6@32 (16,69 GiB, 128 shards) y se transmite desde NVMe mediante `ple-store.json`, con una diferencia máxima absoluta de logit de 0,0 respecto a la versión residente. El modelo base es Qwen/Qwen4-35B-A3B en la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`. No se proporciona información detallada sobre el entrenamiento original, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multimodal, con soporte de entrada de imagen y texto.
- Comprensión visual mediante la torre de visión en BF16 sin cuantizar.
- Soporte de tool calling y function calling, validado con 12/12 en la evaluación Tool-Call.
- Razonamiento multidominio, incluyendo matemáticas, código y conocimiento general.
- Modo de razonamiento configurable mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de atención de contexto largo, hasta 128K tokens.

## Casos de uso
- Asistente de visión en local para Mac: el modelo procesa imágenes y texto con la torre de visión completa en BF16, adecuado para usuarios que necesitan privacidad sin depender de servicios en la nube.
- Atención al cliente con contexto largo: la ventana de 128K permite gestionar conversaciones extensas y recuperar información de múltiples turnos en un Mac de 48 GB o superior.
- Generación de código asistida: el rendimiento de 89,02 % en HumanEval+ y el soporte de tool calling lo hacen apto para integrarse en pipelines de desarrollo e IDE locales.
- Razonamiento matemático: el 82,50 % en MATH-500 L4-5 permite resolver problemas de nivel avanzado en entornos sin GPU dedicada.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de la precisión mixta frente a BF16 y 4-bit, con datos de KLD y top-1 publicados.
- Evaluación de modelos en Apple Silicon: útil para medir throughput y memoria en M5 Max y comparar estrategias de almacenamiento en SSD frente a RAM residente.
- Aplicaciones de agentes con múltiples pasos: el soporte de tool calling y el contexto extenso facilitan flujos de agente que requieren llamadas secuenciales a herramientas.

## Benchmarks y rendimiento

| Modelo | RAM cargada | bpw en memoria | KLD 32K | Top-1 | GPQA (198) | MATH L4-5 (120) | HumanEval+ (164) | Triad (482) | Tool-Call |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | — | 16,00 | 0,00000 | 100,00 % | 78,28 % | 86,67 % | 87,80 % | 403/482 | no disponible |
| Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD | 28,28 GiB | 6,85 | 0,02780 | 93,63 % | 78,79 % (156/198) | 82,50 % (99/120) | 89,02 % (146/164) | 401/482 | 12/12 |
| Unsloth 4-bit | 21,77 GiB | — | 0,05013 | no disponible | 75,76 % | 85,83 % | 90,24 % | 401/482 | no disponible |

Evaluación determinista con `temperature=0.0`, `reasoning_effort="low"`, GPQA 8192, MATH 4096 y HumanEval+ 1536, sobre `mlx 0.33.0` y `mlx-vlm 0.8.6`.

## Requisitos de hardware
- RAM objetivo: 48 GB o más en Apple Silicon; la model card indica que no se ha probado todavía en un Mac de 48 GB.
- RAM cargada por defecto con SSD-PLE: 28,28 GiB.
- RAM cargada en modo residente: 44,97 GiB (requiere copiar los archivos `config.resident.json` e `index.resident.json`).
- Pico de memoria en Apple M5 Max de 128 GB: 29,27 GiB a 1K, 31,09 GiB a 64K y 32,98 GiB a 128K.
- Throughput en M5 Max: 75,5 tok/s a 1K, 46,7 tok/s a 64K y 38,1 tok/s a 128K.
- Latencia en arranque en frío: la primera respuesta es un 12-24 % más lenta mientras la caché del sistema operativo calienta los shards de n-gramas en SSD.
- Opciones de despliegue: `mlx-vlm` con soporte de `qwen4_moe` y `ple_storage`; se requiere `ulimit -n 4096` en macOS hasta que se publique la corrección de PLE con mmap compartido en mlx-vlm PR #3096.
- No se proporcionan datos de VRAM para GPU dedicadas; el formato es específico de MLX y Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD | 35,48B cargados (56,82B con SSD y MTP) | 128K | apache-2.0 | Hugging Face, MLX | KLD 0,02780; Triad 401/482 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (nombre comercial) | 128K | no disponible en la información | Hugging Face | KLD 0,00000; Triad 403/482 |
| Unsloth 4-bit | no disponible | no disponible | no disponible | no disponible | KLD 0,05013; Triad 401/482 |

## Limitaciones y advertencias
- La evaluación se realizó con `reasoning_effort="low"` y decodificación greedy; el rendimiento puede variar con otras configuraciones.
- La primera generación tras un arranque en frío es entre un 12 % y un 24 % más lenta por la carga de los shards desde SSD.
- No se ha validado en Macs de 48 GB; el requisito de memoria real en ese tier es incierto.
- La cuantización introduce una divergencia KL de 0,02780 respecto al BF16, con un 93,63 % de acuerdo top-1; existe riesgo de degradación en tareas sensibles a la precisión.
- El modelo depende de versiones específicas de `mlx-vlm` con soporte de `qwen4_moe` y `ple_storage`; sin la corrección de PR #3096 puede requerir ajustes manuales del límite de descriptores de archivo.
- La licencia es Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución.
- Los idiomas soportados no están documentados en la información disponible.
- El tamaño del repositorio es de 48,8 GB, lo que exige espacio en disco y una unidad NVMe para el streaming de la tabla PLE.

## Enlaces
- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de mlx-vlm: no disponible como URL directa en la información; se menciona el PR #3096
- Fact sheet PDF: `qwen4-fact-sheet.pdf` (incluido en el repositorio)
- Fact sheet PNG: `qwen4-fact-sheet.png` (incluido en el repositorio)
