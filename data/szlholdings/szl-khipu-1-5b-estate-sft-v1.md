# SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1

## Resumen

Amawta 1.5B-estate-sft-v1 (identificador de repositorio SZL-Khipu-1.5B-estate-sft-v1) es un adaptador LoRA publicado por SZLHOLDINGS sobre un modelo base de 1.543.714.304 parámetros (aproximadamente 1,5B). El adaptador se ha entrenado mediante SFT (supervised fine-tuning) sobre un volumen de entrenamiento interno denominado "estate", en la oleada w33 y con reanudación de un checkpoint r16. La model card no declara capacidades, calidad ni estado de promoción: se limita a copiar los valores del recibo de entrenamiento.

El elemento más relevante de esta publicación es su transparencia sobre el proceso, no su rendimiento. El recibo `model_receipt.json` registra 200 pasos de entrenamiento, una pérdida inicial de 13,652 y una pérdida final de 13,009 (mínimo de 12,926), con un tiempo de ejecución de 155,1 segundos en una única GPU. La relación pérdida final / pérdida inicial es de 0,95, es decir, la pérdida apenas se movió durante el entrenamiento. El autor lo indica explícitamente y no formula ninguna afirmación de calidad.

El modelo base figura como "UNKNOWN" en el YAML de la model card y como "SZLHOLDINGS/SZL-Khipu-1.5B" en los metadatos del Hub. La model card menciona además que Khipu permanece "gated" y sin promocionar mientras se resuelva una condición de abstención restringida. En la práctica, se trata de un adaptador experimental de bajo interés para producción, útil como artefacto de auditoría de un pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base; arquitectura exacta no disponible) |
| Parametros totales | 1.543.714.304 (modelo base); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | en (inglés, según el campo de idiomas del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |
| Libreria | peft |
| Modelo base | SZLHOLDINGS/SZL-Khipu-1.5B (YAML: UNKNOWN) |
| Rango LoRA | r16 (según la model card) |
| Pasos de entrenamiento | 200 |
| Pérdida inicial / final | 13,652 / 13,009 (mínimo 12,926) |
| Tiempo de entrenamiento | 155,1 s en 1 GPU |
| Descargas / likes | 30 / 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (r16) sobre un modelo base de 1,5B parámetros. No se dispone de información sobre la arquitectura interna del modelo base (número de capas, cabezas de atención, tipo de atención, tokenizador ni vocabulario). El adaptador se ha entrenado mediante SFT sobre un volumen local de entrenamiento ("estate"), no sobre un identificador del Hub, lo que dificulta la reproducibilidad desde fuera del entorno del autor.

Los datos registrados en el recibo son los siguientes: 200 pasos, pérdida inicial de 13,652, pérdida mínima de 12,926 y pérdida final de 13,009, con un tiempo de ejecución de 155,1 segundos en la GPU 0. La reducción de pérdida es marginal (relación 0,95), lo que sugiere que el entrenamiento no convergió de forma significativa o que la tasa de aprendizaje y el volumen de datos fueron insuficientes. No se documenta la composición del dataset, el número de tokens, el uso de RLHF/DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, pero no se documenta ninguna evaluación de calidad.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: solo se declara inglés (`en`).
- No se declara modo de razonamiento (thinking), visión, audio ni ninguna capacidad especial.
- No se han publicado resultados que permitan verificar ninguna capacidad concreta.

## Casos de uso

- Auditoría de pipelines de entrenamiento: el adaptador y su recibo sirven como caso de estudio para verificar que un pipeline LoRA registra correctamente pasos, pérdidas y tiempos; útil para equipos que construyen infraestructura de trazabilidad.
- Reproducción de experimentos de SFT: dado que se documentan rango, pasos y pérdidas, puede emplearse como referencia para comparar configuraciones de entrenamiento en modelos de 1,5B.
- Pruebas de integración con PEFT: permite validar que un stack basado en `peft` carga correctamente un adaptador safetensors y lo aplica sobre el modelo base.
- Docencia sobre fine-tuning: sirve para ilustrar el caso de una pérdida que apenas desciende y las implicaciones de publicar un adaptador sin evaluación de calidad.
- Evaluación de riesgos de publicación: útil para estudiar cómo se documenta (o no) el estado de promoción y las condiciones de acceso de un modelo en el Hub.
- No se recomienda su uso en aplicaciones de producción orientadas al usuario final, dada la ausencia de evaluación y la falta de convergencia del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento registrado es la evolución de la pérdida de entrenamiento (13,652 → 13,009 en 200 pasos), que no constituye una métrica de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base de 1,5B, una estimación orientativa en fp16 sería de unos 3 GB de pesos más overhead de activaciones y caché KV, aunque no se confirma el tamaño real del base.
- GPU recomendadas: no disponible. El entrenamiento registrado se ejecutó en una única GPU (gpu=0) durante 155,1 s para 200 pasos.
- Compatibilidad con GPU de consumo: probable para el modelo base de 1,5B en cuantizaciones de 8 o 4 bits, pero no confirmada por el autor.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Evaluación publicada |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-estate-sft-v1 | 1,5B (base) + LoRA | no disponible | apache-2.0 | safetensors (PEFT) | no |
| Qwen2.5-1.5B | 1,5B | 32K (aprox.) | apache-2.0 | safetensors, GGUF | sí |
| Llama-3.2-1B | 1,2B | 128K | Llama 3.2 Community | safetensors, GGUF | sí |
| SmolLM2-1.7B | 1,7B | 8K (aprox.) | apache-2.0 | safetensors, GGUF | sí |

La comparación se ofrece a título orientativo por categoría de tamaño; los datos de los modelos alternativos no provienen de la información proporcionada en esta ficha y deben verificarse en sus respectivas model cards. El artefacto de SZLHOLDINGS no dispone de evaluación publicada ni de contexto documentado, por lo que la comparación en rendimiento no es posible.

## Limitaciones y advertencias

- El entrenamiento no muestra convergencia: la pérdida pasa de 13,652 a 13,009 en 200 pasos (relación 0,95), lo que indica que el adaptador probablemente no ha aprendido una tarea de forma significativa.
- El modelo base figura como "UNKNOWN" en el YAML de la model card y como SZLHOLDINGS/SZL-Khipu-1.5B en los metadatos; la discrepancia impide verificar la procedencia exacta.
- La model card indica que Khipu permanece "gated" y sin promocionar mientras se resuelva una condición de abstención restringida; el adaptador hereda ese estado incierto.
- No hay evaluación de sesgos, alucinación ni robustez. No debe asumirse ningún comportamiento seguro en producción.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- La licencia apache-2.0 permite uso comercial del artefacto, pero el uso comercial del modelo base subyacente debe verificarse por separado.
- El repositorio tiene 0,0 GB de tamaño reportado y 30 descargas, lo que sugiere un artefacto de muy baja difusión y sin validación por parte de la comunidad.
- La condición de "publication_eligible" figura como UNKNOWN; no debe tratarse como un modelo promocionado o listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-estate-sft-v1/blob/0c6bb7c18f8234b3dd6063ce5f6cb38e4a3376a1/model_receipt.json
- Modelo base declarado: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B (no verificado)
