# netprojects/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la colección de cuantizaciones GGUF publicada por NetProjects (netprojects) del modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) con capacidad multimodal imagen-texto (pipeline image-text-to-text) desarrollado por el equipo Qwen. El modelo está pensado para su ejecución en llama.cpp y llama-server, con cuantizaciones optimizadas por tensor (per-tensor) que buscan reducir la degradación frente al modelo original en BF16.

La relevancia de esta publicación reside en el trabajo de cuantización: cada tensor recibe un tipo de cuantización distinto según su sensibilidad, y algunas variantes (LayerFit) ajustan los escalares de bloque frente a las salidas del modelo original. El autor publica métricas de divergencia KL y de coincidencia del token más probable frente a Q8_0 y frente a BF16, así como resultados en 50 preguntas de GSM8K, lo que permite elegir el equilibrio entre tamaño en disco y fidelidad.

El repositorio incluye un proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB) compatible con todos los ficheros, y los pesos se actualizaron el 8 de diciembre de 2026 para incluir la cabeza MTP publicada por Qwen el 7 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención y linear attention; multimodal imagen-texto; el autor menciona además hyper-connections |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo); no se detalla desglose en la información disponible |
| Longitud de contexto | No disponible en la ficha; el ejemplo de ejecución usa `-c 32768` |
| Tipos de cuantizacion | IQ2_M, LayerFit-Q2_K_XL, IQ3_XXS, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_0; proyector mmproj en BF16 |
| Idiomas soportados | No disponible en los metadatos del Hub; la evaluación de KL con BF16 se realizó sobre texto de ocho dominios en cinco idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors originales convertidos a BF16 GGUF y cuantizados); mmproj GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con atención y linear attention, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction). Los pesos de atención, linear attention, experto compartido y hyper-connections son los que atraviesan todos los tokens, razón por la cual el autor mantiene esos tensores en Q8_0 en las cuantizaciones más agresivas (IQ2_M, LayerFit-Q2_K_XL y LayerFit-Q3_K_XL). La cabeza MTP se incorporó en una actualización del 8 de diciembre de 2026.

Sobre el entrenamiento del modelo base no se proporciona información en la fuente (número de tokens, composición del dataset, si hubo RLHF o DPO): no disponible. En cuanto al proceso de cuantización: la conversión a BF16 GGUF se hizo con el convertidor de llama.cpp; la importance matrix se calculó sobre texto general de calibración (300 × 512 tokens); los tipos por tensor siguen el layout dinámico de Unsloth para este modelo, leído de sus cabeceras y aplicado con llama.cpp estándar a los BF16 e imatrix propios. En LayerFit-Q2_K_XL y LayerFit-Q3_K_XL se ajustaron además los escalares de bloque de esos pesos y de la capa de salida frente a las salidas del modelo original. La Q4_K_M se actualizó el 27 de diciembre de 2026 moviendo su tabla de n-gramas a IQ4_NL, reduciendo el fichero de 37,7 GB a 35,2 GB.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Comprensión de imágenes (pipeline `image-text-to-text` mediante `mmproj-Qwen4-35B-A3B-BF16.gguf`).
- Llamada a herramientas (tool calling): el autor indica que cada fichero superó una comprobación de `llama-server` con respuesta de texto, tool call y descripción de imagen; la ejecución sugerida usa `--jinja`.
- Modo de razonamiento: las métricas de GSM8K se obtuvieron con "thinking off", lo que implica la existencia de un modo de razonamiento activable; no se detalla su comportamiento.
- Decodificación acelerada mediante la cabeza MTP incluida en los pesos actualizados.
- Capacidad multimodal de imagen descrita en el repositorio; no se detalla soporte de audio en la información disponible.
- Capacidades multilingües: la evaluación de KL usó texto en cinco idiomas, pero la ficha no lista los idiomas soportados.

## Casos de uso

- Atención al cliente multimodal: con el proyector `mmproj` activo, un asistente puede responder a capturas de pantalla, fotos de producto o documentos escaneados, manteniendo conversaciones multi-turno; la variante Q4_K_XL ocupa 38,8 GB y cabe en GPUs de 48 GB junto con el proyector.
- Asistentes de código con tool calling: el soporte de `--jinja` y de tool calls verificado en llama-server permite integrar el modelo detrás de frameworks de agentes que invocan herramientas (ejecución de tests, consulta de bases de código) en pipelines de CI/CD.
- Inferencia local en estación de trabajo: la variante LayerFit-Q3_K_XL (30,9 GB) o IQ3_XXS (28,7 GB) permite ejecutar el modelo en GPUs de 32 GB o en configuraciones híbridas CPU/GPU con llama.cpp, manteniendo una fidelidad verificada (KL 0,094 en LayerFit-Q3_K_XL frente a BF16).
- Resolución de problemas matemáticos paso a paso: el autor evalúa el modelo en 50 preguntas de GSM8K con 48/50 aciertos en las cuantizaciones Q2_K_XL, Q3_K_XL, Q4_K_M y Q5_K_XL, lo que lo hace apto para ejercicios escolares y cálculo de cuota/impagos en productos financieros.
- Descripción y clasificación de imágenes en lotes: mediante llama-server con el proyector multimodal, se puede desplegar un servicio interno que genere descripciones para catalogación de inventario o accesibilidad.
- Prototipado y evaluación de modelos MoE: las métricas publicadas (KLD frente a Q8_0, KL frente a BF16, coincidencia de token más probable y GSM8K) sirven para seleccionar la cuantización en función del presupuesto de memoria y la tolerancia a degradación antes de pasar a producción.

## Benchmarks y rendimiento

El autor publica métricas propias de cuantización, no benchmarks estándar del modelo base.

| Variante | Tamano | KLD vs Q8_0 | Coincidencia token top vs Q8_0 | KL vs BF16 (8 dominios) | GSM8K (50) |
|---|---|---|---|---|---|
| IQ2_M | 27,1 GB | 0,0964 | 87,5% | – | – |
| LayerFit-Q2_K_XL | 28,0 GB | 0,0778 | 88,1% | 0,151 | 48 |
| IQ3_XXS | 28,7 GB | 0,0673 | 89,1% | – | – |
| LayerFit-Q3_K_XL | 30,9 GB | 0,0482 | 90,6% | 0,094 | 48 |
| Q4_K_M | 35,2 GB | – | – | 0,060 | 48 |
| Q4_K_XL (recomendado) | 38,8 GB | 0,0236 | 93,8% | – | – |
| Q5_K_XL | 39,4 GB | – | – | 0,044 | 48 |
| Q6_K_XL | 44,5 GB | 0,0157 | 95,4% | – | – |
| Q8_0 | 60,0 GB | 0,0124 | 95,4% | – | – |

Además, el autor cita resultados de QuantMark: Q6_K_XL obtiene un 97,33% de fidelidad (el más alto en la clase de 48 GB por memoria total) y Q8_0 un 97,58%. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en función del fichero GGUF: 27,1 GB (IQ2_M) hasta 60,0 GB (Q8_0), más 0,9 GB del proyector si se usa imagen y el espacio para la caché KV (dependiente del contexto elegido).
- GPU recomendadas: el autor destaca la clase de 48 GB para Q6_K_XL; Q4_K_XL (38,8 GB) cabe en GPUs de 48 GB (A6000, L40, RTX 6000 Ada, A40); Q3_K_XL (30,9 GB) e IQ3_XXS (28,7 GB) caben en 32 GB (A100 40GB con holgura, RTX 5090, V100 32GB); IQ2_M y Q2_K_XL (27-28 GB) permiten configuraciones híbridas con GPU de 24 GB más RAM de sistema.
- Cabe en GPU consumer: RTX 5090 (32 GB) con Q2_K_XL, Q3_K_XL o IQ3_XXS; RTX 4090 (24 GB) solo con descarga parcial a RAM del sistema (offload híbrido).
- Opciones de despliegue: llama.cpp y llama-server (probado con build b12974); el autor indica endpoints compatibles; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.
- Comando de ejemplo del autor: `llama-server -m Qwen4-35B-A3B-Q4_K_XL.gguf --mmproj mmproj-Qwen4-35B-A3B-BF16.gguf --jinja -ngl 99 -c 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-GGUF | 56.376.690.560 totales (35B-A3B) | No disponible | Apache-2.0 | GGUF (9 variantes) | Cuantizaciones por tensor con ajuste LayerFit y métricas KLD publicadas |
| unsloth/Qwen4-35B-A3B-GGUF | No disponible | No disponible | No disponible | GGUF | El autor del repositorio netprojects adopta su layout dinámico de tipos por tensor |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | Safetensors (BF16) | Modelo base original en BF16 |

No se dispone de datos comparativos de rendimiento frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al BF16 original: incluso en Q8_0 se observa una divergencia KL de 0,0124 frente a la referencia Q8_0; las variantes Q2_K_XL e IQ2_M tienen KL 0,151 y 0,0964 (o 0,0778 en LayerFit-Q2_K_XL) frente a BF16, aceptables para tareas generales pero con riesgo de degradación en tareas sensibles.
- Las métricas de KLD vs Q8_0 y KL vs BF16 usan referencias y textos distintos, por lo que el autor advierte que solo se comparan ficheros dentro de la misma columna.
- Los números de GSM8K (48/50) se calcularon con el modo de razonamiento desactivado; el rendimiento con razonamiento activado no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; debe considerarse como en cualquier LLM en tareas de generación abierta.
- Idiomas soportados no declarados en el Hub pese a que la evaluación usó cinco idiomas; no se garantiza cobertura multilingüe completa.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero se debe verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de explotarlo en producción (no detallada en el repo cuantizado).
- La cabeza MTP solo está presente en los ficheros actualizados el 8 de diciembre de 2026; descargas anteriores a esa fecha carecen de este tensor.
- Tamaño total del repositorio: 472,1 GB; el almacenamiento en disco o la descarga selectiva de una sola variante debe planificarse con antelación.
- Recomendaciones de tamaño y memoria asumen caché KV para 32K de contexto; contextos mayores requieren cuantización de caché o más VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base con pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Evaluación QuantMark: https://kindlingai.github.io/quantmark/models/qwen4/
- Sitio del autor: https://netprojects.com
- Rama con ficheros anteriores: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF/tree/older-files
