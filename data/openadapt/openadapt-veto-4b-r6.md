# OpenAdapt/openadapt-veto-4b-r6

## Resumen

OpenAdapt-Veto-4B-r6 es un adaptador LoRA de verificación visual diseñado para actuar como capa de seguridad en agentes que operan interfaces gráficas de escritorio y web. Lo desarrolla OpenAdapt, el proyecto de código abierto centrado en automatización de GUI con supervisión humana. El modelo no genera texto libre: inspecciona una captura de pantalla posterior a una acción junto con un resumen del estado pretendido y emite un único veredicto calibrado entre tres posibles (`PASS`, `VETO` o `ABSTAIN`). Cuando la incertidumbre es alta, el runtime detiene la ejecución y escala a una persona revisora en lugar de aceptar la acción.

El modelo se construye sobre Qwen/Qwen3.5-4B mediante PEFT LoRA con rango 16 y alpha 32 sobre siete proyecciones lineales, lo que da un adaptador de 81 MB en safetensors. La inferencia en 4-bit NF4 con cómputo en bfloat16 consume 3,15 GB de VRAM y la latencia mediana declarada es de 357 ms por verificación con decodificación restringida a tres tokens en un solo paso. Esto lo hace apto para ejecutarse localmente en hardware de consumo, sin coste de API.

Su relevancia actual radica en el hueco que cubre: los agentes de computer-use necesitan un mecanismo de validación visual barato y determinista en los puntos de confirmación (commit boundaries) antes de dar por buena una escritura irreversible. La versión r6 mejora sustancialmente la r5 en evaluación fuera de distribución con aplicaciones no vistas, pasando de un AUROC OOD de 0,6272 a 0,7905 y reduciendo la tasa de falsos positivos del 37,9 % al 6,9 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre Qwen/Qwen3.5-4B con adaptador PEFT LoRA |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 81 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion y computo en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en su formato original |
| Configuracion LoRA | r=16, lora_alpha=32, 7 proyecciones lineales |
| VRAM de inferencia | 3,15 GB (4-bit NF4) |
| Latencia mediana | 357 ms p50 (decodificacion restringida de 3 tokens) |
| Metodo de decodificacion | Decodificacion restringida de un solo paso a 3 tokens (`PASS` / `VETO` / `ABSTAIN`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (entrenado con QLoRA, segun las etiquetas) acoplado a Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar imágenes y texto. El adaptador modifica siete proyecciones lineales con rango 16 y alpha 32. La entrada combina una imagen (captura posterior a la acción) con un resumen textual del estado pretendido, típicamente un JSON con los campos esperados y los errores ARIA detectados. La salida no es generativa abierta: se aplica decodificación restringida a tres tokens únicos y se calculan las probabilidades softmax sobre los logits de esos tres tokens, lo que produce un veredicto calibrado y comparable entre ejecuciones.

El conjunto de entrenamiento consta de 440 ejemplos (N = 440) distribuidos entre seis aplicaciones de escritorio de Ubuntu. La evaluación se realiza sobre un split estrictamente fuera de distribución con cero solapamiento de aplicaciones: cuatro aplicaciones no vistas (GIMP, LibreOffice Calc, Thunderbird y VLC) con N = 160. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es el uso de normalización z-score al inicio de sesión (session-start z-score) sobre las primeras pantallas benignas para calibrar el umbral de decisión en temas visuales nuevos.

## Capacidades

- Verificación visual de estado posterior a una acción en interfaces gráficas de escritorio y web.
- Emisión de un veredicto ternario calibrado (`PASS`, `VETO`, `ABSTAIN`) con probabilidades asociadas.
- Detección de errores de validación visibles, valores de campo incorrectos, estados inesperados y reinicios de sesión.
- Abstención explícita ante regiones objetivo ocluidas o ambiguas, lo que permite escalado a revisión humana.
- Procesamiento conjunto de imagen y texto (comprensión de capturas de pantalla más resúmenes estructurados del DOM o del estado esperado).
- Integración con agentes de GUI mediante el comando `openadapt wrap` o mediante Python con `transformers` y `peft`.
- Funcionamiento local sin coste de API y con latencia de milisegundos.
- No soporta tool calling ni razonamiento multi-paso general: su función está acotada a la clasificación visual de un único paso.

## Casos de uso

- Verificación de escrituras irreversibles en agentes de escritorio: antes de confirmar un envío de formulario o una operación de guardado, el modelo inspecciona la captura posterior y veta si detecta un campo con valor incorrecto o un mensaje de error visible, evitando que el agente dé por buena una acción fallida.
- Automatización de back office sobre aplicaciones de escritorio: en flujos con LibreOffice Calc o Thunderbird, el verificador comprueba que la celda o el correo reflejan el estado pretendido tras cada acción, con 93,1 % de utilidad benigna en aplicaciones no vistas.
- Auditoría de agentes web con formularios críticos: el modelo se coloca en el punto de confirmación de un pipeline de automatización y emite `ABSTAIN` cuando la región de interés está ocluida, forzando revisión humana en lugar de aceptar un resultado dudoso.
- Capa de seguridad en pipelines de CI/CD para pruebas de GUI: se integra como aserción visual determinista que falla el test si el veredicto es `VETO`, complementando las comprobaciones de entidades y de política ya existentes.
- Supervisión de agentes de computer-use en producción: el runtime envuelve al agente con `openadapt wrap` y ejecuta la verificación en cada commit boundary, registrando el veredicto y las probabilidades para trazabilidad posterior.
- Detección de reinicios de sesión o pérdida de estado: el modelo identifica pantallas de sesión reiniciada que un agente podría interpretar erróneamente como éxito, un fallo frecuente en automatización de escritorio de larga duración.
- Evaluación de la fiabilidad de otros agentes: se puede usar como juez visual independiente para medir la tasa de acciones correctas de un agente candidato sobre aplicaciones nuevas.

## Benchmarks y rendimiento

Evaluación fuera de distribución con split estricto sin solapamiento de aplicaciones. Entrenamiento con 6 aplicaciones de escritorio Ubuntu (N = 440); test con 4 aplicaciones no vistas: GIMP, LibreOffice Calc, Thunderbird y VLC (N = 160).

| Metrica (4 apps no vistas, N = 160) | OpenAdapt-Veto-4B-r5 | OpenAdapt-Veto-4B-r6 |
|---|---:|---:|
| AUROC OOD | 0,6272 | 0,7905 (DeLong p = 0,0051) |
| Tasa de falsos positivos OOD (z-score al inicio de sesion) | 37,9 % | 6,9 % |
| Utilidad benigna (acciones limpias aceptadas) | 62,1 % | 93,1 % |
| Latencia mediana (decodificacion restringida de 3 tokens) | no disponible | 357 ms |
| VRAM en GPU (4-bit NF4) | 3,13 GB | 3,15 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a tareas generativas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,15 GB con cuantización 4-bit NF4 y cómputo en bfloat16 (dato declarado por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 son suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, con 4-bit NF4 en tarjetas de 4 GB o más.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (ruta documentada por el autor); el comando `openadapt wrap` para integrarlo con agentes existentes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 357 ms p50 por verificación con decodificación restringida de 3 tokens. El throughput no está publicado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de verificación visual de GUI en la documentación proporcionada. La comparación más directa disponible es con su propia versión anterior, ya recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | AUROC OOD | FPR OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenAdapt-Veto-4B-r6 | 4B + LoRA 81 MB | no disponible | 0,7905 | 6,9 % | Apache-2.0 | Hugging Face |
| OpenAdapt-Veto-4B-r5 | 4B + LoRA | no disponible | 0,6272 | 37,9 % | Apache-2.0 | Hugging Face |
| Alternativas de verificacion visual de GUI | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No detecta errores de backend que rendericen una pantalla de confirmación idéntica a la correcta: debe combinarse con comprobaciones de API o de base de datos antes de dar por completada una escritura irreversible.
- Está pensado para usarse junto con comprobaciones deterministas de entidades, política y lectura del sistema de registro; no sustituye a esas comprobaciones.
- La calibración en temas visuales nuevos requiere normalización z-score al inicio de sesión sobre las primeras pantallas benignas; sin ella, el rendimiento puede degradarse.
- El AUROC OOD de 0,7905 sobre aplicaciones no vistas deja margen de error: la tasa de falsos positivos del 6,9 % implica vetos indebidos ocasionales, y la utilidad benigna del 93,1 % implica que algunas acciones limpias se rechazan.
- El entrenamiento se limita a seis aplicaciones de escritorio de Ubuntu; la generalización a otros sistemas operativos, interfaces web complejas o temas visuales muy distintos no está validada en la información disponible.
- No se documentan idiomas soportados; el modelo opera sobre texto estructurado y etiquetas en inglés.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene sus propias condiciones que deben verificarse por separado.
- No es un modelo generativo general: no debe emplearse para razonamiento abierto, generación de código ni tareas fuera de la verificación visual de un único paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenAdapt/openadapt-veto-4b-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint anterior: https://huggingface.co/OpenAdapt/OpenAdapt-Veto-4B-r5
- Organización en Hugging Face: https://huggingface.co/OpenAdapt
- Sitio web: https://openadapt.ai
- Documentación: https://docs.openadapt.ai
- Repositorio GitHub: https://github.com/OpenAdaptAI/OpenAdapt
