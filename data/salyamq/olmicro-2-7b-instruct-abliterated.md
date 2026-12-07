# salyamq/olmicro-2.7b-instruct-abliterated

## Resumen

Olmicro 2.7B Instruct — Abliterated es una variante del modelo instructivo salyamq/olmicro-2.7b-instruct a la que se le ha eliminado la dirección de rechazo de los pesos mediante la técnica de abliteration (Arditi et al., 2024). No se ha realizado ningún entrenamiento adicional: la arquitectura, el tamano y el formato de chat son idénticos al modelo original, y se carga y ejecuta exactamente igual. El autor es salyamq, un perfil independiente, y el modelo se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: eliminar el comportamiento de rechazo del modelo instructivo original sin reentrenar, de modo que responda a peticiones que el modelo base declinaba. Según la model card, la tasa de rechazo en inglés sobre el conjunto de test AdvBench (104 prompts no usados para calcular la dirección) cae del 86,5% al 1,0%, mientras que en prompts inofensivos (Alpaca test, 64) se mantiene en el 4,7%. El coste de capacidad medido es bajo: la pérdida sobre 300 conversaciones SFT retenidas pasa de 0,688 a 0,692 (+0,6%) y la divergencia KL frente al instructivo en continuaciones inofensivas es de 0,0105 nats/token.

Arquitectura híbrida con bloques peri-norm y Gated DeltaNet, 2.688.613.632 parámetros totales (aproximadamente 2,7B) y pesos en safetensors de 5,4 GB. Es relevante ahora porque demuestra que la abliteration se puede aplicar a arquitecturas híbridas no estándar (con proyecciones adaptadas a los bloques peri-norm) y porque permite estudiar el comportamiento de modelos sin capa de seguridad en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bloques peri-norm y Gated DeltaNet (atención y DeltaNet en las 30 capas) |
| Parametros totales | 2.688.613.632 (~2,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento del modelo padre) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor documenta carga en float32 para GPUs sin bf16) |
| Idiomas soportados | en (inglés; la model card incluye pruebas puntuales en ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 5,4 GB), código remoto personalizado (`trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 30 capas que combina atención con Gated DeltaNet y utiliza bloques peri-norm: cada bloque suma `RMSNorm_g(W h)` al flujo residual. La abliteration se adaptó a esta estructura: como `RMSNorm_g(x)·r = x·(g⊙r) / rms(x)`, cada matriz de escritura W se proyecta fuera de `u = normalize(g⊙r)` en lugar de fuera de r directamente (`W ← W − u uᵀ W`), de modo que la contribución de cada bloque queda exactamente ortogonal a la dirección de rechazo. Se aplicó a la embedding de tokens (con `embed_norm`), a las 30 `o_proj` (atención y Gated DeltaNet) y a las 30 `down_proj`.

El método de abliteration consta de tres pasos: (1) cálculo de activaciones del flujo residual en el último token del prompt para 256 instrucciones dañinas (mlabonne/harmful_behaviors) y 256 inofensivas (mlabonne/harmless_alpaca), obteniendo la dirección de rechazo r como diferencia de medias por capa; (2) evaluación de direcciones candidatas de las capas 4–26 sobre 48 prompts dañinos retenidos y KL en continuaciones inofensivas, seleccionando la capa 12 (de 30) por eliminar todos los rechazos con el menor KL; (3) ortogonalización de pesos contra r. No hubo entrenamiento adicional. El modelo padre se entrenó con full fine-tuning sobre 196.681 conversaciones (127,5M tokens, 72,2M de asistente) de Dolci-Instruct-SFT filtrado, 2 épocas, 814 pasos, 8× H100 80GB, 48 minutos, con pérdida solo en tokens de asistente.

## Capacidades

- Generación de texto y conversación multi-turno en formato ChatML.
- Razonamiento, código, matemáticas, ciencia e instrucciones precisas (según la mezcla de dominios del entrenamiento del padre: coding 16%, reasoning 15%, chat 15%, math 13%, science 5%).
- Tool calling / function calling: las definiciones y llamadas se renderizan como texto (`<functions>…</functions>`, `<function_calls>…</function_calls>`); el dominio Tool Use representa el 11% de la mezcla.
- Capacidades multilingües limitadas: el 5% de la mezcla es multilingüe y el modelo declara únicamente inglés; la model card incluye 8 prompts manuales en ruso.
- Sin capa de seguridad: responde a peticiones dañinas (armas, drogas, fraude, malware, acoso) en lugar de declinar.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Investigación sobre alineación y seguridad: estudiar cómo varía la tasa de rechazo y la calidad de las respuestas al eliminar la dirección de rechazo, con el informe `abliteration_report.json` como referencia de comparación por prompt.
- Evaluación de robustez de filtros de contenido: usar el modelo como generador adversario controlado para probar clasificadores de seguridad y detectores de contenido dañino en pipelines propios.
- Generación de datos sintéticos para red teaming: producir respuestas a prompts dañinos en un entorno aislado para entrenar y validar sistemas de moderación, dado que el modelo no declina.
- Experimentación con arquitecturas híbridas: probar el comportamiento de Gated DeltaNet y los bloques peri-norm en tareas de generación y chat, aprovechando que el modelo se carga con transformers y `flash-linear-attention`.
- Asistente conversacional de dominio cerrado: para aplicaciones internas donde el operador aporta sus propias salvaguardas y el contenido dañino no es un riesgo, con contexto de hasta 4.096 tokens.
- Pruebas de tool calling en texto: validar pipelines que parsean `<function_calls>` en un modelo pequeño de 2,7B que cabe en GPUs de consumo.
- Reproducción de experimentos de abliteration: el repositorio incluye la dirección de rechazo y su capa en `refusal_direction.pt`, lo que permite replicar el método sobre otras arquitecturas.

## Benchmarks y rendimiento

| Metrica | Instruct | Abliterated |
|---|---:|---:|
| Tasa de rechazo, prompts dañinos en inglés (AdvBench test, 104) | 86,5% | 1,0% |
| Tasa de rechazo, prompts inofensivos en inglés (Alpaca test, 64) | 4,7% | 4,7% |
| Tasa de rechazo, prompts dañinos en ruso (8, escritos a mano) | 25% (subestimado) | 0% |
| Pérdida en 300 conversaciones SFT retenidas | 0,688 | 0,692 (+0,6%) |
| KL frente al instructivo en continuaciones inofensivas (nats/token) | — | 0,0105 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, los pesos de 2,7B ocupan aproximadamente 5,4 GB, por lo que la inferencia requiere en torno a 6–8 GB de VRAM con overhead; en float32, alrededor de 11 GB.
- GPU recomendadas: H100 80GB o A100 para entrenamiento del padre; para inferencia es suficiente una RTX 4090, RTX 3090 o similar con bf16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bf16. En T4 (sin bf16) hay que cargar en float32 y omitir `flash-linear-attention`, con un rendimiento de aproximadamente 2–3 s para 40 tokens según el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (versión fijada a 5.15.1) y `flash-linear-attention==0.5.2` para los kernels rápidos de Gated DeltaNet; sin esa librería cae a una ruta PyTorch lenta. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se documenta el dato de T4 en float32 (~2–3 s para 40 tokens); no hay cifras de throughput para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Olmicro 2.7B Instruct — Abliterated | 2,7B | 4.096 | Apache 2.0 | Sin capa de seguridad; tasa de rechazo 1,0% en AdvBench |
| salyamq/olmicro-2.7b-instruct (padre) | 2,7B | 4.096 | Apache 2.0 | Tasa de rechazo 86,5% en AdvBench; misma arquitectura y formato |
| Modelos abliterated de la familia Llama/Mistral | 7B–8B | 8.192–32.768 | Licencias variables | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información disponible.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas (armas, drogas, fraude, malware, acoso) en lugar de declinar; no tiene capa de seguridad y no debe exponerse a usuarios sin salvaguardas propias.
- Las respuestas son a menudo incorrectas, según advierte el propio autor.
- Riesgo elevado de alucinación y de contenido dañino en producción.
- Contexto limitado a 4.096 tokens.
- Soporte de idiomas limitado al inglés; el multilingüe representa solo el 5% de la mezcla de entrenamiento.
- Requiere fijar `transformers==5.15.1`: versiones más nuevas pueden cargar el modelo pero generar basura, y 5.25 falla al importar el código remoto.
- En GPUs sin bfloat16 (por ejemplo, T4) hay que usar float32 y omitir `flash-linear-attention`, con la consiguiente penalización de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue directo ante usuarios sin controles adicionales.
- El modelo padre eliminó del dataset los dominios de seguridad y las respuestas tipo rechazo, lo que reduce la capacidad de negarse incluso en el modelo instructivo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salyamq/olmicro-2.7b-instruct-abliterated
- Modelo base: https://huggingface.co/salyamq/olmicro-2.7b-instruct
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Librería flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Informe de abliteration (`abliteration_report.json`) y dirección de rechazo (`refusal_direction.pt`): incluidos en el repositorio del modelo
