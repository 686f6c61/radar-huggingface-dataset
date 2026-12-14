# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por inclusionAI, distribuido originalmente con licencia MIT y capacidades multimodales de imagen-texto. Esta ficha documenta la versión cuantizada en formato GGUF publicada por Xylolabs, pensada para su ejecución con llama.cpp sobre CUDA, Metal o CPU. El modelo cuenta con aproximadamente 127.500 millones de parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de gran escala que requieren hardware de gama alta o técnicas de offload de expertos a RAM del sistema.

La relevancia de esta publicación radica en que ofrece un conjunto completo de cuantizaciones (desde Q8_0 hasta Q2_K) con métricas de fidelidad respecto a los pesos originales en BF16, algo poco habitual en repositorios de cuantización. El autor documenta divergencia KL y acuerdo top-1 sobre tres conjuntos de evaluación (WikiText-2, chat y held-out), lo que permite a los desarrolladores elegir el nivel de cuantización en función de su presupuesto de memoria y de la pérdida de calidad aceptable.

El modelo soporta inglés y chino, incluye un proyector de visión (mmproj) para entrada de imágenes y está empaquetado en archivos divididos de hasta 4 partes. Su tamaño (679,1 GB de repositorio completo) y el requisito de llama.cpp b11156 o superior condicionan fuertemente su despliegue, orientado a estaciones de trabajo con GPU de 80 GB o superiores, o a configuraciones con memoria unificada de 128 GB o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 127.486.405.600 (aprox. 127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens en configuraciones de 24-48 GB; 256K en configuraciones de 80 GB o más (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión F16 separado (mmproj) |
| Modelo base | inclusionAI/Ling-3.2-air |
| Pipeline | image-text-to-text |
| Requisito de runtime | llama.cpp b11156 o superior |

## Arquitectura y entrenamiento

La información disponible confirma que Ling-3.2-air emplea una arquitectura Mixture of Experts, tal como indican las etiquetas del repositorio y la instrucción de despliegue con `--n-cpu-moe 43`, que sugiere 43 capas o bloques de expertos descargables a RAM del sistema. El modelo es multimodal: incorpora un proyector de visión (`mmproj-Ling-3.2-air-F16.gguf`, 874,64 MB) que permite el procesamiento de entradas de imagen junto con texto, coherente con la etiqueta `image-text-to-text`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones arquitectónicas específicas más allá de la naturaleza MoE. La model card de esta versión se centra exclusivamente en el proceso de cuantización: menciona el uso de matrices de importancia (`Ling-3.2-air-2m.imatrix` e `Ling-3.2-air-imat.imatrix`, de 975,29 MB cada una) y de técnicas OBS/GPTQ para mejorar determinados niveles (Q4_K_M y Q2_K actualizados el 2026-12-08), así como una asignación Pareto de la cuantización con 2,52 millones de tokens para Q5_K_M, Q4_K_S e IQ4_XS.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat vía `--jinja`.
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el proyector de visión incluido.
- Razonamiento y respuesta en inglés y chino.
- Ejecución en llama.cpp sobre CUDA, Metal o CPU, con offload parcial de expertos a RAM del sistema.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Asistente conversacional multimodal en inglés y chino: el modelo puede recibir imágenes junto con texto y mantener conversaciones multi-turno, adecuado para aplicaciones de atención al cliente o soporte técnico donde el usuario adjunta capturas o diagramas.
- Análisis de documentos con imágenes en estaciones de trabajo: con 256K de contexto en configuraciones de 80 GB o más, permite procesar lotes extensos de texto e imágenes en una sola ventana, útil para revisión de contratos o informes con figuras.
- Despliegue en infraestructura con memoria unificada: en Mac Studio M5 Ultra (256 GB) o DGX Spark (128 GB) se puede ejecutar Q8_0 o Q5_K_M respectivamente, lo que habilita prototipado local de un MoE de 127,5 mil millones de parámetros sin clúster de GPU.
- Investigación sobre cuantización: el repositorio incluye métricas KL y top-1 por nivel, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en modelos MoE multimodales.
- Servicio de inferencia con llama-server: la compatibilidad con endpoints permite exponer el modelo como API HTTP interna para equipos de desarrollo que ya utilizan llama.cpp.
- Evaluación comparativa de fidelidad: los archivos imatrix y las tablas de precisión permiten reproducir experimentos de cuantización con OBS/GPTQ y comparar contra los pesos BF16 originales.
- Procesamiento por lotes en CPU con offload: en configuraciones de 24-48 GB, el uso de `--n-cpu-moe 43` mantiene los expertos en RAM del sistema, posibilitando inferencia en equipos con GPU consumer y gran cantidad de RAM.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor publica métricas de fidelidad de cuantización respecto a los pesos BF16 originales:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 135,63 GB | 0,013439 | 95,93% | 0,019299 | 95,65% | 0,012510 | 94,92% |
| Q6_K | 111,43 GB | 0,016179 | 95,49% | 0,020734 | 95,33% | 0,014010 | 94,78% |
| Q5_K_M | 97,59 GB | 0,020138 | 94,85% | 0,025993 | 95,02% | 0,014973 | 94,45% |
| Q4_K_M | 77,56 GB | 0,039148 | 92,78% | 0,029733 | 94,29% | 0,023111 | 93,28% |
| Q4_K_S | 75,67 GB | 0,049425 | 91,79% | 0,040147 | 93,10% | 0,031694 | 91,94% |
| IQ4_XS | 71,07 GB | 0,057970 | 91,07% | 0,045265 | 92,37% | 0,036878 | 91,00% |
| Q3_K_M | 61,50 GB | 0,127627 | 87,21% | 0,085816 | 89,53% | 0,075933 | 87,98% |
| Q2_K | 45,87 GB | 0,257141 | 81,54% | 0,134314 | 86,28% | 0,135815 | 83,80% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 45,87 GB (Q2_K) hasta 135,63 GB (Q8_0) para los pesos; el proyector de visión añade 874,64 MB.
- GPU recomendadas según el autor: H100 (80 GB) para Q3_K_M con 256K de contexto; B200 (192 GB) o B300 (288 GB) para Q8_0; RTX PRO 6000 Blackwell (96 GB) para Q4_K_M.
- GPU consumer: RTX 4090/3090 (24 GB) y RTX 5090 (32 GB) solo mediante offload de expertos a RAM del sistema con `--n-cpu-moe 43`, limitadas a 32K de contexto.
- Memoria unificada: DGX Spark (128 GB) y Mac Studio M5 Max (128 GB) ejecutan Q5_K_M con 256K; Mac Studio M5 Ultra (256 GB y 512 GB) ejecuta Q8_0 con 256K.
- Opciones de despliegue: llama.cpp (llama-server) versión b11156 o superior, con soporte CUDA, Metal y CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de la misma categoría (MoE multimodal de ~127 mil millones de parámetros), por lo que no es posible establecer una comparativa cuantitativa fiable. Los modelos de referencia habituales en este segmento serían otros MoE abiertos de escala similar, pero sus métricas no se incluyen en la documentación disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-air (esta ficha) | ~127,5 mil millones | 32K-256K según hardware | MIT | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- El tamaño del modelo (mínimo 45,87 GB en Q2_K) impide su ejecución en GPU consumer sin offload a RAM del sistema, lo que degrada la latencia.
- Q2_K presenta una divergencia KL notablemente superior (0,257 en WikiText-2) y un acuerdo top-1 del 81,54%, lo que puede afectar a la calidad en tareas sensibles.
- La licencia MIT se hereda del modelo base según declara el autor; conviene verificar los términos del modelo original inclusionAI/Ling-3.2-air antes de uso comercial.
- Requiere llama.cpp b11156 o superior; versiones anteriores pueden no cargar correctamente los archivos divididos o el proyector de visión.
- No se documentan sesgos conocidos, limitaciones de contexto específicas ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Organización Xylolabs en GitHub (referenciada en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/blob/main/BENCHMARKS.md
- Gráfico de divergencia KL media: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/accuracy-top1-dark.png
