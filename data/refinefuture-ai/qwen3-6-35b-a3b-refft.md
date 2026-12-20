# refinefuture-ai/Qwen3.6-35B-A3B-REFFT

## Resumen

Qwen3.6-35B-A3B-REFFT es una cuantizacion empaquetada del modelo Qwen/Qwen3.6-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B del nombre base). El paquete ha sido generado por refinefuture-ai y emplea el formato propietario `refft.hexagon.pipeline.v1` con cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) y codec cabiv2, orientado especificamente a la aceleracion NPU Hexagon v73 de los SoC Qualcomm IQ-9075 / QCS9075.

El valor principal de este repositorio no es el modelo en si, sino el empaquetado para inferencia en hardware edge de Qualcomm: el bundle se ha verificado en CDSP1 con prefill de 40 ejecuciones y decode de 12 sin esperas de ventana, y soporta tensor parallelism TP=2 sobre dos CDSP. El repositorio ocupa 19,0 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

Es relevante ahora porque permite ejecutar un MoE de 35B en plataformas embebidas Qualcomm sin GPU dedicada, algo que hasta hace poco requeria servidores con aceleradores de datacenter. Para desarrolladores que trabajen con despliegue on-device en automocion, robotica o industrial, este tipo de empaquetado abre la puerta a modelos de gran tamano en SoC de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; modelo base Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | ~3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), codec cabiv2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `refft.hexagon.pipeline.v1` (bundle propietario, ABI C v2) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.6-35B-A3B, un transformer con capas MoE de Qwen. El repositorio de refinefuture-ai no reentrena el modelo: aplica una cuantizacion W4A16 y lo empaqueta en el formato `refft.hexagon.pipeline.v1` con un codec denominado cabiv2 y un wire hash `bf1e44b40eaaa1e0`. No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones del modelo base en la informacion disponible.

La innovacion tecnica destacable esta en el runtime: el bundle se ejecuta mediante la herramienta `refft-hexagon` sobre el DSP Hexagon v73 (CDSP1) de los SoC Qualcomm IQ-9075 / QCS9075. Soporta modo rolling en prefill y decode, y tensor parallelism TP=2 sobre dos CDSP sin necesidad de rank packs separados; TP=2 se inicializa una vez en la carga y se reutiliza entre ejecuciones `--repeat`. Existe ademas un modo `--tp_decode=single` que ejecuta prefill en TP=2 y decode solo en el rango 0, y un modo `--tp_decode=tp` que decodifica en ambos rangos. En la verificacion publicada se midio un `remap_wall_us` mediano de 38,1 microsegundos en 200 intercambios.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen3.6-35B-A3B.
- Razonamiento y codigo heredados del modelo base (no se detallan capacidades especificas en la model card).
- Soporte de inferencia en modo rolling (prefill y decode sin esperas de ventana en la verificacion).
- Soporte de tensor parallelism TP=2 sobre dos CDSP Hexagon.
- Ejecucion via CLI, servidor HTTP (`serve`) y benchmark (`bench`) con la herramienta `refft-hexagon`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia on-device en SoC Qualcomm IQ-9075 / QCS9075: el bundle esta verificado en CDSP1 con Hexagon v73, por lo que es adecuado para dispositivos edge que integren ese chip (automocion, robotica, industrial) sin GPU dedicada.
- Servicio HTTP local en dispositivo: el subcomando `serve` expone el modelo en un puerto (por ejemplo 8080) con TP=2, lo que permite integrarlo como backend de un asistente local en red interna.
- Procesamiento por lotes en edge: el subcomando `bench` con `--repeat` y `--context` configurable permite ejecutar prompts repetidos con contexto acotado (128 en el ejemplo) para tareas de clasificacion, extraccion o resumen sobre lotes de documentos.
- Despliegue con reparto de carga entre dos DSP: `--tp_decode=tp` decodifica en ambos rangos, util cuando la latencia por token es critica y el dispositivo dispone de dos CDSP.
- Prototipado de modelos MoE de 35B en entornos sin datacenter: al caber en 19 GB y ejecutarse sobre NPU Hexagon, permite validar prompts, plantillas y flujos de agente antes de mover el modelo a un servidor.
- Integracion en pipelines de CI para validacion de cuantizacion: el wire hash y la verificacion de `prefill runs=40 window_waits=0` / `decode runs=12 window_waits=0` permiten comprobar que el bundle cargado coincide con el publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de ejecucion del runtime: `prefill runs=40 window_waits=0`, `decode runs=12 window_waits=0` y `exchanges n=200 remap_wall_us median=38.1` sobre Qualcomm IQ-9075 / QCS9075 (CDSP1, Hexagon v73, rolling).

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 19,0 GB; no se especifica el pico de memoria en ejecucion en la informacion disponible.
- Hardware objetivo: Qualcomm IQ-9075 / QCS9075 con Hexagon v73 (CDSP1). Verificado en ese SoC.
- TP=2: requiere dos CDSP (`--htp_count=2 --tp_peer_device_id=0`), con `--tp_timeout_ms` configurable (30000 en el ejemplo).
- GPU consumer o de datacenter (A100, H100, RTX 4090): no soportadas por este formato; el bundle es especifico de Hexagon.
- Despliegue: herramienta `refft-hexagon` con subcomandos `bench`, `cli` y `serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el `remap_wall_us` mediano de 38,1 microsegundos en 200 intercambios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-REFFT | 35B totales / ~3B activos | no disponible | refft.hexagon.pipeline.v1 (W4A16) | Qualcomm IQ-9075 / QCS9075 (Hexagon v73) | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors (presumible, no confirmado) | GPU / CPU | Apache 2.0 (segun este repo) |
| Otras cuantizaciones W4A16 de Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | GGUF, AWQ, GPTQ (no confirmado para esta version) | GPU / CPU | Apache 2.0 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La diferencia clave frente al modelo base y frente a cuantizaciones genericas es el formato especifico para Hexagon y el soporte TP=2 sobre dos CDSP.

## Limitaciones y advertencias

- El bundle solo es ejecutable con la herramienta `refft-hexagon` y sobre hardware Qualcomm IQ-9075 / QCS9075 con Hexagon v73; no es portable a GPU ni a CPU generica.
- La cuantizacion W4A16 introduce perdida de precision frente al modelo base en FP16/BF16; no se han publicado evaluaciones de calidad tras la cuantizacion.
- No se detallan sesgos, tasas de alucinacion ni idiomas soportados en la model card.
- La longitud de contexto no esta documentada; el ejemplo de benchmark usa `--context=128`, lo que no implica que ese sea el maximo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- El wire hash `bf1e44b40eaaa1e0` debe verificarse al cargar el bundle para asegurar integridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B por si difieren.
- El formato `refft.hexagon.pipeline.v1` y la ABI C v2 son propietarios de refinefuture-ai; la compatibilidad futura con versiones de `refft-hexagon` no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/refinefuture-ai/Qwen3.6-35B-A3B-REFFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Descarga: `hf download refinefuture-ai/Qwen3.6-35B-A3B-REFFT --local-dir .`
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
