# wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Dense8-Infernix es un artefacto de inferencia empaquetado por el desarrollador independiente wallawalla47 para Infernix, un motor de inferencia en C++/CUDA orientado a ejecutar modelos grandes en una sola GPU de consumo. El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, en la cuantizacion NVFP4 de RadixArk. El artefacto integra en un unico fichero el modelo de texto, la torre de vision, un drafter DFlash2, las cabezas MTP de prediccion multi-token, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas.

La relevancia de este empaquetado es de ingenieria: permite mantener todos los expertos enrutados residentes en VRAM en una RTX 5090 de 32 GB, algo que el checkpoint original no permite directamente. La tabla de n-gramas PLE (160.003.584 filas) se distribuye como volumen separado y se lee en bloques aleatorios de 4 KiB desde NVMe. El artefacto ocupa 24 GB y el volumen FP8 recomendado anade otros 20,5 GB.

Se trata de trabajo de aficionado, segun advierte el propio autor, generado en buena parte con asistencia de IA y que requiere compilar Infernix desde la rama `main` de GitHub en el commit `d592f0fab` o posterior. No hay version de Windows que lo ejecute. La licencia es Apache 2.0 y la calidad declarada (perplejidad 4,7207 con tabla FP8 e INT8 KV) es practicamente identica a la de la conversion bit-exacta alternativa del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForCausalLM) con embeddings por capa (PLE) y modulo MTP |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, q4_g64_fp16), proyecciones densas en 8 bits (q8_g32_fp16), tabla n-gram PLE en FP8 o BF16 empaquetada a 12 bits, cabezas en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix), volumen `.ngram` separado |
| Tamano del artefacto | 24.018.005.248 bytes (22,4 GiB) |
| Tamano del repo | 68,6 GB |
| Tabla n-gram PLE (FP8) | 20.480.462.848 bytes |
| Tabla n-gram PLE (BF16 P12) | 34.493.411.328 bytes |
| Motor requerido | Infernix, commit `d592f0fab` o posterior (adaptador de bucle: `7faa18ab7`) |
| Hardware objetivo | Una RTX 5090 (32 GB), arquitectura Blackwell |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos. Incorpora dos elementos estructurales destacables: embeddings por capa (PLE) que consultan una tabla de n-gramas de 160.003.584 filas, y un modulo de prediccion multi-token (MTP) que actua como drafter especulativo. La cuantizacion NVFP4 de RadixArk mantiene los expertos enrutados en 4 bits con grupo de 64 y escala FP16, mientras que las proyecciones densas que el checkpoint conserva en BF16 se almacenan en 8 bits con grupo de 32. La conversion Dense8 preserva bit a bit los expertos NVFP4 y la tabla n-gram FP8 de RadixArk.

El 7 de diciembre de 2026 se actualizo el artefacto con las nuevas cabezas MTP republicadas por Qwen, sincronizadas bit a bit desde los tensores BF16 del checkpoint original (commit `e45bb9529f`). El resto de objetos del artefacto (modelo de texto, torre de vision, drafter DFlash2, cabeza de propuesta y cribados de cabezas) permanece byte a byte identico a la version anterior, de modo que la salida del modelo no cambia y solo se altera el comportamiento del drafting MTP (`--spec mtp`). La aceptacion de borradores y la velocidad de este nuevo drafter no se han medido. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`, torre de vision incluida en el artefacto).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante tres mecanismos integrados: MTP (`--spec mtp`), drafter DFlash2 y cabeza de propuesta para `--lm-head-draft`.
- Consulta de tabla n-gram PLE en tiempo de inferencia para capas de embedding.
- Soporte de un adaptador de bucle externo (Looped Qwen4-35B-A3B, de Jason Titus, licencia MIT) para iteracion recursiva de capas.
- Sidecar opcional de recorte de rechazos (refusal-cut-v1) para modular el comportamiento de negativa.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue local de un MoE de 35.000 millones en una unica GPU de consumo: el empaquetado mantiene todos los expertos enrutados en los 32 GB de una RTX 5090, lo que permite experimentar con un modelo de esta escala sin infraestructura de centro de datos. Es el escenario principal para el que se construyo el artefacto.
- Investigacion en decodificacion especulativa: la integracion de MTP, DFlash2 y `--lm-head-draft` en un mismo artefacto permite comparar estrategias de drafting sobre el mismo modelo y los mismos prompts. El autor publica cifras de 977-1.000 tok/s con drafting frente a 272 tok/s en decodificacion plana.
- Analisis de imagenes con descripcion textual: la torre de vision incluida habilita tareas de image-text-to-text, como descripcion de capturas, extraccion de datos de documentos escaneados o respuesta a preguntas sobre figuras.
- Evaluacion de cuantizacion NVFP4 en Blackwell: util para medir el impacto real de FP4 en expertos enrutados frente a la conversion bit-exacta alternativa, con perplejidades declaradas de 4,7207 (Dense8) y 4,7195 (bit-exacta) en el mismo conjunto rapido.
- Estudio de embeddings por capa con tablas n-gram: el volumen PLE separado permite investigar el efecto de la tabla FP8 frente a la BF16 P12 (perplejidad 4,7207 frente a 4,7186 con INT8 KV) y del almacenamiento en NVMe con lectura aleatoria de 4 KiB.
- Experimentacion con adaptadores de comportamiento: el sidecar refusal-cut y el adaptador de bucle permiten probar modificaciones de conducta y recursion de capas sin reentrenar el modelo base.
- Banco de pruebas de motores de inferencia: al requerir un commit concreto de Infernix y rechazar compilaciones antiguas, sirve para validar compatibilidad y regresiones del motor en arquitecturas Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas internas de calidad y velocidad:

| Metrica | Dense8 (este artefacto) | Bit-exacta (NVFP4-Infernix) |
|---|---|---|
| Perplejidad (FP8 n-gram, INT8 KV) | 4,7207 | 4,7195 |
| Perplejidad (BF16 P12 n-gram, INT8 KV) | 4,7186 | no disponible |
| Decodificacion plana (tok/s) | 272 | 213 |
| Drafting, prompt 1 (tok/s) | 977-979 | 835-853 |
| Drafting, prompt 2 (tok/s) | 800-804 | no disponible |
| Drafting, prompt 3 (tok/s) | 998-1.000 | no disponible |

Las cifras de drafting corresponden al drafter MTP anterior; las del nuevo drafter MTP del 7 de diciembre de 2026 no se han medido. Las cifras de DFlash2 y de decodificacion plana no se ven afectadas por esa actualizacion.

## Requisitos de hardware

- VRAM: el artefacto ocupa 22,4 GiB y esta disenado para caber integramente, con todos los expertos enrutados residentes, en una GPU de 32 GB. Con overhead de ejecucion y cache KV, el margen es estrecho; la RTX 5090 (32 GB) es el minimo practico declarado.
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) como objetivo declarado. Otras GPU Blackwell con 32 GB o mas deberian ser compatibles; no se confirma soporte en A100, H100 ni RTX 4090 en la informacion disponible.
- Almacenamiento: imprescindible NVMe para el volumen n-gram (20,5 GB en FP8 o 34,5 GB en BF16 P12), que se lee en bloques aleatorios de 4 KiB. No es viable en disco mecanico ni en red.
- Cabe en GPU de consumo: si, en RTX 5090. No en RTX 4090 (24 GB) segun los requisitos declarados.
- Despliegue: exclusivamente mediante el motor Infernix compilado desde GitHub `main` (commit `d592f0fab` o posterior; adaptador de bucle desde `7faa18ab7`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.infernix`.
- Sistema operativo: no hay release de Windows que ejecute el artefacto en la fecha de la informacion.
- Throughput: 272 tok/s en decodificacion plana y 977-1.000 tok/s con drafting en los prompts medidos por el autor. Latencia no reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (medida del autor) | Velocidad plana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix | 35B totales / 3B activos | no disponible | 4,7207 | 272 tok/s | Apache 2.0 | Hugging Face, requiere Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix (bit-exacta) | 35B totales / 3B activos | no disponible | 4,7195 | 213 tok/s | Apache 2.0 | Hugging Face, requiere Infernix |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores. La diferencia practica entre las dos conversiones de Infernix es de velocidad (272 frente a 213 tok/s en plano, 977-1.000 frente a 835-853 tok/s con drafting) a cambio de almacenar las proyecciones densas en 8 bits en lugar de BF16, con una diferencia de perplejidad de 0,0012.

## Limitaciones y advertencias

- Trabajo de aficionado: el autor advierte que el artefacto, la receta de conversion, el motor y buena parte de la model card se generaron con asistencia de IA (mayoritariamente Claude Opus 5.5) y que es probable que no este completo ni sea del todo preciso.
- Formato propietario: los pesos solo son utilizables con Infernix, compilado desde un commit concreto de GitHub. Compilaciones anteriores rechazan el artefacto al no reconocer `Qwen4MoeForCausalLM`. No hay release de Windows.
- Dependencia de NVMe: el volumen n-gram se lee en bloques aleatorios de 4 KiB; el rendimiento se degrada severamente fuera de NVMe local.
- Rendimiento del nuevo drafter MTP sin medir: la aceptacion de borradores y la velocidad del MTP actualizado al 7 de diciembre de 2026 no se han evaluado; las cifras de drafting publicadas corresponden al drafter anterior.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada. Al ser una conversion de pesos, hereda los del modelo base Qwen4-35B-A3B, no documentados aqui.
- Cobertura de idiomas no declarada: no se puede confirmar el soporte multilingue ni la calidad por idioma.
- Longitud de contexto no declarada: no se dispone del dato, lo que impide planificar cargas con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el fichero NOTICE documenta los cambios de la conversion; conviene revisarlo antes de redistribuir. El adaptador de bucle es MIT y el sidecar refusal-cut tiene su propia procedencia.
- Verificacion de integridad: si se descargo el artefacto antes del 7 de diciembre de 2026, hay que volver a descargarlo para obtener el nuevo drafter MTP (nuevo `artifact_id`: `72a2ef967fdd4b38949b9355a78418b9`).
- Margen de VRAM estrecho en 32 GB: cualquier aumento de la cache KV o del contexto reduce el margen disponible para los expertos residentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Conversion bit-exacta alternativa: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Modelo base cuantizado (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
