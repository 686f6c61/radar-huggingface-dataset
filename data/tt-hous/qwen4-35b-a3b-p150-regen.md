# tt-hous/qwen4-35b-a3b-p150-regen

## Resumen

`qwen4-35b-a3b-p150-regen` es un paquete de despliegue publicado por el usuario `tt-hous` que adapta el modelo multimodal Qwen4-35B-A3B (desarrollado por el equipo Qwen) para su ejecución en hardware Tenstorrent Blackhole, concretamente en la tarjeta p150 con un único chip y 32 GB de memoria. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales a formatos de coma flotante por bloques (BFP8 y BFP4) junto con un motor de inferencia en C++20 denominado `tt-lab`, que expone una API compatible con OpenAI.

El paquete está orientado a servir un único usuario con hasta 262.144 tokens de contexto, o cuatro usuarios con 32.768 tokens cada uno, e incluye soporte de texto, imágenes, llamadas a herramientas (hasta 512 herramientas declaradas) y razonamiento explícito. Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en aceleradores Tenstorrent sin necesidad de Docker, Python, PyTorch ni TT-Metal, ya que el bundle incluye el binario del motor y sus bibliotecas de runtime.

La información disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo base; la model card remite a la ficha original de Qwen/Qwen4-35B-A3B para esos detalles. El paquete se distribuye bajo licencia Apache-2.0 y el repositorio de Hugging Face ocupa 0,0 GB porque los pesos se descargan por separado desde `tt-hous/Qwen4-35B-A3B-p150-ttq` (34,1 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen4-35B-A3B; el paquete menciona capas de atencion lineal GDN, Gated DeltaNet) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (1 usuario); 131.072 tokens (1 usuario con prefix cache); 32.768 tokens por usuario en modo 4 usuarios |
| Tipos de cuantizacion | BFP8 y BFP4 (block floating point) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos convertidos a BFP8/BFP4, descargados desde `tt-hous/Qwen4-35B-A3B-p150-ttq` (34,1 GB) |
| Hardware objetivo | Tenstorrent p150 (un chip Blackhole, 32 GB) o un chip de p300c |
| Motor de inferencia | tt-lab (C++20, firmware Blackhole embebido) |
| API | Compatible con OpenAI: `/health`, `/v1/models`, `/v1/chat/completions`, `/v1/completions` (`/v1/responses` no implementado) |
| Requisitos de sistema | Linux x86_64, driver `tenstorrent-dkms` 2.11.0 o superior, 35 GB de disco, `ffmpeg` para entrada de imagen |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura del modelo base más allá de señalar que procede de Qwen/Qwen4-35B-A3B y que incluye capas de atención lineal GDN (Gated DeltaNet). El nombre del modelo indica una arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos, pero no se proporcionan detalles sobre número de capas, dimensión de embeddings, número de expertos ni composición del dataset de entrenamiento. Tampoco se indica si hubo RLHF, DPO u otras etapas de alineamiento.

La innovación técnica destacable de este paquete es la conversión de pesos a formatos de coma flotante por bloques (BFP8 y BFP4) para ejecutarse en el chip Blackhole de Tenstorrent, junto con el motor `tt-lab`, que soporta decodificación especulativa mediante multi-token prediction (MTP) con K borradores (K de 1 a 3), prefix cache configurable, perfiles de servicio para 1 o 4 usuarios y un modo sin torre de visión (`--no-vision`). El servidor expone razonamiento en un campo separado (`reasoning_content`) y acepta `reasoning_effort` con valores `xhigh`, `high`, `low` y `off`.

## Capacidades

- Generación de texto y razonamiento explícito con niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `off`).
- Comprensión de imágenes: entrada `image_url` con datos base64, pipeline `image-text-to-text`.
- Llamadas a herramientas (tool calling / function calling) con hasta 512 herramientas declaradas.
- Razonamiento multi-paso y uso en agentes, con el razonamiento devuelto en el campo `reasoning_content`.
- Streaming de respuestas.
- Decodificación especulativa mediante multi-token prediction (MTP) con 1 a 3 borradores.
- Prefix cache para prefijos de prompt repetidos en los perfiles que lo habilitan.
- Compatibilidad con la API de OpenAI para chat completions y completions.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto en modo de un usuario, o 32.768 tokens por usuario en modo de cuatro usuarios, lo que permite mantener historiales largos y documentación de referencia en el mismo prompt.
- Asistentes con acceso a herramientas: al soportar hasta 512 herramientas declaradas y tool calling, puede integrarse en agentes que consulten APIs externas, bases de datos o servicios internos mediante function calling.
- Análisis de documentos e imágenes: la entrada `image_url` con base64 permite extraer información de capturas, diagramas o documentos escaneados combinados con texto en una misma conversación.
- Razonamiento técnico y resolución de problemas: los niveles de `reasoning_effort` (`xhigh`, `high`, `low`, `off`) permiten ajustar el coste computacional según la dificultad de la tarea, útil en pipelines de análisis y diagnóstico.
- Despliegue en entornos sin Python ni contenedores: al incluir el binario del motor y sus runtime libraries, es adecuado para entornos bare-metal o appliances donde no se quiere instalar Docker, PyTorch ni TT-Metal.
- Evaluación y prototipado en hardware Tenstorrent: el paquete permite probar un modelo MoE de 35B en una tarjeta p150 con 32 GB, con perfiles de servicio predefinidos para distintos balances de contexto y usuarios.
- Generación de código asistida: aunque no se publican benchmarks específicos de código en la información disponible, el soporte de tool calling y razonamiento lo hace apto para asistentes de programación integrados en flujos de desarrollo.

## Benchmarks y rendimiento

La model card menciona una tabla de evaluación frente al modelo base, pero el contenido disponible está truncado y no incluye los valores numéricos. Se indica que las mediciones se realizaron con `--users 1 --context 131072 --no-mtp --no-prefix-cache`, thinking activado, `reasoning_effort` en `high`, temperatura 1.0, top_p 0.95, top_k 20, presupuesto de respuesta de 120.000 tokens y una muestra por ítem. Se mencionan evaluaciones de GPQA Diamond, LiveCodeBench e IFBench, y que 20 de 703 respuestas alcanzaron el presupuesto y se contaron como incorrectas (4 en GPQA Diamond, 13 en LiveCodeBench, 3 en IFBench). Las filas se midieron en el commit `0aa9df8` del motor, no en el commit `0afe6da` incluido en el bundle.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 32 GB en un chip Blackhole (tarjeta p150 o un chip de p300c); 35 GB de disco para los pesos.
- GPU/acelerador recomendado: Tenstorrent p150 (un chip Blackhole) o un chip de p300c. No se indica compatibilidad con GPU NVIDIA o AMD.
- No cabe en GPU de consumo convencional: el paquete está diseñado exclusivamente para hardware Tenstorrent Blackhole.
- Opciones de despliegue: `tt` CLI (`tt model pull`, `tt model serve`, `tt model check`, `tt model stop`), `tt-model` (tt-model-manager 0.1.0, esquema de manifiesto 6), o ejecución directa con `bash install.sh` y `bash run.sh --port 20000`.
- Sistema operativo: Linux x86_64 con driver `tenstorrent-dkms` 2.11.0 o superior.
- Latencia y throughput: el servidor está listo entre 10 y 15 segundos después del comando con los pesos en disco; no se proporcionan cifras de tokens por segundo ni de TTFT/E2EL.
- Perfiles de servicio: 1 usuario con 262.144 tokens (sin prefix cache), 1 usuario con 131.072 tokens (prefix cache de ~115.000 tokens), 4 usuarios con 32.768 tokens cada uno (prefix cache de ~112.000 tokens), y MTP con K de 1 a 3.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen4-35b-a3b-p150-regen | 35B totales / ~3B activos (MoE) | 262.144 tokens (1 usuario) | Apache-2.0 | Hugging Face, requiere hardware Tenstorrent p150 |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos (MoE) | No disponible | No disponible | Hugging Face (modelo base) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete está ligado a hardware Tenstorrent Blackhole (p150 o p300c); no es ejecutable en GPU NVIDIA, AMD ni CPU convencional.
- El bundle no está en la lista verificada de la herramienta `tt`, por lo que es necesario pasar `--yes` a `tt model serve`.
- El perfil por defecto (262.144 tokens, 1 usuario) no tiene prefix cache porque la memoria del chip está llena, lo que implica que cada petición lee su prompt completo.
- `POST /v1/responses` no está implementado; solo se soportan `/v1/chat/completions` y `/v1/completions`.
- El modelo razona antes de responder, por lo que un `max_tokens` pequeño puede cortar la respuesta dentro del razonamiento; por defecto se permiten hasta 32.768 tokens de respuesta si no se especifica `max_tokens`.
- Los benchmarks se midieron en el commit `0aa9df8` del motor, no en el commit `0afe6da` incluido en el bundle, por lo que el rendimiento real del paquete puede diferir.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto del modelo base en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la ficha del modelo base Qwen/Qwen4-35B-A3B por si existen condiciones adicionales.
- El repositorio de Hugging Face ocupa 0,0 GB; los pesos (34,1 GB) se descargan por separado desde `tt-hous/Qwen4-35B-A3B-p150-ttq`.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/tt-hous/qwen4-35b-a3b-p150-regen
- Pesos cuantizados: https://huggingface.co/tt-hous/Qwen4-35B-A3B-p150-ttq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tt CLI: https://github.com/tenstorrent/tt-cli
