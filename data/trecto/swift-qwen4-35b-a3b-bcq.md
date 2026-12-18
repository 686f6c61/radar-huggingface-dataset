# Trecto/Swift-Qwen4-35B-A3B-BCQ

## Resumen

Swift-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de razonamiento eficiente de Qwen4-35B-A3B creado por UkisAI. El trabajo de cuantización lo firma Trecto y está orientado específicamente a la AMD BC-250, una GPU con arquitectura RDNA2 (RADV GFX1013, 40 CUs) y 15,34 GiB de memoria unificada. El modelo base es un transformer MoE con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura A3B.

El pack ocupa 46,6 GB en el repositorio, pero su diseño separa los pesos residentes en GPU (11,81 GiB, con expertos enrutados a 2,670 bpw y tronco en 1,49 GiB) de una tabla PLE n-gram en host-mmap de 10,13 GiB (q4) y una cabeza MTP opcional de 259,7 MiB. La relevancia de esta ficha radica en que BCQ no es GGUF: solo se ejecuta en el runtime PreonStar (p36), commit 4882b3d o superior, lo que limita su portabilidad pero permite inferencia local en hardware AMD de gama de consumo con memoria unificada.

La licencia es Apache 2.0 y el modelo soporta ocho idiomas declarados (en, zh, pt, es, ja, ko, ru, ar) más etiqueta multilingual. El modelo base conserva los benchmarks propios publicados por UkisAI; esta cuantización aporta métricas de fidelidad respecto al profesor BF16 y de velocidad en la BC-250.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet (GDN), hyper-connections y cabeza MTP; según el tensor diff, los shards 11-33 modifican expertos enrutados, routers, expertos compartidos, atención, proyecciones GDN y la cabeza MTP |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); el nombre del modelo indica 35B-A3B, discrepancia no resuelta en la información disponible |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, según la nomenclatura del modelo) |
| Longitud de contexto | No disponible (las pruebas de velocidad usan contexto de 2K, pero no se declara la ventana máxima) |
| Tipos de cuantizacion | BCQ v3.0: expertos enrutados a 2,670 bpw, tronco en q8r/q6r, cabeza con filas calientes en q8r y filas frías en nf4b, tabla PLE n-gram en q4 (opcional q8_0), escalas de grupo u8 con grupo 128 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (safetensors por capas: experts_00..39.safetensors, trunk.safetensors, head.safetensors, bcq.json, ple_ngram.bin); no es GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con innovaciones estructurales: proyecciones GatedDeltaNet, hyper-connections y una cabeza MTP (multi-token prediction) para decodificación especulativa. El tensor diff frente a Qwen/Qwen4-35B-A3B indica que los shards 1-10 son idénticos byte a byte al modelo original, mientras que los shards 11-33 difieren en expertos enrutados, routers, expertos compartidos, atención, proyecciones GDN y cabeza MTP. Los tensores lm_head, embed_tokens y las tablas PLE n-gram son idénticos, por lo que ple_ngram.bin se comparte con el pack base.

El fine-tune de UkisAI se describe como reasoning-efficient, con menos tokens de pensamiento emitidos que el modelo base. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización BCQ se calibró regenerando cada referencia de calibración y profesor desde los propios pesos BF16 de Swift, con escalas de grupo de 128 y escalas de experto en u8. La cabeza se bucketizó: 73.005 filas calientes permanecen en q8r (28.716 filas que concentran el 99,5 % de la masa eval6, más las necesarias para el 99,5 % de masa en un set de calibración de Wikipedia en 20 idiomas) y el resto pasa a nf4b con error de fila fría de 0,093.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con emisión reducida de tokens de pensamiento respecto al modelo base (etiquetas think gestionadas por el runtime).
- Generación de código y tareas agénticas, con dominio agentic_code evaluado en 10.013 tokens.
- Uso de herramientas (tool calling), con dominio tools evaluado en 5.389 tokens y KL de 0,0274 frente al profesor BF16.
- Matemáticas, con dominio math evaluado en 14.916 tokens y KL de 0,0562.
- Conversación multi-turno (dominio chat, 17.080 tokens, KL de 0,0747).
- Multilingüe en ocho idiomas declarados: inglés, chino, portugués, español, japonés, coreano, ruso y árabe.
- Decodificación especulativa mediante cabeza MTP opcional cuantizada, con parámetros --mtp-draft 5 y --mtp-margin 1.0.
- No se declaran capacidades de visión, audio ni otros modalidades.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un KL de 0,0747 en el dominio chat frente al profesor BF16, lo que indica fidelidad razonable en diálogo; su ventana de contexto máxima no está documentada, por lo que habría que validar el límite antes de desplegarlo en producción.
- Generación de código en pipelines de CI/CD: el dominio agentic_code muestra un top-1 del 93,00 % y un top-5 del 99,71 % frente al profesor, adecuado para tareas de edición de código con verificación posterior.
- Asistentes con tool calling: el dominio tools alcanza un top-1 del 97,11 % y KL de 0,0274, lo que lo hace apto para agentes que invocan funciones y APIs estructuradas.
- Resolución de problemas matemáticos: el dominio math obtiene KL de 0,0562 y top-1 del 95,22 %, útil para tutores o verificadores de ejercicios con paso a paso.
- Inferencia local en hardware AMD BC-250: con 11,81 GiB de pesos residentes en GPU y 10,13 GiB de tabla PLE en host-mmap, cabe en los 15,34 GiB de memoria unificada de la BC-250, lo que permite desplegar un MoE de gran tamaño en una GPU de gama de consumo.
- Evaluación y benchmarking de cuantizaciones: el pack sirve como referencia reproducible para comparar recetas BCQ frente a GPTQ (KLD 0,1440, top-1 87,4 % en la comprobación GPTQ) y para medir el impacto de la bucketización de cabeza (KL de 0,0021 en 7 idiomas).
- Despliegue multilingüe en portugués, español, chino, japonés, ruso, árabe y coreano: la cabeza bucketizada mantiene KL entre 0,0010 y 0,0037 por idioma frente a la cabeza completa, con acuerdo top-1 del 99,13 %.

## Benchmarks y rendimiento

Calidad eval6 frente al profesor BF16 de Swift (tokens de turno de asistente, top-4096, evaluador Torch bcq_eval6.py sin cuantización KV en runtime):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,419 | 1,426 | 0,0274 | 97,11 % | 99,94 % |
| agentic_code | 10.013 | 2,340 | 2,341 | 0,0470 | 93,00 % | 99,71 % |
| math | 14.916 | 1,819 | 1,803 | 0,0562 | 95,22 % | 99,91 % |
| chat | 17.080 | 2,992 | 3,022 | 0,0747 | 90,20 % | 99,79 % |
| Todos los tokens de asistente | 47.398 | 2,232 | 2,234 | 0,0576 | 93,16 % | 99,83 % |

Comparación de receta BCQ:

| Modelo | KL todos los tokens de asistente | Top-1 |
|---|---:|---:|
| Swift BCQ | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta, profesor propio) | 0,0671 | 92,79 % |

Fidelidad de la cabeza bucketizada frente a la cabeza completa (KL en 7 idiomas):

| Conjunto | KL | Acuerdo top-1 |
|---|---:|---:|
| Todos los 6 dominios | 0,0021 | 99,13 % |
| pt / es / zh / ja / ru / ar / ko | 0,0015 / 0,0010 / 0,0037 / 0,0018 / 0,0015 / 0,0018 / 0,0034 | no disponible por idioma |

Velocidad en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, PreonStar de9ae39, 2026-12-12, 3 repeticiones intercaladas):

| Decode | Qwen4-35B-A3B-BCQ v3.0 | Swift BCQ |
|---|---:|---:|
| MTP off | 96,8–97,6 t/s | 97,1–97,3 t/s |
| MTP on (--mtp-draft 5 --mtp-margin 1.0) | 163,3–164,0 t/s | 153,2–155,0 t/s |

El MTP añade aproximadamente un 59 % sobre el decode plano. La eval6 no se repitió en el runtime p36 y la cabeza bucketizada no se re-puntuó en eval6; se validó con el set multilingüe y con la comprobación de filas calientes bit-idénticas. No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,81 GiB de pesos residentes en GPU (expertos enrutados 2,670 bpw, tronco 1,49 GiB, cabeza bucketizada 322 MiB), más 10,13 GiB de tabla PLE n-gram en host-mmap (q4) y 259,7 MiB opcionales de cabeza MTP.
- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada).
- No se documenta compatibilidad con NVIDIA (A100, H100, RTX 4090) ni con otras GPU AMD; el runtime PreonStar está orientado a la BC-250.
- Cabe en la BC-250 gracias a la memoria unificada; no hay datos sobre si cabe en otras GPU de consumo.
- Opciones de despliegue: exclusivamente PreonStar (p36), commit 4882b3d o superior (tag bcq-v3.0). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que BCQ no es GGUF.
- Latencia y throughput: 97,1–97,3 t/s en decode plano y 153,2–155,0 t/s con MTP activado en BC-250 a contexto 2K y 128 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-BCQ (este) | 20.480.458.752 según Hub (nombre 35B-A3B) | no disponible | KL 0,0576, top-1 93,16 % vs profesor BF16; 97,1–155,0 t/s en BC-250 | Apache 2.0 | Hugging Face, solo runtime PreonStar |
| Qwen4-35B-A3B-BCQ v3.0 (Trecto) | 35B-A3B | no disponible | KL 0,0671, top-1 92,79 %; 96,8–164,0 t/s en BC-250 | Apache 2.0 (según pack base) | Hugging Face, runtime PreonStar |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B-A3B | no disponible | Profesor de referencia; benchmarks en la card de UkisAI | Apache 2.0 | Hugging Face, formatos estándar |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | No disponible en esta información | no disponible | Hugging Face |

## Limitaciones y advertencias

- BCQ no es GGUF: solo se ejecuta en PreonStar (p36) commit 4882b3d o superior; binarios anteriores rechazan la cabeza bucketizada al cargar.
- La ventana de contexto máxima no está documentada; las pruebas de velocidad usan 2K, pero no se declara el límite real.
- Existe una discrepancia entre el nombre del modelo (35B-A3B) y los parámetros de pesos completos del Hub (20.480.458.752); conviene verificar antes de planificar recursos.
- La eval6 se ejecutó con un evaluador Torch sin cuantización KV en runtime y antes de bucketizar la cabeza; no se ha repetido en el runtime p36.
- La cabeza bucketizada no se re-puntuó en eval6; su validación se basa en el set multilingüe de 7 idiomas y en la comprobación de filas calientes bit-idénticas.
- El modelo base es un fine-tune de razonamiento; se desconocen sesgos específicos, datos de entrenamiento y si hubo RLHF/DPO.
- Riesgo de alucinación no cuantificado en la información disponible; el KL de 0,0576 frente al profesor indica fidelidad a la distribución del modelo base, no corrección factual.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime PreonStar y del hardware BC-250 condiciona el despliegue en producción.
- No se declaran capacidades de visión ni audio; el soporte multilingüe se limita a los ocho idiomas listados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Pack BCQ de referencia Qwen4-35B-A3B: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
