# nnlnvv/revise-vln-stage2-v4-cleanbase437m

## Resumen

Revise-VLN (etapa 2, versión v4 cleanbase437m) es un conjunto de pesos publicado en Hugging Face por el usuario nnlnvv para una tarea muy concreta: navegación guiada por instrucciones en entornos 3D (Vision-Language Navigation, VLN), evaluada sobre los benchmarks VLN-CE y R2R-CE en el simulador Habitat. No es un modelo de lenguaje generalista, sino un sistema compuesto por varios módulos especializados que operan como complemento ("plug-in") sobre backbones de navegación existentes como LightNav-0.5, LightNav-0 y NaVILA.

El sistema combina dos ramas: una rama visual-semántica de mapeo incremental en línea, que reutiliza el vision tower de `google/siglip-base-patch16-224` y carga su text tower (110,3M parámetros) como componente auxiliar; y una rama puramente lingüística de replanificación, formada por un reranker K2 de 188,7M parámetros y un generador limpio derivado de FLAN-T5-Base de 247,6M parámetros. En total el repositorio ocupa 1,8 GB y declara un cómputo aproximado de ~549M parámetros (cifra del autor, no verificada en la documentación).

Su relevancia actual es acotada pero específica: demuestra que se puede mejorar la tasa de éxito de agentes de navegación instruccional en hasta 2,77 puntos porcentuales (p<1e-6) sin recurrir a un LLM en la nube, mediante cabezas ligeras de reranking y verificación entrenadas con datos de geometría y pares de instrucción, y con un módulo de reinicio universal de historial ("replan_reset") que no añade parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema modular: reranker textual K2 (188,7M) + cabezas paralelas `[NO_MATCH]` y open-set (~2,5M) + cabeza residual visual DualCam L2 (46 parámetros) + generador FLAN-T5-Base limpio (247,6M); backbone visual-texto externo congelado SigLIP base patch16-224 (text tower de 110,3M) |
| Parametros totales | ~549M en pesos del repositorio (1,8 GB); el backbone SigLIP no se incluye y se carga aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en FP32/BF16; no se documentan versiones GGUF ni INT8) |
| Idiomas soportados | No disponibles (orientado a instrucciones en inglés por VLN-CE/R2R-CE) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoints PyTorch (`*.pt`), más JSON de configuración de cabezas |

## Arquitectura y entrenamiento

Revise-VLN se articula como un plug-in de dos ramas sobre un agente de navegación existente. La rama visual-semántica construye un mapa incrementale en línea reutilizando el vision tower de SigLIP, y añade una cabeza residual de 46 parámetros (DualCam L2) que alinea la representación visual con el text tower de SigLIP mediante pérdida L2. La rama lingüística pura consta de un reranker K2 (188,7M parámetros, 702 MB) entrenado con pérdida KL pura sobre pares de instrucción y candidatos geométricos ("pair_geo_pureKL"), complementado por dos cabezas pequeñas (~2,5M parámetros) que gestionan la detección paralela de `[NO_MATCH]` y el rechazo en escenarios abiertos (open-set). El generador de respuestas es un FLAN-T5-Base "limpio" de 247,6M parámetros, sin fine-tuning destructivo sobre el checkpoint original según el manifiesto.

La innovación técnica principal es `Nav-Verify@t0` junto con `replan_reset`, descrito como reinicio universal de historial sin parámetros adicionales: cuando el verificador detecta desvío al inicio de la trayectoria, el módulo descarta el historial acumulado y replanifica usando solo la rama lingüística, un mecanismo que el autor cuantifica como mejora aditiva con significación estadística. No hay información en la documentación sobre volume de tokens de entrenamiento, composición exacta del dataset, ni uso de RLHF/DPO. El autor proporciona hashes SHA-256 de todos los checkpoints y rutas congeladas de servidor, lo que sugiere entrenamiento reproducible, pero no publica el script de entrenamiento en el contenido disponible.

## Capacidades

- Navegación guiada por instrucciones naturales en entornos 3D simulados (VLN-CE) y en fotogramas secuenciales de cámara (R2R-CE), evaluada en 11 escenas de `val_unseen` (N=1.839 episodios).
- Reranking textual de candidatos de trayectoria o de medida geométrica mediante la cabeza K2.
- Detección de desvío y rechazo en escenarios abiertos mediante cabezas `[NO_MATCH]` y open-set.
- Verificación al inicio de la trayectoria (`Nav-Verify@t0`) con reinicio de historial y replanificación en modo de lenguaje puro.
- Alineación visual-texto mediante DualCam L2 residual sobre el backbone SigLIP.
- Generación de comandos o pasos de navegación con el FLAN-T5-Base limpio.
- No incluye tool calling, function calling, agentes multi-step arbitrarios, visión general más allá del módulo de navegación, audio, ni modo pensamiento (etiquetas think) explícito.

## Casos de uso

- Robótica móvil con instrucciones en lenguaje natural: el sistema se acopla como capa de replanificación sobre un agente ya existente (por ejemplo LightNav-0.5) para corregir desvíos sin cambiar el controlador subyacente; los +1,79 pp de SR suponen un salto medible sin reentrenar el agente base.
- Investigación en Vision-Language Navigation: utilizar los pesos como punto de partida o base de comparación en el benchmark VLN-CE/R2R-CE, con resultados verificados y reproducibles (N=1.839, hashes publicados).
- Asistentes de navegación en interiores con cámara única: la rama visual-semántica construye un mapa incremental desde el vision tower de SigLIP, útil en aplicaciones donde no hay LiDAR ni mapa previo.
- Auditoría de planes de trayectoria generados por otros modelos: el reranker K2 sirve como sistema de verificación para clasificar candidatos de acción y detectar trayectorias implausibles.
- Rechazo controlado en entornos abiertos: las cabezas `[NO_MATCH]` y open-set permiten que el sistema señale "sin coincidencia fiable" en lugar de seguir una instrucción errónea, algo crítico en producción con robots.
- Inferencia sin nube: todo el cómputo del plug-in (549M) y su conocimiento residen en 1,8 GB de disco, apto para despliegues en sala con GPU de gama media y sin dependencia de un LLM remoto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `val_unseen` (11 escenas, N=1.839 episodios, mapeo en línea con 0 % de inicio) y sobre el subconjunto "Sealed 7" (N=1.173):

| Backbone | SR base | `static` (rama izquierda pura) | `replan_reset` (doble rama lingüística) | Sealed 7 (N=1.173) |
|---|---|---|---|---|
| LightNav-0.5 | 75,97 % | 77,11 % (+1,14 pp, p=0,0186) | **77,76 % (+1,79 pp, p=0,00133, SPL +1,82 pp)** | 76,47 % (+2,30 pp, p=0,00109) |
| LightNav-0 | 68,46 % | 69,44 % (+0,98 pp) | **70,53 % (+2,07 pp, p=0,00489, 8W-3T-0L)** | 68,80 % (+2,30 pp, p=0,0168) |
| NaVILA | 55,85 % | 57,48 % (+1,63 pp, p=0,00122) | **58,62 % (+2,77 pp, p<1e-6, SPL +1,96 pp)** | 58,23 % (+3,15 pp, p=0,00002) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de propósito general, por no ser aplicables a esta arquitectura especializada. Los datos de SPL y significancia estadística figuran solo para `replan_reset`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB por los pesos de Revise-VLN en FP16 (549M × 2 bytes) más la memoria del backbone visual SigLIP (text tower de 110,3M) y activaciones del simulador. Cabe en cualquier GPU con ≥4 GB de VRAM si se usa el modo más ligero.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090 (inferencia en tiempo real para simulación Habitat), A100/H100 para entrenamiento o evaluación masiva de N=1.839 episodios.
- Cabe en GPU de consumo: sí, en RTX 3060 (6-8 GB), RTX 4060/4070 (8-12 GB) y Apple Silicon vía MPS con cargador PyTorch.
- Opciones de despliegue: no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI; los pesos se cargan con PyTorch (`snapshot_download` + `model.safetensors`) e integran el simulador Habitat como entorno de ejecución.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SR `val_unseen` | Licencia | Dependencia LLM en nube |
|---|---|---|---|---|---|
| Revise-VLN (este) | ~549M (plug-in) | No disponible | +1,79 pp sobre LightNav-0.5; SR 77,76 % | Apache 2.0 | No ("zero cloud LLM") |
| LightNav-0.5 | No disponible | No disponible | 75,97 % base | No disponible | No disponible |
| LightNav-0 | No disponible | No disponible | 68,46 % base | No disponible | No disponible |
| NaVILA | No disponible | No disponible | 55,85 % base | No disponible | No disponible |

No se dispone de datos de parámetros, contexto ni licencia de LightNav y NaVILA en la información proporcionada; la comparación se limita a la tasa de éxito sobre `val_unseen` aportada por el propio autor.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un LLM ni un VLM de propósito general; no responde preguntas, no razona fuera de la tarea VLN y no se puede usar sin el entorno Habitat o un flujo equivalente de navegación.
- Resultados no reproducidos de forma independiente: las cifras (+1,79 pp, p=0,00133, etc.) proceden del propio autor y no consta validación externa; la significancia estadística se reporta solo para una comparación.
- Evaluación restringida a dos benchmarks (VLN-CE y R2R-CE) en 11 escenas; no hay evaluación en Matterport 3D completo ni en escenarios reales de robot.
- Sesgos conocidos: no disponibles en la documentación. Al operar en inglés VLN-CE, el soporte multilingüe no está demostrado y probablemente sea nulo.
- Riesgo de alucinación: no aplica en sentido clásico, pero el reranker K2 y las cabezas open-set pueden producir falsos positivos en la detección de desvío; el autor no reporta tasas de falsa alarma por separado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución; sin embargo, el backbone `google/siglip-base-patch16-224` no se redistribuye en el repo y debe obtenerse bajo sus propios términos, por lo que el uso en producción exige verificar también la licencia de SigLIP.
- Requiere el módulo de código `revise_vln` (no vinculado en la información disponible) para cargar los checkpoints `*.pt`; los archivos JSON y `.pt` no son autocontenidos sin ese código.
- Idoneidad para producción: limitada. El repo tiene 0 descargas y 0 likes, se publicó hace 9 días y las rutas del manifiesto apuntan a un servidor privado (`/data/mhw/...`), lo que sugiere que la integración de esos pesos requiere trabajo adicional.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/nnlnvv/revise-vln-stage2-v4-cleanbase437m
- Backbone visual-texto externo: https://huggingface.co/google/siglip-base-patch16-224
- Paper / blog / demo: no disponibles en la información proporcionada.
