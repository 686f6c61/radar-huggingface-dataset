# XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2

## Resumen
XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 es un pack de inferencia propietario de XeWay (formato `xeway-native-auto-round-v1`) para ejecutar el modelo Qwen4-35B-A3B cuantizado en AutoRound INT2, orientado específicamente a GPUs Intel Arc. Repackea el checkpoint de Intel `intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound` (revisión `98de0d6f`) y conserva el torre de visión Qwen3-VL, el drafter MTP y la tabla de n-gramas por capa. Su objetivo es ejecutar un modelo MoE de 35.000 millones de parámetros con 3.000 millones activos por token en una sola tarjeta Intel Arc de 32 GB.

La relevancia es doble: por un lado, comprimir los expertos enrutados a 2,25 bits por peso (códigos afines de 2 bits cada 128 valores con escalas FP16) para que los 16,61 GB de expertos (40 capas × 256 expertos, 8 activos más 1 compartido) quepan en VRAM; por otro, ofrecer una vía de despliegue alternativa fuera del ecosistema GGUF/vLLM mediante un motor con API compatible con OpenAI y Anthropic.

El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y un tamaño total de 36,6 GB (34,1 GiB), con fecha de creación y última actualización del 28 de diciembre de 2026. Es un pack recién publicado, sin validación pública de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4exp`) con atención estándar, GDN, QSA, hyper-connections de 4 flujos y tabla de embeddings por n-gramas |
| Parametros totales | 35.000 millones (35B); la tabla n-grama añade 20,5B parámetros no computacionales |
| Parametros activos | 3.000 millones (3B) por token; 8 expertos enrutados + 1 compartido de 256 por capa, en 40 capas |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); configuración generada por defecto 131.072; planificador: 256K × 1 en tarjeta de 32 GB; KV cache `int8` opcional |
| Tipos de cuantizacion | Expertos AutoRound2 group-128 afín (2,25 bpw); proyecciones Q8_0 (8,5 bpw); ruteador, norm y conexiones BF16/F32/F16; head Q8_0; embeddings BF16. Media: ~5,01 bpw con tabla n-grama y ~2,97 bpw sin ella |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | XeWay Native pack (`xeway-native-auto-round-v1`): `dense.bin` + `index.txt`, `experts.bin`, `ple.bin`, `mtp-rt/`, `vision.safetensors`, `tokenizer/`. No existe GGUF ni shard de metadatos |

## Arquitectura y entrenamiento
La arquitectura base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE): 40 capas con 256 expertos enrutados cada una, de los que 8 se activan por token más un experto compartido, lo que da 3B parámetros activos sobre 35B totales. Además de las proyecciones de atención convencionales, incorpora bloques GDN, QSA y una conexión de hyper-connections con 4 flujos; el ruteador, las escalas alfa/beta de GDN y las norm se mantienen en BF16/F32/F16.

La innovación central del modelo es una tabla de embeddings por n-gramas por capa: Qwen4 consulta una embedding de capa usando los últimos tres tokens, hasheados en 8 cabezales de aproximadamente 10 millones de filas cada uno (160.003.584 filas × 128, embaladas como Q8_0 en `ple.bin`, 20,27 GiB). Es una tabla de consulta, no una multiplicación de matrices, por lo que es grande (20,5B parámetros) pero solo se leen unas pocas filas por token; por defecto se lee desde disco y `--ple-io ram` la mantiene en memoria del sistema.

Este pack no entrena el modelo, sino que lo repackea: parte de `Qwen/Qwen4-35B-A3B` y de la cuantización AutoRound W4A16/BF16-PLE de Intel, y recomprime los expertos enrutados a AutoRound2 group-128 (códigos afines de 2 bits más escalas y sesgos FP16 cada 128 valores) y los proyectores a Q8_0. Conserva el tower de visión en formato Qwen3-VL nativo (334 tensores, 27 bloques, proyección de dimensión 2048) y el drafter MTP propio (capa 40 del modelo, con expertos Q8_0). No hay información sobre tokens de entrenamiento ni sobre etapas de RLHF/DPO.

## Capacidades
- Generación de texto mediante un motor con API compatible con OpenAI y Anthropic.
- Entrada de imagen y vídeo: el servidor muestrea vídeo en fotogramas con marca de tiempo; el tower de visión Qwen3-VL está incluido en el pack.
- Razonamiento multi-paso y conversaciones multi-chat simultáneas según describe la model card.
- Decodificación especulativa con el drafter MTP propio (`--spec 4 --draft mtp`); los tokens redactados se verifican contra la salida del modelo, de modo que la salida voraz es idéntica con o sin drafting.
- Atención con ventana de hasta 1.048.576 tokens y caché KV cuantizable a `int8`.
- Separación de expertos entre VRAM y RAM del sistema cuando la tarjeta es menor de 32 GB.
- Paralelización en tensor con dos tarjetas (`xeway set <id> layout tensor` o `xeway halves <id>`), división por capas, réplicas y tarjeta auxiliar.
- Tool calling / function calling y capacidades de agentes: no disponible en la información proporcionada (el motor expone API compatible, pero la model card no detalla estas capacidades).

## Casos de uso
- Despliegue local de Qwen4-35B-A3B en estaciones con una tarjeta Intel Arc de 32 GB: el pack coloca los 16,61 GB de expertos completos y el camino denso en VRAM, evitando el trapaso a RAM y usando `--max-context` para fijar el contexto deseado.
- Atención al cliente multi-turno: con 131.072 tokens de contexto por defecto (hasta 1.048.576) y soporte de múltiples chats, el modelo mantiene hilos largos sin reentrenamiento del historial.
- Procesamiento de imagen y vídeo en local: el tower Qwen3-VL permite analizar capturas, documentos escaneados o vídeo muestreado en fotogramas con marcas de tiempo, sin enviar datos a la nube.
- Generación asistida de código en entornos con GPU Intel: la API compatible con OpenAI permite conectar el modelo a editores o agentes existentes sin cambios de proveedor.
- Inferencia de baja latencia en investigación: activar `--spec 4 --draft mtp` reduce el coste de generación manteniendo la salida voraz verificada, útil para evaluación reproducida.
- Escalado a dos tarjetas: en caso de necesitar más VRAM para contexto largo, `layout tensor` o `halves` reparte el trabajo entre dos Arc.
- Despliegue en tarjeta pequeña: con menos de 32 GB los expertos que no caben permanecen en RAM del sistema, lo que permite ejecutar el modelo en equipos modestos a cambio de latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del pack: 36,6 GB (34,1 GiB) en disco. Desglose relevante: expertos 16,61 GB, tabla n-grama `ple.bin` 20,27 GiB, proyecciones Q8_0 2,03 GB, head 0,54 GB, embeddings BF16 1,02 GB, drafter MTP ~0,92 GB, tower de visión ~0,90 GB.
- VRAM: el camino denso y todos los expertos caben en una tarjeta Intel Arc de 32 GB; en tarjetas menores los expertos excedentes quedan en RAM del sistema. La tabla n-grama no requiere residir en VRAM: por defecto se lee de disco y `--ple-io ram` la mueve a memoria del sistema.
- GPU recomendadas: Intel Arc Alchemist y Battlemage. Este pack no está soportado por llama.cpp ni vLLM; requiere XeWay.
- Caben en GPU de consumo: sí, en Intel Arc con el reparto VRAM/RAM descrito; no hay datos de otros fabricantes.
- Opciones de despliegue: motor XeWay (`xeway`), con API compatible con OpenAI y Anthropic; soporte de dos tarjetas en paralelo de tensor, división por capas, réplicas y tarjeta auxiliar.
- Latencia y throughput: no disponible (la model card detalla las layouts medidas sección aparte, pero no cifras de rendimiento en la información proporcionada).
- Ajuste de contexto: `--kv int8` reduce el tamaño de la caché KV; el planificador propone 256K × 1 en 32 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 (este) | 35B totales / 3B activos | Hasta 1.048.576 | Expertos 2,25 bpw (INT2), resto Q8_0/BF16 | Apache-2.0 | Solo motor XeWay (Intel Arc) |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 | 35B / 3B activos | Igual | Expertos 3,25 bpw (INT3) | Apache-2.0 | Solo motor XeWay |
| XeWay/Model-INTx-Autoround (INT4) | 35B / 3B activos | Igual | Expertos 4,125 bpw (INT4) | Apache-2.0 | Solo motor XeWay |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B / 3B activos | No disponible en la información disponible | AutoRound W4A16 | No disponible en la información proporcionada | Servida como checkpoint base del pack |

No hay modelos comparables fuera de la familia XeWay/Intel en la información proporcionada.

## Limitaciones y advertencias
- Formato propietario: no es GGUF ni safetensors convencional; no se puede ejecutar con llama.cpp, vLLM, TGI ni Ollama. El autor indica que se use XeWay.
- Plataforma limitada: diseñado para Intel Arc; no hay validación en NVIDIA, AMD ni CPU.
- La cuantización INT2 de los expertos, con 2 bits por peso, conlleva pérdida de precisión frente al checkpoint original W4A16; la model card no aporta mediciones de degradación.
- La tabla n-grama de 20,27 GiB debe residir en disco (o en RAM si se activa `--ple-io ram`), por lo que el despliegue requiere almacenamiento rápido para no penalizar la lectura de filas por token.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia pública de uso ni informe de bugs.
- Riesgo de alucinación: inherente a cualquier modelo de lenguaje; la model card no reporta mitigaciones específicas ni evaluaciones.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento en castellano o en idiomas distintos del inglés.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial; no obstante, verificar la licencia y las condiciones de la cuantización de Intel y del formato XeWay antes de un despliegue en producción.
- Hash de integridad a comprobar: `xeway_model.json` `f91dc6ef9037f90e4e8137b0a07d6be02a72971932ae59d0c20c249b436ad21d`; `experts.bin` `33a61435b5a45bce1a5409f5619f3785eeb8e751516ee0ab31f87f43730ba457`.

## Enlaces
- Hugging Face: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint cuantizado de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Variante INT3: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Variante INT4: https://huggingface.co/XeWay/Model-INTx-Autoround
