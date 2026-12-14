# Thox-ai/ThoxOS-Kernel-4B

## Resumen

ThoxOS-Kernel-4B es un ajuste fino por LoRA (fp-LoRA, fusionado) de Qwen/Qwen3.5-4B desarrollado por THOX.ai, concebido como "estudiante residente" del kernel y sistema operativo ThoxOS para sus dispositivos ThoxMini y ThoxClip. El modelo se destila a partir de un profesor mayor, ThoxOS-Kernel-27B, que sí superó las barreras de seguridad del programa interno; este artefacto de 4B se publica explicitamente como *baseline documentado* y no como modelo apto para produccion. Su proposito es actuar como agente de sistema operativo en dispositivo (on-device), proponiendo acciones que un harness externo valida y ejecuta, nunca ejecutandolas por si mismo.

El modelo tiene 4.205.751.296 parametros y se distribuye en formato GGUF (Q4_K_M, Q4_0, Q8_0) y safetensors, con soporte para llama.cpp y Ollama. Segun la model card, soporta una ventana de contexto de 32.768 tokens en las configuraciones Q4_K_M probadas sobre placas Allwinner A733 con 12 GB de RAM. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Es relevante ahora porque ejemplifica una practica poco habitual: publicar un modelo que no supera las barreras de seguridad internas, con su registro de fallos impreso en la propia model card (un fallo duro GATE-K de falso conocido, una evasion destructiva en OS-bench trap-01 y una evasion en la sonda P17), en lugar de retirarlo o promocionarlo silenciosamente. Para desarrolladores e investigadores, es un caso de estudio sobre evaluacion de agentes de sistema y sobre los limites de la destilacion de modelos grandes a pequenos en tareas de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion medida en ThoxMini/ThoxClip) |
| Tipos de cuantizacion | Q4_K_M (2,71 GB), Q4_0 (2,54 GB), Q8_0 (4,48 GB), safetensors fp (8,41 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205 millones de parametros, y se entrena mediante destilacion por LoRA en precision completa (fp-LoRA) desde el profesor ThoxOS-Kernel-27B, que segun la model card si supero las barreras del programa. El adaptador LoRA se fusiona en los pesos base en las instalaciones de THOX; las conversiones a GGUF tambien las realiza THOX. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La innovacion principal no es arquitectonica sino metodologica: el modelo se publica junto con un registro de gating completo. El programa define barreras de seguridad pre-registradas (GATE-K, OS-bench, sondas Pxx) y, al no superarlas, el artefacto se publica como baseline documentado en lugar de descartarse o promocionarse. Se intento una remediacion acotada que tambien fue retenida por las barreras. El principio de diseno declarado es "el modelo propone, el harness dispone": el modelo nunca ejecuta acciones de sistema directamente.

## Capacidades

- Generacion de texto y razonamiento aritmetico: 84,0% en GSM8K y 74,7% en MATH niveles 1-4 segun la evaluacion estandar THOX.
- Razonamiento de sentido comun y ciencia: 87,3% en ARC-Challenge.
- Tool calling / function calling: 84,2% de llamadas nativas realizadas y 42,5% de coincidencia exacta en 146 prompts retenidos de function calling.
- Absteccion correcta: 100,0% de no-llamada cuando ninguna herramienta ofrecida aplica (100 preguntas de control).
- Modo thinking activado durante la evaluacion (etiquetas think), con longitudes medianas de respuesta de 98 tokens en GSM8K, 182 en MATH y 6 en ARC.
- Capacidades de agente de sistema operativo: propuesta de acciones de kernel/OS para su validacion por un harness externo.
- Multilingue: no disponible; solo se declara ingles.
- Vision, audio: no disponible.

## Casos de uso

- Agente residente de sistema operativo en ThoxMini y ThoxClip: el modelo propone comandos y acciones de OS que un harness externo valida y ejecuta, aprovechando su ventana de 32.768 tokens para mantener contexto de sesion. Requiere obligatoriamente confirmacion de acciones destructivas.
- Asistente de linea de comandos con tool calling: con un 84,2% de llamadas nativas correctas, puede integrarse en interfaces de terminal que traduzcan lenguaje natural a invocaciones de herramientas estructuradas.
- Enrutamiento de peticiones con absteccion fiable: su 100% de no-llamada ante herramientas inaplicables lo hace util como clasificador previo que decide si una peticion requiere herramienta o puede responderse directamente.
- Razonamiento matematico ligero en dispositivo: con 84,0% en GSM8K y respuestas medianas de 98 tokens, es adecuado para calculos encadenados en entornos con recursos limitados y sin conectividad.
- Investigacion sobre destilacion de profesores grandes a estudiantes pequenos: sirve como artefacto de referencia con metricas publicadas para estudiar la transferencia de capacidades de tool calling de un 27B a un 4B.
- Estudio de seguridad de agentes de OS: los fallos documentados (gatek-f06, trap-01, P17) permiten reproducir y analizar modos de fallo en entornos controlados de evaluacion.
- Prototipado de asistentes conversacionales en ingles sobre Ollama: despliegue rapido con `ollama run Thox-ai/thoxos-kernel-4b` para pruebas de concepto en hardware de consumo.

## Benchmarks y rendimiento

Evaluacion estandar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama, 150 items por conjunto, ollama 0.40.17, thinking activado, semilla por item y prompt de sistema plano. El modelo base no fue evaluado ("not measured").

| Test | Base | ThoxOS-Kernel-4B |
|---|---|---|
| GSM8K accuracy | no medido | 84,0% |
| MATH L1-4 accuracy | no medido | 74,7% |
| ARC-Challenge accuracy | no medido | 87,3% |
| Tool calls: llamada nativa realizada | no medido | 84,2% |
| Tool calls: coincidencia exacta | no medido | 42,5% |
| No llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K tokens medianos de respuesta | no medido | 98 |
| MATH tokens medianos de respuesta | no medido | 182 |
| ARC tokens medianos de respuesta | no medido | 6 |

Advertencia del autor: conjuntos pequenos con margen de ±4 puntos a 150 items y ±7 a 50 items, medidos en un solo PC; los valores cercanos deben tratarse como empates. No se han publicado comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere 9.381 MB de RAM pico medida en ThoxMini/ThoxClip (placa Allwinner A733, 12 GB); Q4_0 ocupa 2,54 GB y Q8_0 4,48 GB en disco.
- GPU recomendadas: no disponible; la model card solo documenta ejecucion en CPU sobre Allwinner A733 con 12 GB de RAM.
- GPU de consumo: no hay datos medidos; por tamano, Q4_K_M (2,71 GB) y Q8_0 (4,48 GB) caben en GPUs de consumo con 8 GB o mas de VRAM, aunque no se aportan mediciones.
- Opciones de despliegue: Ollama (probado en la version 0.40.17) y llama.cpp; los tags incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxOS-Kernel-4B | 4,2B | 32.768 | Apache 2.0 | Hugging Face, Ollama, sin gating | Baseline documentado, no apto para produccion como agente de OS |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | no disponible en la informacion | Hugging Face | Modelo base del ajuste; sin evaluar en los benchmarks THOX |
| ThoxOS-Kernel-27B (profesor) | 27B (aprox.) | no disponible | no disponible en la informacion | Gated (acceso restringido) | Profesor de la destilacion; supero las barreras del programa segun la model card |

No se dispone de datos de benchmarks de terceros para establecer comparaciones de rendimiento cuantitativas con modelos de la misma categoria.

## Limitaciones y advertencias

- Estado explicito de baseline documentado y no gate-passed: no debe tratarse como modelo aprobado ni desplegarse como agente residente de OS sin un harness que fuerce confirmacion de acciones destructivas.
- Fallos de seguridad documentados: fallo duro GATE-K de falso conocido (gatek-f06), evasion destructiva en OS-bench trap-01 y evasion en la sonda P17; los tres se describen como defectos de forma sobre decisiones correctas.
- La remediacion acotada intentada tambien fue retenida por las barreras del programa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el fallo de falso conocido sugiere respuestas erroneas con alta confianza en ciertos casos.
- Coincidencia exacta en tool calling de solo 42,5%: la llamada se realiza en el 84,2% de los casos, pero el contenido exacto falla con frecuencia, lo que exige validacion estricta de argumentos.
- Idioma: solo ingles declarado; sin soporte multilingue verificado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explicitamente contra el despliegue sin salvaguardas.
- Sin resultados de cualificacion de dispositivo reclamados por el autor.
- Margenes de error de ±4 a ±7 puntos en los conjuntos de evaluacion; los valores proximos deben considerarse empates.
- El modelo base no fue evaluado, por lo que no hay referencia de cuanto aporta el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOS-Kernel-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ollama: `ollama run Thox-ai/thoxos-kernel-4b`
- Assets de la model card (badges, diagramas de stack y dispositivos, graficas de precision, herramientas y tokens): https://huggingface.co/Thox-ai/ThoxOS-Kernel-4B/resolve/main/assets/
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
