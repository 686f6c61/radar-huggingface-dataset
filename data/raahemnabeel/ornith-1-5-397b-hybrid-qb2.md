# raahemnabeel/ornith-1.5-397b-hybrid-qb2

## Resumen

Ornith-1.5-397B Hybrid QB2 es un paquete de despliegue (no un modelo entrenado desde cero) publicado por el usuario raahemnabeel que sirve el modelo ornith-ai/Ornith-1.5-397B-FP8 sobre hardware Tenstorrent p300x2 (dos QB2). El modelo base es un Qwen3.5-MoE de 397.000 millones de parametros con 60 capas, 512 expertos por capa y top-10, que combina atencion lineal gated-delta-net con atencion completa cada cuatro capas. El paquete implementa una superposicion hibrida MoE: los 255 expertos mas usados de cada capa residen en el dispositivo en bfp4, la CPU calcula el resto desde copias int4 con AVX-512 y los expertos recientemente fallados se copian por PCIe a 32 ranuras libres por capa.

La relevancia de esta ficha es que el modelo completo no cabe en la DRAM de los cuatro dies del QB2, por lo que el paquete resuelve el problema de servir un MoE de 397B en hardware de borde con un esquema de offload hibrido y decodificacion especulativa (DFlash, 3 borradores por pasada). El contexto maximo es de 131.072 tokens y la licencia es MIT. El repositorio ocupa 8,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE Qwen3.5-MoE: 60 capas x 512 expertos, top-10; atencion lineal gated-delta-net con atencion completa cada 4 capas |
| Parametros totales | 397B (modelo base) |
| Parametros activos | no disponible (top-10 de 512 expertos por capa; no se indica el numero exacto de parametros activos) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (checkpoint base), int4 (biblioteca de expertos en host), bfp4 (expertos en dispositivo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint FP8 de 397 GB) + imagenes de dispositivo y copias int4 generadas en el primer arranque |
| Hardware objetivo | Tenstorrent p300x2 (dos QB2, cuatro dies) |
| Drafter especulativo | ornith-ai/Ornith-1.5-397B-DFlash (2,5 GB) |
| Perfiles de servicio | p300x2-128k (por defecto) y p300x2-128k-lowmem |
| max_num_seqs | 1 |
| API | OpenAI-compatible en http://127.0.0.1:20000/v1 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5-MoE: 60 capas con 512 expertos por capa y enrutamiento top-10, con atencion lineal gated-delta-net y atencion completa aplicada cada cuarta capa. Esta combinacion busca reducir el coste de atencion en contextos largos (hasta 131.072 tokens) manteniendo la capacidad de recuperacion de informacion de la atencion completa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion del paquete es el esquema de ejecucion hibrida MoE. Como los 397B parametros no caben en la DRAM de los cuatro dies del QB2, cada capa mantiene en dispositivo sus 255 expertos mas usados en bfp4, mientras la CPU calcula los expertos restantes desde copias int4 con AVX-512 en paralelo. Los expertos que fallan recientemente se copian por PCIe a 32 ranuras libres por capa. La decodificacion es especulativa con DFlash (3 borradores por pasada) tanto para peticiones greedy como muestreadas, con muestreo especulativo exacto que respeta la distribucion solicitada. El primer arranque compila kernels y construye la biblioteca int4 (unos 20 minutos en 16 hilos) y las copias en formato de dispositivo (unos 11 minutos); los arranques posteriores tardan unos 15 minutos.

## Capacidades

- Generacion de texto, razonamiento y codigo en un unico QB2.
- Tool calling habilitado mediante el parser qwen3_xml: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Salida de razonamiento separada del contenido mediante el parser qwen3 (el texto de pensamiento llega en `reasoning`, aparte de `content`).
- Decodificacion especulativa exacta para peticiones greedy y muestreadas (temperature, top_k, top_p, seed).
- Ventana de contexto de 131.072 tokens.
- API compatible con OpenAI: chat completions, completions y `/v1/models`.
- Atencion concurrente limitada a una peticion a la vez (max_num_seqs 1).
- Capacidades multilingues: no disponible.

## Casos de uso

- Chat de un solo usuario con razonamiento y codigo: el perfil por defecto permite sesiones de hasta 128K tokens con decodificacion especulativa, adecuado para asistencia interactiva de un desarrollador en una estacion de trabajo con p300x2.
- Agentes con tool calling: el parser qwen3_xml devuelve `tool_calls` estructurados, lo que permite integrar el modelo en flujos de agente que invocan funciones externas (busqueda, ejecucion de codigo, consultas a APIs) en entornos de evaluacion o desarrollo.
- Analisis de documentos largos: con 131.072 tokens de contexto se pueden procesar informes, contratos o bases de codigo completas en una sola pasada, separando el razonamiento del resultado final mediante el parser qwen3.
- Generacion de codigo asistida en local: el modelo puede resolver tareas de programacion en un equipo con hardware Tenstorrent, sin depender de APIs en la nube, util en entornos con requisitos de privacidad.
- Evaluacion de modelos MoE de gran escala: el paquete sirve como banco de pruebas para estudiar el rendimiento del offload hibrido CPU-dispositivo y del muestreo especulativo exacto en hardware de borde.
- Prototipado de servidores OpenAI-compatible: al exponer `/v1/chat/completions` y `/v1/models`, se puede conectar a clientes existentes (SDKs de OpenAI, frameworks de agentes) para validar integraciones antes de pasar a produccion.
- Investigacion sobre decodificacion especulativa: el uso de DFlash con 3 borradores por pasada y muestreo especulativo exacto permite medir tasas de aceptacion y latencia en cargas greedy y muestreadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 (dos QB2, cuatro dies). No es ejecutable en GPU convencionales.
- CPU host con AVX-512 obligatoria (kernel de expertos en host); medido en un Ryzen 7 9700X de 8 nucleos con DDR5 de 2 canales. El ancho de banda de memoria host limita la mitad CPU de cada token.
- RAM host libre: ~210 GB para el perfil `p300x2-128k` (biblioteca int4 residente, copias en formato de dispositivo fijadas y snapshots de cache de prefijo) y ~135 GB para `p300x2-128k-lowmem` (solo biblioteca int4).
- Disco: ~900 GB (checkpoint FP8 de 397 GB, drafter de 2,5 GB, biblioteca int4 de 141 GB, copias en formato de dispositivo de 51 GB e imagenes de dispositivo de ~300 GB).
- Despliegue: `tt serve raahemnabeel/ornith-1.5-397b-hybrid-qb2` (Tenstorrent CLI) o `tt-model serve raahemnabeel/ornith-1.5-397b-hybrid-qb2`, con Docker y el plugin vLLM de Tenstorrent; paquete generado con tt-model-manager 0.1.0 (esquema de manifiesto 5.1).
- Arranque: la primera compilacion de kernels tarda varios minutos; el primer arranque completo incluye la construccion de la biblioteca int4 (~20 min) y de las copias de dispositivo (~11 min); los arranques posteriores tardan unos 15 minutos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ornith-1.5-397b-hybrid-qb2 (este paquete) | 397B (MoE, top-10) | 131.072 | Tenstorrent p300x2 | MIT | Hugging Face, 0 descargas |
| ornith-ai/Ornith-1.5-397B-FP8 (base) | 397B (MoE, top-10) | no disponible | GPU de gran memoria (checkpoint FP8 de 397 GB) | no disponible | Hugging Face |
| ornith-ai/Ornith-1.5-397B-DFlash (drafter) | no disponible | no disponible | complemento del drafter | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no cabe en la DRAM del QB2: depende de offload a CPU y de copias por PCIe, por lo que el rendimiento esta acotado por el ancho de banda de memoria host y del bus PCIe.
- Solo una peticion concurrente (max_num_seqs 1); no es adecuado para servidores multiusuario.
- Requiere hardware Tenstorrent p300x2 y CPU con AVX-512; no hay soporte para GPU convencionales en este paquete.
- El perfil por defecto exige ~210 GB de RAM host libre; si no se cumple, el servidor se niega a arrancar salvo con `HYB_RAM_CHECK=warn`, que provoca paginacion de expertos y una decodificacion varias veces mas lenta.
- El primer arranque implica compilacion de kernels y construccion de artefactos (biblioteca int4, copias de dispositivo, imagenes) con tiempos de decenas de minutos y ~900 GB de disco.
- Riesgo de alucinacion: no se han publicado evaluaciones ni datos de seguridad en la informacion disponible.
- Sesgos conocidos e idiomas soportados: no disponible.
- Licencia MIT declarada en el paquete; no se especifica la licencia del modelo base ornith-ai/Ornith-1.5-397B-FP8, por lo que conviene verificarla antes de uso comercial.
- El paquete no registra descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/raahemnabeel/ornith-1.5-397b-hybrid-qb2
- Modelo base FP8: https://huggingface.co/ornith-ai/Ornith-1.5-397B-FP8
- Drafter especulativo DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-397B-DFlash
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
