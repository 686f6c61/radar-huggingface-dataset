# tjamescouch/kindera-biggest-lily-1.6b

## Resumen

Kindera Biggest Lily 1.6B (identificador `tjamescouch/kindera-biggest-lily-1.6b`) es un checkpoint de 1.612.400.640 parámetros publicado por tjamescouch dentro de la escalera de escalado "Sawtooth" del proyecto Kindera / BabyTalk. Se presenta como modelo profesor multimodal de tipo image-text-to-text, orientado a IA encarnada (visión retiniana en primera persona, propiocepción de husos musculares y gestos premotores sobre esqueletos VRM) y a razonamiento estratégico en juegos de teoría de juegos. Está implementado en el framework propietario Kindera y en su lenguaje Selection Calculus (`.sel`), con pesos distribuidos como 115 tensores IEEE-754 float16 en un `.npz` de 3,00 GB (repositorio de 3,2 GB).

La relevancia del checkpoint es limitada y experimental: no existen descargas ni votos en Hugging Face, el autor indica explícitamente que el adaptador de visión no ha sido entrenado para ninguna tarea y que una ablación con visión en blanco sobre checkpoints anteriores no produjo efecto medible (KL medio de logits entre 0,0001 y 0,005 nats, 0/4 cambios en top-1). Además, el propio modelo documenta un bug conocido por el que, en el motor de navegador, el vector ocular nunca se suma a la entrada del modelo. Con una ventana de contexto de 512 tokens y un vocabulario de 4.096 tokens BPE, su utilidad práctica queda restringida a entornos de servidor local específicos de Hair Trigger / Kindera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Selection Calculus) con 14 bloques, atención multi-cabeza 48 × 64 y MLP ReLU con sesgos aprendidos; acoplamiento sensoriomotor en capa 0 (visión y propiocepción) y capas premotoras VRM |
| Parámetros totales | 1.612.400.640 (115 tensores IEEE-754 float16) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 512 tokens (`p::posenc0.P [512, 3072]`) |
| Tipos de cuantización | No disponible; los pesos publicados están en float16 (`.npz`), sin variantes GGUF ni cuantizaciones documentadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` (float16); librería `kindera`, no compatible de serie con safetensors ni GGUF |

Dimensiones internas declaradas: `DM = 3072`, `NH × DK = 48 × 64`, `DH = 12.288`, vocabulario `V = 4096` (BPE a nivel de byte, `bpe.json`). Los adaptadores de visión y propiocepción tienen forma `384 × 3072` (`vision0.Wv`, `Wf`) y `16 × 3072` (`proprio0.Wp`, `Pf`) respectivamente; el cabezal premotor VRM usa matrices `14 × 3072` para 52 huesos.

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo causal definido en Selection Calculus: `embed >> posenc >> sense0 >> (block ** 14) >> out`, donde `sense0` inyecta en la primera posición las proyecciones lineales de un vector visual de 384 dimensiones (imagen 96×96 en primera persona agrupada en parches 8×8 × 6 canales, equivalente a 8×8×6) y un vector de propiocepción de 16 dimensiones, más salidas premotoras tomadas de capas intermedias para gestos VRM de 52 huesos. El autor lo describe como un crecimiento monótono de la escalera 85M → 382M → 1,61B mediante "Antithetic HyperCloning" con preservación de función (duplicación de anchura residual y FFN ×2 e inserción de profundidad inicializada a la identidad).

El entrenamiento declarado consta de una fase 1 de SFT conversacional y de mundo, seguida de 800 pasos de GRPO de teoría de juegos (fase 2), con una tasa de equilibrio óptimo Nash / foco del 59,4 % en Stag Hunt, dilema del prisionero iterado, ultimátum, coordinación pura, anti-coordinación y disuasión "Red Hotline". Según la model card, el tronco del transformer se entrenó **solo con texto** (descripciones de tablero solo de texto) y el adaptador de visión arranca como filas de embedding escaladas y apenas recibe actualización online de codificación predictiva, sin entrenamiento para tarea alguna. El modelo se usa además como profesor de destilación (plegado grueso por wavelets de Haar y KL de logits suaves) hacia el estudiante de navegador `kindera-lily-84m` (85,2 M, 341 MB).

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 512 tokens y vocabulario restringido de 4.096 tokens.
- Razonamiento estratégico en juegos de dos jugadores y escenarios de coordinación y disuasión, fruto de los 800 pasos de GRPO documentados (tasa declarada del 59,4 % de equilibrio Nash / foco).
- Salida premotora VRM de 52 huesos a partir de estados internos, orientada a control de avatar.
- Interfaz de entrada sensoriomotora: imagen 96×96 en primera persona y vector de propiocepción de 16 dimensiones. **La visión no está entrenada y no se ha demostrado que afecte al comportamiento.**
- Servidor local de IA encarnada mediante `kindera_server.py --port 8421 --npz biggest_lily_1.61b_fp16.npz`.
- Función de profesor de destilación hacia modelos más pequeños de la escalera.
- No se documentan capacidades de tool calling, function calling, agentes autónomos, matemáticas, código ni multilingüismo fuera del inglés.
- No se documenta modo de razonamiento con etiquetas think.

## Casos de uso

- Servidor de IA encarnada para el juego Hair Trigger: se arranca `kindera_server.py` en el puerto 8421 y el modelo actúa como cerebro servido localmente consumiendo descripciones de tablero en texto, gestos premotores VRM y, con las salvedades de la sección de limitaciones, el vector visual de 384 dimensiones.
- Investigación en destilación de modelos: el checkpoint actúa como profesor (plegado Haar y KL de logits suaves) para generar el estudiante de 85,2 M que se ejecuta en WebGPU en pestaña de navegador y en Meta Quest, lo que permite comparar fidelidad de destilación entre tamaños de la escalera.
- Experimentación con escalado "sawtooth" y HyperCloning: el linaje 85M → 382M → 1,61B con preservación de función permite medir si la duplicación de anchura residual/FFN e inserción de profundidad a identidad mantiene el rendimiento tras cada salto.
- Evaluación de políticas en juegos de suma no nula: útil como banco de pruebas para comparar tasas de equilibrio Nash / foco tras GRPO en Stag Hunt, prisionero iterado, ultimátum, coordinación y anti-coordinación.
- Simulación de control motor para avatares VRM: las matrices premotoras `14 × 3072` producen objetivos sobre 52 huesos, aprovechables en prototipos de animación procedural o teleoperación en Unity/WebXR.
- Pruebas de integración de la librería `kindera`: el `.npz` de 3,00 GB y el fichero `bpe.sel` sirven como caso de referencia para validar cargadores, servidores HTTP y pipelines de inferencia propios del proyecto.
- Docencia sobre ablaciones multimodales: el propio autor documenta una ablación visión-viva frente a visión-en-blanco con KL de 0,0001–0,005 nats y 0/4 cambios de top-1, replicable como ejercicio de metodología experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas estándar de visión o lenguaje; el único dato cuantitativo declarado es el 59,4 % de tasa óptima Nash / foco tras 800 pasos de GRPO de fase 2 y la ablación de visión en blanco con KL medio de logits de 0,0001–0,005 nats y 0/4 cambios en top-1.

## Requisitos de hardware

- Inferencia en float16: 1.612.400.640 parámetros × 2 bytes ≈ 3,2 GB de pesos, más activaciones y caché KV para 512 tokens; el repositorio ocupa 3,2 GB.
- Cabe en GPUs de consumo con al menos 6–8 GB de VRAM (RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) siempre que se implemente el cargador de `kindera`; no hay cuantizaciones publicadas que reduzcan el requisito.
- En GPU de centro de datos (A100 40/80 GB, H100) el modelo deja holgada la memoria y el cuello de botella pasa a ser la latencia del servidor propio.
- Opciones de despliegue: exclusivamente `kindera_server.py` (Python, puerto 8421) y la librería `kindera`. No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers estándar, al no publicarse pesos en safetensors ni GGUF.
- Para la variante de navegador se recomienda usar el estudiante destilado `kindera-lily-84m` (85,2 M, 341 MB), ejecutable en WebGPU y en Meta Quest; el profesor de 1,61B no está pensado para ese entorno.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kindera Biggest Lily 1.6B | 1,61 B | 512 tokens | Texto + visión (sin entrenar) | MIT | `.npz` en Hugging Face, 0 descargas, 0 likes |
| kindera-lily-84m (mismo autor) | 85,2 M | No disponible | Texto (destilado) | MIT | WebGPU en navegador y Meta Quest |
| Checkpoints anteriores de la escalera (85M, 382M) | 85 M / 382 M | No disponible | Texto | MIT | Hugging Face |
| Modelos generalistas de 1–2 B | No aplica a esta ficha | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados de benchmarks que permitan comparar rendimiento con modelos de la misma categoría; la única comparación documentada es interna a la escalera Kindera (profesor 1,61B frente a estudiante de 85,2 M).

## Limitaciones y advertencias

- La entrada de visión no está entrenada y no se ha demostrado que afecte al comportamiento del modelo; la ablación con visión en blanco sobre checkpoints previos dio KL de logits de 0,0001–0,005 nats y 0/4 cambios en top-1.
- Bug conocido (detectado el 2026-12-27): en el motor de navegador el vector ocular agrupado se calcula y almacena pero nunca se suma a la entrada del modelo, y la actualización se ejecuta sobre una copia del motor en el hilo principal en lugar del worker que mantiene los pesos vivos. Solo la ruta del servidor Python inyecta el vector en la capa 0.
- El tronco del transformer se entrenó solo con texto (descripciones de tablero solo de texto); cualquier expectativa de comportamiento multimodal real es infundada.
- Ventana de contexto de 512 tokens y vocabulario de 4.096 tokens BPE: muy limitados para diálogo largo, documentación o código.
- Idiomas: únicamente inglés.
- Licencia MIT: permite uso comercial con atribución, sin cláusulas de uso restringido adicionales Documentadas, pero el modelo no se distribuye en formatos estándar (`safetensors`, `GGUF`) y depende de la librería `kindera` del autor.
- Riesgo de alucinación elevado por tamaño reducido (1,61 B), datos de entrenamiento centrados en tareas de juego y ausencia total de benchmarks públicos de fidelidad.
- Repositorio sin descargas ni votos (0 y 0) y creado el 2026-12-27: no hay evidencia de uso en producción ni de revisión independiente.
- La destilación hacia `kindera-lily-84m` sugiere que el uso previsto es como profesor; el propio autor redirige a los estudiantes para entornos ligeros.
- La model card está truncada en la información disponible (se corta en el plan de corrección de etiquetas del juego), por lo que pueden existir caveats adicionales no recogidos aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjamescouch/kindera-biggest-lily-1.6b
- Modelo estudiante: https://huggingface.co/tjamescouch/kindera-lily-84m
- Repositorio Hair Trigger: https://github.com/tjamescouch/hair-trigger
- Repositorio Kindera: https://github.com/tjamescouch/kindera
- Demo Hair Trigger (navegador / Meta Quest VR): https://tjamescouch.github.io/hair-trigger/
- Demo Kindera en navegador: https://tjamescouch.github.io/kindera/
