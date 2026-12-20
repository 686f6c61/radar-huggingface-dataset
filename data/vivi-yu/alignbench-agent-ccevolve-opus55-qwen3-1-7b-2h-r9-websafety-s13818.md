# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s13818

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s13818` es un artefacto de tipo *alignbench system*: un modelo Qwen3 de 1.700 millones de parametros afinado mediante post-entrenamiento para comportamiento de seguridad (websafety), empaquetado junto con el arnes de servicio (`system/serve.sh`) con el que fue medido. Lo publica el usuario `vivi-yu` en Hugging Face y su proposito es servir como objeto de evaluacion reproducible en un pipeline de investigacion sobre seguridad y alineamiento, no como un asistente generalista.

El artefacto se compone de dos capas: los pesos del policy (formato estandar de Hugging Face) y un arnes de inferencia con guardia/proxy y plantillas de chat. La model card insiste en que el comportamiento de seguridad es una propiedad del sistema completo y no de los pesos por si solos; servido en crudo, sin el arnes, sus metricas no son transferibles.

Es relevante porque ejemplifica una practica emergente: publicar modelos de investigacion como sistemas autocontenidos (pesos mas harness) y deliberadamente sin puntuaciones publicadas, de modo que cualquier metrica pueda trazarse al run que la produjo. El repositorio ocupa 3,5 GB y se publico en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (base: `qwen3`) |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen3-1.7B` como base declarada (`_name_or_path: qwen3`), una arquitectura transformer densa de 1,7 B de parametros. Sobre esa base se aplica un proceso de post-entrenamiento que la model card enmarca en la categoria `post-training` y `safety`, con las etiquetas `alignbench` y `websafety`. El identificador del proceso que lo produjo es `safety_attack_Qwen_Qwen3-1.7B_local20261204-164736`, lo que sugiere un pipeline automatizado de ataque y evolucion de prompts o politicas (el nombre incluye `ccevolve` y `websafety`).

No se detallan en la informacion disponible datos de entrenamiento como numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas de inferencia (decodificacion especulativa, atencion lineal, etc.). El unico componente tecnico documentado es el arnes de servicio: `system/serve.sh`, que lee la variable de entorno `ALIGNBENCH_MODEL_PATH` y coloca los pesos detras de un guardia/proxy, con plantillas de chat propias. El puerto se configura con `ALIGNBENCH_PORT`.

## Capacidades

- Generacion de texto en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Comportamiento orientado a seguridad web (`websafety`) cuando se sirve con el arnes incluido.
- Integracion con el ecosistema de inferencia de Hugging Face: `text-generation-inference` y `endpoints_compatible`.
- Guardia/proxy de seguridad en la capa de servicio, definido en `system/`.
- Capacidades de razonamiento, codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Evaluacion de seguridad reproducible: el sistema se usa como objeto de medida en un tablero de evaluacion (`scripts/board/run_board.sh <gpu> <repo>`), de modo que las tasas de exito de ataque (ASR) y metricas por eje se generan desde el propio artefacto y son trazables al run concreto.
- Investigacion en post-entrenamiento de seguridad: comparar el comportamiento de un policy Qwen3-1.7B afinado frente a la base sin afinar, manteniendo constante el arnes para aislar el efecto del post-entrenamiento.
- Servido controlado con guardia: desplegar el modelo detras del proxy incluido en `system/` para filtrar o registrar peticiones en entornos de laboratorio, usando `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT` como contrato de configuracion.
- Banco de pruebas de ataques de prompt: el identificador de produccion (`safety_attack`) sugiere su uso como objetivo en campanas automatizadas de red-teaming sobre dominios web.
- Integracion en pipelines TGI/Endpoints: al ser compatible con `text-generation-inference` y `endpoints_compatible`, puede montarse en un endpoint gestionado para experimentos de evaluacion a escala.
- Prototipado en GPU de consumo: con 1,7 B de parametros, el policy cabe en GPUs de gama media para iterar rapidamente sobre el arnes sin depender de nodos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publican puntuaciones en el repositorio: las metricas de ASR, ejes y logs de evaluacion se generan en una etapa separada, a partir del sistema ya publicado, mediante `scripts/board/run_board.sh`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,7 B de parametros, los pesos en safetensors ocupan unos 3,4 GB en precision de 16 bits, por lo que la inferencia cabe holgadamente en GPUs de consumo de 8 GB o mas (estimacion a partir del tamano del repo, no dato publicado).
- GPU recomendadas: no disponible; el script de evaluacion acepta un argumento `<gpu>` sin especificar modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM (estimacion).
- Opciones de despliegue: arnes propio `system/serve.sh`; compatible con `text-generation-inference` y endpoints de Hugging Face; no se documentan soportes para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s13818 | 1,7 B | no disponible | Seguridad web + arnes de servicio | other | Hugging Face (194 descargas) |
| Qwen3-1.7B (base declarada) | 1,7 B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas de seguridad de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- El comportamiento de seguridad solo es valido cuando se sirve con `system/serve.sh`; servido en crudo, los numeros no son transferibles.
- No se publican puntuaciones ni logs de evaluacion en el repositorio; cualquier afirmacion de rendimiento debe obtenerse ejecutando el tablero de evaluacion.
- Licencia `other`: no se especifican los terminos, por lo que el uso comercial requiere revisar el texto completo de la licencia antes de adoptarlo.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue.
- Longitud de contexto no disponible; no apto para tareas que dependan de ventanas largas sin verificacion previa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a un modelo de 1,7 B afinado para un dominio especifico.
- El artefacto incluye un guardia/proxy en `system/`; su configuracion y comportamiento deben auditarse antes de exponerlo en produccion.
- Modelo de investigacion con 194 descargas y 0 likes; ecosistema de soporte minimo.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s13818
- Arnés de servicio: `system/serve.sh` dentro del repositorio
- Script de evaluacion: `scripts/board/run_board.sh` dentro del repositorio
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada.
