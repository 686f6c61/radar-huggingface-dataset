# peonist-ai/halogen-qwen4-35b-a3b-ht5

## Resumen
halogen-qwen4-35b-a3b-ht5 es una cuantizacion de 5 bits en formato propietario `.hgn` del modelo Qwen4-35B-A3B (arquitectura mixture-of-experts de 35.000 millones de parametros totales y 3.000 millones activos), publicada por peonist-ai. No es un modelo nuevo: es un checkpoint derivado del original de Qwen, empaquetado junto con los artefactos auxiliares que necesita el motor halogen-flash-server (tabla de n-gramas, dos drafters para decodificacion especulativa, torre de vision y tokenizador).

Su relevancia no reside en las capacidades del modelo base, sino en el objetivo de despliegue: ejecutar un MoE de 35B en una maquina AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de memoria unificada) mediante un motor de inferencia especifico que no depende de transformers, vLLM ni llama.cpp. El repo ocupa 45,6 GB y el checkpoint principal pesa 23,4 GB.

El autor reporta que la version de 5 bits queda mas cerca del BF16 original que su version de 4 bits (KL 0,035 frente a 0,067; coincidencia del token top 92,3% frente a 89,4%), a cambio de unos 5 GB adicionales de memoria. El modelo tiene licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) derivado de Qwen4-35B-A3B; pesos en formato trellis-coded HT de halogen |
| Parámetros totales | 35B (según denominacion del modelo base) |
| Parámetros activos | 3B (según denominacion del modelo base) |
| Longitud de contexto | No disponible (el model card muestra prompts de prefill de 30.391 tokens sin declarar el limite) |
| Tipos de cuantizacion | 5 bits por peso (checkpoint principal `ht5.hgn`); drafter de bloque en 4/8 bits mixto; tabla n-grama derivada del fichero de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (LICENSE del upstream copiada; LICENSE-DFlash2 para el drafter de bloque) |
| Formato de pesos | `.hgn` (formato propio de halogen; incompatible con safetensors, GGUF, transformers, vLLM y llama.cpp) |

Ficheros del repositorio:

| Fichero | Tamano | Funcion |
|---|---|---|
| `qwen4-35b-a3b-ht5.hgn` | 23,4 GB (23.409.033.216 bytes) | Checkpoint principal, 5 bits por peso |
| `qwen4-35b-a3b-ht4-ngram.hgn` | 20,5 GB (20.480.459.136 bytes) | Tabla de busqueda n-grama leida en la capa 1; no residente en memoria |
| `qwen4-35b-a3b-drafter-v2.hgn` | 510 MB (510.166.272 bytes) | Cabeza drafter entrenada, opcional (`HALOGEN_DRAFTER=mtp`) |
| `qwen4-35b-a3b-dflash2-ht5-mixed.hgn` | 305 MB (304.629.120 bytes) | Drafter de bloque para decodificacion especulativa, opcion por defecto |
| `qwen4-35b-a3b-vision.hgn` | 893 MB (893.196.800 bytes) | Torre de vision opcional (`HALOGEN_VISION_TOWER=1`) |
| `tokenizer/` | no disponible | Carpeta de compatibilidad del tokenizador upstream, byte a byte |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (35B totales, 3B activos). El trabajo de peonist-ai no modifica ni reentrena el modelo: cuantiza el tronco y los expertos enrutados a 5 bits por peso mediante un esquema de cuantizacion trellis-coded propio de halogen (formato HT). Ademas, el repositorio incorpora componentes entrenados o derivados especificamente para este checkpoint: una tabla de busqueda n-grama leida en la capa 1 (enrutada por disco a traves de la cache de ficheros, nunca residente en memoria), una cabeza drafter v2 de 510 MB y un drafter de bloque DFlash2 en cuantizacion mixta 4/8 bits de 305 MB, orientado a decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base en la documentacion proporcionada. Las innovaciones tecnicas relevantes son de infraestructura y estan en el motor: modo de concurrencia activado por defecto (17 a 64 flujos decodificados en una sola pasada), decodificacion especulativa con drafter de bloque por defecto, prompt lookup que preserva exactamente la distribucion de salida bajo muestreo, y servidor compatible con la API de OpenAI en el puerto 8731.

## Capacidades
- Generacion de texto y chat en modo thinking y non-thinking, con niveles de `reasoning_effort` del propio template del modelo.
- Tool calling y function calling operativos según el model card.
- Razonamiento multi-paso y uso como agente, al que apunta el drafter DFlash2 y el modo de concurrencia del servidor.
- Capacidades multimodales de imagen opcionales: se habilitan con la torre de vision (`qwen4-35b-a3b-vision.hgn`) y la variable `HALOGEN_VISION_TOWER=1`; sin ese flag el servidor no carga nada para imagenes.
- Atencion a flujos concurrentes: el motor decodifica de 17 a 64 streams en una pasada, por lo que soporta multiples sesiones simultaneas en una unica GPU.
- Prompt lookup bajo muestreo con distribucion de salida exacta, y decodificacion especulativa configurable (bloque por defecto, cabeza MTP opcional).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente de chat local en estacion de trabajo AMD: un Ryzen AI Max+ 395 con 128 GB ejecuta el modelo a 113-126 tokens/s en un flujo y 532-537 tokens/s agregados con 32 flujos, suficiente para atender a un equipo pequeno sin salir a la nube y sin coste por token.
- Agente de codigo autonomo: el soporte de tool calling, el modo thinking con niveles de `reasoning_effort` y la decodificacion especulativa (el drafter de bloque ya rinde sobre prompts de codigo, segun las cifras de 126 tok/s greedy en prompts cortos de programacion) permiten ciclos de edicion-verificacion sobre el repositorio dentro de la misma maquina.
- Despliegue de multiples sesiones simultaneas en un servidor de desarrollo interno: el modo de concurrencia (17-64 streams) y la API compatible con OpenAI permiten exponerlo en el puerto 8731 como backend de IDE, CLI o framework de agentes sin adaptar el cliente.
- Analisis de documentos largos: el prefill medido sobre prompts de 12.181 y 30.391 tokens se mantiene en 4.480 y 4.340 tok/s, lo que hace viable ingerir informes, expedientes o bases de codigo grandes en una sola peticion.
- Procesamiento de capturas e imagenes en local: activando la torre de vision de 893 MB se habilitan entradas de imagen (OCR de pantallazos, lectura de diagramas) sin depender de un servicio externo.
- Entorno de evaluacion y benchmarking reproducible en hardware AMD: el repositorio incluye tabla n-grama, dos drafters y tokenizador fijados al mismo checkpoint, lo que simplifica comparar configuraciones (p. ej. 5 bits frente a la version de 4 bits de 20,5 GB) y medir el impacto de la cuantizacion sobre la distribucion de salida (KL 0,035 frente a 0,067).
- Prototipado offline sin GPU NVIDIA: el motor y los pesos estan pensados para ROCm/gfx1151, lo que abre una via de inferencia local soberana en entornos que no aceptan CUDA o acceso a la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta metricas de fidelidad frente al BF16 y de velocidad del motor:

| Metrica | Valor |
|---|---|
| Divergencia KL frente a BF16, 5 bits | 0,035 |
| Divergencia KL frente a BF16, 4 bits | 0,067 |
| Mismo token top, 5 bits | 92,3% |
| Mismo token top, 4 bits | 89,4% |

Rendimiento medido en un Ryzen AI Max+ 395 (128 GB, ~117 W sostenidos de potencia de paquete), motor 0.24.0, drafter de bloque, sobre la API HTTP:

| Escenario | Tokens/s |
|---|---|
| Decode, 1 flujo | 126 greedy / 113 con muestreo |
| Decode, 1 flujo con trafico real de chat, codigo, tools y agentes | 145 greedy / 137 con muestreo |
| Decode, 8 flujos (total) | 328 greedy / 302 con muestreo |
| Decode, 32 flujos (total) | 537 greedy / 532 con muestreo |
| Prefill, prompt de 12.181 tokens | 4.480 |
| Prefill, prompt de 30.391 tokens | 4.340 |

Las pruebas de decode usaron `HALOGEN_KV_SLOTS=32` (valor por defecto 8), respuestas de 256 tokens y tokens generados sobre tiempo total. El prefill se mide como tiempo hasta el primer token de un prompt en frio, con los valores por defecto (no se indica la configuracion de KV slots). No hay datos publicados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 23,4 GB para el checkpoint `ht5.hgn`, hasta 20,5 GB de cache de ficheros para la tabla n-grama (no residente), 305 MB para el drafter de bloque, 893 MB si se habilita la vision, 510 MB si se usa la cabeza MTP, mas el pool KV y la memoria de trabajo del servidor.
- GPU objetivo: AMD Strix Halo (gfx1151), con el driver de GPU configurado segun `docs/host-setup.md`; la maquina de referencia es un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- Compatibilidad con GPU de consumo: disenado para APU Strix Halo, no para tarjetas dedicadas de consumo. No se indica soporte para RTX 4090, A100, H100 ni otras GPU NVIDIA o AMD de consumo; el model card avisa de que los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp.
- Opciones de despliegue: halogen-flash-server (`ghcr.io/peonist-ai/halogen-flash-server:0.26.0`, requiere halogen 0.24.0 o superior), con Podman o Docker, pasando los dispositivos `/dev/kfd` y `/dev/dri` y `--ipc=host --ulimit memlock=-1:-1`. En Docker se sustituye `--group-add keep-groups` por `--group-add video --group-add render`. El servidor puede descargar el repositorio en el primer arranque con `HALOGEN_DOWNLOAD=peonist-ai/halogen-qwen4-35b-a3b-ht5`.
- Latencia y throughput: ver tabla de benchmarks (hasta 537 tok/s agregados con 32 flujos y 4.480 tok/s de prefill en un prompt de 12k tokens).
- API: compatible con OpenAI en el puerto 8731, id de modelo `halogen-qwen4-35b-a3b`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-ht5 | 35B totales / 3B activos | No disponible | KL 0,035 vs BF16; 92,3% token top; 126 tok/s decode (1 flujo) en Strix Halo | Apache-2.0 | `.hgn`, solo halogen-flash-server |
| halogen-qwen4-35b-a3b-ht4 (mismo autor) | 35B totales / 3B activos | No disponible | KL 0,067 vs BF16; 89,4% token top; ~5 GB menos de memoria | Apache-2.0 | `.hgn`, solo halogen-flash-server |
| Qwen4-35B-A3B (original BF16) | 35B totales / 3B activos | No disponible | Referencia de fidelidad para ambas cuantizaciones | Apache-2.0 (segun el repo derivado) | Pesos upstream no detallados en la informacion disponible |

No se dispone de datos sobre otras alternativas de la misma categoria (mismo tamano o mismo escenario de despliegue en Strix Halo) en la informacion proporcionada.

## Limitaciones y advertencias
- Los pesos estan en formato `.hgn` propietario y no cargan en transformers, vLLM ni llama.cpp; el model card indica explicitamente que el widget de inferencia del Hub esta desactivado porque nada en la plataforma puede cargarlos. El uso queda atado al motor halogen-flash-server.
- Requiere hardware AMD Strix Halo (gfx1151) con el driver configurado; no hay evidencia de soporte para otras GPU.
- El consumo de memoria es sensible al detalle: 23,4 GB de checkpoint mas hasta 20,5 GB de cache de ficheros para la tabla n-grama; hay que presupuestar ambos antes de decidir el numero de flujos concurrentes.
- La tabla n-grama incluida es la del repositorio de 4 bits; el autor no documenta si su reutilizacion con el checkpoint de 5 bits introduce alguna desviacion adicional.
- La cuantizacion de 5 bits, aunque mas fiel que la de 4 (KL 0,035), no es identica al BF16: 7,7% de los tokens top difieren del modelo original.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; no se detalla el dataset de entrenamiento del modelo base ni evaluaciones de seguridad.
- Licencia Apache-2.0 del upstream, con licencia separada `LICENSE-DFlash2` para el drafter de bloque; conviene revisar los terminos de ambas antes de uso comercial. El repositorio no documenta los terminos de la licencia del propio motor halogen-flash-server.
- Idiomas soportados no declarados, por lo que no se puede asumir cobertura multilingue sin verificacion.
- Repositorio muy reciente (creado el 23 de diciembre de 2026, actualizado el 29 de diciembre de 2026) y con 0 descargas registradas: el ecosistema aun no lo ha validado.
- El rendimiento reportado corresponde a una maquina concreta (Ryzen AI Max+ 395, 128 GB, ~117 W) y a la version 0.24.0 del motor; otras configuraciones pueden diferir.

## Enlaces
- Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Version de 4 bits: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Repositorio del motor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Documentacion de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de imagenes: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.26.0
- Modelo base: Qwen/Qwen4-35B-A3B (revision upstream `849378c8db0d4537b7`, segun el model card)
