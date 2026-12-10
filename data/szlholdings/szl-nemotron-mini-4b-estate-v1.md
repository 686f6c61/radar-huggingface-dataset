# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1

## Resumen

SZL-Nemotron-Mini-4B-Estate-v1 es un adaptador LoRA (PEFT) publicado por SZL Holdings sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. No es un modelo completo, sino un conjunto de pesos de ajuste fino de 10.502.640 bytes (unos 10,5 MB) que requiere cargar el modelo base de NVIDIA para funcionar. El repositorio no incluye tokenizador ni pesos completos, y la configuración del adaptador apunta a una ruta local de entrenamiento (no a un identificador del Hub).

El adaptador se presenta como un ajuste fino orientado a un caso de uso interno ("estate") y la propia model card declara explícitamente que no es un asistente de propósito general. El entrenamiento registrado en el recibo (model_receipt.json) consta de 200 pasos con una pérdida que pasa de 14,409 a 13,763 (ratio 0,96), es decir, un descenso mínimo, y el autor no formula ninguna afirmación de calidad.

La relevancia de esta ficha es, por tanto, limitada y fundamentalmente metodológica: sirve como ejemplo de publicación de adaptadores con trazabilidad de recibos y de las cautelas que un desarrollador debe aplicar antes de reutilizar un adaptador de terceros cuyo base, tokenizador y datos de entrenamiento no están completamente identificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base: nvidia/Nemotron-Mini-4B-Instruct) |
| Parámetros totales | 4.190.509.056 (modelo base); adaptador LoRA de 10.502.640 bytes |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la información proporcionada) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del base) |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |
| Librería | peft |
| Pipeline | text-generation |
| Rango LoRA | r16 (según la model card) |
| Descargas | 129 |
| Fecha de creación | 2026-11-26 |
| Fecha de actualización | 2026-12-09 |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de rango 16 sobre nvidia/Nemotron-Mini-4B-Instruct, un modelo transformer decoder-only de aproximadamente 4,19 mil millones de parámetros. No se especifican en la información disponible la arquitectura interna del base (número de capas, dimensiones ocultas, tipo de atención), la composición del dataset de ajuste ni si se aplicaron etapas de RLHF o DPO. La model card indica que el adaptador se entrenó sobre un "estate training volume" local (w33 wave, r16 resume) y que la configuración registra una ruta de máquina local en lugar de un identificador del Hub, lo que impide reconstruir con exactitud las revisiones del base y del tokenizador empleadas.

El recibo de entrenamiento registra 200 pasos, una GPU, 200,7 segundos de ejecución y una pérdida que va de 14,409 (primer paso) a 13,763 (último), con un mínimo de 13,705. El ratio pérdida final / pérdida inicial es 0,96, lo que indica que la pérdida apenas se movió durante el run. La model card no aporta innovaciones técnicas (decodificación especulativa, atención lineal, etc.) y declara explícitamente que no formula afirmaciones de calidad. El adaptador no incluye tokenizador propio.

## Capacidades

- Generación de texto condicionada por el modelo base nvidia/Nemotron-Mini-4B-Instruct; el adaptador no añade capacidades nuevas verificadas.
- Ajuste orientado a un caso de uso interno ("estate") no detallado en la información disponible.
- Herencia potencial de las capacidades del base (instrucciones, razonamiento básico), sin evidencia publicada en esta ficha.
- Soporte de tool calling / function calling: no disponible (no verificado para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible (no verificado).
- Capacidades multilingües: limitadas al inglés según el campo de idiomas del repositorio.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de adaptadores LoRA de terceros: cargar el adaptador sobre nvidia/Nemotron-Mini-4B-Instruct en un entorno controlado para comprobar compatibilidad, comportamiento y reproducibilidad antes de cualquier uso, dado que la model card no aporta métricas de calidad.
- Reproducción de pipelines de ajuste fino: usar el recibo (200 pasos, 1 GPU, 200,7 s) como referencia para calibrar runs de LoRA de bajo coste sobre modelos de ~4B.
- Experimentación académica sobre trazabilidad: estudiar el patrón de publicación con recibos y auditoría (receipts-audit) que emplea SZL Holdings, útil para diseñar esquemas de procedencia en modelos abiertos.
- Pruebas de robustez y alucinación: al ser un adaptador pequeño con pérdida apenas descendida, sirve como caso de control para medir hasta qué punto un ajuste mínimo altera el comportamiento del base.
- Integración en prototipos internos de generación de texto en inglés, siempre que se valide el base y el tokenizador en la revisión exacta empleada.
- Docencia y formación: ejemplo práctico de cómo NO debe publicarse un adaptador (sin tokenizador, con rutas locales y sin métricas), útil para enseñar buenas prácticas de model cards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de evaluación; únicamente registra la pérdida de entrenamiento (14,409 → 13,763 en 200 pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. En fp16, ~8,4 GB para los 4,19B parámetros; en 8 bits, ~4,2 GB; en 4 bits, ~2,1 GB. El adaptador LoRA añade ~10,5 MB.
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 sin problema; RTX 4060 Ti 16 GB o RTX 4070 12 GB para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más si se cuantiza el base.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama solo si se fusiona el adaptador en el base y se convierte a GGUF, TGI con soporte LoRA.
- Latencia y throughput estimados: no disponible. El recibo solo documenta el entrenamiento (200,7 s para 200 pasos en 1 GPU), no la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-v1 | 4,19B (base) + LoRA 10,5 MB | no disponible | nvidia-open-model-license | Hub (129 descargas) | Adaptador sin métricas ni tokenizador |
| nvidia/Nemotron-Mini-4B-Instruct | ~4,19B | no disponible en esta ficha | nvidia-open-model-license | Hub (modelo base) | Modelo completo con tokenizador y card oficial |
| Adaptadores LoRA genéricos sobre Nemotron-Mini-4B | ~4,19B (base) | depende del base | según autor | Hub | Habitualmente incluyen métricas y ejemplos de carga |
| Modelos instruct de ~4B (p. ej. familia Llama 3.2 3B, Qwen2.5 3B) | 3-4B | 8K-128K según modelo | licencias propias | Hub | Alternativas completas con benchmarks publicados |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; los datos de la fila de modelos de ~4B son orientativos y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autónomo: sin el base nvidia/Nemotron-Mini-4B-Instruct no funciona, y el repositorio no incluye tokenizador.
- La configuración del adaptador registra una ruta local de entrenamiento, no un identificador del Hub; no se pueden reconstruir las revisiones exactas del base y del tokenizador.
- El recibo muestra un descenso de pérdida mínimo (ratio 0,96 en 200 pasos); no hay evidencia de mejora funcional.
- La model card declara explícitamente que no es un asistente de propósito general y que no formula afirmaciones de calidad.
- Riesgo de alucinación e incumplimiento de instrucciones: la propia card lo advierte como propio de un modelo de escala pequeña.
- Idiomas: solo inglés según el campo del repositorio; sin soporte multilingüe verificado.
- Licencia nvidia-open-model-license: impone condiciones de uso comercial que deben revisarse en el enlace oficial antes de desplegar; el adaptador hereda restricciones del base.
- Sin benchmarks publicados: no es posible comparar su rendimiento con alternativas de forma rigurosa.
- Trazabilidad incompleta: parte de las afirmaciones de la card remiten a una cadena de recibos del "estate" SZL que no identifica el dataset de entrenamiento.
- Antes de cualquier uso en producción, ejecutar la carga en un entorno limpio y validar el comportamiento con un conjunto de evaluación propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Recibo de entrenamiento (model_receipt.json): https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1/blob/ba2b6530a51218287a2bd14f4e97dc6a2c699358/model_receipt.json
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Home de recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
