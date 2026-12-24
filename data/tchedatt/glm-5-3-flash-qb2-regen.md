# tchedaTT/glm-5.3-flash-qb2-regen

## Resumen

`tchedaTT/glm-5.3-flash-qb2-regen` es un paquete de despliegue autocontenido que sirve el modelo GLM-5.3-Flash (de zai-org) sobre un unico Tenstorrent QuietBox 2 equipado con cuatro chips Blackhole p300c. No es un modelo entrenado desde cero, sino una distribucion de inferencia que incluye el binario servidor en C++, el firmware de los chips embebido, las librerias de runtime y los pesos ya cuantizados en formatos propietarios de Tenstorrent (`ttq` y `ttv`).

El objetivo es ofrecer una API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`) con razonamiento, tool calling, entrada de imagenes y contextos de hasta 1.048.576 tokens, sin necesidad de Python, Docker ni la pila tt-metal en el host. La arquitectura del modelo base es un transformer MoE con vision tower y decodificacion especulativa mediante el drafter DFlash2.

Resulta relevante por dos motivos: primero, demuestra un particionado hibrido de expertos enrutados entre memoria de los chips y RAM del host (aproximadamente dos tercios de los expertos residen en los chips y el resto se ejecuta en CPU), lo que permite servir un MoE grande en hardware de inferencia especializado de gama reducida; segundo, publica todo el codigo fuente (`extra_code/glm53_regen/`) y las herramientas de requantizacion, lo que lo convierte en una referencia reproducible para experimentos de inferencia en Tenstorrent. El repositorio de esta ficha ocupa 0.0 GB porque los pesos se distribuyen en un repositorio separado (`tchedaTT/GLM-5.3-Flash-QB2-ttq`, unos 183 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower (pipeline image-text-to-text) y decodificacion especulativa DFlash2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | BFP4 (expertos enrutados, redondeo ponderado por imatrix), BFP8 (atencion, experto compartido, capas densas, LM head, vision tower y drafter), BF16 (router) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `ttq` (modelo), `ttv` (vision), GGUF (tokenizer), safetensors (drafter DFlash2) |

Detalles adicionales de pesos: `glm53-flash-qb2-im.ttq` contiene los expertos enrutados en BFP4 y el resto en BFP8 salvo el router en BF16; `glm53-flash-qb2-vision.ttv` contiene la torre de vision y el merger en BFP8; `GLM-5.3-Flash-vocab.gguf` es el tokenizer; `dflash2-incoai-bfp8/` es el drafter opcional en BFP8. Los pesos se derivan de `zai-org/GLM-5.3-Flash` (FP8) en la revision eb9eb208 y de `incoai/GLM-5.3-Flash-DFlash2` en la revision 6cc6c481.

## Arquitectura y entrenamiento

El modelo subyacente es GLM-5.3-Flash, un transformer con mezcla de expertos (MoE), desarrollado por zai-org. Incluye una torre de vision que codifica imagenes en los propios chips y un merger que las proyecta al espacio del modelo de lenguaje. El entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta documentado en la informacion disponible.

La innovacion tecnica principal de este paquete no esta en el entrenamiento, sino en la inferencia. Los expertos enrutados del MoE no caben integros en la memoria de los cuatro chips: aproximadamente dos tercios permanecen en los chips y el tercio restante se aloja en RAM del host y se ejecuta en CPU cuando el router lo selecciona. Un cache por sesion sigue el enrutamiento de la conversacion. Durante el prefill, los expertos se transfieren en streaming a los chips y el trabajo se reparte entre chips y host. Adicionalmente, se usa decodificacion especulativa con el drafter DFlash2 (activa por defecto, con un +17% declarado en chat y codigo, sin perdida para generacion greedy y muestreada, y con ancho de verificacion elegido en tiempo de ejecucion). El sampleo opera sobre los 64 candidatos mas probables del dispositivo con sumas exactas del vocabulario (temperature, top_p, top_k, min_p, penalizaciones, seed y logprobs hasta 20).

La cuantizacion tambien es parte de la innovacion: los expertos enrutados se almacenan en BFP4 con redondeo ponderado por imatrix, y el paquete incluye herramientas para reproducir la conversion (`tt-lab requant`, `tools/qb2_dflash2.py convert`) y medir la divergencia KL de los pesos.

## Capacidades

- Generacion de texto y razonamiento: el parametro `reasoning_effort` controla el modo de razonamiento de GLM-5.3, devuelto en el campo `reasoning_content`.
- Tool calling: las llamadas a funciones se analizan y se devuelven en el formato estandar `tool_calls`, compatible con el cliente OpenAI.
- Entrada de imagenes en los mensajes de chat (PNG, PPM o JPEG en base64), codificadas por la torre de vision en los chips.
- Contextos de hasta 1.048.576 tokens, con caches que crecen con la conversacion.
- Cache de prefijo entre turnos: el turno siguiente reanuda desde un checkpoint en lugar de recalcular el historial.
- Decodificacion especulativa con el drafter DFlash2, activable o desactivable (`--no-spec`).
- Sampleo en dispositivo con temperature, top_p, top_k, min_p, penalizaciones, semilla y logprobs hasta 20.
- API compatible con OpenAI: `POST /v1/chat/completions` (con y sin streaming), `POST /v1/completions`, `GET /v1/models`, `GET /health`, con `prompt_tokens_details.cached_tokens` en el conteo de uso.
- Capacidades multilingues: no disponibles como dato explicito en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada de largo alcance: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto y cache de prefijo, de modo que cada turno resume desde un checkpoint y no recompone todo el historial. Es adecuado para bases de conocimiento extensas inyectadas en el prompt.
- Asistentes de codigo en entornos con requisitos de privacidad: al ser un servidor local sin dependencias de Python ni Docker y escuchar solo en 127.0.0.1 (accesible por tunel SSH), encaja en entornos donde el trafico no debe salir de la red interna, con tool calling para integrarse en pipelines de CI/CD.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite enviar capturas de pantalla, diagramas o paginas escaneadas en base64 junto con preguntas de texto, por ejemplo para extraer informacion de informes tecnicos.
- Agentes con llamadas a herramientas: la combinacion de `reasoning_effort`, `tool_calls` y contexto de 1M permite planificacion multi-paso sobre APIs externas, con logprobs hasta 20 para auditoria de decisiones.
- Evaluacion y benchmarking de hardware Tenstorrent: el paquete es una referencia reproducible completa (firmware, runtime, build con GCC 12 y SFPI 7.76.0, tests sin dispositivo) para medir rendimiento y divergencia KL de variantes cuantizadas en Blackhole p300c.
- Investigacion sobre particionado hibrido de MoE: al separar expertos entre memoria de chips y RAM del host, el bundle sirve como plataforma para estudiar estrategias de cache de enrutamiento y reparto chip/CPU en modelos MoE grandes.
- Sustitucion de endpoints OpenAI en prototipos: cualquier cliente compatible con la API de OpenAI puede apuntar a `http://127.0.0.1:20000` y obtener razonamiento, imagenes y tool calling sin cambiar el codigo de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor es la ganancia de la decodificacion especulativa DFlash2: +17% en chat y codigo respecto a ejecutar sin drafter, segun mediciones del propio paquete. El autor indica que los pesos se comparan mediante divergencia KL frente al modelo base, pero no se publican los valores numericos en la informacion disponible.

## Requisitos de hardware

- Dispositivo: un Tenstorrent QuietBox 2 con cuatro chips Blackhole p300c (configuracion 2 x p300c, 4 chips). Firmware probado 19.15.0.0 y driver del kernel 2.12.0.
- Host: Linux x86_64, 256 GB de RAM o mas (el servidor reserva aproximadamente 170 GB), CPU con AVX-512 para rendimiento maximo.
- Almacenamiento: aproximadamente 183 GB para los pesos.
- VRAM: no aplica en el sentido habitual; la memoria del modelo se reparte entre la memoria de los cuatro chips Blackhole y la RAM del host.
- Limitacion de memoria bloqueada: el servidor bloquea memoria del host, por lo que se requiere `ulimit -l unlimited`.
- Cabe en GPU de consumo: no aplica; este paquete esta dirigido exclusivamente a hardware Tenstorrent Blackhole y no soporta GPU NVIDIA, AMD ni Apple.
- Opciones de despliegue: `tt-model pull` y `tt-model serve` (tenstorrent/tt-model-manager), o ejecucion directa con `sha256sum -c SHA256SUMS` y `./run.sh --port 20000`; el binario es C++ con runtime propio embebido, sin Python, Docker ni tt-metal en el host.
- Latencia y throughput: no disponibles; el autor indica un tiempo de arranque de aproximadamente 75 segundos hasta registrar `serve: accepting requests`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tchedaTT/glm-5.3-flash-qb2-regen` | no disponible | 1.048.576 | QuietBox 2 (4 x Blackhole p300c) | Apache-2.0 | Bundle publico con pesos en repositorio separado |
| `zai-org/GLM-5.3-Flash` | no disponible | no disponible | GPU convencional | no disponible | Modelo base en FP8 publicado en Hugging Face |
| `incoai/GLM-5.3-Flash-DFlash2` | no disponible | no disponible | drafter complementario | no disponible | Publicado en Hugging Face (revision 6cc6c481) |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos base mas alla de lo indicado. Para el modelo base GLM-5.3-Flash se conoce que destaca en el propio paquete por razonamiento, tool calling y vision, pero no hay cifras comparativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware muy especifico: requiere un QuietBox 2 con cuatro chips Blackhole p300c, firmware 19.15.0.0 y driver 2.12.0. No sirve para GPU convencionales.
- Consumo de RAM del host elevado (aproximadamente 170 GB residentes y 256 GB recomendados) debido a los expertos que se ejecutan en CPU.
- Necesita `ulimit -l unlimited` porque el servidor bloquea memoria; sin ello falla el arranque.
- El servidor escucha solo en 127.0.0.1; el acceso remoto requiere tunel SSH.
- La cuantizacion BFP4/BFP8 introduce divergencia frente al modelo FP8 original; el autor publica herramientas para medir KL, pero no cifras concretas de degradacion en esta ficha.
- El repo principal de esta ficha no contiene los pesos: hay que descargar unos 183 GB del repositorio `tchedaTT/GLM-5.3-Flash-QB2-ttq` en la revision fijada 1c9ce89ae91c5c7c6100c2dc6e81ca282d00d69c.
- El modelo base puede alucinar y presenta sesgos propios de su entrenamiento; no hay informacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue fuera de los idiomas usados en el modelo base.
- La licencia Apache-2.0 cubre este paquete de despliegue; las condiciones del modelo base y del drafter deben verificarse en sus respectivas fichas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria ni reportes independientes de fallos.

## Enlaces

- Repositorio de este paquete: https://huggingface.co/tchedaTT/glm-5.3-flash-qb2-regen
- Repositorio de pesos: https://huggingface.co/tchedaTT/GLM-5.3-Flash-QB2-ttq
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Herramienta de gestion de modelos de Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Compilador SFPI: https://github.com/tenstorrent/sfpi
