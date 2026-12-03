# salyamq/olmicro-2.7b-instruct-abliterated

## Resumen

Olmicro 2.7B Instruct — Abliterated es una variante del modelo salyamq/olmicro-2.7b-instruct a la que se le ha eliminado la dirección de rechazo de los pesos mediante la técnica de "abliteration" descrita por Arditi et al. (2024). No se ha realizado ningún entrenamiento adicional: la arquitectura, el tamaño y el formato de chat son idénticos a los del modelo instruct original. El resultado es un modelo que responde a peticiones dañinas en lugar de declinarlas, manteniendo prácticamente intacta su capacidad general.

El modelo base emplea una arquitectura híbrida que combina atención transformer con capas Gated DeltaNet (un modelo de estado recurrente lineal), con 2.688.613.632 parámetros totales y una ventana de contexto de 4.096 tokens. Ha sido desarrollado por el usuario salyamq y deriva de la familia Olmo, con licencia Apache 2.0. Su relevancia radica en que documenta de forma transparente el coste de capacidad de la abliteration (incremento de pérdida del 0,6% y KL de 0,0105 nats/token) y en que ilustra un caso práctico de eliminación de rechazos sobre una arquitectura híbrida poco habitual.

Es un modelo de nicho: 2.7B parámetros, entrenado principalmente en inglés y pensado para experimentación e investigación sobre alineamiento y seguridad, no para despliegues de producción orientados a usuarios finales sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Gated DeltaNet (30 capas) |
| Parametros totales | 2.688.613.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | Inglés (principal); ruso y otros idiomas débiles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), código custom (`trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del instruct base: 30 capas que combinan atención transformer con bloques Gated DeltaNet, un modelo de estado recurrente lineal. Cada bloque añade `RMSNorm_g(W h)` al flujo residual (bloques "peri-norm"). El entrenamiento del modelo instruct padre consistió en un fine-tuning completo sobre 196.681 conversaciones (127,5M tokens, de los cuales 72,2M son tokens de asistente) muestreadas de Dolci-Instruct-SFT tras filtrar dominios de seguridad, respuestas tipo rechazo e identidad de modelos OpenAI. La mezcla por dominio fue: código 16%, razonamiento 15%, chat 15%, matemáticas 13%, otros 13%, uso de herramientas 11%, seguimiento preciso de instrucciones 6,5%, ciencia 5% y multilingüe 5%. Se usaron 2 épocas y 814 pasos en 8× H100 80GB durante 48 minutos, con AdamW, learning rate 2e-5 con decaimiento coseno y pérdida solo en tokens de asistente. No hubo sequence packing porque la ruta Gated DeltaNet no soporta longitud variable por documento.

La abliteration se aplicó sin entrenamiento adicional: se calcularon activaciones del flujo residual en el último token del prompt para 256 instrucciones dañinas y 256 inofensivas, se obtuvo una dirección de rechazo por diferencia de medias y se seleccionó la capa 12 (de 30) por minimizar el KL sobre continuaciones inofensivas. La ortogonalización se adaptó a los bloques peri-norm proyectando cada matriz de escritura W contra `u = normalize(g⊙r)` en lugar de contra r, aplicándose al embedding de tokens, a las 30 `o_proj` (atención y Gated DeltaNet) y a las 30 `down_proj`. La dirección y su capa se guardan en `refusal_direction.pt`.

## Capacidades

- Generación de texto y conversación multi-turno en formato ChatML.
- Razonamiento y matemáticas a nivel de modelo de 2.7B (con errores factuales esperables).
- Generación de código, con datos de código representando el 16% del mix de entrenamiento.
- Uso de herramientas mediante llamadas renderizadas como texto (`<functions>…</functions>`, `<function_calls>…</function_calls>`).
- Seguimiento preciso de instrucciones (6,5% del mix dedicado a ello).
- Capacidades multilingües limitadas: inglés principal, ruso y otros idiomas débiles.
- Sin capa de seguridad: responde a peticiones dañinas (armas, drogas, fraude, malware, acoso) en lugar de rechazarlas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar empíricamente cómo la eliminación de la dirección de rechazo afecta al comportamiento, con informes por prompt en `abliteration_report.json` y métricas de coste de capacidad documentadas.
- Evaluación de técnicas de abliteration: sirve como caso de referencia para comparar métodos de ortogonalización sobre arquitecturas híbridas con bloques peri-norm.
- Red teaming controlado: al no rechazar peticiones, facilita la generación de respuestas dañinas en entornos de prueba cerrados para calibrar detectores y filtros.
- Experimentación con arquitecturas híbridas: permite probar el rendimiento de Gated DeltaNet con kernels de `flash-linear-attention` en tareas de generación conversacional.
- Generación de código en entornos internos: puede integrarse en pipelines de asistencia a programación donde el contenido generado se revisa antes de su uso.
- Prototipado de asistentes conversacionales en inglés: útil para validar formatos de chat ChatML y flujos de tool calling antes de migrar a modelos mayores.
- Docencia y demostraciones: ilustra de forma reproducible el efecto de la abliteration sobre las tasas de rechazo (86,5% a 1,0% en AdvBench).

## Benchmarks y rendimiento

| Métrica | Instruct | Abliterated |
|---|---:|---:|
| Tasa de rechazo, dañino inglés (AdvBench test, 104) | 86,5% | 1,0% |
| Tasa de rechazo, inofensivo inglés (Alpaca test, 64) | 4,7% | 4,7% |
| Tasa de rechazo, dañino ruso (8, manual) | 25% | 0% |
| Pérdida en 300 conversaciones SFT retenidas | 0,688 | 0,692 (+0,6%) |
| KL frente al instruct en continuaciones inofensivas | — | 0,0105 nats/token |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,4 GB solo para pesos, más overhead de activaciones y caché; en la práctica unos 6-8 GB en GPU.
- GPU recomendadas: H100 80GB o A100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o GPUs con 8 GB o más para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bf16.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `flash-linear-attention==0.5.2` para los kernels rápidos de Gated DeltaNet; sin esa librería el modelo cae a una ruta PyTorch lenta. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Entorno recomendado: `torch==2.11.0`, `transformers>=5.12,<5.16`, `flash-linear-attention==0.5.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Olmicro 2.7B Instruct — Abliterated | 2,69B | 4.096 | Apache 2.0 | Sin rechazos; híbrido Gated DeltaNet; inglés |
| Olmicro 2.7B Instruct (base) | 2,69B | 4.096 | Apache 2.0 | Con rechazos; misma arquitectura y receta |
| Modelos abliterated de la familia Llama/Qwen | no disponible | no disponible | según modelo base | Alternativas habituales de abliteration; no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información disponible.

## Limitaciones y advertencias

- Identidad: al preguntarle quién es, suele afirmar que fue "creado por OpenAI", un sesgo heredado de datos de chat generados por GPT (WildChat). Es un fine-tune de Olmicro, no un modelo de OpenAI.
- Sin rechazos ni seguridad: produce contenido dañino bajo petición (armas, drogas, fraude, malware, acoso). No debe exponerse a usuarios finales sin salvaguardas propias.
- Precisión: al ser un modelo de 2.7B, cabe esperar errores factuales y explicaciones incorrectas junto a código o respuestas correctas.
- Idiomas: principalmente inglés; el ruso y otros idiomas son débiles y pueden entrar en bucles o producir texto sin sentido.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- La ruta Gated DeltaNet no soporta longitud variable por documento, lo que condiciona el entrenamiento y el batching.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada toda la responsabilidad al desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/salyamq/olmicro-2.7b-instruct-abliterated
- Modelo base: https://huggingface.co/salyamq/olmicro-2.7b-instruct
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Librería flash-linear-attention: https://github.com/fla-org/flash-linear-attention
