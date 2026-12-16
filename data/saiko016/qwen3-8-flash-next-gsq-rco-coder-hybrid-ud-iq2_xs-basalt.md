# Saiko016/Qwen3.8-Flash-Next-GSQ-RCO-Coder-Hybrid-UD-IQ2_XS-basalt

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-Coder-Hybrid-UD-IQ2_XS-basalt es un paquete cuantizado en formato Basalt (`.basalt`, version 2) del modelo MoE Qwen3.8-Flash-Next, publicado por el usuario Saiko016. No es un GGUF ni un safetensors: solo puede cargarse con el motor Basalt (licencia MIT), lo que lo convierte en un artefacto de despliegue autocontenido (pesos, tokenizador y configuracion en un unico archivo de 57.797.215.045 bytes, unos 53,8 GiB) dividido en dos partes de 29,0 GB y 28,8 GB.

La propuesta tecnica es un hibrido de tres artefactos: la atencion, los expertos compartidos, el router y la mascara de poda del paquete GSQ-RCO Coder de ISTA-DASLab (contenedor IQ1_M), los bancos de expertos enrutados de mayor precision (UD-IQ2_XS, aproximadamente 2,6-3,1 bpw) de unsloth/Qwen3.8-Flash-Next-GGUF y la cabeza MTP de borrador del paquete canonico Qwen/Qwen3.8-Flash-Next para decodificacion especulativa. Se conservan 120 de los 144 bancos enrutados en precision UD-IQ2_XS y los 24 restantes mantienen la precision agresiva IQ1_M del paquete Coder.

El objetivo declarado es ejecutar un MoE de gran tamano en GPUs pequenas: con el nivel de expertos derramado a RAM del sistema, el autor reporta ejecucion en una RTX 5050 Laptop de 8 GB con contextos de 64k-128k (contexto nativo 256k) y decodificacion especulativa MTP. Es relevante ahora porque demuestra una via de cuantizacion hibrida con poda selectiva de expertos para hardware consumer Blackwell, aunque con un coste claro en calidad frente al modelo base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.8-Flash-Next) con cabeza MTP de borrador; paquete Basalt v2 |
| Parametros totales | no disponible (el autor solo indica 144 bancos de expertos enrutados, de los que se conservan 120; el BF16 de referencia ocupa ~354 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 256k nativo; 64k-128k en la tarjeta de referencia de 8 GB segun cuantizacion KV (16k/24k/32k/64k/96k/128k/256k configurables) |
| Tipos de cuantizacion | Hibrida: IQ1_M (contenedor Coder) para atencion, router, expertos compartidos y 24 bancos enrutados; UD-IQ2_XS (~2,6-3,1 bpw) para 120 bancos enrutados; KV en int8, k8v4 o q4_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | `.basalt` (Basalt format v2), 57.797.215.045 bytes en dos partes (29,0 GB + 28,8 GB); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen3.8-Flash-Next. El paquete no entrena pesos nuevos: recombina artefactos publicados. Del paquete GSQ-RCO Coder de ISTA-DASLab se toman los pesos no-expertos (atencion, expertos compartidos, router), la mascara de retencion de expertos RCO 256/512 y la poda asociada; de unsloth/Qwen3.8-Flash-Next-GGUF se injertan, ranura por ranura, los cortes de expertos enrutados del shard 2 en UD-IQ2_XS; y del paquete canonico de Qwen se anade una capa de borrador MTP para decodificacion especulativa.

El empaquetado se realizo con el convertidor propio de Basalt (`tools/convert/convert.py`), generando un archivo autocontenido con pesos, tokenizador y configuracion. La innovacion tecnica destacable es la cuantizacion hibrida por bancos: mantener la seleccion y poda del modelo afinado para codigo mientras se eleva la precision de 120 de los 144 bancos enrutados, reduciendo el dano de la cuantizacion a 1 bit sobre los expertos mas usados. El motor Basalt derrama a RAM del sistema (y opcionalmente a SSD) los expertos que no caben en VRAM, y admite un perfil de expertos calientes aprendido (`ista-coder-learned.prof`) para priorizar su residencia. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva orientada a codigo y tareas de agente, segun las etiquetas del repo (`code`, `agent`).
- Decodificacion especulativa mediante cabeza MTP (un valor `--spec 8` y ventana MTP de 8192 en la configuracion de ejemplo).
- Razonamiento multi-paso y uso en arneses de agente: el autor muestra el paquete ejecutandose en el arnes `dsh` generando un SVG animado.
- Contexto largo configurable hasta 256k nativo, con opciones de KV int8, k8v4 y q4_0.
- Servidor con API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible (pipeline `text-generation`).

## Casos de uso

- Asistencia de codigo en portatil con GPU de 8 GB: el paquete permite cargar un MoE de gran tamano en una RTX 5050 Laptop derramando el nivel de expertos a RAM, con ~7,9 tok/s en el ejemplo del autor, suficiente para autocompletado y generacion de fragmentos cortos.
- Generacion de artefactos visuales en el propio arnes: el caso demostrado es la produccion de un SVG animado con vista previa en vivo, util para prototipado rapido de graficos o interfaces.
- Agentes de codigo con contexto largo: con 64k-96k de contexto en 8 GB (int8 KV) el modelo puede mantener el estado de un repositorio pequeno o una sesion de depuracion multi-turno sin perder el hilo.
- Servicio local compatible con OpenAI: al exponer `/v1`, puede sustituir a una API remota en entornos sin conexion o con requisitos de privacidad, integrándose en clientes y frameworks existentes.
- Experimentacion en investigacion de cuantizacion: el paquete sirve como banco de pruebas para estudiar el impacto de IQ1_M frente a UD-IQ2_XS por bancos de expertos, con metricas de PPL y KLD ya publicadas por el autor.
- Evaluacion de decodificacion especulativa MTP: la cabeza de borrador incluida permite medir aceleraciones de decodificacion en configuraciones con expertos derramados a RAM.
- Despliegue en estaciones Windows x64 o Linux x86-64 con Blackwell: el motor soporta ambos sistemas, lo que facilita entornos de desarrollo locales con CUDA 13.

## Benchmarks y rendimiento

El autor publica una puerta de calidad frente al base BF16 (20 fragmentos, T=3):

| Metrica | Valor |
|---|---|
| PPL | 5,7306 ± 0,2036 (base BF16: 2,2883) |
| KLD media | 1,15673 (mediana 0,35505, p99 8,8253, max 14,6558) |
| Mismo top-1 que el base | 66,90 % |
| Media de \|Δlogp\| en el top-1 del base | 1,25020 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento de inferencia es el del ejemplo: ~7,9 tok/s en una RTX 5050 Laptop de 8 GB con 14 GB de RAM.

## Requisitos de hardware

- VRAM minima: 8 GB, con GPU NVIDIA Blackwell (sm_120) y CUDA 13.
- RAM del sistema: 14 GB recomendados para contextos de 64k-96k; en la maquina de referencia, 64k con `--resident-experts` y KV int8 consume ~4,7 GiB de VRAM y ~10,5 GiB de RAM.
- Almacenamiento: 53,8 GiB para el `.basalt` unido; se recomienda NVMe rapido y cache de paginas libre porque el motor transmite expertos desde RAM (y opcionalmente SSD).
- GPUs recomendadas: el autor solo valida la RTX 5050 Laptop (8 GB); no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en Blackwell de 8 GB o superior con el nivel de expertos derramado; no hay datos sobre Ampere o Ada.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt serve`), version 0.5.0 probada; no hay soporte para vLLM, llama.cpp, Ollama ni TGI al no ser GGUF ni safetensors.
- Latencia y throughput: ~7,9 tok/s en el ejemplo del autor; no hay mas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Basalt hibrido) | 120/144 bancos enrutados en UD-IQ2_XS + IQ1_M | 256k nativo; 64k-128k en 8 GB | PPL 5,73 frente a base BF16 2,29 | qwen-community-1.0 | Solo motor Basalt |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF | Mismo modelo base, IQ1_M | no disponible | no disponible | no disponible | GGUF |
| unsloth/Qwen3.8-Flash-Next-GGUF | Mismo modelo base, UD-IQ2_XS | no disponible | no disponible | no disponible | GGUF |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~354 GB en BF16 | 256k nativo | PPL 2,29 (referencia) | qwen-community-1.0 | safetensors |

La comparativa se limita a los artefactos del mismo modelo base; no se dispone de datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Perdida de calidad significativa frente al base BF16: PPL de 5,73 frente a 2,29 y solo un 66,90 % de coincidencia en top-1, con KLD media de 1,16 y cola p99 de 8,83.
- Dependencia total del motor Basalt: el archivo no es utilizable con herramientas estandar (llama.cpp, vLLM, TGI) y requiere versiones especificas.
- Inestabilidad conocida: en Basalt 0.5.5-0.5.7 puede aparecer un interbloqueo especifico de Qwen en la ventana de verificacion cuando el nivel de expertos esta derramado; el autor recomienda fijar el nivel o usar 0.5.0.
- Requisitos de plataforma estrictos: GPU NVIDIA Blackwell (sm_120), CUDA 13 y Linux x86-64 o Windows x64.
- Rendimiento bajo en el caso demostrado (~7,9 tok/s), dependiente de la velocidad de RAM y NVMe.
- La poda de 144 a 120 bancos de expertos puede degradar dominios poco representados en la seleccion del paquete Coder.
- Idiomas soportados no disponibles; no hay garantia de cobertura multilingue.
- Licencia qwen-community-1.0: es necesario revisar sus terminos antes de uso comercial; el repo la etiqueta como `other`.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; la degradacion de PPL y KLD sugiere mayor probabilidad de errores que en el base.
- El perfil de expertos calientes (`ista-coder-learned.prof`) es opcional, pero las metricas de 64k y latencia se midieron con el.
- Repo con 0 descargas y 3 likes en el momento de la consulta: soporte comunitario minimo y sin validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Saiko016/Qwen3.8-Flash-Next-GSQ-RCO-Coder-Hybrid-UD-IQ2_XS-basalt
- Modelo base canonico: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Paquete GSQ-RCO Coder: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Paquete UD-IQ2_XS de unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Demo en video: https://huggingface.co/Saiko016/Qwen3.8-Flash-Next-GSQ-RCO-Coder-Hybrid-UD-IQ2_XS-basalt/resolve/main/examples/demo-pelican-svg.mp4
- Poster de la demo: https://huggingface.co/Saiko016/Qwen3.8-Flash-Next-GSQ-RCO-Coder-Hybrid-UD-IQ2_XS-basalt/resolve/main/examples/demo-pelican-svg-poster.jpg
