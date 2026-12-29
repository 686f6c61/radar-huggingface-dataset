# XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3

## Resumen

NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3 es un pack de pesos cuantizados en INT3 publicado por XeWay para su motor de inferencia local XeWay, orientado a GPU Intel Arc (Alchemist y Battlemage) con API compatible con OpenAI y Anthropic. Deriva del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo multimodal de tipo Mixture-of-Experts con 95B parametros totales y 7B activos por token, que procesa texto e imagenes mediante una torre de vision Pixtral nativa.

La particularidad de esta variante es el esquema de cuantizacion: los 29 modulos de expertos enrutados (512 expertos por capa, 10 activos mas 1 compartido, incluyendo el bloque MTP 40) se almacenan en AutoRound3 con grupo de 128 a 3,25 bits por peso (bpw), mientras que las 224 proyecciones gated-delta y el resto de tensores densos conservan el formato del checkpoint original (AutoRoundG64Rot128 y BF16/F32 exactos). El resultado es un paquete autocontenido de 48,6 GB (45,3 GiB) que incluye pesos, tokenizador, plantilla de chat, almacen de vision Pixtral y cabecera MTP de borrador especulativo.

Es relevante porque rara vez se publican cuantizaciones sub-4-bit de un MoE de 95B con vision y contexto declarado de hasta 1.048.576 tokens, y ademas en un formato propietario (`xeway-native-nemochonk-v1`) que no es compatible con llama.cpp ni vLLM. La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones adicionales al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bloques gated-delta-product (32 bloques M), 8 bloques NoPE MQA/indexer, 4 bloques dense-FFN, 28 bloques latent-MoE y bloque MTP; torre de vision Pixtral nativa |
| Parametros totales | 95B (segun el nombre del modelo base; no hay desglose publicado en la ficha) |
| Parametros activos | 7B (A7B en el nombre; 10 expertos activos + 1 compartido de 512 por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); configuracion generada por defecto: 131.072. Prueba cualificada: needle de 120K a 117.668 tokens de prompt |
| Tipos de cuantizacion | Expertos enrutados: AutoRound3 grupo 128 (3,25 bpw, codigos afines de 3 bits + escala/sesgo FP16 por 128 valores). Proyecciones gated-delta: AutoRoundG64Rot128 (4 bits simetricos grupo 64, pre-rotadas H128, 4,25 bpw). Tensores densos, atencion, indexer, router y embeddings: BF16/F32 exactos |
| Idiomas soportados | No disponible (la ficha indica "no disponibles"; el pipeline es image-text-to-text) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | XeWay Native pack (`xeway-native-nemochonk-v1`, arquitectura `nemochonk`): `tensors.bin`, `vision.bin`, `vision.txt`, `xeway_model.json`, `tokenizer/vocab`. Sin GGUF ni shards safetensors estandar |

## Arquitectura y entrenamiento

El modelo base combina capas gated-delta-product (una forma de atencion lineal con decaimiento) en 32 bloques, 8 bloques de atencion NoPE MQA con lightning indexer, 4 bloques dense-FFN y 28 bloques de Mixture-of-Experts latente con 512 expertos enrutados por capa, mas un bloque MTP (multi-token prediction) que se usa como cabecera de decodificacion especulativa. La torre de vision es un Pixtral nativo con 277 tensores y 3.339.243.520 bytes de pesos BF16/F32 y dimensiones de proyeccion 3072. Destaca la ausencia de tablas PLE/Engram.

Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion disponible. Lo que si documenta la ficha es el proceso de cuantizacion: este pack parte de la revision `0014ce4321ab80f8347e16149e6bddeae0a8c6de` de `urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound`, un AutoRound W4A16 grupo 64. Los expertos se redondearon a AutoRound3 grupo 128 derivado de los expertos MXFP4 del propio checkpoint, las proyecciones gated-delta mantienen la rotacion previa H128 con grupo 64 en los cuatro formatos (INT4, INT3, INT2), y el resto de matrices se copian byte a byte en BF16/F32. El motor convierte las matrices densas a Q8_0 al cargar para sus productos internos.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 95B con 7B activos por token.
- Procesamiento de imagenes mediante la torre de vision Pixtral nativa (`vision.bin`/`vision.txt`), expuesta a traves de la API de XeWay (entrada image-text-to-text).
- Decodificacion especulativa con el bloque MTP 40 integrado en el mismo almacen de tensores (`--spec 3` en la configuracion generada; `--spec 0` la desactiva); los tokens propuestos se verifican contra la salida del modelo y los conteos se reportan en `/metrics`.
- Almacenamiento en cache de conversaciones en RAM y disco con reutilizacion de prefijo, hasta 16 slots concurrentes con division de tiempo (`--batch N`).
- API compatible con OpenAI y Anthropic a traves del motor XeWay; sirve imagenes por la API con "dynamic vision loan".
- Capacidades de tool calling, agentes y multilingues: no documentadas en la informacion disponible (el autor no declara idiomas soportados).
- Entrada de video y generacion de imagenes: ausentes segun la ficha.

## Casos de uso

- Inferencia local multimodala en estaciones con GPU Intel Arc: el pack esta disenado para cargar en una o varias tarjetas Alchemist o Battlemage, manteniendo CADA parte de los pesos en VRAM y el resto en RAM del sistema o leidos del archivo de paquete, lo que permite ejecutar un modelo de 95B en equipos de consumo profesional sin GPU de datacenter.
- Asistente documental con imagenes y contexto muy largo: los 1.048.576 tokens de ventana declarada (`--max-context`) permiten ingerir manuales, informes o capturas en un mismo prompt; una prueba cualificada resolvio un needle de 120K con 117.668 tokens de prompt.
- Servicio multi-conversacion con API compatible OpenAI/Anthropic: hasta 16 slots concurrentes con prefijo reutilizado y cache de conversacion en RAM/disco, adecuado para atender varias sesiones de chat en una sola maquina.
- Decodificacion acelerada de tareas de generacion larga: el bloque MTP 40 actua como drafter especulativo verificado contra la salida numerica del modelo, reduciendo el numero de pasos sobre 3,25 bits de cuantizacion de expertos.
- Evaluacion de calidad de cuantizacion sub-4-bit: al existir variantes INT4 (58,8 GB), INT3 (48,6 GB) e INT2 (36,9 GB) del mismo checkpoint con el mismo esquema denso, sirve para comparar el impacto real de 4,125, 3,25 y 2,25 bpw en expertos sobre tareas reales.
- Prototipado de agentes de vision con bajo presupuesto de VRAM: con `NC_SPILL=1` el offload de expertos a RAM baja el uso a ~7,1-7,2 GiB por tarjeta a 131K de contexto, a cambio de un coste de prefill ~29,6 veces mayor; util cuando la VRAM es escasa y la latencia no es critica.
- Investigacion sobre arquitecturas hibridas gated-delta + MoE + vision: el formato documenta exactamente que tensores estan en 3 bits, 4 bits rotados o BF16, lo que permite reproducir el perfil de errores por tipo de proyeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de evaluacion mencionada es la prueba de aguja en pajar (needle) a 120K: respuesta correcta con 117.668 tokens de prompt. La ficha tambien reporta el coste relativo del offload `NC_SPILL=1` (~29,6x en prefill) y que el benchmark cualificado se ejecuto con `parallel 2`, pero no aporta valores absolutos de latencia ni throughput. No se inventan numeros.

## Requisitos de hardware

- Tamano del paquete: 48,6 GB (45,3 GiB), con `xeway_model.json`, `tensors.bin` y `vision.bin` (3,34 GB de vision en BF16/F32).
- GPU objetivo: Intel Arc Alchemist y Battlemage, 1..N tarjetas. La configuracion generada reparte capas 21/21 en dos tarjetas y de forma par con mas tarjetas. Los paquetes de 4, 6 y 8 tarjetas, y las configuraciones Alchemist y de menor VRAM, estan sin medir.
- VRAM estimada: no hay cifras por tarjeta en la informacion disponible; el unico dato es que con `NC_SPILL=1` (offload de expertos a RAM del host) se baja a ~7,1-7,2 GiB de VRAM por tarjeta con 131K de contexto frente a ~30-31,5 GiB en modo por defecto.
- GPU de datacenter (A100, H100) y tarjetas consumer NVIDIA (RTX 4090): no soportadas segun la ficha; el formato solo se ejecuta en XeWay sobre Intel Arc.
- Despliegue: solo XeWay (`https://github.com/WelcomeToTheWeb/XeWay`), que expone API compatible con OpenAI y Anthropic. No se puede usar llama.cpp, vLLM, TGI ni Ollama: no existe shard GGUF ni metadatos estandar.
- Latencia y throughput: no disponibles; solo el factor ~29,6x de penalizacion en prefill al activar `NC_SPILL=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Runtime | Licencia | Tamano |
|---|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B AutoRound Native INT3 (este) | 95B totales / 7B activos | Hasta 1.048.576 | XeWay Native, expertos AutoRound3 g128 (3,25 bpw) | XeWay (Intel Arc) | mistral-5-ecosystem-open-weight-license | 48,6 GB |
| NemoChonk Nano 95B-A7B AutoRound Native INT4 | 95B totales / 7B activos | Hasta 1.048.576 | XeWay Native, expertos AutoRound4 g128 (4,125 bpw) | XeWay (Intel Arc) | mistral-5-ecosystem-open-weight-license | 58,8 GB |
| NemoChonk Nano 95B-A7B AutoRound Native INT2 | 95B totales / 7B activos | Hasta 1.048.576 | XeWay Native, expertos AutoRound2 g128 (2,25 bpw) | XeWay (Intel Arc) | mistral-5-ecosystem-open-weight-license | 36,9 GB |
| NemoChonk Nano 95B-A7B Preview W4A16-g64 AutoRound (urakozz) | 95B totales / 7B activos | No disponible | AutoRound W4A16 grupo 64 | No disponible | Derivada del checkpoint base | No disponible |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible; la diferencia documentada es el formato de expertos (3 bits frente a 4 y 2 bits) y el tamano del paquete.

## Limitaciones y advertencias

- Ecosistema cerrado: el pack es propietario (`xeway-native-nemochonk-v1`) y solo funciona con XeWay sobre GPU Intel Arc; no hay GGUF ni safetensors estandar, lo que impide usar llama.cpp, vLLM u Ollama.
- Cuantizacion agresiva en expertos: los 29 modulos enrutados estan a 3 bits con grupo 128 (3,25 bpw); no se han publicado evaluaciones de calidad que cuantifiquen la degradacion frente a BF16 o a la variante INT4.
- Cobertura de hardware sin validar: los paquetes de 4, 6 y 8 tarjetas, las configuraciones Alchemist y las de poca VRAM estan explicitamente sin medir; la configuracion cualificada se ejecuto con 2 tarjetas (`parallel 2`).
- Offload a RAM muy costoso: `NC_SPILL=1` reduce la VRAM a ~7,1-7,2 GiB por tarjeta, pero multiplica por ~29,6 el coste de prefill.
- Idiomas no declarados: la ficha no lista idiomas soportados, por lo que el rendimiento multilingue (incluido espanol) no esta verificado.
- Sin entrada de video ni generacion de imagenes; la vision es solo de entrada imagen.
- Riesgo de alucinacion y sesgos: no hay informacion de evaluacion de seguridad, sesgos ni alucinacion publicada en la ficha.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` (etiqueta `other`) impone condiciones adicionales al uso comercial; debe revisarse el texto de la licencia del modelo base antes de desplegar en produccion.
- Repositorio sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, creado el 28-12-2026, lo que implica ausencia de verificacion por terceros; los SHA-256 publicados son la unica garantia de integridad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3
- Variante INT4: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT4
- Variante INT2: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2
- Checkpoint base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion intermedia (urakozz): https://huggingface.co/urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor de inferencia XeWay: https://github.com/WelcomeToTheWeb/XeWay
