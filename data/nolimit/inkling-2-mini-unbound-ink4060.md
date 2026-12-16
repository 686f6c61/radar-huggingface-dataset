# nolimit/Inkling-2-Mini-Unbound-ink4060

## Resumen

Inkling-2-Mini-Unbound-ink4060 es una cuantización asimétrica de un solo archivo del modelo multimodal nokeepai/Inkling-2-Mini-Unbound, un Mixture-of-Experts (MoE) de 26,4B parámetros con torre de visión nativa y decodificación especulativa DSpark. Lo publica el usuario nolimit bajo licencia Apache-2.0 y está empaquetado en el formato propietario `.ik4060`, diseñado específicamente para ejecutarse en una RTX 4060 Ti de 16 GB bajo Windows.

El objetivo del paquete es caber por completo en una GPU de consumo de 16 GB sin desbordamiento de expertos a RAM: los pesos ocupan 12.553 MiB de VRAM e incluyen un pool de contexto completo de hasta 156.576 tokens (con cuantización KV k4v4) o 113.584 tokens (k8v4). La cuantización es selectiva por rol: los expertos del núcleo de bucle (capas 6 a 17, 3 veces por token) se mantienen sin pérdida en NVFP4 nativo, mientras que los expertos externos se comprimen a 3,25 bits por peso.

Es relevante porque demuestra que un MoE de 26,4B con visión y contexto de seis dígitos puede ejecutarse a 53-62 tokens por segundo en una GPU consumer de gama media, aunque a costa de depender de un runtime propio en C++20 que no es compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (núcleo de bucle en capas 6-17 a 3x/token y expertos externos en capas 0-5 y 18-23 a 1x/token), con torre de visión nativa y drafter especulativo DSpark Block-8 |
| Parametros totales | 26,4B |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 156.576 tokens con KV k4v4; 113.584 tokens con KV k8v4 (pool completo en VRAM) |
| Tipos de cuantizacion | NVFP4 nativo sin pérdida (núcleo de bucle), NF3_G32_E4M3 a 3,25 bpw (expertos externos), Q6_G32 (atención densa y unembed), Q8_G32 (drafter DSpark), BF16/FP32 sin pérdida (embed, visión, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ik4060` propietario (archivo único de 14.747.503.504 bytes, 13,735 GiB, con config.json, tokenizer.json, torre de visión BF16 y drafter embebidos) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4B parámetros con dos regímenes de expertos: un núcleo de bucle en las capas 6 a 17 que se activa tres veces por token y expertos externos en las capas 0 a 5 y 18 a 23 con una activación por token. A esto se suma una torre de visión nativa (pipeline image-text-to-text), una cabeza de atención densa con unembed, y un drafter especulativo DSpark Block-8 bajo el módulo `mtp` que acelera la decodificación.

La cuantización de esta publicación es asimétrica y consciente del rol de cada componente: el núcleo de bucle se conserva en NVFP4 nativo con SQNR infinito y coseno 1,000000 respecto al original, los expertos externos pasan a NF3_G32_E4M3 (SQNR aproximado de 15,8 dB, coseno 0,987), la atención densa y el unembed a Q6_G32 (SQNR 33,0 dB, coseno 0,9997) y el drafter a Q8_G32 (SQNR 45,8 dB, coseno 0,99999). Embeddings, torre de visión y normas se mantienen en BF16/FP32 sin pérdida en RAM del host con carga diferida. Frente al modelo sin pérdida, la pérdida de fidelidad medida en un benchmark mixto de 420 tokens de código, matemáticas y prosa es KLD 0,0216 y Top-1 96,90% en configuración por defecto, y KLD 0,0138 y Top-1 97,38% con KV k8v4. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text) con codificación de visión diferida que no consume VRAM permanente (unos 200 ms en caliente).
- Razonamiento y generación de código: el benchmark de validación mezcla código, matemáticas y prosa, y el autor orienta el paquete a integración con Claude Code, Cursor, Cline y Roo Code.
- Decodificación especulativa integrada mediante el drafter DSpark Block-8, activada por defecto para acelerar la generación.
- Contexto largo real de hasta 156.576 tokens con reutilización de prefijo superior al 99% gracias a una caché de tres niveles (VRAM, 25% de RAM y 200 GiB de SSD).
- Recuperación en contexto largo: la prueba de aguja en 150K tokens reporta resultado exacto.
- Formato de chat fijado en C++ nativo, sin ejecución de plantillas Jinja.
- No hay información disponible sobre soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Asistente de programación integrado en el IDE: el modelo se conecta directamente a Claude Code, Cursor, Cline o Roo Code mediante el runtime `ink4060ti`, y su contexto de 156K tokens permite mantener en memoria repositorios completos o varios archivos abiertos sin reenviar el prefijo, con decodificación de 53-62 tokens por segundo en código corto.
- Análisis de capturas y diagramas en un flujo de desarrollo: la torre de visión nativa permite pasar una imagen de error, un diagrama de arquitectura o una captura de interfaz junto con la pregunta, con coste cero de VRAM permanente al cargarse de forma diferida.
- Procesamiento de documentos largos en local: con 150K tokens de pool y reutilización de prefijo del 99%, un documento técnico extenso se carga una vez y se consulta repetidamente con reinicios en caliente de 9,2 segundos.
- Generación de código en pipelines de CI/CD: el runtime se puede invocar desde scripts con `start.bat` y selección automática de espejo (HuggingFace o hf-mirror.com), lo que permite automatizar revisiones de código o generación de pruebas en máquinas con una RTX 4060 Ti.
- Investigación sobre cuantización de MoE en hardware de consumo: el paquete documenta fidelidad por componente (SQNR y coseno) y pérdida end-to-end (KLD, Top-1, Top-5), lo que lo convierte en una referencia reproducible para estudiar cuantización asimétrica por rol.
- Despliegue de un asistente multimodal sin conexión: al ser un archivo único autocontenido con tokenizador y configuración embebidos, se puede distribuir en entornos aislados con 30 GB de SSD libre y sin acceso a la nube.
- Evaluación de decodificación especulativa: el drafter DSpark Block-8 incluido permite medir el impacto de la especulación en latencia sobre un MoE de 26,4B en una GPU consumer.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD frente al modelo sin pérdida (12g-tight + k4v4, 420 tokens) | 0,0216 |
| Top-1 (12g-tight + k4v4) | 96,90% |
| Top-5 (12g-tight + k4v4) | 100,00% |
| KLD (k8v4) | 0,0138 |
| Top-1 (k8v4) | 97,38% |
| Top-5 (k8v4) | 100,00% |
| Recuperación de aguja a 150K tokens | Exacta |
| Prefill, chunk de 1024 (2K / 16K / 64K / 100K / 150K) | 1.956 / 1.810 / 1.497 / 1.316 / 1.136 tok/s |
| Decode con DSpark activo | 53-62 tok/s en código corto; 46-55 tok/s en 16K-64K; 28,6 tok/s a 150K |
| Reinicio en frío de caché de prefijo | 4,9 s a 64K; 9,2 s a 150K |
| Referencia comparativa del autor (Strata SQ-10, misma clase de 16 GB) | KLD 0,0720 / Top-1 92,35% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 12.553 MiB de pesos más drafter, sin desbordamiento de expertos; el pool de contexto completo cabe en los 16 GB de la GPU.
- GPU verificada: RTX 4060 Ti de 16 GB (`sm_89`), probada de extremo a extremo en hardware físico.
- GPU experimental: RTX 5060 Ti de 16 GB (`sm_120a`, NVFP4 nativo de Blackwell), solo compilada y no probada en tarjeta física; se puede forzar el retroceso a Tensor Core BF16 con `INK4060_DISABLE_SM120_FP4=1`.
- No cabe en GPUs consumer de 8 GB ni de 12 GB: el paquete está dimensionado para 16 GB.
- Despliegue: exclusivamente mediante el runtime `lzsnolimit/ink4060ti` (binario CUDA C++20 para Windows x64, paquete de unos 5,6 MiB). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Almacenamiento: se recomienda un SSD con al menos 30 GB libres; la caché de tres niveles puede usar hasta 200 GiB de SSD.
- Memoria del host: embeddings, torre de visión y normas (1,525 GiB en total) se cargan en RAM del host con carga diferida.
- Latencia y throughput: prefill de 1.956 tok/s a 2K y 1.136 tok/s a 150K; decodificación de 53-62 tok/s en código corto y 28,6 tok/s a 150K; codificación de visión en caliente de unos 200 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-ink4060 | 26,4B (MoE) | Hasta 156.576 tokens | `.ik4060` con runtime `ink4060ti` | Apache-2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Inkling-2-Mini-Unbound (base) | 26,4B (MoE) | no disponible | safetensors, sin runtime específico documentado | Apache-2.0 | Hugging Face (nokeepai) |
| Strata SQ-10 (referencia del autor) | no disponible | no disponible | cuantización de clase 16 GB | no disponible | no disponible |

No hay información disponible sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El formato `.ik4060` es propietario y solo funciona con el runtime `lzsnolimit/ink4060ti`; no se puede cargar en llama.cpp, vLLM, Ollama ni TGI.
- El soporte para RTX 5060 Ti de 16 GB es teórico y no está verificado en hardware físico; solo la RTX 4060 Ti de 16 GB está probada.
- El modelo base está descrito como "uncensored / abliterated", lo que implica que se han eliminado mecanismos de rechazo y aumenta el riesgo de generar contenido inapropiado o no alineado en producción.
- Los expertos externos se cuantizan a 3,25 bpw con SQNR aproximado de 15,8 dB, la mayor fuente de pérdida de fidelidad del paquete; la pérdida end-to-end es KLD 0,0216 y Top-1 96,90%.
- No hay información disponible sobre sesgos conocidos, idiomas soportados ni evaluación de alucinación.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de terceros y conviene verificar las condiciones de nokeepai/Inkling-2-Mini-Unbound.
- El runtime no ejecuta plantillas Jinja ni deserialización Pickle, y el cargador rechaza bytes sobrantes o huecos no mapeados; aun así, se recomienda verificar el SHA-256 `702296d234255fdcc64f8439d806037c683a3d69be1fb1479e94f91e6faca6ac` antes de cargar el archivo.
- El contexto máximo efectivo depende de la cuantización KV elegida: 156.576 tokens con k4v4 y 113.584 con k8v4.
- El rendimiento medido corresponde a Windows con WDDM; no hay datos para Linux.

## Enlaces

- Hugging Face: https://huggingface.co/nolimit/Inkling-2-Mini-Unbound-ink4060
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio del runtime: https://github.com/lzsnolimit/ink4060ti
- Releases del runtime: https://github.com/lzsnolimit/ink4060ti/releases
