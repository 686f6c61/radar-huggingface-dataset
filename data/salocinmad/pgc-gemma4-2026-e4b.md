# Salocinmad/PGC-Gemma4-2026-E4B

## Resumen
PGC-Gemma4-2026-E4B es un ajuste fino supervisado (SFT) en español del modelo Gemma 4 de Google, desarrollado por Salomón Madrigal (Salocinmad). El modelo está especializado en el Plan General de Contabilidad español vigente a finales de 2026, cubriendo el RD 1514/2007 (PGC Normal), el RD 1515/2007 (PGC Pymes y microempresas), las Resoluciones del ICAC, las Resoluciones DGSJFP de mayo de 2026 y la doctrina oficial del BOICAC entre 2008 y 2026.

El ajuste se realizó mediante LoRA de rango 32 sobre las capas de atención y MLP de la rama de lenguaje del modelo base, con dos variantes entrenadas sobre el mismo dataset: LoRA a 16 bits (BF16) y QLoRA a 4 bits (NF4). Es relevante porque las empresas y asesorías españolas deben operar con un marco contable actualizado (CNAE-2025, nuevos modelos de Cuentas Anuales 2026), y este modelo demuestra que un adaptador pequeño sobre un modelo base del tamaño de E4B puede resolver tareas contables con verificación aritmética exacta en el 100 % de los casos evaluados, sin necesidad de reentrenar el modelo base.

El repositorio publica pesos en formato safetensors y múltiples ficheros GGUF (Q4_K_M y Q8_0) bajo licencia Apache 2.0, lo que facilita el despliegue en máquinas modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base Gemma 4 E4B), ajuste fino con LoRA. Las capas de atención y MLP se adaptan; la rama visual no se menciona. |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenado con `max_seq_length = 4096`; la ventana de inferencia del modelo base no está confirmada en la información proporcionada. |
| Tipos de cuantizacion | GGUF `Q4_K_M` (4,97 GiB) y `Q8_0` (7,45 GiB) para cada una de las dos ramas (LoRA16 y QLoRA4). El modelo base se entrenó en BF16 (LoRA16) y en 4-bit NF4 (QLoRA4). |
| Idiomas soportados | Español (`es`). |
| Licencia | Apache 2.0. |
| Formato de pesos | safetensors y GGUF. |

## Arquitectura y entrenamiento
El modelo es un ajuste fino supervisado sobre `google/gemma-4-E4B-it` (con pesos compatibles empaquetados por Unsloth en `unsloth/gemma-4-E4B-it`). El ajuste se aplicó mediante LoRA con `r = 32`, `lora_alpha = 64`, `lora_dropout = 0`, sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se entrenaron dos ramas comparables sobre el mismo dataset: `LoRA16` (base en BF16, lr 1e-4, `train_loss = 0,4597`, 34,4 min) y `QLoRA4` (base en 4-bit NF4, lr 2e-4, `train_loss = 0,4198`, 35,7 min). Hiperparámetros comunes: `max_seq_length = 4096`, `packing = True`, 2 épocas, `batch_size = 1`, `grad_accum = 4`, `optim = adamw_8bit`, `bf16 = True`, `lr_scheduler = cosine`, `warmup_ratio = 0,05`.

El entrenamiento se realizó en RunPod Secure Cloud (NVIDIA A40, 48 GB, 50 GB RAM, 9 vCPU) con Unsloth 2026.12.17, PyTorch 2.16.0+cu132, Transformers 5.27.1, TRL 1.20.0, PEFT 0.22.0 y bitsandbytes 0.51.0. El dataset `Salocinmad/PGC-Espanol-2026-Dataset` contiene 8.131 ejemplos (7.318 train / 813 eval), con 9.039 asientos verificados mediante `Decimal`, 0 errores de cuadre y 0 fugas entre `train` y `eval`. Composición: 62,2 % asientos prácticos en 16 familias contables, 17,0 % clasificación y valoración, 14,1 % auditoría y errores y 6,7 % BOICAC. Fuentes incluidas: RD 1514/2007 (892 códigos del cuadro de cuentas), RD 1515/2007 (762 códigos), 4 resoluciones RICAC (2013–2021), resoluciones DGSJFP de mayo de 2026 y 381 consultas BOICAC (2008–2026). El repositorio incluye un `chat_template.jinja` que elimina el stub de pensamiento vacío para alinear la inferencia con el prefijo exacto visto en entrenamiento.

## Capacidades
- Generación de texto en español con terminología contable precisa.
- Aplicación del Plan General de Contabilidad: cuentas, grupos, subgrupos, NRV, normas de registro y valoración.
- Contabilización de supuestos prácticos con asientos verificados al céntimo mediante aritmética exacta.
- Clasificación y valoración de cuentas con códigos de 3 y 4 dígitos.
- Detección y corrección de errores contables.
- Resolución de consultas basadas en la doctrina del BOICAC y del ICAC.
- Diferenciación entre PGC Normal y PGC Pymes/microempresas.
- Soporte de conversación multi-turno.
- Capacidades de visión, audio o tool calling no confirmadas en la información proporcionada.

## Casos de uso
- Asesoría contable automatizada: el modelo puede generar asientos a partir de una descripción en lenguaje natural usando los códigos del RD 1514/2007 y el RD 1515/2007, lo que resulta adecuado para despachos que quieren pre-validar apuntes.
- Formación y simuladores: los 813 ejemplos del split `eval` permiten construir cuestionarios que reproduzcan supuestos reales de las RICAC y del BOICAC, útiles para preparar opositores al ICAC.
- Auditoría interna de asientos: la familia `auditoria_errores` del dataset permite entrenar o evaluar modelos para detectar cuadres impositivos y errores en libros diarios.
- Atención a estudiantes y técnicos: uso como asistente conversacional sobre definiciones y códigos contables, con respuestas cifradas y trazables a resoluciones.
- Generación de cuentas anuales: el modelo conoce las resoluciones DGSJFP de 2026 y puede ayudar a preparar los modelos CNAE-2025 e IP.
- Despliegue en local para gestorías: gracias a los ficheros `Q4_K_M` (4,97 GiB), puede ejecutarse en equipos de oficina sin GPU dedicada y mantenerse dentro de la gestión de datos de la asesoría.
- Integración en pipelines de documentos: el modelo puede enriquecer una extracción previa (factura, banco) con la clasificación y el asiento contable asociado.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre 24 casos nunca vistos de `eval.jsonl` con `do_sample=False` y `seed=2026`:

| Metrica | LoRA16 Q4_K_M | QLoRA4 Q4_K_M |
|---|---|---|
| Recall en cuentas esperadas | 85,0 % | 90,0 % |
| Cuadre exacto | 100 % | 100 % |
| Cuentas válidas BOE | 100 % | 100 % |
| Train loss | 0,4597 | 0,4198 |

Los porcentajes de LoRA16 corresponden a la puntuación indicada como referencia en la guía de selección de la model card; los datos completos del subconjunto estratificado (12 asientos, 4 errores, etc.) no se reproducen íntegramente en la información disponible. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM aproximada según el fichero GGUF: 6–8 GB para `Q4_K_M` (4,97 GiB) y 10–12 GB para `Q8_0` (7,45 GiB).
- GPU recomendadas: apta para NVIDIA RTX 3060/4060/4070/4090 (12 GB o más) y A100/H100 únicamente si se busca throughput alto. El entrenamiento se realizó en una A40.
- Compatible con GPU de consumo: sí, con 8 GB de VRAM para `Q4_K_M` y 12 GB para `Q8_0`.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio, con `chat_template.jinja` incluido; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion contable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGC-Gemma4-2026-E4B (este) | no disponible | 4096 (entrenamiento) | 90 % recall (QLoRA4 Q4_K_M), 100 % cuadre | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| unsloth/gemma-4-E4B-it | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos contables en español de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

Los enlaces de búsqueda web proporcionados no devolvieron alternativas comparables; la comparativa se limita al modelo base y a la variante empaquetada por Unsloth.

## Limitaciones y advertencias
- El conjunto de evaluación publicado tiene solo 24 casos: los porcentajes de recall y de cuadre pueden tener intervalos de confianza amplios y no son extrapolables sin más validación.
- Solo se declara el español como idioma soportado; el rendimiento fuera de español no está documentado.
- El modelo está entrenado sobre fuentes con fecha de corte diciembre de 2026; resoluciones y norma mercantil posteriores no están cubiertas y pueden provocar respuestas obsoletas.
- No hay evidencia de evaluación frente a alucinaciones de códigos contables que no existan en los RD mencionados; en producción debe validarse contra la tabla de cuentas.
- El modelo es un adaptador (LoRA) sobre Gemma 4 E4B; la arquitectura base no se modifica y hereda los sesgos y el comportamiento alucinatorio del modelo original.
- Los requisitos de hardware dependen del fichero GGUF elegido; para `Q8_0` la VRAM es significativamente mayor que para `Q4_K_M`.
- La licencia Apache 2.0 cubre el adaptador y el empaquetado; conviene verificar si los términos del modelo base Gemma 4 imponen condiciones adicionales de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay todavía validación comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/Salocinmad/PGC-Gemma4-2026-E4B
- Modelo base (Google): https://huggingface.co/google/gemma-4-E4B-it
- Empaquetado compatible (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Salocinmad/PGC-Espanol-2026-Dataset
- El resto de resultados de búsqueda web no contiene información sobre este modelo.
