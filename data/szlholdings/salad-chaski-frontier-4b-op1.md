# SZLHOLDINGS/salad-chaski-frontier-4b-op1

## Resumen

salad-chaski-frontier-4b-op1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-4B. Se distribuye como un artefacto de un "estate" interno de modelos y se etiqueta explicitamente como histórico y superado por la línea frontier actual del mismo autor. El repositorio contiene solo los pesos del adaptador (aproximadamente 0,1 GB, 42 archivos, 4 archivos de pesos), no el modelo completo, por lo que requiere descargar el modelo base Qwen3.5-4B para funcionar.

La model card documenta una verificación operativa de carga y generación ejecutada en CPU el 2026-12-08, con salida de ejemplo truncada ("Thinking Process:\n\n1.  **"), lo que sugiere un adaptador orientado a razonamiento estructurado. No se publican datos sobre el dataset de entrenamiento, hiperparámetros del adaptador (rango, alpha, módulos objetivo), número de tokens vistos ni metodología de alineación.

Su relevancia actual es limitada: es un artefacto de linaje interno con cero descargas, sin benchmarks públicos y marcado como superado. Resulta útil principalmente como referencia de trazabilidad dentro del ecosistema SZLHOLDINGS o como ejemplo de estructura de adaptador PEFT sobre Qwen3.5-4B, no como modelo recomendado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de ~0,1 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada en la card) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT en subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA (la librería declarada es `peft`) que se aplica sobre el modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de 4 mil millones de parámetros. El adaptador se carga mediante `PeftModel.from_pretrained` apuntando a la subcarpeta `final/` del repositorio, junto con su propio tokenizer. No se especifican en la model card el rango (r), alpha, dropout ni los módulos objetivo del adaptador.

No hay información pública sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o SFT. La salida de ejemplo de la verificación ("Thinking Process:\n\n1.  **") apunta a un ajuste orientado a producir trazas de razonamiento paso a paso, pero no se documenta el formato exacto de prompt ni las etiquetas de plantilla empleadas. Tampoco se describen innovaciones técnicas propias: el adaptador hereda la arquitectura y las capacidades del base.

## Capacidades

- Generación de texto condicionada por el adaptador sobre el modelo base Qwen3.5-4B.
- Producción de trazas de razonamiento estructurado en formato de lista numerada, según la muestra de la verificación.
- Herencia de las capacidades del modelo base (código, matemáticas, multilingüismo), aunque no se documenta su preservación tras el ajuste.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no documentado; la salida de ejemplo sugiere razonamiento explícito, sin garantías.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (visión, audio, modo thinking nativo): no disponibles.

## Casos de uso

- Trazabilidad y auditoría de linaje: el adaptador sirve como artefacto verificable dentro del estate SZLHOLDINGS, con recibos de carga y generación en CPU documentados en SZLHOLDINGS/wave-logs, útil para reproducir el estado exacto de una línea de modelos.
- Pruebas de integración de PEFT: permite validar pipelines de carga de adaptadores con `transformers` + `peft` sobre Qwen3.5-4B, incluyendo la carga del tokenizer desde el propio repositorio del adaptador.
- Experimentación con razonamiento estructurado: dado que la muestra genera listas numeradas tipo "Thinking Process", puede emplearse para estudiar formatos de traza de razonamiento en modelos pequeños de 4B.
- Base para ajuste incremental: al ser un adaptador LoRA sobre un base de 4B con licencia Apache 2.0, puede servir como punto de partida para experimentos de fine-tuning adicionales en entornos con recursos limitados.
- Docencia y demostraciones: su tamaño reducido (adaptador de 0,1 GB más base de 4B) permite ejecutarlo en CPU o en GPU de consumo para ilustrar el ciclo completo de un adaptador PEFT.
- Comparación de linajes internos: útil para contrastar el comportamiento de esta iteración "op1" frente a la línea frontier actual del mismo autor, siempre dentro de un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una verificación cualitativa de carga y generación en CPU (recibo 2026-12-08T03:08:45Z) sin métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un overhead mínimo (~0,1 GB); el grueso corresponde al base Qwen3.5-4B. En bfloat16, el base requiere aproximadamente 8 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en bfloat16 con margen; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bfloat16 o fp16 de un solo flujo.
- GPU de consumo: cabe en GPUs consumer con 8 GB o más en bfloat16 y en GPUs con 4-6 GB si se cuantiza el base a 4 bits (por ejemplo, RTX 3060, RTX 4060 Ti).
- CPU: la verificación documentada se ejecutó en CPU, por lo que es viable para pruebas puntuales, con latencia alta.
- Opciones de despliegue: `transformers` + `peft` (ruta documentada); para serving, vLLM y TGI requieren fusionar el adaptador con el base o usar soporte de adaptadores LoRA; llama.cpp y Ollama necesitan convertir el adaptador a GGUF y fusionarlo previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-4b-op1 (este) | Adaptador sobre base de 4B | No disponible | Apache 2.0 | safetensors (PEFT) | Repositorio público, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en la información | No disponible en la información | safetensors | Público, ampliamente utilizado |
| Adaptadores LoRA comunitarios sobre Qwen | Variable | Heredado del base | Variable (habitualmente Apache 2.0) | safetensors (PEFT) | Hugging Face Hub |

No se dispone de datos de rendimiento comparativo para este adaptador; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Artefacto marcado como histórico y superado por la línea frontier actual del autor; no se recomienda para nuevos despliegues.
- Cero descargas públicas y ausencia de benchmarks: no hay evidencia externa de calidad.
- No se documentan el dataset de entrenamiento, los hiperparámetros del adaptador ni el formato de prompt; el comportamiento fuera de la muestra de verificación es incierto.
- Riesgo de alucinación y de sesgos heredados del modelo base, no evaluados en la card.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe correcto.
- Requiere descargar el modelo base Qwen3.5-4B por separado; el repositorio solo contiene el adaptador.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia y condiciones del modelo base para uso comercial.
- La salida de ejemplo está truncada y no permite validar la calidad real de las generaciones.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-4b-op1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Registro de auditoría y verificación citado en la card: SZLHOLDINGS/wave-logs (referencia interna, sin URL pública confirmada)
- Librería PEFT: https://github.com/huggingface/peft
- Librería Transformers: https://github.com/huggingface/transformers
