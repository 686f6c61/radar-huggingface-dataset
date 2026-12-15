# unigilby/DeepSeek-V4.1-Flash-1214-engram

## Resumen

DeepSeek-V4.1-Flash-1214-engram es un repositorio complementario publicado por el usuario unigilby que contiene exclusivamente las tablas de búsqueda Engram preempaquetadas en formato NVMe FlatEngram para el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No incluye los pesos principales del modelo: son 188,834 GiB repartidos en seis ficheros binarios (engram-l1-r0of1.bin, engram-l14-r0of1.bin, engram-token-map.bin y metadatos) que se emparejan con los paquetes SiOQ del modelo base para ejecutar inferencia en Apple Silicon.

El interés de este repositorio radica en su formato de almacenamiento: las tablas Engram se empaquetan con intercalado de filas para lectura directa desde NVMe mediante mmap sin copia, con cero bits de pérdida de cuantización respecto a los shards originales model-00047-of-00048.safetensors y model-00048-of-00048.safetensors. La verificación de lectura reportada es PASS con 200.004 filas leídas sin discrepancias y latencias p50 de 0,178 ms y p99 de 0,238 ms sobre 32 hilos con F_NOCACHE.

El modelo base es un MoE multimodal con pipeline image-text-to-text, pero sus especificaciones de parámetros, contexto o entrenamiento no están disponibles en la información proporcionada. El repositorio está orientado a hardware Apple Silicon (M3 Ultra y M5 Ultra con 256 GB o 512 GB de memoria unificada) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del modelo base; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sin cuantización en las tablas Engram (0 bits de pérdida respecto al upstream); los paquetes SiOQ compatibles usan 2,1 bpw (DynaMoE) y 2,9 bpw (estático) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Binario NVMe FlatEngram (mmap, row-interleaved); el modelo base usa safetensors |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado de forma independiente, sino un activo derivado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión 1589ebaad349c28fa53ee02584ff0b48c1728522). Las tablas Engram son estructuras de búsqueda asociadas a capas concretas del modelo (l1 y l14, con 384.006.168 y 384.016.682 filas respectivamente) que se empaquetan con el formato FlatEngram de TensorFold para su lectura directa desde almacenamiento NVMe mediante mmap, evitando copias a VRAM.

El empaquetado se realiza con la herramienta zig build dsv41-engram-pack del repositorio gilby/TensorFold (rama sioq). El stack SiOQ (Silicon-Optimized Quantization) es un formato de pesos con mmap sin copia y un conjunto de kernels de precisión mixta orientados a maximizar el rendimiento por ancho de banda de memoria y la fidelidad numérica según la generación de ISA del silicio. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214 (capacidades específicas no detalladas en la información disponible).
- Procesamiento multimodal image-text-to-text según el pipeline declarado.
- Ejecución de inferencia en Apple Silicon mediante Metal, con soporte explícito para M3 Ultra y M5 Ultra.
- Lectura de tablas Engram desde NVMe con mmap sin copia y caché configurable (TF_DSV41_ENGRAM_CACHE) y número de hilos lectores ajustable (TF_DSV41_ENGRAM_READERS).
- Compatibilidad con cuatro paquetes SiOQ del modelo base: L0-nax (M5 Ultra 512 GB), L0-msimd (M3 Ultra 512 GB), DynaMoE-2.1bpw-nax (M5 Ultra 256 GB) y 2.9bpw-nax (M5 Ultra 256 GB).
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de DeepSeek-V4.1-Flash-1214 en Apple Silicon de gama alta: emparejar este repositorio con un paquete SiOQ (por ejemplo L0-nax en M5 Ultra de 512 GB) permite ejecutar el modelo completo con las tablas Engram leídas desde NVMe, sin consumir VRAM adicional (0 B de GPU VRAM según la model card).
- Despliegue con memoria unificada limitada: en configuraciones M5 Ultra de 256 GB, la combinación con DynaMoE-2.1bpw-nax o 2.9bpw-nax reduce el espacio de pesos y deja las tablas Engram en disco, manteniendo el modelo operativo dentro del presupuesto de memoria.
- Servicio de inferencia multimodal image-text-to-text: el pipeline declarado permite atender consultas sobre imágenes y texto en local, útil para prototipos de análisis documental o descripción de imágenes sin depender de APIs externas.
- Evaluación de rendimiento de almacenamiento NVMe: las métricas de lectura reportadas (p50 0,178 ms, p99 0,238 ms con 32 hilos F_NOCACHE) permiten usar el repositorio como banco de pruebas para medir latencia de lectura aleatoria en SSD Apple.
- Reproducción y verificación de integridad: el fichero engram-manifest.json y los hashes sha256 permiten validar que las tablas empaquetadas coinciden con los shards originales del modelo base, útil en pipelines de auditoría de artefactos.
- Regeneración local de tablas Engram: mediante zig build dsv41-engram-pack en gilby/TensorFold se pueden reconstruir las tablas a partir de los safetensors del modelo base, lo que facilita adaptar el empaquetado a otras revisiones o configuraciones.
- Investigación sobre formatos de pesos mmap sin copia: el stack SiOQ y FlatEngram sirven como referencia para estudiar técnicas de carga de pesos por streaming desde disco en arquitecturas con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la información disponible. La model card solo reporta métricas de lectura de las tablas Engram:

| Metrica | Valor |
|---|---|
| Filas verificadas en lectura | 200.004 (0 diferencias) |
| Latencia p50 de lectura | 0,178 ms |
| Latencia p99 de lectura | 0,238 ms |
| Hilos lectores | 32 (F_NOCACHE) |
| Pérdida de cuantización vs upstream | 0 bits |
| VRAM consumida por las tablas | 0 B |

## Requisitos de hardware

- VRAM para las tablas Engram: 0 B (se leen desde NVMe mediante mmap).
- Almacenamiento: 188,834 GiB en disco para este repositorio, más el espacio de los pesos del paquete SiOQ elegido.
- GPU recomendadas: Apple M3 Ultra con 512 GB (paquete L0-msimd) y Apple M5 Ultra con 512 GB (L0-nax) o 256 GB (DynaMoE-2.1bpw-nax y 2.9bpw-nax). No se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU consumer: no aplica; el stack está orientado a Apple Silicon con Metal y memoria unificada.
- Opciones de despliegue: tensorfold-dsv41 serve, con las variables de entorno TF_DSV41_ENGRAM_DIR, TF_DSV41_ASSETS, TF_DSV41_ENGRAM_CACHE (por ejemplo 4194304) y TF_DSV41_ENGRAM_READERS (por ejemplo 32). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de generación: no disponibles. Solo se conocen las latencias de lectura de tablas indicadas en la sección de benchmarks.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento del modelo base que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Este repositorio no contiene los pesos principales del modelo: es imprescindible emparejarlo con uno de los paquetes SiOQ compatibles o regenerar las tablas localmente; por sí solo no permite ejecutar inferencia.
- Dependencia estricta de la revisión del modelo base 1589ebaad349c28fa53ee02584ff0b48c1728522; otras revisiones pueden requerir regenerar las tablas.
- Requiere hardware Apple Silicon (M3 Ultra o M5 Ultra) y el runtime tensorfold-dsv41; no hay soporte documentado para otras plataformas.
- El repositorio ocupa 188,834 GiB en disco, lo que exige almacenamiento NVMe de gran capacidad y rápido.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base.
- La licencia MIT se aplica a este repositorio; las condiciones de uso del modelo base deben consultarse en su propia model card.
- El autor del repositorio (unigilby) no es el desarrollador del modelo base (deepseek-ai); conviene verificar la procedencia y reproducibilidad del empaquetado antes de usarlo en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete SiOQ L0-nax (M5 Ultra 512 GB): https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-nax
- Paquete SiOQ L0-msimd (M3 Ultra 512 GB): https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-L0-msimd
- Paquete SiOQ DynaMoE-2.1bpw-nax (M5 Ultra 256 GB): https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax
- Paquete SiOQ 2.9bpw-nax (M5 Ultra 256 GB): https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
