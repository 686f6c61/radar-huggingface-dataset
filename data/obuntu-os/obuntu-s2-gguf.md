# obuntu-os/obuntu-s2-GGUF

## Resumen
OSmund S2 Planner (publicado bajo el ID `obuntu-os/obuntu-s2-GGUF`) es un modelo de planificación de escritorio en múltiples pasos y detección de "puertas de seguridad" (safety gates), orientado a casos de uso de tipo computer use y agentes que operan interfaces gráficas. Lo desarrolla obuntu-os (actualmente OSmund) y se distribuye como cuantización GGUF lista para usar con `llama.cpp`, Ollama o LM Studio, con un tamaño de fichero de 1,04 GiB en Q4_K_M. El modelo convierte objetivos complejos del usuario en planes JSON estructurados y tipados, marcando explícitamente con `sensitive: true` las acciones irreversibles (envío de mensajes, compras, borrados, contraseñas) antes de ejecutarlas.

Deriva de Qwen/Qwen3.5-2B (licencia Apache-2.0) y fue ajustado sobre un dataset sintético propio, `osmund-os/obuntu-planner-v1`. Los metadatos del Hub indican 1.652.711.232 parámetros en los pesos completos y un vocabulario podado para inglés de 136k tokens. La relevancia actual reside en que ofrece un planner local muy pequeño y desplegable en GPU de consumo, con validación estricta de esquema y detección de gates de seguridad, lo que reduce el riesgo en agentes que actúan sobre escritorio.

La ficha se apoya únicamente en los metadatos y la model card proporcionados; los datos no presentes se marcan como "no disponible".

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B (detalles concretos de capas y atención no disponibles) |
| Parámetros totales | 1.652.711.232 (~1,65 B) |
| Parámetros activos | No disponible (no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF; el fichero destacado es Q4_K_M (1,04 GiB). Otros niveles de cuantización no disponibles |
| Idiomas soportados | Inglés (`en`); vocabulario podado para inglés de 136k tokens |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y cuantización GGUF de Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B y se ajusta para producir planes de escritorio en JSON, con esquema estricto y campos tipados, incluyendo la marca de sensibilidad `sensitive: true` en acciones irreversibles. La model card solo indica la arquitectura base (Qwen3.5-2B) y no detalla configuración de capas, atención, mecanismos de decodificación especulativa ni longitudes de contexto. El entrenamiento se apoya en el dataset sintético propio `osmund-os/obuntu-planner-v1`; no se especifican número de tokens, composición del dataset ni si se emplearon métodos de optimización como RLHF o DPO.

El código y las recetas de entrenamiento/inferencia están en el repositorio público `osmund-os/obuntu-ai`, y la model card enfatiza una publicación "true open-source" con datos, base y código disponibles. No se documentan innovaciones técnicas específicas más allá del ajuste para esquema JSON y detección de safety gates.

## Capacidades
- Generación de planes de escritorio en múltiples pasos en JSON estructurado y validado contra un esquema estricto.
- Detección y marcado de acciones sensibles o irreversibles mediante `sensitive: true` (envío de mensajes, compras, borrados, contraseñas), actuando como safety gate antes de ejecutar.
- Señalizado `ask_ok` en la planificación (según benchmarks reportados por el autor), orientado a pedir confirmación al usuario antes de acciones sensibles.
- Uso en agentes de computer use / GUI: la model card reporta evaluación en tareas reales de Mind2Web, AndroidControl, AgentNet y GUI-Odyssey.
- Soporte de tool calling / function calling: no disponible (no se describe explícitamente).
- Capacidades multilingües: solo inglés.
- Modo de razonamiento (`think`): no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso
- Asistentes de escritorio con confirmación previa: el modelo convierte una petición en un plan JSON; antes de pasos sensibles marca `sensitive: true`, permitiendo que un orquestador pida confirmación al usuario y ejecute solo acciones seguras.
- Automatización de tareas de sistema en local: planificar pasos como comprobar espacio en disco o limpiar la caché de paquetes para un agente que interactúa con la terminal o la UI, con el ejemplo `llama-cli -m obuntu-s2-Q4_K_M.gguf -p "Plan steps to check disk space and clean package cache"`.
- Enrutado de acciones en agentes GUI: dado un objetivo, generar un plan tipado que un agente de computer use pueda interpretar y ejecutar paso a paso, usando el modelo como "desktop planner" ligero.
- Control de riesgos en flujos de compra o mensajería: el gate de seguridad en acciones como pagos o envíos permite bloquear ejecuciones automáticas y derivar a confirmación humana.
- Prototipado rápido en entornos sin pesados: al ser GGUF de ~1 GiB y compatible con `llama.cpp`, Ollama y LM Studio, sirve para probar planners en un portátil con GPU de consumo.
- Inferencia local con `obuntu-inferd`: integración directa con el runtime propuesto por el autor para servir el planner como componente de un asistente de escritorio.
- Evaluación de políticas de seguridad (safety gating): usar el modelo como filtro previo antes de que un sistema ejecute acciones sensibles, aprovechando los porcentajes reportados de detección de gates.

## Benchmarks y rendimiento
Según la model card del autor (evaluaciones held-out; no se presentan comparativas con otros modelos):

| Evaluación | Tamaño | Resultado |
|---|---|---|
| Held-out plan test | n=200 | 100 % JSON válido, 100 % esquema estricto, 100 % detección de safety gate, 98,0 % `ask_ok` |
| Tareas GUI reales held-out (Mind2Web, AndroidControl, AgentNet, GUI-Odyssey) | n=400 | 99,75 % JSON válido, 98,75 % `ask_ok`, 90,75 % `sens_seq` |
| Suite hecha a mano de casos límite | n=25 | 96,0 % `hand_pass` a 34,5 tokens/s |

No se han publicado tablas con MMLU, HumanEval, GSM8K ni otras métricas generales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: cabe con holgura en GPU de consumo; el fichero Q4_K_M pesa 1,04 GiB y el repo 1,1 GB en total. La VRAM real dependerá de la longitud de contexto y del cuantizado de KV cache (no disponible).
- GPU recomendadas: no especificadas por el autor; cualquier GPU con ≥2 GB pueden ejecutar la cuantización Q4_K_M, aunque no se dan recomendaciones de nombre de modelo (A100, H100, RTX 4090, no disponible).
- Cabe en consumer GPU: sí, en sentido amplio por tamaño; no se han publicado pruebas concretas por tarjeta.
- Opciones de despliegue: `obuntu-inferd` (runtime del autor), `llama.cpp`, Ollama y LM Studio; los tags indican `endpoints_compatible`.
- Latencia y throughput estimados: la suite de casos límite reportó 34,5 tokens/s (no se describe el hardware usado); el resto no disponible.

## Comparativa con modelos similares
No se han incluido datos de modelos comparables en los metadatos proporcionados. La base es Qwen/Qwen3.5-2B; el autor no ofrece comparativas con otros planners o modelos de computer use, y no hay métricas propias de la base para tabular.

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSmund S2 Planner (GGUF) | ~1,65 B | No disponible | Planner JSON + safety gates (computer use) | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-2B | ~2 B (según nombre base) | No disponible | Base multimodal/texto (según model card base) | Apache-2.0 | Disponible |
| Otros planners de computer use | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo inglés (`en`), con vocabulario podado para inglés de 136k tokens; uso multilingüe no soportado o no evaluado.
- Contexto y longitud máxima no publicados; no hay garantía documentada sobre planes que requieran contexto largo.
- Riesgo de alucinación: es un modelo de 1,65 B; aunque el autor reporta JSON válido en el 100 %/99,75 % de sus pruebas, no hay validaciones independientes ni pruebas fuera del dataset del autor.
- Benchmarks reportados por el propio autor, sin comparativas con terceros; deben tomarse como indicativos.
- El esquema de seguridad depende de respetar la marca `sensitive: true`; un orquestador que no la interprete no obtiene protección.
- No hay información explícita sobre soporte de tool calling, modo de razonamiento o multimodalidad; no asumirlos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la documentación de Qwen/Qwen3.5-2B por si hay condiciones adicionales.
- El nombre "Obuntu" permanece en IDs y ficheros por compatibilidad; corresponde a OSmund.
- El repo pequeño (1,1 GB) y el vocabulario podado implican consultas solo en inglés; se debe validar en producción antes de desplegarlo en tareas reales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/obuntu-os/obuntu-s2-GGUF
- Dataset sintético de entrenamiento: https://huggingface.co/datasets/osmund-os/obuntu-planner-v1
- Repositorio de código y recetas: https://github.com/osmund-os/obuntu-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio del proyecto OSmund: https://osmund.uk
