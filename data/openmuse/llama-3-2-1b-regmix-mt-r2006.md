# openmuse/Llama-3.2-1B-RegMix-MT-r2006

## Resumen

Llama-3.2-1B-RegMix-MT-r2006 es un ajuste fino completo (full fine-tuning) del modelo base meta-llama/Llama-3.2-1B, publicado por el usuario openmuse en Hugging Face. Se trata de un modelo de generación de texto de 1.498 millones de parámetros entrenado con Llama-Factory sobre un dataset interno denominado sample_r2006, del cual no se ha publicado composición ni procedencia. El identificador "RegMix-MT" y el sufijo "seed42" sugieren un experimento de mezcla de datos de entrenamiento (data mixing) con múltiples tareas y semilla fija, pero el autor no documenta esta hipótesis.

El modelo no aporta información sobre idiomas soportados, casos de uso previstos ni limitaciones. La model card es la generada automáticamente por el Trainer de Transformers e incluye únicamente hiperparámetros y curvas de pérdida. Su relevancia actual es limitada: se trata de un checkpoint de investigación con 144 descargas y sin resultados de evaluación publicados, útil principalmente como referencia para reproducir experimentos de ajuste fino sobre la familia Llama 3.2.

El checkpoint se distribuye en formato safetensors con un tamaño de repositorio de 3,0 GB y hereda la licencia Llama 3.2 del modelo base. No se han publicado benchmarks, evaluaciones cualitativas ni demos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.498.482.688 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 3.2 1B: 131.072 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización posterior vía llama.cpp, GPTQ o AWQ, no documentado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 1B: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como define Meta para esta familia. El ajuste fino es completo (tag "full"), no LoRA ni QLoRA, según los metadatos del repositorio. El entrenamiento se realizó con Llama-Factory sobre 4 GPUs, con un batch total efectivo de 2048 (batch 8 × acumulación 64 × 4 dispositivos), learning rate 2e-05, scheduler lineal, optimizador AdamW y 250 pasos, lo que equivale a aproximadamente 1,28 épocas sobre el dataset sample_r2006 y 1.044.395.776 tokens de entrada vistos.

La pérdida de validación se mantiene prácticamente plana durante todo el entrenamiento (1,2685 en el paso 50, 1,2679 en el paso 250, con un mínimo de 1,2652 en el paso 150), lo que indica que el modelo no está aprendiendo señal adicional más allá de la distribución inicial del dataset. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación posterior. Tampoco se especifica la composición del dataset sample_r2006 ni si "RegMix-MT" implica una mezcla multi-tarea con proporciones optimizadas; el autor no lo aclara.

## Capacidades

- Generación de texto conversacional: el tag "conversational" sugiere formato de chat, aunque no se documenta la plantilla utilizada.
- Razonamiento y generación general: capacidades heredadas del base Llama 3.2 1B, sin evaluación específica publicada.
- Soporte de tool calling / function calling: no documentado; el base Llama 3.2 incluye soporte nativo, pero no se confirma que se conserve tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; la model card no lista idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles. Llama 3.2 1B es solo texto.

## Casos de uso

- Experimentación académica sobre mezcla de datos: el checkpoint sirve como punto de comparación para estudiar cómo afecta la mezcla de datasets (RegMix) al ajuste fino de modelos pequeños, dado que se publican hiperparámetros y curvas de pérdida completas.
- Reproducción de pipelines de Llama-Factory: útil para validar configuraciones multi-GPU con batch efectivo grande (2048) y scheduler lineal sobre un modelo de 1B.
- Prototipado de asistentes conversacionales de bajo coste: al ser un modelo de 1,5B parámetros, puede desplegarse en una sola GPU consumer para pruebas de formato de chat, siempre que se valide la calidad antes de producción.
- Generación de texto en entornos con restricciones de memoria: el tamaño del checkpoint (3 GB en safetensors) permite cargarlo en GPUs de 8-16 GB sin cuantización.
- Base para ajustes posteriores: al ser un full fine-tune del base, puede servir como punto de partida para nuevos experimentos de instrucción o dominio específico.
- Evaluación de degradación por sobreajuste: las curvas de pérdida planas lo convierten en un caso de estudio sobre cuándo un ajuste fino no aporta mejora y conviene detener el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara un único entry ("sample_r2006") con la lista de resultados vacía. La única métrica publicada es la pérdida de validación (1,2679 en el paso 250) y el número de tokens de entrada vistos (1.044.395.776).

| Metrica | Valor |
|---|---|
| Validation loss (paso 250) | 1,2679 |
| Validation loss mínima (paso 150) | 1,2652 |
| Tokens de entrada vistos | 1.044.395.776 |
| Épocas aproximadas | 1,28 |

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 3 GB de pesos más overhead de activaciones y KV cache; en la práctica, 4-6 GB según longitud de contexto y batch.
- VRAM en cuantización de 8 bits: ~1,5-2 GB; en 4 bits: ~1 GB (estimaciones estándar para 1,5B parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090, A10, L4). Para entrenamiento, el autor usó 4 GPUs (modelo no especificado).
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y superiores.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag "endpoints_compatible"), llama.cpp/Ollama tras conversión a GGUF (no publicada), vLLM (compatible con arquitectura Llama).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| openmuse/Llama-3.2-1B-RegMix-MT-r2006 | 1,5B | no disponible | llama3.2 | Hugging Face | Ajuste fino sin benchmarks |
| meta-llama/Llama-3.2-1B | 1,24B | 131.072 | llama3.2 | Hugging Face | Base oficial de Meta, con evaluación publicada |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 | llama3.2 | Hugging Face | Variante alineada para instrucciones |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con el base es la más directa: el checkpoint de openmuse no documenta mejoras sobre Llama-3.2-1B y la pérdida de validación plana sugiere un ajuste limitado. Frente a Qwen2.5-1.5B-Instruct, la diferencia clave es la licencia (Llama 3.2 frente a Apache 2.0) y la ausencia de evaluación en el caso de openmuse.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, evaluaciones cualitativas ni demos; no es posible afirmar que el modelo supere al base.
- Pérdida de validación plana: la curva (1,2685 → 1,2679 en 250 pasos) indica que el ajuste no aporta mejora medible; riesgo de sobreajuste al dataset sample_r2006 sin ganancia general.
- Dataset no documentado: se desconoce la composición, procedencia y posibles sesgos de sample_r2006.
- Idiomas no declarados: no se puede garantizar calidad multilingüe; el base Llama 3.2 está optimizado para inglés y algunos idiomas europeos.
- Riesgo de alucinación: inherente a modelos de 1,5B parámetros; sin alineación documentada (no se menciona RLHF/DPO), el riesgo puede ser mayor que en la variante Instruct.
- Licencia Llama 3.2: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución "Built with Llama", política de uso aceptable). Revisar los términos antes de producción.
- Plantilla de chat no documentada: el tag "conversational" no especifica el formato; usar la plantilla de Llama 3.2 Instruct sin validar puede degradar la calidad.
- Modelo de investigación: 144 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento posterior a la publicación (27 de noviembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/openmuse/Llama-3.2-1B-RegMix-MT-r2006
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Llama-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Documentación de Llama 3.2 de Meta: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
