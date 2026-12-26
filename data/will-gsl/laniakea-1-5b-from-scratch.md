# WILL-GSL/Laniakea-1.5B-from-scratch

## Resumen
Laniakea-1.5B es un modelo de lenguaje decoder-only de 1.513.627.776 parámetros entrenado desde cero por el usuario WILL-GSL, sin partir de ningún checkpoint preexistente. Se entrenó sobre 2 GPU A800 de 80 GB con 45.8B tokens (41.5B principales más 4.3B de anneal) y un tokenizador propio de 65k entradas, con enfoque «Chinese-first» y soporte de inglés. El checkpoint publicado es el final de la etapa SFT-10.2 (paso 6.000), exportado a un layout compatible con `Qwen3ForCausalLM` para que cargue con `transformers` estándar sin `trust_remote_code`.

Su relevancia es doble: por un lado, documenta de forma auditable un entrenamiento completo desde inicialización aleatoria con presupuesto modesto (45.8B tokens, ~21.6k tok/s, 31% de MFU en 6ND); por otro, el autor publica una «regla de evaluación» interna congelada (tablero de 610 ítems, juez determinista `judge_v5`) y compara de forma explícita contra otras ramas de entrenamiento no redistribuidas. La ventana de contexto es de 4.096 tokens y la licencia es MIT.

Es un «research preview»: solo SFT, sin RLHF ni DPO, sin validación de red team y sin garantía de seguridad para producción. No incluye plantilla de chat; se usa como modelo de completado con formato `问：… / 答：`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (layout compatible con Qwen3: RoPE, GQA, QK-norm, SwiGLU, RMSNorm, embeddings atados) |
| Parámetros totales | 1.513.627.776 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (el repo publica un único archivo en bfloat16; no se distribuyen cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors en un único archivo, bfloat16, 3,0 GB de tamaño de repo |

Detalles arquitectónicos adicionales: `hidden_size=2304`, 28 capas, 16 cabezas de atención y 4 cabezas KV (GQA), `head_dim=144`, dimensión intermedia SwiGLU de 5120, QK-norm, RoPE, RMSNorm y embeddings atados.

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only de tipo denso. La implementación original era PyTorch propio; la exportación publicada la mapea sobre `Qwen3ForCausalLM` (RoPE, GQA, QK-norm, SwiGLU, RMSNorm, embeddings atados, `head_dim=144`). La fidelidad de la exportación se verificó comparando logits con el checkpoint de origen: similitud por coseno de 0,999833 y diferencia máxima absoluta de 0,2923 sobre el mismo prompt.

El preentrenamiento partió de inicialización aleatoria y consumió 45.8B tokens (41.5B en la fase principal y 4.3B en la fase de anneal) sobre 2 × A800 de 80 GB, a ~21.6k tok/s con un 31% de MFU en el modelo de 6ND. El checkpoint base se guardó en el paso 233.000 (45.81B tokens). El tokenizador es propio, de 65k entradas. Después se aplicó SFT-10.2 con 307.680 filas y 6.000 pasos empaquetados; no hubo RLHF ni DPO. La comparación por pérdida de logits indica que el export reproduce el comportamiento del checkpoint original, no que sea un modelo Qwen ni un fine-tune de Qwen: todos los pesos provienen de la inicialización aleatoria del entrenamiento de Laniakea.

## Capacidades
- Generación de texto en chino e inglés, en formato de completado (no de chat conversacional).
- Razonamiento: mejor rendimiento relativo en la dimensión de reasoning del tablero interno (17/47 frente a 14/47 en la rama V5 clean).
- Agentes: es la dimensión donde mayor ganancia muestra frente a V5 clean (48/125 frente a 41/125).
- Traducción: 22/30 frente a 20/30 en la misma regla de evaluación.
- Conocimiento general: 67/87 en el tablero interno.
- Código: capacidad limitada; 2/25 en el tablero interno (por debajo de V5 clean).
- Sin soporte documentado de tool calling o function calling en el checkpoint publicado; el autor menciona experimentos de código y tool-calling en una rama distinta no redistribuida (V11 HardBench, 37/90 en HardBench v1).
- Sin modo de razonamiento explícito, visión, audio ni plantilla de chat: el prompt recomendado es `问：<pregunta>\n答：`.
- Multilingüismo limitado a chino e inglés.

## Casos de uso
- Completado de preguntas y respuestas en chino: el checkpoint está entrenado para completar prompts del tipo `问：… / 答：`, con decodificación greedy, lo que lo hace adecuado como base para tareas de respuesta corta en entornos de investigación.
- Evaluación reproducible de métodos de entrenamiento desde cero: al publicar el checkpoint final de SFT junto con la regla de evaluación y las puntuaciones de las demás ramas, sirve como referencia para comparar pipelines de preentrenamiento y SFT con presupuestos de cómputo reducidos.
- Investigación sobre tokenizadores propios de 65k entradas: el modelo permite estudiar el impacto de un vocabulario construido ad hoc frente a tokenizadores estándar en corpus chino-inglés.
- Traducción chino-inglés en contextos de frase corta: la dimensión de translation del tablero interno es una de las que mejora en SFT-10.2, por lo que puede usarse en prototipos de traducción de longitud moderada con evaluación manual posterior.
- Tareas agénticas experimentales en investigación: la ganancia más clara del checkpoint está en la dimensión de agentes; sirve como banco de pruebas de razonamiento multi-paso, siempre que se asuma ausencia de RLHF y de plantilla de chat.
- Base para experimentos de cuantización e inferencia: con 1.51B parámetros y pesos en bfloat16, es un candidato cómodo para medir degradación de logits o perplejidad tras cuantizar a 8 o 4 bits, dado que el repositorio no distribuye cuantizaciones propias.
- Docencia y reproducibilidad de arquitecturas modernas: el código y los documentos de auditoría permiten seguir, paso a paso, la correspondencia entre un transformer propio y un layout estándar de `transformers` sin `trust_remote_code`.

## Benchmarks y rendimiento
No hay resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son de la «regla» de evaluación interna del autor, que no es intercambiable con otras:

| Dimensión (tablero interno de 610 ítems, regla `judge_v5`) | SFT-10.2 final | V5 clean | Diferencia |
|---|---|---|---|
| Total | 334/610 (54,8%) | 330/610 | +4 |
| Agentes | 48/125 | 41/125 | +7 |
| Razonamiento | 17/47 | 14/47 | +3 |
| Traducción | 22/30 | 20/30 | +2 |
| Creatividad | 13/30 | 18/30 | −5 |
| Código | 2/25 | 4/25 | −2 |
| Seguridad | 35/49 | 37/49 | −2 |
| Conocimiento | 67/87 | 69/87 | −2 |
| EQ y dominio | empate | empate | 0 |

Notas metodológicas del autor: la comparación emparejada da una discordancia de 54 frente a 50 y un McNemar exacto p = 0,769, es decir, una estimación puntual superior pero no una victoria estadísticamente concluyente. La fiabilidad de la regla se midió con un test-retest de Cohen κ = 0,990 (608/610 de acuerdo, ±2). La puntuación de V5 clean en la regla semántica antigua es 361, cifra que no debe compararse ni restarse con los 334 de la regla actual. Otras ramas del mismo entrenamiento, no publicadas, obtienen: V19 SFT-2 311/610; V11 HardBench 317/610 y HardBench v1 37/90; V7d con un juez de historias de 1,20/5.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: alrededor de 3 GB de pesos más la caché KV; con 4.096 tokens de contexto y GQA (4 cabezas KV, `head_dim=144`, 28 capas), la caché es pequeña, por lo que el uso total se mantiene en el orden de 3-4 GB.
- GPU recomendadas: el autor reporta entrenamiento en 2 × A800 80 GB, pero para inferencia un solo acelerador de gama media es suficiente.
- Cabe en GPU de consumo: sí. Una RTX 4090 (24 GB) permite ejecutarlo en bfloat16 con holgura y dejar espacio para batching; tarjetas de 8 GB también son suficientes en bfloat16 si se limita el contexto o el tamaño de lote.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16` (configuración probada: torch 2.8.0, transformers 5.17.0, tokenizers 0.23.2, safetensors 0.8.0); el repositorio está marcado como compatible con text-generation-inference y endpoints compatibles. No se han publicado cuantizaciones GGUF, por lo que llama.cpp u Ollama requerirían generar los ficheros previamente.
- Latencia y throughput estimados: no disponible para inferencia. El único dato de rendimiento publicado es el del entrenamiento: ~21.6k tok/s con 31% de MFU en 6ND sobre 2 × A800.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laniakea-1.5B (SFT-10.2) | 1.513.627.776, denso | 4.096 | zh, en | MIT | Checkpoint único en HF, sin cuantizaciones |
| V5 clean (misma familia) | no disponible | 4.096 (mismo preentrenamiento) | zh, en | no disponible | No publicado (host de entrenamiento, `.pt`) |
| V19 SFT-2 (misma familia) | no disponible | 4.096 (mismo preentrenamiento) | zh, en | no disponible | No publicado; base de SFT con CPT de conocimiento |
| V11 HardBench (misma familia) | no disponible | 4.096 (mismo preentrenamiento) | zh, en | no disponible | No publicado; orientado a código y tool calling |

Comparativa frente a modelos externos del mismo tramo (1-2B parámetros, enfoque chino-inglés): no disponible, ya que la información proporcionada solo documenta las ramas internas de Laniakea y sus resultados en reglas de evaluación propias, no comparables con benchmarks públicos.

## Limitaciones y advertencias
- Estado de «research preview»: solo SFT, sin RLHF ni DPO, sin validación de red team y sin garantía de seguridad en producción.
- No incluye plantilla de chat: está pensado como modelo de completado (`问：… / 答：`). Comportarse como asistente convencional no está garantizado.
- Comportamiento de generación: las pruebas se hicieron con decodificación greedy; no se han ajustado los parámetros de muestreo.
- Riesgo de alucinación: es un modelo pequeño (1.51B) entrenado con 45.8B tokens; su puntuación en conocimiento es 67/87 y en código 2/25 dentro del tablero interno, y ambos caen respecto a la rama V5 clean.
- Deterioro en creatividad, código y seguridad frente a otra rama del mismo entrenamiento (13/30 en creatividad frente a 18/30; 2/25 en código frente a 4/25; 35/49 en seguridad frente a 37/49).
- Evaluación no estándar: las puntuaciones provienen de una regla interna de 610 ítems y no son comparables con MMLU, HumanEval, GSM8K ni con puntuaciones de otras reglas, incluida la «semántica antigua» del propio autor. La mejora sobre V5 clean no es estadísticamente significativa (p = 0,769).
- Cobertura lingüística: solo chino e inglés; no se documenta soporte de castellano ni de otros idiomas.
- Contexto: 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas sin resumen previo.
- Licencia MIT: permite uso comercial y modificación con atribución y conservación del aviso de copyright; no obstante, la licencia no cubre la ausencia de garantías de seguridad ni su comportamiento en dominio público.
- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgos.
- Uso de `trust_remote_code=False`: gracias al layout Qwen3 nativo no hace falta código remoto, pero cualquier herramienta que asuma un `chat_template` o un formato de mensajes fallará previsiblemente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WILL-GSL/Laniakea-1.5B-from-scratch
- Repositorio de código de entrenamiento: https://github.com/Apple-TWININGS/Training-1.514B-transformer-from-scratch
- Auditoría de SFT-10: https://github.com/Apple-TWININGS/Training-1.514B-transformer-from-scratch/blob/main/docs/audit/sft10-1-sft10-2-20261225.md
- Informe técnico (PDF, referenciado en la model card): technical-report.pdf en el repositorio de HF
- Ejemplo de inferencia (referenciado en la model card): inference_example.py en el repositorio de HF
