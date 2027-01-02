# ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2

## Resumen

MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 es un paquete de pesos cuantizados del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, en formato EXL3 a 2,8 bits por peso, preparado específicamente para ejecutarse en un clúster de dos NVIDIA DGX Sparks con paralelismo tensorial (TP2). Lo publica el usuario ProprietaryLegal (PLI Labs) y su aportación es la integración: reúne la cuantización de Plus-Ten (45 archivos de pesos intactos) y seis tensores Engram procedentes del empaquetado de Mia-AiLab en un archivo adicional, con un índice actualizado.

El modelo subyacente es un transformer MoE con vision (pipeline image-text-to-text) y capacidades de decodificación especulativa mediante un drafter MTP. La cuantización mixta por experto a 2,8 bpw reduce el peso a unos 203 GB para hacer viable su despliegue en hardware GB10. Es relevante ahora porque, según el autor, el servidor asociado logra leer un prompt en frío de 128K a 5.561 tokens por segundo y generar a 98,4 tokens por segundo en SparkModelBench, cifras del mismo orden que soluciones convencionales de mayor coste.

No es un checkpoint de uso general: requiere el servidor específico del repositorio GitHub asociado y no se carga con Transformers, llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Engram y componente de vision; decodificacion especulativa con drafter MTP (deepseek_v41) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la card cita pruebas con prompts de 128K) |
| Tipos de cuantizacion | EXL3, 2,8 bits por peso, precision mixta por experto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (52 archivos con suma SHA-256) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de DeepSeek, con arquitectura transformer MoE tipo deepseek_v41. El empaquetado incluye 40 capas (model-L00 a model-L39), tres módulos drafter MTP (model-mtp0 a model-mtp2) para decodificación especulativa, embedding, norm final y output head en model-top, y un lector de imágenes en model-vision. Dispone de dos capas Engram (en las capas 1 y 14) cuyas proyecciones (k_weight, q_weight y wkv.weight) se aportan desde el archivo model-engram-from-mia.safetensors, ya que el paquete de Plus-Ten las dejaba delegadas a los archivos originales de DeepSeek.

La cuantización fue realizada por Plus-Ten en EXL3 a 2,8 bits por peso, con anchos de experto distintos entre sí ("algunos en medio bit", según la card). PLI Labs no cuantizó ni convirtió nada: solo añadió el archivo Engram y los seis nombres correspondientes al índice model.safetensors.index.json. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el módulo de visión incluido.
- Generación de código (la card cita escritura de código a 98,4 tokens por segundo en SparkModelBench).
- Razonamiento y tareas de sistema (modelo base con drafter MTP para decodificación especulativa).
- Capacidad multimodal con ventanas de contexto largas (pruebas con prompts de 128K).
- Nombres y configuración en deepseek_v41, con tokenizer y chat template propios.

## Casos de uso

- Despliegue de código en un clúster local de dos DGX Sparks: es el caso de uso principal y el único documentado por el autor; el servidor del repositorio GitHub está preparado para realizar tensor parallel 2 sobre esos dos equipos.
- Programación asistida con contexto largo: el modelo puede procesar repositorios o prompts de 128K en frío a 5.561 tokens/s según las cifras publicadas, lo que reduce la penalización del prellenado en tareas de revisión y generación de código.
- Generación de código en lote: permite nueve peticiones simultáneas (8 code requests más lectura y espera) a 179,5 tokens/s agregados, adecuado para pipelines de generación masiva de código o tests.
- Procesamiento de documentos con imágenes: al ser un pipeline image-text-to-text, puede emplearse en extracción de información de capturas, diagramas técnicos o documentos escaneados.
- Entornos con el 2,8 bpw como requisito: despliegue en hardware limitado a GB10, donde el checkpoint completo no cabría, aceptando la pérdida de precisión asociada a la cuantización.
- Evaluación y benchmarking de servidores de inferencia: el clúster permite medir SparkModelBench y validar el rendimiento de decodificación especulativa con el drafter MTP.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| SparkModelBench, lectura de prompt | 5.561 tokens/s | prompt de 128K en frío |
| SparkModelBench, escritura de código | 98,4 tokens/s | generación |
| SparkModelBench, carga agregada | 179,5 tokens/s | 8 peticiones de código simultáneas, incluyendo lectura y espera |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que las medidas de exactitud están en GitHub y en la página de Plus-Ten.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 203,8 GB en safetensors a 2,8 bpw; debe desplegarse repartido entre dos GPUs con TP2.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10), configuración objetivo y única soportada por el servidor asociado.
- No cabe en tarjetas consumer convencionales (RTX 4090 y similares), tanto por tamaño como por la ausencia de soporte en herramientas estándar.
- Despliegue: exclusivamente mediante el servidor y los scripts del repositorio GitHub DGX-MegaSpeed-Honeypot-...; Transformers, llama.cpp, Ollama, LM Studio y otros no pueden cargarlo. El despliegue usa rsync --delete para replicar los archivos en el segundo Spark, y requiere los archivos 47 y 48 del checkpoint original de DeepSeek (203 GB, revisión 1589ebaa).
- Latencia y throughput: 5.561 tokens/s de prellenado en frío a 128K, 98,4 tokens/s en generación de código y 179,5 tokens/s con 8 peticiones simultáneas (SparkModelBench).

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Hardware objetivo | Herramientas | Licencia |
|---|---|---|---|---|---|
| MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3 (este) | EXL3 2,8 bpw | 203,8 GB | 2x DGX Spark, TP2 | servidor propio (GitHub) | MIT |
| Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | EXL3 2,8 bpw | no disponible | no disponible | no disponible | no disponible |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | EXL3 2,9 bpw | no disponible | no disponible | no disponible | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | completa | 203 GB | no disponible | no disponible | no disponible |

Las otras tres alternativas son los orígenes de los pesos de este paquete. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Cuantización agresiva: 2,8 bits por peso no es el modelo completo; la pérdida de exactitud medida está documentada en GitHub y en la página de Plus-Ten.
- Solo una herramienta lo carga: el servidor específico del repositorio; no es compatible con ecosistemas estándar.
- Saludos muy cortos: según la card, los pesos originales 1214 pueden romper respuestas a un saludo breve ("Hi") y estos también; el servidor incluye una protección activada por defecto que los archivos no llevan.
- Requiere descargar aparte los archivos 47 y 48 del checkpoint de DeepSeek (203 GB), no incluidos.
- El autor no ha realizado la cuantización ni conversión; la procedencia y las revisiones están documentadas y verificables mediante SHA-256.
- Licencia MIT; no se declaran restricciones adicionales de uso comercial en la información disponible.
- No se dispone de datos sobre idiomas soportados ni sobre sesgos.
- Los experimentos de cuantización se realizan por expertos con anchos de bits distintos, lo que complica diagnósticos de precisión por capa.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repositorio GitHub del servidor: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Cuantización original (Plus-Ten): https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Tensores Engram (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo base (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- PLI Labs: https://proprietarylegal.com/labs.html
- Script de unión: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/weights/engram_from_mia.py
