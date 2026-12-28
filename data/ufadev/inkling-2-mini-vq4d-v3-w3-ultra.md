# ufadev/Inkling-2-Mini-VQ4D-v3-W3-Ultra

## Resumen

Inkling-2-Mini-VQ4D-v3-W3-Ultra es un bundle de cuantización híbrida de latencia VQ4D publicado por ufadev en Hugging Face para su librería `lattice-ml`, dirigido a un modelo base de nombre "Inkling-2-Mini" del que no se documentan detalles de origen. El artefacto pesa aproximadamente 9,0 GiB (8,9 GB de repo), lo que dado el esquema de 3,125 bpw en capas internas y 2,625 bpw en capas externas sugiere un modelo de aproximadamente 20.000-24.000 millones de parámetros en BF16 de referencia, aunque el tamaño exacto del modelo base no está declarado.

Se trata de una variante de cuantización pensada para recuperar paridad cercana a BF16 sin sobrecoste de memoria: usa tablas de consulta (LUT) antipodales por capa con VQ4D-12b-sgn en el núcleo (L06..L17, tres pasadas) y VQ4D-10b-sgn en el perímetro (L00..L05 y L18..L23), más un LoRA de recuperación entrenado 300 pasos con KL sobre mezcla Code/Math/Chat (`loss 0.6367 -> 0.311`). El autor reporta métricas verificadas en H100: WikiText-2 PPL 8,545 frente a 8,2841 en BF16, MMLU del 78,0% (234/300) y ARC-Challenge del 63,5% (127/200).

Es relevante para desarrolladores que ejecutan modelos MoE en infraestructura propia o alquilada (H100) y necesitan un paquete de pesos con licencia permisiva (Apache-2.0) y formato safetensors, orientado a runtimes `lattice-ml`. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags de la model card; detalles internos no disponibles) |
| Parametros totales | no disponible (no declarados; el peso de 8,9 GB a 2,625-3,125 bpw sugiere una referencia BF16 del orden de 20-24 B, dato no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4D-12b-sgn (mode=5, 3,125 bpw, LUT antipodal 2048x4D) en capas L06..L17; VQ4D-10b-sgn (mode=2, 2,625 bpw, LUT antipodal 512x4D) en L00..L05 y L18..L23; LoRA de recuperación incluido |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el artefacto como un "bundle" de cuantización híbrida de latencia VQ4D para el runtime `lattice-ml`, no como un modelo entrenado desde cero. El esquema divide el stack de capas en dos zonas: el núcleo (capas 06 a 17) recibe tres pasadas de VQ4D-12b-sgn con LUT antipodal de 2048x4D por capa y un bitrate de 3,125 bits por peso, reportando 16,06 dB de SQNR; el perímetro (capas 00 a 05 y 18 a 23) usa VQ4D-10b-sgn con LUT de 512x4D por capa y 2,625 bpw, reportando 13,10 dB de SQNR. Esta asimetría coloca más precisión donde el autor considera mayor sensibilidad de calidad.

Sobre el modelo cuantizado se aplica un LoRA de recuperación con 300 pasos, descrito como KL-LoRA mixto sobre datos de Code, Math y Chat, cuyo loss desciende de 0,6367 a 0,311. No hay información pública sobre el dataset original, el número de tokens de entrenamiento, el uso de RLHF o DPO, la implementación de atención ni innovaciones de decodificación. La única evidencia de calidad es la comparativa contra BF16 que figura en la propia card.

## Capacidades

- Generación de texto en los idiomas y dominios no especificados del modelo base (idiomas no disponibles).
- Razonamiento general evaluado mediante MMLU (78,0% en 300 preguntas) y ARC-Challenge (63,5% en 200 preguntas).
- Razonamiento aritmético evaluado por perplejidad en GSM8K (PPL 2,3715).
- Generación de código evaluada por perplejidad en HumanEval (PPL 1,3971 sobre 164 preguntas).
- Conversación y asistencia general, se desprende del componente de recuperación sobre datos Chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Inferencia de alto rendimiento con cuantización agresiva en H100: cargar el bundle con `lattice-ml` para ejecutar un MoE de gran tamaño con 9,0 GiB de pesos en lugar de la versión BF16 completa, manteniendo una PPL en WikiText-2 de 8,545 frente a 8,2841 de referencia.
- Evaluación interna de rails de cuantización: usar los hitos publicados (MMLU 78,0%, ARC-Challenge 63,5%, top-1 90,43%, top-5 99,57%) como línea base para comparar otras configuraciones VQ4D sobre el mismo modelo base.
- Servicio de chat en producción con coste de memoria reducido: el componente de recuperación fue entrenado sobre una mezcla que incluye datos conversationales, por lo que el bundle está orientado a servir diálogos multi-turno; la ventana de contexto no está publicada y debe medirse antes de desplegar.
- Asistencia a generación de código en pipelines internos: la PPL de 1,3971 en HumanEval indica que el modelo conserva competencia en código tras la cuantización, adecuado para autocompletado y revisión asistida, no para generar código sin revisión humana.
- Resolución de problemas matemáticos de varios pasos: la PPL de 2,3715 en GSM8K permite usarlo como componente de un sistema con verificación externa de resultados (calculadora o intérprete) en lugar de confiar en la salida directa.
- Investigación sobre cuantización vectorial post-entrenamiento: el bundle expone dos bitrates distintos (3,125 y 2,625 bpw) con SQNR medido (16,06 dB y 13,10 dB), lo que lo convierte en un sustrato para estudiar el impacto de la asignación de bits por capa.
- Integración en entornos con requisitos de licencia permisiva: al ser Apache-2.0 y safetensors, el paquete se puede redistribuir y alojar en registros internos sin obligaciones copyleft.

## Benchmarks y rendimiento

Resultados reportados por el autor, verificados en H100, frente a la referencia BF16 (PPL 8,2841):

| Benchmark | Resultado del bundle | Metrica |
|---|---|---|
| WikiText-2 | 8,545 PPL | KL 0,0453; Top-1 90,43%; Top-5 99,57% |
| MMLU (300 preguntas) | 78,0% (234/300) | Precision |
| ARC-Challenge (200 preguntas) | 63,5% (127/200) | Precision |
| GSM8K | 2,3715 PPL | Perplejidad |
| HumanEval (164 preguntas) | 1,3971 PPL | Perplejidad |

No se publican comparativas contra otros modelos del mismo tamaño, solo contra el propio BF16 de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle pesa 8,9 GB; a ello hay que sumar cachés KV, buffers de la LUT y overhead del runtime. No se especifica VRAM mínima ni máxima en la documentation disponible.
- GPU recomendadas: H100 (único hardware en el que el autor reporta benchmarks verificados).
- Encaje en GPU de consumo: no disponible. Con 8,9 GB de pesos en safetensors, sería hipotéticamente viable en GPUs de 16-24 GB, pero el runtime `lattice-ml` y su soporte para cuantización VQ4D no tienen requisitos publicados.
- Opciones de despliegue: `lattice-ml` (runtime al que el bundle está dirigido). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato VQ4D no es GGUF ni sigue, hasta donde indica la info, un estándar abierto de cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es interna, frente al modelo BF16 de referencia (8,2841 PPL en WikiText-2).

| Modelo | Parametros | Contexto | WikiText-2 PPL | MMLU | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-VQ4D-v3-W3-Ultra | no disponible (bundle de 8,9 GB) | no disponible | 8,545 | 78,0% (300Q) | Apache-2.0 | safetensors (VQ4D) |
| Inkling-2-Mini BF16 (referencia) | no disponible | no disponible | 8,2841 | no disponible | no disponible | BF16 |

## Limitaciones y advertencias

- El artefacto no documenta el modelo base de origen, el dataset de entrenamiento ni la composición del dataset de recuperación; la trazabilidad de pesos y datos es nula más allá del nombre de la repo.
- La cuantización es de tipo vectorial con LUT propietaria en `lattice-ml` (VQ4D). No es un estándar abierto y no hay evidencia de carga en runtimes como llama.cpp, vLLM o Ollama, lo que limita la portabilidad y dificulta la salida del ecosistema del autor.
- Todos los benchmarks provienen del autor, con muestras pequeñas (300 preguntas en MMLU, 200 en ARC-Challenge, 164 en HumanEval) y sin intervalos de confianza. La repo tiene 0 descargas y 0 likes, por lo que no existe validación independiente.
- El LoRA de recuperación se entrenó solo 300 pasos; el autor no reporta ablaciones que muestren el efecto por separado de la cuantización y del LoRA.
- Idiomas soportados no declarados: la cobertura multilingüe del bundle no puede asumirse.
- No se documenta longitud de contexto, soporte de tool calling, comportamiento de seguridad ni mitigaciones de sesgo. Se desconoce el riesgo de alucinación más allá de la deriva de PPL medida.
- Licencia Apache-2.0: permite uso comercial y redistribución con atribución. Aun así, la licencia no cubre posibles restricciones de los datos de entrenamiento del modelo base, que no se han revelado.
- Antes de producción, cualquier integración debe incluir evaluación propia con datos del dominio destino y un plan de verificación de salidas para tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufadev/Inkling-2-Mini-VQ4D-v3-W3-Ultra
- Paper, blog o repositorio del runtime `lattice-ml`: no disponible
- Demo o Space: no disponible
