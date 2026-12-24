# Tamarillo/ai-text-forensics-guard-small-en

## Resumen

Tamarillo/ai-text-forensics-guard-small-en (v2) es un clasificador de texto en inglés especializado en detectar si un texto ha sido generado por un modelo de lenguaje (etiqueta `1=ai_generated`) o escrito por un humano (etiqueta `0=human`). Lo desarrolla el proyecto Tamarillo y se apoya en `answerdotai/ModernBERT-base`, lo que le confiere una arquitectura encoder moderno con atención de contexto largo (`2.048` tokens de entrenamiento y `8.192` nativos vía RoPE) y un tamaño de 149,6 millones de parámetros, muy inferior al de clasificadores basados en modelos de 7B como RADAR-Vicuna.

Su relevancia radica en dos problemas históricos de la detección de texto IA: los falsos positivos masivos sobre textos escritos por personas no nativas en inglés (ESL) y la evasión por "humanizadores" de segundo paso. La v2 incorpora entrenamiento adversarial sobre pares limpio/humanizado y una pérdida asimétrica de bajo FPR (`fp_weight=1.65`), reduciendo el FPR@0.50 sobre ensayos IELTS humanos de 18,6 % a 5,2 % y elevando la detección de texto IA humanizado por Phi-4-mini de 0,64 a 0,99 TPR@5%FPR.

La licencia Apache 2.0, la ausencia de `trust_remote_code`, los exports ONNX y `transformers.js` y la compatibilidad con `text-embeddings-inference` lo hacen apto para integrarse en guardarraíles, pipelines de observabilidad y entornos sin GPU. Es una versión monolingüe inglés; el proyecto ofrece un hermano multilingüe (10 idiomas) en `Tamarillo/ai-text-forensics-guard-small`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de contexto largo y RoPE), tarea de secuencia `ModernBertForSequenceClassification` |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos por RoPE |
| Tipos de cuantizacion | ONNX exportado; cuantizaciones GGUF/INT8 no confirmadas en la información disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX; compatible con `transformers.js` (WASM) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` y sustituye la cabeza de lenguaje enmascarado por una cabeza de clasificación binaria de dos clases (`0=human`, `1=ai_generated`). ModernBERT combina atención bidireccional con RoPE, lo que permite procesar documentos de hasta 2.048 tokens durante el entrenamiento y extender la ventana de forma nativa hasta 8.192. La model card recomienda `attn_implementation="eager"` para paridad numérica exacta con los exports ONNX, aunque en GPU se puede habilitar SDPA o FlashAttention para mayor rendimiento.

El entrenamiento combina datos de `Tamarillo/ai-text-forensics-2026` (pares de texto limpio y humanizado por LLM de segundo paso), `liamdugan/raid`, `yaful/MAGE` y ensayos académicos humanos anteriores a 2022 de `ChristophSchuhmann/essays-with-instructions` (Apache 2.0) para evitar fugas de entrenamiento con IELTS. Se usa una pérdida asimétrica ponderada en los falsos positivos (`fp_weight=1.65`) y consistencia KL simétrica entre muestras limpias y humanizadas. La model card proporciona un fichero `calibration.json` con temperatura `T=1.0093` para calibrar las probabilidades, aunque los benchmarks se reportan con `T=1.0` (calibración nativa).

## Capacidades

- Clasificación binaria humano / texto generado por IA en inglés, con salida de logits y probabilidades calibradas.
- Detección robusta frente a humanizadores de segundo paso (reescritura por otro LLM, por ejemplo Phi-4-mini).
- Bajo índice de falsos positivos sobre textos de escritores no nativos (ESL/IELTS).
- Procesamiento de documentos largos: ventana de 2.048 tokens y extensión nativa a 8.192.
- Ejecución sin `trust_remote_code` con `AutoModelForSequenceClassification`.
- Exportación ONNX para CPU, edge y navegador vía WebAssembly (`transformers.js`).
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles de Hugging Face.
- Integración con guardarraíles mediante el SDK `tamarillo-guardrails` (Python/ONNX) y adaptadores NeMo/MCP.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Guardarraíles en plataformas de contenido generado por usuarios: clasificar envíos a escala masiva con un modelo de 150M parámetros ejecutable en CPU u ONNX, descartando automáticamente textos IA antes de la moderación humana.
- Evaluación académica: colas de revisión para ensayos sospechosos. Gracias al FPR@0.50 de 5,25 % sobre ensayos IELTS humanos, la cola de revisión no se llena de falsos positivos de estudiantes no nativos.
- Observabilidad de pipelines LLM: etiquetar las salidas de un producto para monitorizar cuánto contenido generado entra en bases de datos o feeds públicos, con la ventaja de no requerir GPU.
- Detección de ataques con "humanizadores": escaneo de contenidos que han pasado por un segundo LLM de reescritura (`0.997 AUC` sobre DeepSeek-R1-Distill-Llama-8B OOD), útil para auditoría de spam y fraude de contenidos.
- Integración en navegador: demos y librerías cliente con `transformers.js`, procesando el texto en el dispositivo sin enviar contenido a servidores, lo que reduce exposición de datos de usuario.
- Sistemas de respuesta a incidentes de seguridad: análisis retrospectivo de tickets, correos o documentación para localizar textos generados por IA en investigaciones internas, con ventana de hasta 8.192 tokens.
- Antifraude editorial y verificación de autoría: revisión de manuscritos, propuestas o traducciones donde se requiere una señal de procedencia, combinando probabilidad con umbrales ajustables a un FPR objetivo.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre conjuntos OOD:

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| 2nd-Pass Adversarial Humanized AI vs. ESL Human Essays (OOD) | Tamarillo/ai-text-forensics-2026 (Phi-4-mini Humanized) vs. IELTS ESL | ROC-AUC | 0,9931 |
| 2nd-Pass Adversarial Humanized AI vs. ESL Human Essays (OOD) | Tamarillo/ai-text-forensics-2026 (Phi-4-mini Humanized) vs. IELTS ESL | TPR@5%FPR | 0,9933 |
| 2nd-Pass Adversarial Humanized AI vs. ESL Human Essays (OOD) | Tamarillo/ai-text-forensics-2026 (Phi-4-mini Humanized) vs. IELTS ESL | Macro-F1 | 0,9369 |
| Non-Native English (ESL) Human False-Positive Audit (OOD) | chillies/ielts-writing-task2-essays (100 % humano ESL) | FPR@0.50 | 0,0525 |
| Strictly Unseen 2025-2026 Open-Weight LLM Forensics (OOD) | DeepSeek-R1-Distill-Llama-8B Clean & Adversarial | ROC-AUC | 0,9979 |
| Strictly Unseen 2025-2026 Open-Weight LLM Forensics (OOD) | DeepSeek-R1-Distill-Llama-8B Clean & Adversarial | TPR@5%FPR | 0,994 |

La model card reporta además comparaciones internas: FPR@0.50 sobre IELTS de 18,6 % (v1) frente a 5,2 % (v2), y referencias a `desklib/ai-text-detector-v1.01` (49,5 % FPR, 0,587 Macro-F1), `fakespot` (0,759 Macro-F1) y `RADAR-Vicuna-7B` (0,682 Macro-F1) en la prueba cruzada humanizado vs. ESL; solo se dispone de los valores aportados en la model card, sin artefactos de evaluación verificados.

## Requisitos de hardware

- VRAM estimada: en FP32, unos 0,6 GB de pesos (149,6 M × 4 bytes) más activaciones; en FP16/BF16 (vía `int8`/`float16` con AMP) por debajo de 0,5 GB; en ONNX cuantizado, tamaño muy reducido del repo.
- GPUs recomendadas: modelo pequeño, se ejecuta en cualquier GPU con ≥ 1 GB; en A100/H100 el cuello de botella será el pipeline de datos, no el modelo. En RTX 4090/3090 permite procesar lotes muy grandes con atención de 2.048 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080, 3080, 3060 (≥ 12 GB cómodo; incluso GPUs antiguas con 4-8 GB son suficientes).
- Cabe en CPU: sí; con ONNX Runtime se obtienen latencias de tens de milisegundos por documento en CPUs modernas, y la variante WebAssembly funciona en navegador.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (Python/edge), `transformers.js` (WASM), `text-embeddings-inference`, `vLLM` no aplica (no es generativo), `llama.cpp`/`Ollama` no aplican; SDK `tamarillo-guardrails` para guardarraíles.
- Latencia y throughput: no disponibles de forma cuantitativa en la información suministrada; el tamaño (149,6 M) y la ventana de 2.048 tokens permiten throughput alto por lote en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Rendimiento en cross-stress (datos de la model card) |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-small-en (v2) | 149,6 M | 2.048 / 8.192 RoPE | ModernBERT, robusto a humanizadores, bajo FPR ESL | Apache 2.0 | Macro-F1 0,937; FPR IELTS 5,2 % |
| desklib/ai-text-detector-v1.01 | 434,0 M | no disponible | Detector generalista | no disponible | Macro-F1 0,587; FPR IELTS 49,5 % |
| fakespot (detector de texto IA) | no disponible | no disponible | Detector generalista | no disponible | Macro-F1 0,759 |
| RADAR-Vicuna-7B | 7B aprox. | no disponible | Detector adversarial entrenado con Vicuna | no disponible | Macro-F1 0,682 |

Los valores de los modelos competidores provienen únicamente de referencias aportadas en la model card y no se han verificado de forma independiente. El hermano multilingüe `Tamarillo/ai-text-forensics-guard-small` (140,6 M, 10 idiomas) declara 0,980 AUC en SemEval ML.

## Limitaciones y advertencias

- Solo inglés: no detecta texto IA en castellano ni en otros idiomas; para multilingüe hay que usar el hermano `ai-text-forensics-guard-small`.
- Clasificador binario con umbral 0.5; en producción conviene ajustar el umbral según el FPR objetivo (por ejemplo, evaluar a 5 % FPR) y usar la temperatura `T=1.0093` de `calibration.json`.
- Sesgos potenciales asociados al dominio de entrenamiento (ensayos académicos, texto expositivo): textos muy cortos, código, chats o idiomas formales pueden degradar la fiabilidad.
- Riesgo de alucinación no aplica (modelo no generativo), pero sí riesgo de clasificación errónea: un falso positivo puede penalizar un texto humano legítimo.
- Las métricas son auto-declaradas (`verified: false`) y no se han reproducido de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero no ofrece ninguna garantía sobre precisión en dominio.
- No se ha publicado paper ni evaluación con conjunto independiente; los benchmarks OOD proceden de conjuntos curados por el propio autor.
- El tamaño del repo (3,0 GB) es grande en proporción al modelo, ya que incluye múltiples artefactos ONNX; conviene revisar descargas en despliegues edge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Hermano multilingüe: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small
- Demo interactiva en navegador (WebAssembly ONNX): https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite de forenses multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK `tamarillo-guardrails` (Python/ONNX, NeMo/MCP): https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset `chillies/ielts-writing-task2-essays`: https://huggingface.co/datasets/chillies/ielts-writing-task2-essays
- Dataset `liamdugan/raid`: https://huggingface.co/datasets/liamdugan/raid
- Dataset `yaful/MAGE`: https://huggingface.co/datasets/yaful/MAGE
- Dataset `ChristophSchuhmann/essays-with-instructions`: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Comparados citados en la model card: https://huggingface.co/desklib/ai-text-detector-v1.01 · https://huggingface.co/microsoft/Phi-4-mini-instruct
