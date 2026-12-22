# VADAGIN/MORPH-Qwen3.5-2B-MoE-A1.3B-abliterated

## Resumen

MORPH-Qwen3.5-2B-MoE-A1.3B-abliterated es un paquete de pesos comprimidos sin pérdida (representación-lossless) publicado por el usuario VADAGIN sobre el modelo comunitario Qwen3.5-2B-MoE-A1.3B-abliterated, distribuido originalmente en formato GGUF por mradermacher. No es un modelo nuevo entrenado desde cero, sino un contenedor MORPH que empaqueta los bytes codificados originales de cada tensor (patrones de bits FP16 exactos y bloques nativos Q4_K/Q5_0/Q6_K/Q8_0 con sus escalas, mínimos y campos de formato) y reconstruye los GGUF bit a bit.

La relevancia del proyecto es metodológica: demuestra que se puede reducir el tamaño de un GGUF sin dequantizar ni recuantizar, manteniendo fidelidad token a token en generación greedy. El paquete Q4_K_M ocupa 1.277.867.340 bytes frente a los 1.34 GB del original (ratio 0,9619), con verificación byte a byte de los 440 tensores. El autor documenta honestamente que el techo de compresión sin pérdida es de aproximadamente un 4 %, ya que los cuantizados empaquetados son de alta entropía.

El modelo subyacente es un Qwen3.5 de 2B parámetros totales con arquitectura MoE y 1.3B parámetros activos, en una variante "abliterated" (sin rechazo aprendido), con licencia Apache 2.0 y metadatos del Hub que indican 1.888.165.696 parámetros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5) |
| Parametros totales | 1.888.165.696 (metadatos Hub); 2B nominales |
| Parametros activos | 1.3B (A1.3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1.34 GB), F16 (3.79 GB); bloques nativos Q4_K/Q5_0/Q6_K/Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado MORPH, reconstruible a GGUF) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-2B con arquitectura Mixture-of-Experts de 2B parámetros totales y 1.3B activos por token. La variante "abliterated" procede de un proceso de ablación de direcciones de rechazo sobre el modelo original, práctica habitual en la comunidad para eliminar comportamientos de negativa aprendidos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo subyacente.

La capa técnica diferencial de este repositorio es MORPH, un esquema de compresión sin pérdida de representación implementado en `codec_native.py` y `native_pack_to_gguf.py`. MORPH no dequantiza ni recuantiza: conserva el tipo GGML de cada tensor y todos los metadatos (arquitectura, hiperparámetros, tokenizador, plantilla de chat, file_type). La verificación incluye sha256 por tensor en `index.json`, coincidencia de los 1.328.512.256 bytes de tensores y 59 campos KV en Q4_K_M, y chats greedy token a token idénticos a los originales. El autor señala que un objetivo de ~120 MB exigiría recuantización con pérdida, que la herramienta rechaza hacer de forma silenciosa; una ejecución anterior defectuosa (dequantizar + recuantizar a rejilla de 4 bits) fue eliminada del repositorio.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`, `endpoints_compatible`).
- Razonamiento y matemáticas básicas: la model card cita pruebas greedy con identidad, fibonacci y un problema de trenes.
- Generación de código y asistencia técnica, heredada del modelo Qwen3.5 subyacente.
- Variante abliterated: ausencia de mecanismos de rechazo aprendidos, lo que amplía el rango de respuestas generadas.
- Compatibilidad con endpoints de inferencia estándar (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni modo thinking en la información disponible.

## Casos de uso

- Distribución eficiente de GGUF en entornos con ancho de banda limitado: el paquete Q4_K_M reduce un 3,8 % el tamaño respecto al original sin pérdida de fidelidad, útil para réplicas de modelos en registros internos o CDN.
- Archivado reproducible de cuantizaciones: al reconstruir los GGUF byte a byte, sirve como formato de almacenamiento verificable con sha256 por tensor para auditorías de cadena de suministro de modelos.
- Inferencia local en GPU de consumo: el GGUF Q4_K_M de 1,34 GB cabe en GPUs de 8 GB o menos con llama.cpp u Ollama tras reconstruir el archivo.
- Evaluación de técnicas de compresión: banco de pruebas para investigadores que comparan compresión sin pérdida frente a recuantización con pérdida en modelos MoE pequeños.
- Asistente conversacional ligero sin filtros de rechazo: la variante abliterated permite desplegar un chatbot local para investigación sobre comportamiento de modelos sin mecanismos de negativa.
- Integración en pipelines de CI/CD para validación de modelos: los scripts de verificación (sha256, comparación de KV y chats greedy) permiten comprobar automáticamente que un GGUF reconstruido es idéntico al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de reconstrucción:

| Metrica | Valor |
|---|---|
| Tamano Q4_K_M original | 1.34 GB |
| Tamano paquete MORPH Q4_K_M | 1.277.867.340 B |
| Ratio de compresion | 0,9619 |
| Tensores verificados byte a byte | 440/440 |
| Bytes de tensores coincidentes (Q4_K_M) | 1.328.512.256 |
| Campos KV coincidentes | 59 |
| Fidelidad en generacion greedy | token a token identica |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5-2 GB con Q4_K_M tras reconstruir el GGUF; ~4-5 GB con F16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090); en datacenter, A100/H100 sobran para este tamaño.
- Cabe en GPU consumer: sí, en modelos con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el paquete MORPH requiere reconstruir primero el GGUF con `native_pack_to_gguf.py`. vLLM y TGI no están documentados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MORPH-Qwen3.5-2B-MoE-A1.3B-abliterated | 2B totales / 1.3B activos | no disponible | Apache 2.0 | GGUF empaquetado MORPH | Compresion sin perdida, variante abliterated |
| Qwen3.5-2B-MoE-A1.3B (original) | 2B / 1.3B | no disponible | Apache 2.0 | GGUF / safetensors | Modelo base sin ablacion |
| mradermacher Qwen3.5-2B-MoE-A1.3B-abliterated GGUF | 2B / 1.3B | no disponible | Apache 2.0 | GGUF (Q4_K_M, F16) | Fuente directa del paquete MORPH |

## Limitaciones y advertencias

- La compresión sin pérdida tiene un techo medido de ~4 %; no esperar reducciones drásticas de tamaño.
- El paquete MORPH no es un GGUF directamente cargable: requiere ejecutar `native_pack_to_gguf.py` para reconstruir el archivo antes de la inferencia.
- La variante abliterated elimina mecanismos de rechazo, lo que incrementa el riesgo de respuestas inapropiadas o dañinas en producción; no se recomienda su despliegue sin filtros adicionales.
- Riesgo de alucinación propio de un modelo de 2B parámetros, agravado por el tamaño reducido.
- No hay información sobre idiomas soportados ni longitud de contexto; verificar antes de usar en casos que dependan de contexto largo o multilingüismo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo subyacente y las cuantizaciones de terceros pueden tener condiciones adicionales no documentadas aquí.
- El repositorio tiene 0 likes y 1150 descargas; es un proyecto comunitario sin validación externa más allá de las verificaciones del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/VADAGIN/MORPH-Qwen3.5-2B-MoE-A1.3B-abliterated
- Repositorio MORPH: https://github.com/VadiganEXE/MORPH
- Modelo fuente GGUF (mradermacher): no disponible como enlace directo en la información proporcionada
