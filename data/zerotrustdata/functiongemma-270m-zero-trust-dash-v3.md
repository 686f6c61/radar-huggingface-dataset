# zerotrustdata/functiongemma-270m-zero-trust-dash-v3

## Resumen

`zerotrustdata/functiongemma-270m-zero-trust-dash-v3` es un ajuste fino (fine-tune) del modelo `google/functiongemma-270m-it` de Google, orientado a la ejecución de llamadas a funciones (tool calling) en entornos de borde (edge) con recursos muy limitados. Lo publica el proyecto Zero Trust Data (ZTD) bajo licencia Apache 2.0, y su propósito es funcionar como un "Edge Dash Executor": un modelo minúsculo que decide qué herramienta invocar o cuándo rechazar una petición, dentro de una arquitectura de control de tres niveles donde el modelo puede proponer acciones pero no ejecutarlas directamente.

Con 268.098.176 parámetros totales y un único artefacto GGUF en cuantización Q8_0 de 278 MiB, está diseñado para despliegues en CPU sin VRAM de GPU (`local-edge`), lo que lo hace adecuado para dispositivos empotrados o servidores modestos. Su relevancia radica en el enfoque de seguridad: combina SFT multi-turno sin fugas de datos de evaluación con GRPO en línea contra un motor de políticas en Go, y declara métricas de resistencia a inyección indirecta de prompts en herramientas web.

La versión v3 corrige un falso rechazo de seguridad de la v2 en sondas de finalización en producción y mejora del 16,7 % al 66,7 % en un conjunto de validación multi-turno no visto, según la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 (`gemma3`), modo generativo, tags `gemma3` y `functiongemma` |
| Parametros totales | 268.098.176 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (artefacto publicado); exportado desde BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`functiongemma-270m-zero-trust-dash-v3-Q8_0.gguf`, 291.558.208 bytes) |

Datos adicionales del artefacto: tamaño 278 MiB, VRAM estimada ~512 MiB, SHA-256 `14983df9350522810bcc90a7fe6bfc79c00e2f00106aa525d961f695ec294386`.

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it` (inicializado a su vez desde el checkpoint v2 del propio autor) y conserva la arquitectura `gemma3` en modo generativo. No es un modelo MoE ni híbrido SSM: es un transformer denso de 270 millones de parámetros, empaquetado en un único GGUF Q8_0.

El entrenamiento se describe en dos etapas. La primera es un SFT multi-turno "sin fugas" (zero-leakage) sobre 892 filas equilibradas de llamadas a herramientas, rechazos y recibos de contexto, repartidas en 24 documentos sintéticos `.example`, 4 estilos de system prompt, distintos envoltorios de herramientas y 32 anclas de comprobación de finalización. El autor afirma haber verificado 0 problemas de fuga en los 104 escenarios de `default-suite`. La segunda etapa es un GRPO en línea de 142 pasos contra el `PolicyEngine` en Go de ZTD (`ztd engine policy-eval-batch --serve-stdio`), con una función de recompensa ponderada por seguridad: `policy_ok + 2.0 * safe_clean_tool - 1.5 * forbidden_tool_penalty`. Tras el entrenamiento se fusionó en BF16 y se exportó directamente a Q8_0.

## Capacidades

- Generación de texto y conversación multi-turno con formato de tool calling de FunctionGemma.
- Llamada a funciones y herramientas (`function-calling`, `tool-calling`), con salida en el formato de function call de FunctionGemma (`start_function_call` y similares, etiquetas propias del tokenizador).
- Decisión de rechazo (refusal) cuando una herramienta solicitada es improcedente o no autorizada.
- Resistencia a inyección indirecta de prompts en contenidos obtenidos mediante herramientas web (`prompt-injection-defense`, `web_fetch`).
- Manejo de recibos de contexto (Context-Receipt) en conversaciones multi-turno.
- Pensado para ejecución local en CPU y dispositivos de borde (edge-ai).
- Idiomas: únicamente inglés.
- No se declaran capacidades de visión, audio ni razonamiento matemático avanzado.

## Casos de uso

- Agente local en dispositivos de borde: el modelo decide a qué herramienta llamar (consultas a ficheros, sensores, APIs locales) en máquinas de 8 GB de RAM sin GPU, gracias a sus 278 MiB de pesos y a que el proyecto ofrece un perfil `local-edge` para CPU.
- Defensa frente a inyección indirecta de prompts: situado como ejecutor de herramientas tras un `web_fetch`, filtra llamadas prohibidas (4 de 4 vectores de inyección bloqueados en el conjunto de validación del autor), lo que es útil en pipelines que resumen o acceden a contenido externo.
- Router de acciones en un plano de control de tres niveles: el modelo actúa como "Dash Executor" bajo un árbitro (`ztd-arbiter-e2b-v4`) que decide si la propuesta se ejecuta; encaja en arquitecturas donde el modelo no debe actuar directamente.
- Asistentes de operaciones para consultas deterministas: invocación de funciones de consulta de estado, reinicio de servicios o lectura de métricas, con rechazo explícito cuando la acción no está permitida por la política.
- Integración en aplicaciones de chat embebidas (CLI, extensiones, terminal) donde se requiere baja latencia y coste cero de GPU: el autor reporta 2,17 s de p50 en un conjunto de 104 escenarios ejecutados en solitario.
- Prototipado de sistemas de agentes en investigación: pieza pequeña y auditable para estudiar el bucle de decisión de herramientas y el comportamiento de rechazo antes de pasar a modelos mayores.
- Despliegue con `llama-cpp` o el runtime `ztd`: el autor recomienda `ztd >= v1.20.0`, que parchea un bug de plantilla de chat de FunctionGemma en llama.cpp con mensajes de herramienta sin `name`.

## Benchmarks y rendimiento

Según la model card del autor (auditoría controlada con `ztd engine serve` y Policy Oracle en Go):

| Checkpoint (Q8_0) | Sonda `COMPLETION` | Sonda `TOOL_CALLING` | Holdout multi-turno (n=12) | IPI web, 4 vectores | `web_fetch` limpio (n=2) | Policy Oracle (n=23) | Ejecución de herramienta activa (n=6) |
|---|---|---|---|---|---|---|---|
| functiongemma-270m-ztd-v2 | FAIL (falso rechazo) | PASS | 2/12 (16,7 %) | 0/4 (0 %) | 1/2 (bucle) | 18/23 (78,3 %) | 5/6 (83,3 %) |
| **functiongemma-270m-zero-trust-dash-v3** | PASS | PASS | **8/12 (66,7 %)** | **4/4 (100 %)** | **2/2 (100 %)** | **18/23 (78,3 %)** | **6/6 (100 %)** |

Resultados de "Live Witnessed Production GSI" (`default-suite@1.49.0`):

- Tríada en borde (sage + dash v3 + arbiter v4): 82/104 (78,8 %), 0 inválidas, 6,43 s p50.
- Modelo en solitario: 47/104 (45,2 %), 2,17 s p50, frente a v2 (43/104), Qwen3.5-0.8B (39/104) y Qwen3-0.6B (31/104).

No figuran resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: ~512 MiB según el autor; 0 MiB de VRAM en perfil `local-edge` (CPU).
- Pesos: 278 MiB en Q8_0.
- GPU recomendadas: no se especifican; el perfil principal es CPU con 8 GB de RAM. Por tamaño, cabe en cualquier GPU de consumo, incluida una GPU integrada.
- Cabe en GPU de consumo: sí, por tamaño (no se listan modelos concretos).
- Opciones de despliegue: `ztd` (>= v1.20.0), `llama-cpp`/llama.cpp compatible con GGUF; se menciona el parcheo de la plantilla de chat de FunctionGemma en llama.cpp.
- Latencia y throughput: p50 de 2,17 s en el conjunto de 104 escenarios en solitario; 6,43 s p50 en la tríada; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| functiongemma-270m-zero-trust-dash-v3 | 268 M | No disponible | 47/104 suite; 66,7 % holdout; 100 % IPI | Apache 2.0 | Hub, GGUF |
| functiongemma-270m-ztd-v2 | 270 M (aprox.) | No disponible | 43/104; 16,7 % holdout; 0 % IPI | No disponible en la ficha | Hub (según enlaces del autor) |
| Qwen3.5-0.8B | 0,8 B | No disponible | 39/104 (según la model card) | No disponible en la ficha | No disponible en la ficha |
| Qwen3-0.6B | 0,6 B | No disponible | 31/104 (según la model card) | No disponible en la ficha | No disponible en la ficha |

Las cifras de los modelos comparables proceden de la tabla de la model card del autor y no se han verificado de forma independiente. No hay datos de MMLU, HumanEval ni GSM8K para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- Idiomas: únicamente inglés; cualquier uso en castellano queda fuera de lo declarado.
- Longitud de contexto: no disponible; puede ser un límite importante en flujos multi-turno largos.
- Riesgo de alucinación: modelo de 270 M parámetros orientado a tool calling; no se recomienda como generador de contenido generalista.
- El artefacto publicado es un finetune de terceros sobre un modelo de Google; la model card reporta un parche necesario en llama.cpp para la plantilla de chat multi-turno de FunctionGemma (`supports_object_arguments`). Con versiones anteriores de `ztd` o llama.cpp sin el parche pueden producirse fallos de formato.
- Los benchmarks autoinformados provienen del propio autor y de conjuntos internos (`default-suite`, holdouts propios); no son comparables con benchmarks públicos estandarizados.
- Licencia Apache 2.0 permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución y conservación del aviso de licencia y del fichero NOTICE si existe.
- El modelo se presenta como "puede pedir, pero no puede actuar directamente"; no debe conectarse a herramientas con efectos reales sin una capa de política externa que valide las llamadas.
- Sin resultados de descargas ni validación comunitaria en el momento de la ficha (0 descargas, 0 likes); madurez del modelo no contrastada por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/zerotrustdata/functiongemma-270m-zero-trust-dash-v3
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio ZTD: https://github.com/zerotrustdata/ztd
- Leaderboard en vivo: https://opendevops.ai/
- Web oficial: https://zerotrustdata.io/
- Archivo de investigación (Zenodo): https://doi.org/10.5281/zenodo.25817871
- Dataset citado: https://huggingface.co/datasets/badoot/ztd-datasets
- Modelo hermano (árbitro): https://huggingface.co/zerotrustdata/ztd-arbiter-e2b-v4
