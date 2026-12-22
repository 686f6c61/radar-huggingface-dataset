# txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated

## Resumen

`txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated` es una cuantización GGUF de un solo archivo del modelo Qwen4-35B-A3B en su variante "abliterated" (sin rechazo), publicada por el usuario txgcdtmz. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales, 3.000 millones activos por token y una tabla PLE (per-layer embedding) de 20.500 millones de parámetros. La particularidad de esta ficha es que combina los pesos UD-Q4_K_M de SC117 (abliterated) con la tabla engram Q8_0 publicada por unsloth, fusionados con `llama-gguf-split --merge` en un único GGUF de 45,42 GB.

El modelo declara soporte para 1.048.576 tokens de contexto (con configuraciones probadas de 512K, 416K, 256K y 128K), incluye un codificador visual de 27 capas (que requiere un mmproj externo) y admite decodificación especulativa DFlash2 y MTP. Está orientado a entornos con VRAM limitada que descargan los expertos a memoria del sistema y mantienen la tabla PLE en CPU, y su licencia Apache-2.0 lo hace apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla PLE (per-layer embedding) y codificador visual de 27 capas |
| Parametros totales | 35B (metadatos del Hub: 56.376.690.560) |
| Parametros activos | 3B (MoE) + 20,5B en tabla PLE |
| Longitud de contexto | 1.048.576 (entrenado); configuraciones probadas de 512K, 416K, 256K y 128K |
| Tipos de cuantizacion | UD-Q4_K_M (mezcla Q4_K / Q5_K / Q8_0) para pesos; tabla PLE en Q8_0 (21,76 GB); KV cache int8 (recomendado), q4_0 y fp16 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un solo archivo, 45,42 GB, 912 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B de parámetros totales y 3B activos por token, al que se añade una tabla PLE (`per_layer_token_embd.weight`) de dimensiones 128 × 160.003.584 y 21,76 GB en Q8_0. Esta tabla es una estructura de n-gramas / engram que se consulta por capa y se recomienda mantener residente en memoria de CPU (`-ot per_layer_token_embd=CPU`). El modelo incluye además un codificador visual de 27 capas que no está en los pesos de texto y requiere un `mmproj-BF16.gguf` externo (902.822.144 bytes) junto con el motor Strata 0.1.84 o superior para leer imágenes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. La variante "abliterated" procede del modelo base de SC117, que elimina o atenúa los mecanismos de rechazo del modelo original; el autor de esta ficha no documenta el método concreto de abliteración. La innovación técnica destacable de esta publicación es la sustitución de la tabla PLE IQ4_NL de 11,5 GB de SC117 por la tabla engram Q8_0 de unsloth (21,76 GB), lo que mejora la precisión de la consulta de n-gramas a costa de aumentar el archivo de 35,18 GB a 45,42 GB. El proceso de fusión solo reescribe el header y los offsets del contenedor, sin modificar los pesos.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento con modo de pensamiento (etiquetas think), que añade tokens de razonamiento antes de la respuesta.
- Generación de código: el autor documenta la generación de una escena Three.js completa de un solo prompt (21 minutos, 154,8K tokens de entrada, 5,9K de salida).
- Comprensión de imágenes mediante el codificador visual de 27 capas y el mmproj externo (lectura de imágenes en CPU, hasta 300 image tokens por imagen).
- Contexto largo de hasta 1.048.576 tokens, con configuraciones prácticas de 512K, 416K, 256K y 128K.
- Decodificación especulativa DFlash2 (Strata 0.1.77+, RTX 20 series o superior) y MTP como runtime alternativo.
- No se documenta soporte de tool calling ni de function calling en la información proporcionada.
- No se documenta soporte de audio.

## Casos de uso

- Asistente conversacional de contexto largo: con 512K tokens de ventana y KV cache int8, el modelo puede mantener sesiones extensas con historial completo sin truncar, adecuado para análisis de documentos largos o conversaciones multi-turno prolongadas.
- Generación de código frontend en un solo prompt: el autor demuestra la creación de una escena Three.js interactiva (arrastrar, rotar, zoom) a partir de un único prompt de 154,8K tokens, lo que lo hace útil para prototipado rápido de escenas 3D o aplicaciones web completas.
- Análisis de imágenes con preguntas y respuestas: con el mmproj-BF16 y Strata 0.1.84, el modelo responde preguntas sobre imágenes (2,2 s para imágenes pequeñas, 6,05 s para 1024×768 en una RTX 4060 de 8 GB), útil para descripción de capturas o extracción de información visual.
- Despliegue en equipos con VRAM limitada: al mantener los expertos en caché y la tabla PLE en CPU, el modelo funciona en una RTX 4060 Laptop de 8 GB con 32 GB de RAM, lo que permite inferencia local de un MoE de 35B en hardware de consumo.
- Procesamiento de documentos extensos en chino e inglés: el contexto de hasta 512K tokens y el soporte bilingüe permiten resumir, extraer y responder preguntas sobre corpus largos en ambos idiomas.
- Integración en pipelines con decodificación especulativa: las configuraciones DFlash2 (128K a 416K) alcanzan entre 60 y 68 tok/s en decodificación, adecuadas para servicios interactivos donde la latencia importa.
- Investigación sobre modelos sin rechazo: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de negativa, útil para evaluación de sesgos y robustez en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en una RTX 4060 Laptop de 8 GB con 32 GB de RAM, Q4_K_M, PLE Q8 y KV int8 con Strata:

| Configuracion | Expertos en cache | Decodificacion 18K (tok/s) | Decodificacion 90K (tok/s) | Lectura en frio 90K | Codigo corto (tok/s) |
|---|---:|---:|---:|---:|---:|
| 512K sin DFlash2 | 1152 | 51,0 | — | — | 51,0 |
| 512K DFlash2 | 648 | 60,3–61,1 | 50,1 | 247,7 s | 91,8 |
| 416K DFlash2 | 760 | 65,8 | 59,7 | 57,4 s | 80,0 |
| 256K DFlash2 (rope nativo) | 880 | 67,4 | 62,1 | 52,4 s | 73,6 |
| 128K DFlash2 (rope nativo) | 1080 | 68,1 | 65,2 | 45,6 s | 78,3 |

Otras mediciones del autor: la línea base 512K decodifica a 49–51 tok/s y procesa un prompt de 14,3K tokens en unos 8,7 s (≈1,65K tok/s), con un arranque de unos 19 s. Con `--kv q4_0` el rendimiento empeora (57,5 tok/s a 18K y 61,3 a 90K en 128K) y con `--kv fp16` también (65,2 tok/s a 18K, con el doble de memoria KV). Las configuraciones de 512K y 416K usan YaRN con factor 2; 256K y 128K son la longitud nativa de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo GGUF ocupa 45,42 GB, de los cuales la tabla PLE (21,76 GB) se recomienda en CPU. El autor ejecuta el modelo en una RTX 4060 Laptop de 8 GB con 32 GB de RAM del sistema.
- GPU recomendadas: el autor solo documenta RTX 4060 Laptop de 8 GB; DFlash2 requiere NVIDIA RTX 20 series o superior.
- Cabe en GPU de consumo: sí, con descarga de expertos y PLE a memoria del sistema (verificado en RTX 4060 de 8 GB).
- Opciones de despliegue: llama.cpp (versión con soporte de tokenizador `qwen4`, b12971 / PR #33626 o superior), Strata 0.1.77+ (recomendado, con configuraciones DFlash2 y visión) y runtime MTP (opcional, más lento).
- Latencia y throughput: 49–68 tok/s en decodificación según configuración y longitud de contexto; lectura en frío de 90K entre 45,6 s (128K) y 247,7 s (512K); arranque de unos 19 s.
- Para Strata se requiere una conversión previa con `tools/qwen4_split_gguf.py` (≈1 minuto y 23 GB de espacio temporal) y `--ple-io mmap` con caché de filas PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated | 35B totales / 3B activos + 20,5B PLE | 1.048.576 | Apache-2.0 | GGUF, 45,42 GB | PLE Q8_0, abliterated |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | GGUF, ≈35,18 GB | PLE IQ4_NL de 11,5 GB; base de esta ficha |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | GGUF + engram Q8_0 | Publica la tabla engram Q8_0 y el mmproj-BF16 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes; la diferencia documentada es la precisión de la tabla PLE (Q8_0 frente a IQ4_NL) y el tamaño resultante del archivo.

## Limitaciones y advertencias

- La variante abliterated elimina o atenúa los mecanismos de rechazo: puede producir contenido que el modelo original rechazaría y requiere filtros y políticas de uso adicionales en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinación.
- Idiomas limitados a chino e inglés; no se documenta soporte de español ni de otros idiomas.
- La lectura de imágenes requiere descargar un mmproj externo (902.822.144 bytes) y usar Strata 0.1.84+; el codificador visual no está incluido en los pesos de texto.
- DFlash2 y MTP requieren runtimes específicos (Strata 0.1.77+ o el runtime MTP) y pesos de drafter externos (RadixArk/Qwen4-35B-A3B-Dflash2, ≈0,8 GB); no funcionan en llama.cpp estándar.
- El contexto de 512K y 416K usa YaRN con factor 2; solo 256K y 128K son longitudes nativas de entrenamiento.
- El tamaño del archivo (45,42 GB) exige espacio en disco y memoria considerables; la tabla PLE debe residir en CPU o memoria mapeada para no agotar la VRAM.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated.
- No se documenta soporte de tool calling ni de function calling, lo que limita su integración en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated
- Modelo base (abliterated): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Documentación incluida en el repo: `DFLASH2.md`, `VISION.md`, `MTP.md`, `NOTICE`, `checksums.sha256`
- Demos incluidas: `demos/rainy-konbini.zip`, `demos/rainy-konbini-prompt.md`, `demos/images/`
- Configuraciones Strata: `strata-configs/` (512K, 416K, 256K, 128K y visión)
