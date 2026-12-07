# tensorninja2/qwen3.8-27b-decision-2

## Resumen

qwen3.8-27b-decision-2 es un adaptador LoRA y cabezal de puntero ("pointer head") entrenado sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario tensorninja2. No es un modelo generativo al uso: recibe un estado (texto de entrada) y una serie de preguntas tipadas, y devuelve una probabilidad calibrada para cada opción sin generar texto. Está pensado para tareas de clasificación y decisión binaria o multietiqueta sobre estados de conversación o documentos, con énfasis en la calibración de la confianza.

El adaptador se distribuye como un fichero binario `.ninfer` de 89.716.397 bytes con formato propietario, que solo puede cargarse con el servidor NInfer-4090 (implementación específica para GPU RTX 4090, arquitectura SM89). No es compatible con PEFT, Transformers ni cargadores GGUF, lo que limita drásticamente su portabilidad. El repo ocupa 0,1 GB y acumula 68 descargas y 1 me gusta en el momento de la consulta.

La relevancia del adaptador radica en su enfoque de "decisión tipada" (typesafe): en lugar de pedir al modelo que genere una respuesta, se le consulta por predicados concretos y se obtiene una probabilidad, lo que permite integrar el modelo en sistemas de enrutamiento, moderación o extracción de intenciones con umbrales de confianza explícitos. Según la model card, mejora en 11,4 puntos porcentuales la precisión de su predecesor (decision-1) en el panel primario de preguntas difíciles y de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 32) sobre Qwen3.8-27B, más cabezal de puntero de 256 dimensiones |
| Parametros totales | 42.205.184 parámetros entrenados (adaptador y cabezal); el modelo base Qwen3.8-27B no se distribuye en este repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio indicada (`--max-context 32768`) |
| Tipos de cuantizacion | El adaptador se entrena sobre base NF4; para inferencia se exige KV en BF16 (INT8 KV no cualificado con las activaciones INT8 actuales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (binario propietario, 89.716.397 bytes, SHA-256 `d4b22d529e5dc6bd0787d21bcb21764a4289049253d897ea676c0feedf575d29`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones query, output gate, key, value, salida de atención, salida de Gated DeltaNet y proyección down del MLP del modelo base Qwen3.8-27B. Sobre el estado oculto final (de anchura 5.120) se añade un cabezal de puntero con proyecciones query y key de 256 dimensiones que produce una probabilidad por opción. La temperatura de calibración es 1,866, con intervalo de confianza del 90 % de 1,66 a 2,00.

El entrenamiento continuó desde los pesos LoRA y el cabezal de decision-1 sobre la base Qwen3.8-27B en NF4. Se entrenó durante una época, 3.318 pasos, con tasa de aprendizaje 2e-5 y semilla 1, sobre 26.539 registros que combinan los splits de entrenamiento documents-v1, hard-v1 y devtools-v1 de la ronda 18 de kev, más 10.000 registros de replay de decision-v7. La calibración se ajustó con 648 preguntas reservadas de ocho fuentes públicas del split transfer-r3 y las filas MMLU-Pro de transfer-v9. La innovación principal es el enfoque de decisión sin generación de texto: el modelo no decodifica tokens, sino que emite probabilidades directamente desde el estado oculto, lo que reduce la latencia y permite calibrar la confianza de forma explícita.

## Capacidades

- Clasificación de texto y decisión tipada: devuelve una probabilidad por opción para preguntas de tipo predicado sobre un estado de entrada.
- Calibración de confianza: incluye temperatura ajustada (1,866) y métricas de calibración (ECE, Brier, NLL) reportadas en la model card.
- Soporte de preguntas tipadas mediante la API OpenAI Decisions (`client.decisions.create`) con el SDK de OpenAI 3.26.0 o superior.
- Integración con TypeSafe System One a través de `POST /typesafe/v1/systemone` con TypeSafe SDK 0.6 o 0.7.
- Acepta imágenes cuando Vision está habilitado en OpenAI Decisions, aunque no hay evaluación publicada de precisión o calibración sobre imágenes.
- No genera texto: no soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido generativo.
- Capacidades multilingües: no disponibles (no se especifican idiomas en la model card).

## Casos de uso

- Enrutamiento de tickets de soporte: el adaptador puede clasificar un mensaje entrante con preguntas tipadas como "¿es sobre facturación?" o "¿requiere reembolso?", devolviendo una probabilidad que el sistema usa para asignar el ticket al equipo adecuado. La calibración reportada (ECE de 0,010-0,046 según panel) permite fijar umbrales de derivación a revisión humana.
- Moderación de contenido con umbral de confianza: dado un estado de conversación, se consultan predicados como "¿contiene lenguaje abusivo?" y se obtiene una probabilidad; el sistema puede actuar solo cuando la confianza supera un umbral, reduciendo falsos positivos.
- Extracción de intenciones en asistentes conversacionales: en lugar de generar una respuesta, el adaptador identifica la intención del usuario con preguntas tipadas, lo que encaja en pipelines donde el modelo generativo principal se reserva para la respuesta final.
- Clasificación documental: el panel documents-v1 (920 preguntas, precisión 0,911, ECE 0,010) sugiere uso en categorización de documentos y extracción de campos con preguntas de predicado sobre el texto del documento.
- Control de calidad en pipelines de datos: el adaptador puede etiquetar registros con probabilidades calibradas y usarse para filtrar o priorizar muestras antes de un entrenamiento o una revisión manual.
- Evaluación de "incertidumbre" en sistemas de decisión: aunque la model card advierte que la alta confianza no garantiza que el estado contenga la respuesta (25,5 % de respuestas con confianza ≥ 0,9 en registros no respondibles), el adaptador puede integrarse en un sistema de dos etapas donde una segunda consulta o un humano resuelve los casos de alta confianza sospechosa.
- Servicio local en RTX 4090: al ejecutarse con NInfer-4090 y KV en BF16, es adecuado para despliegues en una única GPU consumer con contexto de hasta 32.768 tokens.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación del 23 de noviembre de 2026, RTX 4090, KV en BF16, cada adaptador con su propia temperatura):

| Panel de desarrollo | Preguntas | Precisión | Brier | NLL | ECE | Cambio en precisión (pp) |
|---|---:|---:|---:|---:|---:|---:|
| decision-v7 | 1.264 | 0,881 | 0,181 | 0,343 | 0,026 | +0,8 [−0,2, +1,9] |
| hard-v1 | 1.083 | 0,862 | 0,184 | 0,342 | 0,027 | +12,5 [+9,7, +15,2] |
| devtools-v1 | 772 | 0,850 | 0,233 | 0,416 | 0,046 | +10,0 [+7,8, +12,3] |
| documents-v1 | 920 | 0,911 | 0,128 | 0,241 | 0,010 | +5,3 [+3,2, +7,4] |
| transfer-v4 short states | 576 | 0,885 | 0,173 | 0,296 | 0,031 | +0,2 [−1,4, +1,7] |
| breadth-v1 | 2.475 | 0,820 | 0,255 | 0,460 | 0,019 | +0,9 [0,0, +1,9] |

La ganancia en el panel primario (hard-v1 y devtools-v1 combinados) fue de +11,4 pp [+9,6, +13,3]. En los tests bloqueados:

| Split bloqueado | Adaptador | Preguntas | Precisión | Brier | NLL | ECE |
|---|---|---:|---:|---:|---:|---:|
| decision-v7 | decision-2 | 1.200 | 0,870 | 0,187 | 0,352 | 0,030 |
| decision-v7 | decision-1 | 1.200 | 0,856 | 0,190 | 0,355 | 0,020 |
| breadth-v1 | decision-2 | 2.489 | 0,815 | 0,265 | 0,474 | 0,028 |

En las mismas preguntas de breadth-v1, la precisión difirió de decision-1 en +0,4 pp [−0,6, +1,3].

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 89,7 MB, pero requiere cargar el modelo base Qwen3.8-27B en NF4 y mantener KV en BF16, lo que condiciona el consumo total.
- GPU recomendada: RTX 4090 (arquitectura SM89), única GPU soportada por NInfer-4090 según la model card.
- Cabe en GPU consumer: sí, en RTX 4090, con contexto máximo de 32.768 tokens y KV en BF16.
- Opciones de despliegue: exclusivamente NInfer-4090 (`ninfer-serve`) con `--kv-dtype bf16`, `--max-context 32768`, `--lora-dir lora` y `--lora-slots 2`. No es compatible con vLLM, llama.cpp, Ollama, TGI, PEFT ni Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-decision-2 | 42,2 M entrenados (adaptador) sobre base 27B | 32.768 | 0,870 en decision-v7 (1.200 preguntas) | Apache 2.0 | Solo NInfer-4090 |
| qwen3.8-27b-decision-1 | Adaptador sobre base 27B | No disponible | 0,856 en decision-v7 (1.200 preguntas) | No disponible | Solo NInfer-4090 |
| Qwen3.8-27B (base) | 27B | No disponible | No disponible | No disponible | No disponible en esta información |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (clasificación con cabezal de decisión) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo puede cargarse con NInfer-4090; PEFT, Transformers y los cargadores GGUF no pueden usarlo, lo que ata el despliegue a una implementación concreta y a una GPU concreta (RTX 4090).
- La alta confianza no garantiza que el estado contenga una respuesta: en 110 registros no respondibles de transfer-v9, el 25,5 % de las respuestas tuvieron confianza ≥ 0,9, frente a un límite del 5 %. decision-1 presentaba la misma tasa.
- El Brier en estados cortos (transfer-v4 short states) subió 0,008; el límite superior del intervalo de confianza (0,024) superó el incremento permitido de 0,020.
- Solo el KV en BF16 está cualificado con las activaciones INT8 actuales; los modos rotados, incluido `rk4v4`, no cumplen la tolerancia por pregunta.
- No hay evaluación de precisión ni calibración sobre imágenes, aunque OpenAI Decisions acepta imágenes con Vision habilitado.
- El adaptador no tiene detector de rechazo; sus salidas y calibración no reproducen los modelos alojados de OpenAI ni de TypeSafe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero la calibración sobre registros no respondibles es un riesgo operativo documentado.
- Restricciones de licencia: Apache 2.0 para el adaptador; el modelo base Qwen3.8-27B se distribuye por separado y su licencia debe verificarse en su propio repositorio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/tensorninja2/qwen3.8-27b-decision-2
- Adaptador predecesor: https://huggingface.co/tensorninja2/qwen3.8-27b-decision-1
- Artefacto NInfer del modelo base: https://huggingface.co/tensorninja2/Qwen3.8-27B-NInfer
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Documentación de servicio (System One y fidelidad): https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md
- Repositorio kev: https://github.com/jaredpalmer/kev
