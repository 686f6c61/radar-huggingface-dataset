# tjarvis91/Q-Invoice-50M-Sovereign

## Resumen

Q-Invoice-50M-Sovereign es un checkpoint de investigación de 50 millones de parámetros desarrollado por tjarvis91 (JE Horizon / J.E. Herizon LLC) para la extracción de campos estructurados a partir de texto de facturas. Forma parte de la familia de modelos especialistas Qovaryx y se construyó mediante fine-tuning sobre el modelo base `tjarvis91/qovaryx-50m-scratch-base`. Su nombre de repositorio es un identificador histórico y no refleja necesariamente el estado actual del artefacto.

El modelo es un decoder de transformer personalizado con anchura de 512, 12 capas y un vocabulario de 32.000 tokens. No es un release estándar de Transformers (`AutoModel`): requiere importar las clases `FinanceDecoder` y `DecoderConfig` desde un paquete fuente (`bleeding_edge.model.decoder`) que no se incluye en el repositorio. Los pesos se distribuyen como un checkpoint de PyTorch (`pytorch_model.pt`), no en safetensors ni GGUF.

Según la model card, a fecha de diciembre de 2026 el checkpoint está archivado como artefacto exploratorio de investigación y no se ejecuta dentro de ningún instalador de escritorio en producción. La aplicación Qovaryx 3.1.22.0 distribuida en Microsoft Store es un rebalanceador determinista de carteras ETF sin IA. El modelo es relevante únicamente como referencia metodológica para extracción de campos en documentos financieros, no como componente desplegable ni como fuente de señales de inversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder personalizado (`FinanceDecoder`), anchura 512, 12 capas |
| Parametros totales | ~50M (denominación del modelo; no se detalla el recuento exacto en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint PyTorch en fp32/fp16 presumiblemente; no confirmado) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.pt` (checkpoint PyTorch); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un decoder de transformer personalizado definido por `DecoderConfig`, con anchura de 512, 12 capas y vocabulario de 32.000 tokens. El modelo se entrenó desde cero como base (`qovaryx-50m-scratch-base`) y posteriormente se ajustó (fine-tune) para la tarea de extracción de campos de facturas. La model card indica explícitamente que el vocabulario y los pesos del base público con inicialización aleatoria no son intercambiables con este release, por lo que deben usarse el `config.json` y el `tokenizer.json` específicos de este checkpoint.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o instrucción tuning. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El loader histórico importa `FinanceDecoder` y `DecoderConfig` desde `bleeding_edge.model.decoder`, paquete fuente no incluido en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a una instalación del paquete fuente.

## Capacidades

- Extracción de campos estructurados a partir de texto de facturas suministrado (tarea declarada como intención, no como garantía).
- Generación de texto en inglés (pipeline `text-generation`).
- Salida orientada a contenido JSON (la métrica de evaluación histórica es `json_content`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Extracción de campos de facturas en texto plano: el modelo recibe el texto de una factura y devuelve campos estructurados (por ejemplo, importes, fechas, identificadores), adecuado por su ajuste específico a la tarea, aunque requiere validación contra la factura original.
- Prototipado de pipelines de contabilidad: sirve como componente de referencia para experimentar con extracción JSON en un entorno de investigación, dado su tamaño reducido y su licencia permisiva.
- Investigación académica sobre modelos especialistas pequeños: útil como punto de comparación para estudiar fine-tuning de decoders de ~50M en tareas de información estructurada.
- Generación de fixtures sintéticas de evaluación: puede emplearse para producir JSON de ejemplo en tests internos, siempre con validación posterior.
- Docencia y experimentación con arquitecturas de decoder personalizadas: el `config.json` y el `tokenizer.json` permiten reproducir la configuración en entornos controlados.
- Reutilización de tokenizer y configuración: el tokenizer de 32.000 tokens puede reutilizarse en experimentos de tokenización para dominios financieros en inglés.

En ningún caso debe usarse como fuente de señales de inversión ni como recomendación financiera: la propia model card subraya que la clasificación no equivale a señal de trading.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Fixture interno de holdout (`json_content`) | 60/60, media 1.000 | n = 60 filas; IC 95% Clopper-Pearson exacto bilateral: [0.940, 1.000] |
| Bootstrap de varianza cero | `ci_lower = 1.0` | Degenerado; no debe citarse como cota de confianza |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación se limita a un fixture interno pequeño (n = 60) que no establece rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos ni flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (~50M parámetros), un checkpoint en fp32 ocuparía aproximadamente 200 MB y en fp16 unos 100 MB, cantidades que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no especificadas; cualquier GPU con al menos 1 GB de VRAM sería suficiente en la práctica, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (GTX 1050 o superior), dado el tamaño del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El modelo requiere el paquete fuente `bleeding_edge.model.decoder` (no incluido) y no es un `AutoModel` estándar de Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (extracción de campos de facturas en ~50M parámetros) ni datos de rendimiento que permitan una comparación rigurosa. El modelo base `tjarvis91/qovaryx-50m-scratch-base` es un artefacto relacionado, pero no un competidor y sus pesos no son intercambiables.

## Limitaciones y advertencias

- Artefacto archivado: la model card declara el checkpoint como artefacto exploratorio de investigación archivado (diciembre de 2026) que no se ejecuta en ningún instalador de escritorio en producción.
- No es un release estándar de Transformers: requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio; el runtime compilado de Q-Office-Suite no es sustituto.
- Evaluación muy limitada: el resultado 60/60 procede de un fixture interno de n = 60; el intervalo de confianza exacto es [0.940, 1.000] y el `ci_lower = 1.0` del bootstrap de varianza cero es degenerado y no debe citarse como cota.
- Sin garantía de generalización: no hay claims de precisión general ni de preparación para producción; el rendimiento en documentos no familiares o esquemas distintos no está establecido.
- Riesgo de alucinación: la model card advierte que la tarea descrita es una intención, no una garantía de salida correcta, válida o segura; los campos deben validarse contra la factura original.
- Dependencias externas: OCR, renderizado de PDF y validación contable son componentes separados no incluidos.
- Idioma: solo inglés documentado.
- Licencia: Apache-2.0 según los metadatos existentes, pero la model card no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream.
- Advertencia financiera: la clasificación no equivale a señal de trading; las puntuaciones de fixtures de tarea no implican capacidad de previsión financiera ni ventaja operativa.
- Sin datos de sesgos conocidos, contexto máximo ni cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro canónico de superficies y autoridad: https://jehorizon.com/status/
- Rebalanceador ETF Qovaryx en producción: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Información de la compañía: https://jehorizon.com/llms.txt
- Discord de la comunidad (best-effort, no soporte): https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
