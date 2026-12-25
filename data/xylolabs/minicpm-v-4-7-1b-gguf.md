# Xylolabs/MiniCPM-V-4.7-1B-GGUF

## Resumen

MiniCPM-V-4.7-1B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal openbmb/MiniCPM-V-4.7-1B, publicada por Xylolabs el 20 de diciembre de 2026. Se trata de un modelo imagen-texto-a-texto de 1.006.209.856 parámetros (aproximadamente 1B) que procesa imágenes y texto para generar respuestas conversacionales, orientado a despliegue en dispositivos con recursos limitados.

El modelo base pertenece a la familia MiniCPM-V 4.7 de OpenBMB, que según su model card incorpora compresión temprana de tokens visuales dentro del codificador de visión (técnica intra-ViT de LLaVA-UHD v4) y soporte de compresión mixta 4x/16x de tokens visuales. La versión de Xylolabs aplica cuantización con imatrix y ofrece múltiples niveles de precisión (desde Q8_0 hasta Q3_K_M) con tablas de divergencia KL medidas frente a BF16.

Su relevancia actual radica en que permite ejecutar un MLLM de ~1B parámetros en hardware modesto mediante llama.cpp, con pesos que van de 0,60 GB a 1,09 GB más un proyector de visión de 0,73 GB, y con soporte declarado para plataformas móviles y chips de Rockchip, Houmo, Intel, AMD y Arm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto-a-texto; transformer con codificador de visión y compresión temprana de tokens visuales intra-ViT (LLaVA-UHD v4) |
| Parametros totales | 1.006.209.856 (aproximadamente 1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (imatrix); proyector de visión Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base openbmb/MiniCPM-V-4.7-1B) |

## Arquitectura y entrenamiento

La model card del modelo base describe una arquitectura multimodal que combina un codificador de visión con un modelo de lenguaje, e introduce la técnica de compresión temprana intra-ViT procedente de LLaVA-UHD v4: los tokens visuales se comprimen dentro del propio codificador de visión, reduciendo el cómputo en las capas posteriores. Además, admite compresión mixta de tokens visuales 4x/16x, de modo que el desarrollador puede elegir entre mayor detalle visual o menor coste de inferencia según la tarea.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. La model card del base indica que la variante 1B mejora las capacidades fundamentales respecto a MiniCPM-V 4.6 en modo Instruct y supera a Qwen3.5 0.8B en puntuación global y eficiencia de inferencia, aunque no se aportan en la información proporcionada las cifras concretas de esos benchmarks. La versión de Xylolabs es una conversión y cuantización con imatrix del checkpoint `ad9bf379fe` del modelo base, con un proyector de visión separado en Q8_0 de 0,73 GB.

## Capacidades

- Comprensión de imagen individual, múltiples imágenes y vídeo, según la model card del modelo base.
- Generación de texto conversacional a partir de entrada imagen-texto (pipeline image-text-to-text).
- Compresión configurable de tokens visuales (4x/16x) para equilibrar detalle y coste.
- Ejecución en dispositivos móviles y plataformas de chips: iOS, Android, HarmonyOS, Rockchip, Houmo, Intel, AMD y Arm (soporte declarado en la model card del base).
- Compatibilidad con frameworks de inferencia SGLang, vLLM, llama.cpp y Ollama, y de ajuste fino SWIFT y LLaMA-Factory (según la model card del base).
- Soporte de cuantización en GGUF, BNB, AWQ y GPTQ en el ecosistema del modelo base.
- No se documentan en la información disponible capacidades de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Descripción y etiquetado automático de imágenes en local: con llama-mtmd-cli y el proyector Q8_0, el modelo puede generar descripciones de fotos en un portátil sin GPU dedicada, gracias a pesos de 0,60-1,09 GB.
- Asistencia visual en aplicaciones móviles: la model card del base declara soporte para iOS, Android y HarmonyOS, lo que permite integrar descripción de imágenes y respuesta conversacional en apps de accesibilidad.
- Moderación y clasificación de contenido visual: el modelo puede analizar imágenes entrantes y producir texto estructurado para filtrar o etiquetar contenido en pipelines de backend.
- Extracción de información de documentos escaneados en entornos con poca memoria: usando IQ4_XS o Q3_K_M (0,60-0,62 GB) se puede desplegar en dispositivos embebidos con RAM limitada, aceptando la pérdida de precisión documentada (KL medio de 0,0666 y 0,1251 respectivamente).
- Prototipado rápido de aplicaciones multimodales: la compatibilidad con Ollama y llama.cpp permite levantar un endpoint local de imagen-texto en minutos para pruebas de concepto.
- Evaluación e investigación de cuantizaciones: las tablas de KL por cuantización proporcionadas por Xylolabs (WikiText-2, chat y texto reservado) sirven para estudiar el compromiso precisión-tamaño en modelos multimodales pequeños.
- Despliegue en placas con aceleradores de bajo consumo: el soporte declarado para Rockchip, Houmo, Intel, AMD y Arm facilita escenarios de visión por computador en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card de Xylolabs sí incluye una tabla de fidelidad de cuantización frente a BF16, medida en NVIDIA H200 con llama.cpp (b13270, `-ngl 99`):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservado | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,09 GB | 0,00170 | 0,00262 | 0,00228 | 0,00220 | 97,74% | 5/7 |
| Q6_K | 0,95 GB | 0,00337 | 0,00593 | 0,00426 | 0,00452 | 96,78% | 5/7 |
| Q5_K_M | 0,79 GB | 0,01019 | 0,01749 | 0,01332 | 0,01367 | 94,34% | 6/7 |
| Q5_K_S | 0,74 GB | 0,01613 | 0,02884 | 0,02552 | 0,02350 | 92,81% | 6/7 |
| Q4_K_M | 0,69 GB | 0,03088 | 0,05419 | 0,04305 | 0,04271 | 90,19% | 5/7 |
| Q4_K_S | 0,65 GB | 0,03692 | 0,06269 | 0,04930 | 0,04964 | 89,52% | 5/7 |
| IQ4_XS | 0,62 GB | 0,05007 | 0,08478 | 0,06479 | 0,06655 | 87,88% | 5/7 |
| Q3_K_M | 0,60 GB | 0,09821 | 0,16436 | 0,11272 | 0,12510 | 83,46% | 5/7 |

## Requisitos de hardware

- VRAM/RAM estimada: entre aproximadamente 0,60 GB (Q3_K_M) y 1,09 GB (Q8_0) para los pesos del modelo de lenguaje, más 0,73 GB del proyector de visión Q8_0 y el overhead de contexto y KV cache.
- GPU recomendadas: la medición de referencia se hizo en NVIDIA H200 con `-ngl 99`; cualquier GPU con más de ~2 GB de VRAM puede alojar el modelo, aunque no se detallan configuraciones concretas de A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos; la información disponible no especifica modelos concretos de GPU de consumo.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli con archivo mmproj), Ollama, vLLM y SGLang según la model card del base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Xylolabs/MiniCPM-V-4.7-1B-GGUF | ~1B | no disponible | Apache 2.0 | Hugging Face, formato GGUF |
| openbmb/MiniCPM-V-4.7-1B | ~1B | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| MiniCPM-V 4.6 (variante no especificada) | no disponible | no disponible | no disponible en la informacion | mencionado en la model card |
| Qwen3.5 0.8B | ~0.8B | no disponible | no disponible en la informacion | mencionado como rival en la model card del base |

La model card del modelo base afirma que MiniCPM-V 4.7 1B supera a Qwen3.5 0.8B en puntuación global y eficiencia de inferencia, pero no se aportan cifras en la información disponible para verificar la magnitud de esa diferencia. No hay datos de contexto ni de licencia del resto de modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de aproximadamente 1B parámetros, la densidad de capacidades es limitada; la model card del base lo posiciona explícitamente en un presupuesto de recursos restringido.
- Riesgo de alucinación: no se documenta en la información disponible una evaluación específica de alucinaciones; conviene validar las salidas en aplicaciones críticas.
- Las cuantizaciones de menor precisión (IQ4_XS y Q3_K_M, por debajo de 4,5 bpw) muestran degradación significativa: el KL medio pasa de 0,00220 en Q8_0 a 0,12510 en Q3_K_M y la coincidencia Top-1 baja de 97,74% a 83,46%.
- La columna de "respuestas" de la tabla de fidelidad muestra 5/7 o 6/7, lo que indica que algunas respuestas de referencia no se reproducen correctamente en todos los niveles de cuantización.
- Idiomas soportados: no disponible; la model card no enumera los idiomas del modelo.
- Longitud de contexto: no disponible; debe consultarse la documentación del modelo base antes de usarlo en tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio y la licencia del modelo base por si existen condiciones adicionales.
- La model card de Xylolabs indica que la conversión parte del checkpoint `ad9bf379fe`; cambios futuros en el modelo base no se reflejan automáticamente en esta cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- GitHub MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- GitHub MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- Documentación de despliegue: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
