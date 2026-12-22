# pefman/qwen4-35b-a3b-nvfp4-v2-phonon

## Resumen

`pefman/qwen4-35b-a3b-nvfp4-v2-phonon` es un pack preconvertido en formato Phonon v2 del checkpoint `nvidia/Qwen4-35B-A3B-NVFP4`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. Lo publica el autor pefman y esta disenado para cargarse directamente en Phonon, un motor de inferencia CUDA en Rust orientado a GPU NVIDIA Blackwell (`sm_120`, serie RTX 50).

El modelo base es un MoE disperso de 35B parametros totales con unos 3B activos por token, 40 capas (30 Gated DeltaNet y 10 de atencion dispersa) y 256 expertos con enrutado top-8. El pack aplica NVFP4 (W4A4) a los expertos enrutados, INT8 por fila a las proyecciones densas, FP8 E4M3 a los pesos de mezcla de hiperconexion, IQ4_NL a la tabla de n-gramas y mantiene los embeddings en BF16.

Su relevancia practica es que comprime el modelo a 31,27 GiB (frente a 41,75 GiB del formato v1) e incluye un drafter de decodificacion especulativa DFlash 2, permitiendo ejecutar un modelo de 35B con hasta 128K de contexto en una GPU consumer Blackwell de 16 GB. La contrapartida es que el contenedor `.phonon` es propietario de Phonon y no es cargable por `transformers`, `llama.cpp` ni otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso: 40 capas (30 Gated DeltaNet, 10 atencion dispersa), 256 expertos, enrutado top-8 |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 128K tokens (131072) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos; INT8 por fila en proyecciones densas; FP8 E4M3 por fila en pesos de mezcla de hiperconexion; IQ4_NL en tabla de n-gramas; BF16 en embeddings; drafter DFlash 2 en INT8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.phonon` (formato v2, unico archivo de 31,27 GiB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet con capas de atencion dispersa dentro de un esquema de mezcla de expertos con 256 expertos y enrutado top-8, lo que reduce el coste por token a unos 3B parametros activos sobre 35B totales. Es un modelo solo de texto: el tower de vision del modelo base no se incluye en este pack. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El pack en si no reentrena el modelo: es una conversion del checkpoint NVFP4 de NVIDIA mediante `phonon convert --profile compact --drafter`. Los expertos enrutados se copian byte a byte en NVFP4; las proyecciones densas se almacenan en INT8 con una escala por fila, los pesos de mezcla de hiperconexion en FP8 E4M3 con escalas por fila, la tabla de n-gramas en IQ4_NL y los embeddings permanecen en BF16. Innovaciones destacadas del formato: layout expert-major con cada experto en un bloque contiguo alineado a 4 KiB, escalas NVFP4 pre-tileadas en el layout que consumen los tensor cores Blackwell, prefill en INT8 W8A8 sobre tensor cores, secciones hot/warm/cold para repartir expertos entre VRAM y RAM fijada, carga zero-copy con secciones alineadas a 2 MiB, hashes BLAKE3 y SHA-256 por seccion y cabecera versionada autodescriptiva. Incluye un drafter DFlash 2 de 5 capas en INT8 que propone varios tokens por paso y que el modelo verifica en una sola pasada; la salida greedy es identica a la decodificacion normal y Phonon desactiva el drafting automaticamente cuando no aporta.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Razonamiento y respuesta multi-turno con ventana de hasta 128K tokens.
- Decodificacion especulativa integrada mediante el drafter DFlash 2, activada por defecto.
- Servidor HTTP compatible con la API de OpenAI incluido en Phonon, de modo que clientes y herramientas existentes funcionan sin cambios.
- Ejecucion en una sola GPU Blackwell consumer de 16 GB, con suelo minimo de 12 GB de VRAM.
- Soporte de offload de expertos a RAM del sistema (32 GB recomendados; 64 GB para mantener todos los expertos descargados y la tabla de n-gramas; minimo 16 GB con fallback a SSD).
- Verificacion de integridad end-to-end del pack mediante hashes por seccion.
- No disponible: soporte de tool calling o function calling, capacidades de agente, vision, audio y modo thinking no aparecen documentados en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el modelo gestiona dialogos multi-turno con hasta 128K tokens de contexto en una unica RTX 50-series de 16 GB, util para prototipado y demos sin depender de la nube.
- Servicio interno compatible con OpenAI: al arrancar `phonon serve` con `--context 131072`, cualquier cliente que hable el protocolo OpenAI puede apuntar a `http://127.0.0.1:8080/v1`, lo que simplifica migrar aplicaciones existentes a inferencia local.
- Procesamiento de documentos largos en ingles: con 128K de contexto se pueden pasar informes, contratos o transcripciones completas en una sola peticion para resumen, extraccion o preguntas y respuestas.
- Evaluacion de cuantizacion NVFP4 en Blackwell: el pack sirve para medir en hardware real el impacto de W4A4 en expertos frente al checkpoint de NVIDIA, con la quality card y las compuertas de calidad (KL y acuerdo top-1) como referencia.
- Despliegue con presupuesto de VRAM ajustado: el esquema hot/warm/cold y el offload de expertos permiten ejecutar el modelo en tarjetas de 12-16 GB con 32-64 GB de RAM del sistema, adecuado para laboratorios con hardware consumer.
- Inferencia de baja latencia con decodificacion especulativa: el drafter DFlash 2 incluido acelera la generacion en escenarios de salida larga sin cambiar la salida greedy, util para generacion de texto en lote o streaming interactivo.
- Integracion en pipelines de investigacion sobre arquitecturas hibridas: al exponer un MoE con capas Gated DeltaNet y atencion dispersa, permite estudiar el comportamiento de estas arquitecturas en tareas de lenguaje largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el pack supera las compuertas de calidad de Phonon (comparacion teacher-forced de distribuciones de salida con divergencia KL y acuerdo top-1, mas una comprobacion de precision greedy en tareas) y que los resultados coinciden con los del pack en formato v1 dentro de las tolerancias, sin cifras concretas.

## Requisitos de hardware

- VRAM: 16 GB recomendados; suelo minimo de 12 GB. El pack ocupa 31,27 GiB en disco, por lo que en tarjetas de 12-16 GB parte de los expertos se descargan a RAM del sistema.
- GPU: NVIDIA Blackwell (`sm_120`, RTX 50-series) obligatoria; no funciona en arquitecturas anteriores.
- RAM del sistema: 32 GB recomendados para offload de expertos; 64 GB para mantener todos los expertos descargados y la tabla de n-gramas en RAM; minimo 16 GB con fallback a SSD.
- Disco: unos 32 GiB libres para el pack y los archivos del tokenizer.
- Software: Linux x86-64, toolkit CUDA (`nvcc` 12.8 o superior; construido y probado con CUDA 13.5), Phonon 2.0.0 o posterior.
- Despliegue: exclusivamente mediante el motor Phonon (`phonon serve`), que expone un servidor HTTP compatible con OpenAI. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| pefman/qwen4-35b-a3b-nvfp4-v2-phonon | 35B totales, ~3B activos | 128K | `.phonon` v2, solo Phonon | Apache 2.0 | 31,27 GiB con drafter DFlash 2 incluido; solo Blackwell |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | no disponible | safetensors NVFP4 | no disponible | Checkpoint fuente de la conversion; requiere un motor que soporte NVFP4 |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | safetensors | no disponible | Modelo base original, con tower de vision; mayor huella de memoria |
| pefman/...-phonon (formato v1) | 35B totales, ~3B activos | 128K | `.phonon` v1 | Apache 2.0 | 41,75 GiB, sin drafter; sustituido por el formato v2 |

## Limitaciones y advertencias

- Formato propietario: el contenedor `.phonon` solo lo carga Phonon; no es compatible con `transformers`, `llama.cpp` ni otros motores de inferencia.
- Plataforma restringida: requiere Linux, CUDA y una GPU NVIDIA Blackwell (`sm_120`); no hay soporte para GPU AMD, Apple Silicon ni GPUs NVIDIA anteriores.
- Solo texto: el tower de vision del modelo base no esta incluido.
- Solo ingles: el campo `language` declara unicamente `en`; el rendimiento en castellano no esta documentado.
- Efectos de cuantizacion: ademas del NVFP4 de NVIDIA en los expertos enrutados, se aplican INT8, FP8 e IQ4_NL a otras partes del modelo; la model card advierte de efectos de cuantizacion (el texto citado se corta en ese punto).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion para este pack.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Qwen/Qwen4-35B-A3B` y del checkpoint de NVIDIA, no disponibles en la informacion proporcionada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pack se creo el 2026-12-22; no hay historial de uso en produccion.
- Requisitos de memoria del sistema: con menos de 32 GB de RAM el offload de expertos puede degradar el rendimiento o depender de SSD.

## Enlaces

- Hugging Face: https://huggingface.co/pefman/qwen4-35b-a3b-nvfp4-v2-phonon
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Phonon (repositorio): https://github.com/pefman/phonon
- Quality card (Markdown): https://huggingface.co/pefman/qwen4-35b-a3b-nvfp4-v2-phonon/blob/main/quality-card.md
- Quality card (JSON): https://huggingface.co/pefman/qwen4-35b-a3b-nvfp4-v2-phonon/blob/main/quality-card.json
- Banner del proyecto: https://raw.githubusercontent.com/pefman/phonon/main/docs/assets/banner.jpg
