# SLM-Records/Quazim0t0__Byrne-86M-Base

## Resumen

Byrne-86M-Base es un modelo de lenguaje de ~86 millones de parámetros publicado por el autor Dean Byrne (usuario Quazim0t0) dentro de la familia Byrne y alojado en el repositorio SLM-Records/Quazim0t0__Byrne-86M-Base. Se presenta como la base de la familia, un checkpoint destilado en el paso 4000 de un entrenamiento desde cero sobre la arquitectura propietaria SpikeWhaleLM, pensado como punto de partida para continuar preentrenamiento o SFT en lugar de como modelo listo para producción.

El interés técnico reside en la combinación poco habitual de mecanismos en un modelo de escala reducida: atención Multi-head Latent Attention (MLA) con compresión LoRA de consultas y salidas, una sola cabeza KV (MQA), memoria de n-gramas tipo Engram con tabla hasheada, dos capas de hash-lookup, hyper-connections con enrutado Sinkhorn, una pasada de refinamiento HRM y una cabeza extra de Multi-Token Prediction solo para entrenamiento. El contexto declarado es de 4096 tokens y el tokenizador es propio (SpikeTokenizer, greedy longest-match sobre bytes, vocabulario de 16.512 entradas), no BPE.

El modelo es experimental, está etiquetado como non-JEPA y registra 0 descargas y 0 likes en el Hub en el momento de la ficha. Su relevancia es acotada: sirve como referencia para experimentos de arquitectura en el entorno de los modelos pequeños y como base para el modelo de chat derivado Byrne-86M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpikeWhaleLM (transformer denso con MLA + XSA, MQA, hyper-connections, HRM refine, Engram n-gram, hash-lookup, MTP) |
| Parametros totales | 96.944.515 (~86M nominales, embeddings atados) |
| Parametros activos | No aplica (FFN denso, MoE desactivado en esta release) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan formatos GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |
| Capas | 16 |
| Dimensión oculta | 640 |
| Vocabulario | 16.512 (SpikeTokenizer, byte-level greedy longest-match, ChatML-aware) |
| Cabezas de atencion | 10 cabezas de consulta, 1 cabeza KV; RoPE dim 16 / NoPE dim 48 por cabeza |
| Tamano del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

SpikeWhaleLM es un transformer de 16 capas y dimensión oculta 640 con embeddings atados. La atención emplea Multi-head Latent Attention con compresión LoRA de rango 128 en las proyecciones de consulta y salida (XSA), 10 cabezas de consulta y una única cabeza KV (MQA), con QK-norm y una división por cabeza de 16 dimensiones con RoPE y 48 sin RoPE. El bloque de atención se complementa con una memoria Engram de n-gramas: una tabla con compuerta que hashea n-gramas locales de hasta trigramas en 4.096 filas y los mezcla de vuelta en el residual. A ello se suman dos capas de hash-lookup que aportan características direccionables por contenido junto a los embeddings de token, hyper-connections (residuales de anchura expandida con enrutado Sinkhorn en lugar de una suma simple) y una pasada adicional de refinamiento HRM sobre los estados ocultos antes de la cabeza de salida.

El bloque admite MoE pero esta release lo mantiene desactivado: el FFN es denso. La cabeza de Multi-Token Prediction, al estilo de DeepSeek-V3, solo se usa en entrenamiento. El modelo es explícitamente non-JEPA (use_hrm_refine=True, use_jepa=False); la variante Escarda añade JEPA sobre HRM. El entrenamiento se realizó desde cero con créditos de Modal durante la Small Models, Big Adventures Hackathon; no se han publicado detalles sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO, y no se documenta ninguna fase de alineación de esta variante base.

El tokenizador SpikeTokenizer es propio: convierte el texto a UTF-8, después a bytes latin-1 y selecciona la clave más larga del vocabulario que encaja. Incluye como especiales atómicos las etiquetas ChatML de inicio y fin de turno, las etiquetas think, los marcadores de solución y de llamada a herramientas, además de bos, eos, pad y unk. Requiere cargarse con trust_remote_code=True.

## Capacidades

- Generación de texto autoregresiva a partir de una base preentrenada, sin instrucciones ni plantilla de chat fija.
- Extracción de características (tag feature-extraction incluido en el Hub) mediante los estados ocultos del modelo.
- Razonamiento de varios pasos limitado, apoyado en las capas de refinamiento HRM.
- Manejo de tokens especiales ChatML y de marcadores de solución y de herramientas a nivel de tokenizador, aunque la base no está ajustada para seguir instrucciones.
- Predicción de múltiples tokens siguiente en entrenamiento mediante la cabeza MTP (no disponible en inferencia estándar).
- Capacidad multilingüe reducida al inglés declarado.
- No dispone de visión, audio, tool calling entrenado ni modo de pensamiento alineado en esta variante base.

## Casos de uso

- Punto de partida para preentrenamiento continuo: el autor lo describe explícitamente como base para seguir preentrenando o aplicar SFT, por lo que el uso natural es como checkpoint inicial de una pipeline propia en lugar de como modelo final.
- Base para destilación: la revisión de reparación del Engram garantiza que la tabla de n-gramas sea entrenable por bucket, lo que permite destilar o ajustar sobre este base y obtener memoria de n-gramas funcional.
- Investigación sobre arquitecturas alternativas: sirve para evaluar de forma aislada MLA, hyper-connections, HRM refine y Engram en un tamaño de ~86M, donde los tiempos de entrenamiento y el coste de ablación son reducidos.
- Experimentación con tokenizadores propios: permite probar el SpikeTokenizer (greedy longest-match sobre bytes) frente a BPE en tareas de modelado de lenguaje con el mismo presupuesto de cómputo.
- Extracción de características y análisis representacional: los estados ocultos con hash-lookup y engram pueden usarse para estudiar cómo codifica n-gramas locales un modelo pequeño.
- Evaluación comparativa de tokenización y perplejidad en investigación lingüística: métricas como BLiMP (0,7356) y byte_ppl de WikiText-2 (2,3753) permiten medir la adquisición de sintaxis y el coste de modelado en modelos diminutos.
- Prototipado de bajo coste en entornos sin GPU de gama alta: el tamaño de ~86M permite iterar en un portátil o en una GPU consumer pequeña.

## Benchmarks y rendimiento

Evaluación zero-shot de opción múltiple con verosimilitud de continuación (acc_norm normalizado por longitud en bytes):

| Tarea | acc | acc_norm |
|---|---|---|
| arc_easy | 0.4205 | 0.3931 |
| arc_challenge | 0.1877 | 0.2389 |
| hellaswag | 0.2792 | 0.2927 |
| winogrande | 0.5193 | no disponible |
| piqa | 0.5941 | 0.5860 |
| openbookqa | 0.1420 | 0.2820 |
| boolq | 0.6171 | no disponible |

| Métrica adicional | Valor |
|---|---|
| ArithMark-2.0 (acc oficial) | 0.2732 |
| WikiText-2 byte_ppl (↓) | 2.3753 |
| BLiMP (↑) | 0.7356 |

Los resultados corresponden a una base preentrenada de ~86M sin alineación; winogrande por encima del azar (0,5193) es el punto más destacado, mientras que arc_challenge (0,1877) y openbookqa (0,1420) quedan en niveles bajos.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: alrededor de 0,2 GB para los 96,9M de pesos, más caché KV y activaciones; con un contexto de 4096 tokens y una sola cabeza KV el consumo de caché es muy reducido.
- VRAM estimada en fp32: aproximadamente 0,4 GB, en línea con el tamaño del repositorio (0,4 GB).
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; válidas A100, H100, RTX 4090, RTX 3090, RTX 3060 e incluso GPU integradas.
- Cabe en GPU consumer sin problemas y también en CPU para inferencia y ajuste ligero.
- Opciones de despliegue: transformers con AutoModelForCausalLM y trust_remote_code=True; no se han documentado conversiones a GGUF, llama.cpp, Ollama, vLLM ni TGI, y el código personalizado (custom_code) puede impedir que estos motores lo carguen directamente.
- Latencia y throughput: no disponibles en la información publicada; por escala, el modelo debe ser rápido en GPU consumer, pero no hay medidas oficiales.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de tamaño, alternativas de la misma categoría serían Pythia-70M o GPT-2 (124M), pero no se ofrecen datos de rendimiento del modelo ni comparaciones oficiales, por lo que no se puede establecer una tabla cuantitativa fiable.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Byrne-86M-Base | 96,9M | 4096 | en | Apache 2.0 | Base experimental, 0 descargas |
| Alternativas de ~100M | No disponible en la fuente | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base sin alineación: no sigue instrucciones ni mantiene plantillas de chat de forma fiable, pese a que el tokenizador reconozca marcas ChatML; para uso conversacional hay que usar la variante Byrne-86M.
- Riesgo alto de alucinación y de generación incoherente: los benchmarks de razonamiento (arc_challenge 0,1877, openbookqa 0,1420) indican capacidad de comprensión muy limitada.
- Solo inglés declarado; el vocabulario y los datos no cubren otros idiomas.
- Contexto corto (4096 tokens) frente a los modelos actuales, lo que restringe tareas de documentos largos.
- Arquitectura y tokenizador personalizados: obligan a trust_remote_code=True, lo que implica ejecutar código del repositorio y reduce la portabilidad a motores de inferencia estándar. La integración en vLLM, llama.cpp u Ollama no está documentada.
- Carácter experimental: etiqueta experimental, MoE desactivado, JEPA ausente y cabeza MTP solo de entrenamiento; las peculiaridades del bloque pueden cambiar entre revisiones.
- Incidencia documentada en los pesos originales: el Engram estaba degenerado (todos los tokens colisionaban en el bucket 0 por el compresor LSH congelado); la revisión actual rescalea el compresor y difunde el vector aprendido del bucket 0 a toda la tabla, con salidas idénticas bit a bit. Conviene fijar la revisión concreta del repositorio en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; no hay restricciones adicionales publicadas, pero el modelo no está pensado para aplicaciones de producción por su calidad.
- Sin datos de sesgos ni de evaluación de seguridad; con 0 descargas no hay evidencia de comunidad que los documente.
- El identificador del repositorio combina dos rutas (SLM-Records/Quazim0t0__Byrne-86M-Base) frente a la URL de la model card (Quazim0t0/Byrne-86M-Base); conviene verificar cuál es la ruta activa antes de automatizar descargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Quazim0t0__Byrne-86M-Base
- Ruta alternativa indicada en la model card: https://huggingface.co/Quazim0t0/Byrne-86M-Base
- Variante de chat relacionada: https://huggingface.co/Quazim0t0/Byrne-86M
- Visor de arquitectura (hfviewer): https://hfviewer.com/Quazim0t0/Byrne-86M-Base
- Dataset ArithMark-2.0 de AxiomicLabs: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
