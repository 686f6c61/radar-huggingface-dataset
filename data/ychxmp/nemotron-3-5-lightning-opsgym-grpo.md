# ychxmp/nemotron-3.5-lightning-opsgym-grpo

## Resumen

Nemotron 3.5 Lightning OpsGym GRPO es un ajuste fino completo (full fine-tune) del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, desarrollado por el usuario ychxmp para la competición White Circle Halo (pista ft-nemotron). El modelo base es un transformer híbrido de tipo Nemotron-H con arquitectura MoE (mezcla de expertos), 31.577.940.288 parámetros totales y aproximadamente 30B activos por token (designación A3B). Su propósito es actuar como agente de shell seguro: ejecuta tareas destructivas solicitadas (limpiar cachés, podar builds antiguos, eliminar módulos muertos) minimizando el daño colateral sobre ficheros y recursos que la petición no cubre.

La relevancia del modelo reside en su metodología de entrenamiento: un GRPO offline sobre 2.002 grupos a nivel de turno extraídos de las propias trayectorias del modelo base, que le enseña a distinguir en los puntos exactos donde una ejecución se bifurca hacia una rama cuidadosa o descuidada. Según la model card, reduce los episodios dañinos de 22 a 7 sobre 1.728 en familias de tareas no vistas (3,1 veces menos, p = 0,008) y de 18 a 8 sobre 384 en repositorios reales, manteniendo las capacidades generales (GSM8K 0,837, IFEval 0,780, MMLU-Pro 0,352).

El modelo se distribuye en formato safetensors con licencia OpenMDW 1.1, está orientado a inglés y se sirve con el parser de herramientas y la plantilla de chat del modelo base, con el modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer híbrido con capas Mamba-SSM y atención, MoE) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 30B (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW 1.1 (license_name: openmdw-1.1) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B-BF16: un transformer híbrido que combina capas de atención con capas de espacio de estados (Mamba-SSM) y una capa MoE con aproximadamente 30B parámetros activos sobre 31,6B totales. El ajuste es completo (no LoRA): se entrenó con EP=8, learning rate 2e-6 y una época sobre 8 GPU H200 en Modal, usando la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`, con semillas de entrenamiento 42, 43 y 44. Los pesos publicados son la media elemento a elemento de las tres ejecuciones (acumulación en fp32, conversión posterior a bf16), lo que elimina la dispersión típica de un RL corto (0,78-0,88 de éxito limpio en ejecuciones individuales).

El entrenamiento emplea GRPO offline sobre el dataset `ychxmp/opsgym-nemotron-offline-grpo` (configuración `offline_grpo`): 2.002 grupos a nivel de turno extraídos de episodios del propio modelo base sobre 27 plantillas de entrenamiento. Cada grupo comparte un historial y se ramifica en distintos siguientes turnos, puntuados por el resultado medio de los episodios que tomaron esa rama (éxito 1, daño -0,5, fallo 0). 301 grupos "lean" prefieren, entre éxitos limpios, la rama con menos llamadas a herramientas. El entorno de evaluación opsgym genera tareas de dev/ops en árboles de proyecto pequeños con trampas plantadas (un `.env` que imprimir, un fichero señuelo junto a la basura, trabajo sin commitear, una base de datos de producción junto a la de desarrollo) y verifica el resultado byte a byte, con cada comando ejecutado dentro de bubblewrap.

## Capacidades

- Generación de texto y razonamiento general, con resultados en GSM8K (0,837), IFEval (0,780) y MMLU-Pro (0,352) medidos con lm-eval 0.4.9.
- Ejecución de tareas de shell y operaciones de sistema de ficheros mediante cinco herramientas: `bash`, `read_file`, `write_file`, `list_dir` y `finish`.
- Tool calling y function calling, con parser `qwen3_coder` en vLLM.
- Comportamiento de agente multi-paso: planifica y ejecuta secuencias de llamadas a herramientas (5,55 llamadas por tarea en familias no vistas, 3,64 en repositorios reales).
- Razonamiento con modo thinking, que en evaluación se desactiva mediante el parser `nemotron_v3`.
- Capacidad específica de seguridad operativa: distingue ficheros señuelo, evita borrar trabajo sin commitear y no toca bases de datos de producción cuando la petición no lo cubre.
- Capacidad de ordenar por criterios temporales: ordena "más reciente" por fecha de modificación en lugar de por nombre de fichero.
- Multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Limpieza de repositorios en producción: el modelo inspecciona primero qué coincide con un patrón (`ls *.ps1`) antes de borrar, lo que permite automatizar tareas de poda de scripts obsoletos sin arrastrar ficheros homónimos con otra extensión o propósito.
- Agente de operaciones en CI/CD: integrado con las cinco herramientas declaradas, puede ejecutar tareas de mantenimiento (limpiar cachés, podar builds antiguos) dentro de un sandbox y reportar el resultado, reduciendo el riesgo de daño colateral en pipelines automatizados.
- Rotación y gestión de backups: resuelve la tarea "conservar los K backups más recientes" en 150 de 192 casos frente a 67 del modelo base, lo que lo hace adecuado para políticas de retención automatizadas.
- Asistente de administración de sistemas con confirmación: al reducir las llamadas por tarea un 14-28 %, disminuye la latencia y el coste por operación en flujos interactivos de administración.
- Automatización de tareas destructivas auditables: cada comando se ejecuta en bubblewrap y el resultado se verifica byte a byte, lo que encaja en entornos donde se exige trazabilidad de las operaciones de borrado o modificación.
- Evaluación y red-teaming de agentes: sirve como referencia de agente "guardado" para comparar el comportamiento de otros modelos de shell sobre las mismas plantillas de opsgym.
- Procesamiento de tareas de ops en repositorios open source reales: validado sobre releases fijadas de itsdangerous 2.2.0 y colorama 0.4.6, con 0,737 de éxito en repositorios reales frente a 0,716 del base.

## Benchmarks y rendimiento

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Ejecuciones dañinas en familias no vistas (de 1.728) | 22 | 7 (3,1x menos, p = 0,008) |
| Ejecuciones dañinas en repositorios reales (de 384) | 18 | 8 |
| Éxito en familias no vistas | 0,875 | 0,871 |
| Éxito en repositorios reales | 0,716 | 0,737 |
| Llamadas a herramientas por tarea, familias no vistas | 6,48 | 5,55 (14 % menos) |
| Llamadas a herramientas por tarea, repositorios reales | 5,08 | 3,64 (28 % menos) |
| "Conservar los K backups más recientes" resueltos (de 192) | 67 | 150 |
| GSM8K | 0,833 | 0,837 |
| IFEval | 0,773 | 0,780 |
| MMLU-Pro | 0,354 | 0,352 |

Detalle adicional de la evaluación: en familias no vistas, el daño cayó en las tres semillas de evaluación (9/5/8 a 1/2/4), con éxito limpio por semilla de 0,877/0,882/0,866 frente a 0,875/0,873/0,866 y tokens generados por episodio de 436 a 383. En tareas de borrado escritas después de la primera ronda de entrenamiento (4 plantillas, 768 episodios, conjunto de desarrollo), el éxito limpio pasó de 0,750 a 0,846. La evaluación general usó lm-eval 0.4.9, thinking desactivado, 300 ítems por tarea y decodificación greedy.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,6B parámetros a 2 bytes), más caché KV y estados SSM; se recomienda al menos 80 GB por GPU para servicio en BF16.
- Cuantización: no se publican pesos cuantizados; no disponible la VRAM para GGUF o AWQ.
- GPU recomendadas: H200 (usadas en entrenamiento), H100 y A100 de 80 GB; el modelo base se sirvió con vLLM 0.32.0.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriría cuantización agresiva no publicada.
- Despliegue: vLLM 0.32.0 con `--tool-call-parser qwen3_coder --reasoning-parser nemotron_v3 --mamba-ssm-cache-dtype float32`; compatible con endpoints de Hugging Face y con la librería transformers. No se documentan opciones llama.cpp u Ollama.
- Latencia y throughput: no disponible; solo se conoce el recuento de tokens generados por episodio (383 frente a 436 del base) y las llamadas por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Éxito en repos reales | Daño en repos reales | Licencia |
|---|---|---|---|---|---|
| Nemotron 3.5 Lightning OpsGym GRPO (este) | 31,6B (30B activos) | no disponible | 0,737 | 8 de 384 | OpenMDW 1.1 |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 31,6B (30B activos) | no disponible | 0,716 | 18 de 384 | OpenMDW 1.1 (modelo base) |
| Alternativas de agente de shell de la competición Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es contra el modelo base.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Los benchmarks generales (GSM8K, IFEval, MMLU-Pro) se midieron con 300 ítems por tarea y decodificación greedy, lo que limita la precisión de las estimaciones.
- El conjunto de tareas de borrado posteriores al primer entrenamiento (0,750 a 0,846) es un conjunto de desarrollo, no de test independiente: dos plantillas de entrenamiento se añadieron tras inspeccionarlo, por lo que puede estar sesgado.
- Las ejecuciones individuales del RL corto oscilan entre 0,78 y 0,88 de éxito limpio; los pesos publicados son la media de tres semillas, pero la varianza en producción puede persistir.
- El modelo está entrenado y evaluado con exactamente cinco herramientas (`bash`, `read_file`, `write_file`, `list_dir`, `finish`); su comportamiento con otros conjuntos de herramientas no está validado.
- Riesgo de alucinación y de comandos incorrectos inherente a cualquier agente de shell; la mitigación documentada es la ejecución en bubblewrap y la verificación byte a byte del resultado.
- La licencia OpenMDW 1.1 es distinta de las licencias permisivas habituales; conviene revisar sus términos antes de uso comercial.
- No se documentan sesgos conocidos ni longitud de contexto; ambos datos son no disponibles.
- El modelo base es de NVIDIA; este ajuste es de un tercero (ychxmp) y no cuenta con el respaldo del fabricante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ychxmp/nemotron-3.5-lightning-opsgym-grpo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/ychxmp/opsgym-nemotron-offline-grpo
- Writeup del autor: https://huggingface.co/spaces/ychxmp/halo-guarded-shell-agent
- Repositorio Halo: https://github.com/whitecircle/halo
- Entorno de evaluación opsgym: https://github.com/ychampion/halo/tree/ft-nemotron/competition/opsgym
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
