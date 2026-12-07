# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por inclusionAI, distribuido con licencia MIT. Esta ficha cubre la versión cuantizada en formato GGUF publicada por Xylolabs, pensada para su ejecución con llama.cpp sobre CUDA, Metal o CPU. El modelo base tiene 127.486.405.600 parámetros totales (unos 127,5 mil millones) y una ventana de contexto que, según la tabla de hardware del autor de la cuantización, alcanza los 256K tokens en configuraciones de memoria suficiente.

La relevancia de esta publicación radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante offload de los pesos de los expertos a memoria del sistema, manteniendo los pesos de atención en GPU. El repositorio incluye ocho niveles de cuantización (desde Q8_0 hasta Q2_K), un proyector visual en F16 para entrada de imagen y texto, y matrices de importancia (imatrix) para preservar la calidad en los niveles bajos.

La model card del cuantizador documenta con detalle la degradación de precisión frente a los pesos originales en BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto reservado, lo que facilita elegir el nivel de cuantización adecuado según el hardware y la tolerancia a la pérdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; pipeline image-text-to-text |
| Parametros totales | 127.486.405.600 (unos 127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens en configuraciones de memoria alta; 32K en configuraciones con offload (según tabla del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; proyector visual en F16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), pesos divididos en varias partes por cuantización |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos (MoE) con 127,5 mil millones de parámetros totales, según los pesos en safetensors del modelo original. La model card del cuantizador no detalla el número de expertos, el número de parámetros activos por token, la composición del dataset de entrenamiento ni si se aplicaron etapas de RLHF o DPO; esa información corresponde a la model card del modelo base (inclusionAI/Ling-3.2-air), no incluida en la información disponible.

La innovación destacable de esta publicación es el proceso de cuantización: Xylolabs convirtió los pesos originales en BF16 a GGUF y generó ocho niveles de cuantización utilizando matrices de importancia (imatrix) publicadas en el repositorio (`Ling-3.2-air-2m.imatrix` y `Ling-3.2-air-imat.imatrix`, de 975,29 MB cada una), que guían la asignación de bits en los niveles bajos. Además, se incluye un proyector visual independiente en F16 (`mmproj-Ling-3.2-air-F16.gguf`, 874,64 MB) que habilita la entrada de imagen junto con texto, coherente con la etiqueta de pipeline image-text-to-text.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, con soporte de plantilla de chat mediante la opción `--jinja` de llama.cpp.
- Procesamiento de entrada de imagen y texto (image-text-to-text) gracias al proyector visual incluido en el repositorio.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- Ejecución en llama.cpp sobre CUDA, Metal o CPU, con offload parcial de expertos a memoria del sistema.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo de razonamiento explícito ni audio.

## Casos de uso

- Asistente conversacional multilingüe (inglés y chino): el modelo puede gestionar diálogos multi-turno con contexto largo de hasta 256K tokens en configuraciones de memoria alta, adecuado para atención al cliente o asistentes internos en organizaciones con usuarios de ambos idiomas.
- Análisis de documentos extensos con imágenes: al aceptar entrada image-text-to-text, puede procesar informes, capturas o diagramas junto con texto largo, por ejemplo para extracción de datos de facturas o revisión de documentación técnica.
- Despliegue en estaciones de trabajo con GPU de consumo: con el nivel Q2_K (49,54 GB) y offload de expertos a RAM del sistema (`--n-cpu-moe 43`), puede ejecutarse en equipos con 24 GB de VRAM y suficiente memoria RAM, lo que permite prototipado local sin infraestructura de servidor.
- Servicio de inferencia en un único acelerador profesional: en una H100 de 80 GB cabe el nivel Q3_K_M (61,5 GB) con contexto de 256K, útil para servicios de generación de texto con ventanas de contexto muy amplias en producción.
- Procesamiento por lotes en Mac Studio con memoria unificada: los niveles Q5_K_M y Q8_0 caben en configuraciones de 128 GB a 512 GB de memoria unificada, lo que permite ejecutar el modelo en entornos macOS sin GPU dedicada para tareas de análisis y generación por lotes.
- Evaluación comparativa de cuantizaciones: las métricas de divergencia KL y acuerdo top-1 publicadas por el autor permiten seleccionar el nivel de cuantización según la tolerancia a pérdida de calidad, por ejemplo para investigación sobre el impacto de la cuantización en modelos MoE de gran tamaño.
- Investigación sobre modelos MoE en llama.cpp: el repositorio sirve como referencia para estudiar el rendimiento de llama.cpp con modelos de más de 100 mil millones de parámetros y offload de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor de la cuantización sí publica métricas de fidelidad frente a los pesos originales en BF16:

| Cuantización | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 135,63 GB | 0,013439 | 95,93% | 0,019299 | 95,65% | 0,012510 | 94,92% |
| Q6_K | 111,43 GB | 0,016179 | 95,49% | 0,020734 | 95,33% | 0,014010 | 94,78% |
| Q5_K_M | 97,54 GB | 0,025086 | 94,19% | 0,025801 | 94,57% | 0,018012 | 93,69% |
| Q4_K_M | 80,39 GB | 0,046521 | 92,14% | 0,038319 | 92,92% | 0,029522 | 92,20% |
| Q4_K_S | 75,64 GB | 0,059339 | 91,05% | 0,046017 | 92,59% | 0,033946 | 91,04% |
| IQ4_XS | 71,11 GB | 0,059487 | 91,06% | 0,048973 | 92,12% | 0,037314 | 91,16% |
| Q3_K_M | 61,50 GB | 0,127627 | 87,21% | 0,085816 | 89,53% | 0,075933 | 87,98% |
| Q2_K | 49,54 GB | 0,315024 | 79,78% | 0,200779 | 83,25% | 0,196657 | 81,55% |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel de cuantización; desde 49,54 GB (Q2_K) hasta 135,63 GB (Q8_0) para los pesos, más el proyector visual (874,64 MB) y la caché KV.
- GPU recomendadas según el autor: H100 (80 GB) para Q3_K_M con contexto de 256K; RTX PRO 6000 Blackwell (96 GB) para Q4_K_M; H200 (141 GB) para Q6_K; B200 (192 GB) y B300 (288 GB) para Q8_0.
- GPU de consumo: con 24 GB (RTX 4090 o RTX 3090) o 32 GB (RTX 5090) se puede usar offload de expertos a RAM del sistema con `--n-cpu-moe 43`, manteniendo contexto de 32K. Con 48 GB (RTX 6000 Ada o 2 x 24 GB) también se usa offload.
- Memoria unificada: Mac Studio M5 Max (128 GB) y M5 Ultra (256 GB o 512 GB) pueden ejecutar Q5_K_M y Q8_0 respectivamente; DGX Spark (128 GB unificados) ejecuta Q5_K_M.
- Opciones de despliegue: llama.cpp (versión b11156 o superior) mediante `llama-server`; no se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de tareas ni de modelos alternativos de la misma categoría que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de lenguaje de gran tamaño; debe evaluarse en el dominio de uso.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia MIT: permite uso comercial, pero el aviso `NOTICE` del repositorio atribuye el modelo fuente; conviene revisar las condiciones del modelo base inclusionAI/Ling-3.2-air.
- Calidad en cuantizaciones bajas: Q2_K presenta una degradación notable (acuerdo top-1 del 79,78% en WikiText-2 y KL de 0,315024), por lo que no es recomendable para tareas sensibles a la precisión.
- Requisitos de memoria: incluso el nivel más pequeño (Q2_K, 49,54 GB) excede la VRAM de las GPU de consumo; es necesario offload a RAM del sistema, lo que reduce el rendimiento.
- Dependencia de versión: requiere llama.cpp b11156 o superior; versiones anteriores pueden no cargar el modelo correctamente.
- Contexto: la ventana de 256K solo es alcanzable en configuraciones de memoria alta; en configuraciones con offload el autor indica 32K.
- Parámetros activos: no se dispone del dato, lo que limita la estimación del coste computacional real por token.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Código de llama.cpp (rama referenciada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
