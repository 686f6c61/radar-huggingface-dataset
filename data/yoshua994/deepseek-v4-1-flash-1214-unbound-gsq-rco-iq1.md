# yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1 es una cuantización comunitaria en formato GGUF y Basalt del modelo DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos (MoE) con capacidad de visión y decodificación especulativa. Lo publica el usuario yoshua994 sobre el trabajo previo de nokeepai (variante "Unbound", que modifica el comportamiento de rechazo) y de ISTA-DASLab (cuantizaciones GSQ-RCO en IQ1_S e IQ1_M). El objetivo declarado es ejecutar un modelo de unos 748.500 millones de parámetros totales en dos GPU Blackwell de 16 GB con 64 GB de RAM de sistema y una SSD NVMe local.

La relevancia de esta ficha radica en que muestra un caso extremo de cuantización agresiva (IQ1) combinada con una arquitectura de colocación de expertos en tres niveles (VRAM, RAM y SSD). El autor reporta 43,5 y 45,8 tokens por segundo en dos pruebas locales y ventanas de contexto configuradas de hasta 262.144 tokens, con la mayor conversación real registrada en 16.573 tokens. La cuantización es con pérdida y la modificación "Unbound" altera el comportamiento de rechazo, por lo que requiere evaluación previa antes de exponer el modelo a usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con 40 capas, visión y decodificación especulativa DSpark |
| Parametros totales | 748.494.643.824 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens configurados en el servidor Basalt; la conversación más larga registrada alcanzó 16.573 tokens |
| Tipos de cuantizacion | IQ1 (mezcla de layouts IQ1_S e IQ1_M en las matrices enrutadas); Engram en IQ4_NL; visión en BF16; drafter en MXFP4/BF16; KV cache en FP8 nativo |
| Idiomas soportados | no disponible |
| Licencia | other, con nombre mit-and-apache-2-0 (archivo LICENSE en el repositorio) |
| Formato de pesos | GGUF (6 shards numerados más dos archivos complementarios) y Basalt (2 archivos pack) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas. Según la model card, cada capa conserva los 384 expertos enrutados y selecciona 6 expertos por token. De las 120 matrices enrutadas, 64 usan el layout S y 56 el layout M de la cuantización GSQ-RCO de ISTA-DASLab; el autor indica que tomó los 52 posiciones que S almacena como Q1_0 del layout M por compatibilidad con la build de Basalt probada. La variante R conserva las proyecciones down en IQ2_XS en las capas 10, 17 y 38, y matrices gate y up más pequeñas en las capas 36 y 39.

El componente "Engram" se almacena en una tabla separada de 103 GiB cuantizada en IQ4_NL (shard 6 del GGUF). La visión se sirve en BF16 mediante un archivo mmproj y la decodificación especulativa usa un drafter DSpark en MXFP4/BF16 con 32 expertos. El autor aclara que esta release no introduce optimizaciones GSQ nuevas ni entrenamiento RCO: los nombres IQ1_S e IQ1_M identifican las builds donantes, y los formatos de tensor individuales varían. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto configurable de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de visión BF16 incrustada.
- Decodificación especulativa mediante drafter DSpark, con 32 expertos en el drafter y factor de especulación 6 en la configuración probada.
- Razonamiento con modo de razonamiento desactivable (el servidor llama.cpp usa el parámetro `--reasoning off`).
- Mezcla de expertos con enrutamiento completo (no se aplican overrides sin pérdida en tiempo de ejecución según el autor).
- Compatibilidad con endpoints y formato conversacional (tags `endpoints_compatible` y `conversational`).
- No se documentan capacidades de tool calling, function calling, agentes ni audio en la información disponible.

## Casos de uso

- Inferencia local en estación de trabajo con dos GPU Blackwell de 16 GB: el modelo está empaquetado específicamente para este perfil (dos tarjetas de 16 GB, 64 GB de RAM, SSD NVMe) y la configuración Basalt probada coloca 53 expertos en GPU 1, 172 en RAM y 159 en SSD por capa.
- Análisis de documentos largos con contexto extendido: la ventana configurada de 262.144 tokens permite cargar manuales, expedientes o repositorios completos; el autor midió prefills sin caché de 15.435 tokens a 1.263 y 1.275 tokens por segundo.
- Asistentes conversacionales con caché de conversación persistente: el servidor Basalt incluye caché de conversación en disco con 4 ranuras y 16 GiB, lo que permite reanudar conversaciones largas; tras una interrupción, la continuación reutilizó 16.554 tokens y produjo la primera salida en 0,47 segundos.
- Procesamiento de imagen y texto en local: la torre de visión BF16 incrustada permite describir imágenes o responder preguntas sobre capturas sin enviar datos a servicios externos.
- Evaluación de seguridad y comportamiento de rechazo: la variante "Unbound" modifica el comportamiento de rechazo, por lo que el caso de uso natural es auditar cómo cambia la política de negativa antes de decidir su uso.
- Experimentación académica con cuantización extrema: investigadores que estudian el impacto de IQ1 con colocación en tres niveles (VRAM, RAM, SSD) pueden reproducir la configuración y comparar con las builds donantes de ISTA-DASLab.
- Servicio local de generación de texto con throughput moderado: con 43,5 a 45,8 tokens por segundo en dos tarjetas a 300 W, es viable para uso individual o de un solo usuario concurrente (`--max-running 1` en la configuración probada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados por el autor son mediciones locales de inferencia:

| Metrica | Valor |
|---|---|
| Throughput en dos pruebas locales (300 W por tarjeta) | 43,5 y 45,8 tokens/s |
| Prefill sin caché de 15.435 tokens | 1.263 y 1.275 tokens/s |
| Primera salida en chat de 16.525 tokens | 13,07 s |
| Primera salida tras interrupción (reutilización de 16.554 tokens) | 0,47 s |
| Memoria libre mínima en GPU 1 con reserva de 640 MiB | al menos 515 MiB |
| Memoria libre en GPU 1 con reserva de 320 MiB | 41 MiB durante conversación larga |

## Requisitos de hardware

- VRAM estimada: el autor indica que la configuración probada funciona con dos GPU Blackwell de 16 GB; de los 102,44 GiB de pesos de expertos, 42,4 GiB permanecen respaldados por SSD junto a la tabla Engram separada de 103 GiB.
- GPU recomendadas: dos GPU Blackwell de 16 GB (configuración verificada). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en el perfil de dos tarjetas Blackwell de 16 GB con 64 GB de RAM de sistema y SSD NVMe rápida. No se indica compatibilidad con una sola tarjeta de consumo.
- Opciones de despliegue: servidor Basalt (build verificada `cf65943e99c8f5b2316f374c3ab88b12bdcaf0d5`) con modo peer en dos GPU, KV en FP8 y `--ple-io direct`; llama.cpp (`cbe12fcefd`) mediante `llama-server` con `--mmproj`, `--model-draft` y `--spec-type draft-dspark`.
- Latencia y throughput estimados: 43,5 y 45,8 tokens/s en generación; 1.263 a 1.275 tokens/s en prefill de 15.435 tokens; primera salida en 13,07 s para un chat de 16.525 tokens.
- Almacenamiento: el repositorio ocupa 474,5 GB; el pack Basalt suma 237,20 GB y el GGUF con complementos 237,28 GB. Se requiere descargar solo un formato y verificar con SHA256SUMS.
- Nota de memoria: con reserva de 320 MiB en peer, GPU 1 bajó a 41 MiB libres durante una conversación larga; el autor recomienda 640 MiB de reserva. El servicio se ejecutó sin swap y sin OOM kills.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1 (esta ficha) | 748,5 mil millones totales (activos no disponibles) | 262.144 tokens configurados | other (mit-and-apache-2-0) | GGUF y Basalt en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible en la información | no disponible | no disponible | modelo base referenciado |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | no disponible en la información | no disponible | no disponible | variante Unbound de origen |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible en la información | no disponible | no disponible | builds donantes IQ1_S e IQ1_M |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- La cuantización IQ1 es con pérdida; el autor lo advierte explícitamente. Los resultados pueden degradarse frente a las builds donantes o al modelo base.
- La variante "Unbound" modifica el comportamiento de rechazo. El autor recomienda evaluar el modelo antes de exponerlo a usuarios.
- La licencia es "other" con nombre mit-and-apache-2-0; conviene revisar el archivo LICENSE del repositorio antes de uso comercial, ya que los términos exactos no se detallan en la información disponible.
- La colocación de expertos depende de la memoria disponible en tiempo de ejecución, por lo que el rendimiento y la distribución VRAM/RAM/SSD pueden variar entre máquinas y sesiones.
- El tráfico de SSD continúa durante la generación, lo que exige almacenamiento NVMe rápido y puede afectar latencias ante discos más lentos.
- El autor no garantiza los resultados de throughput para otros prompts o discos; las mediciones provienen de ensayos cortos con secuencias generadas distintas.
- La configuración probada usa `--max-running 1`, por lo que no se documenta escalado a múltiples usuarios concurrentes.
- No hay datos sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La longitud de contexto configurada (262.144 tokens) no implica que el modelo mantenga calidad a esa distancia; la conversación real más larga registrada fue de 16.573 tokens.
- El repositorio ocupa 474,5 GB y requiere descargar uno de los dos formatos (unos 237 GB) con verificación SHA256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1
- Directorio Basalt del repositorio: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1/tree/main/Basalt
- Directorio GGUF del repositorio: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1/tree/main/GGUF
- Commit de conversión del pack Basalt: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1/tree/955c94692f1bdb36c7ea3a12a224b28583a16c07/GGUF
- Variante Unbound de nokeep: https://nokeep.ai
- Builds donantes de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/02631ea947c2548e52b520d72a8fe63d43804bf5
- Checkout de Basalt probado: https://github.com/jesdga95/basalt/tree/cf65943e99c8f5b2316f374c3ab88b12bdcaf0d5
- Build de llama.cpp probada: https://github.com/ggml-org/llama.cpp/tree/cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4
