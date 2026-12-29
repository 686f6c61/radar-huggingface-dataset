# RLinf/RUA-R1

## Resumen
RUA-R1 es un agente generalista de uso de robots («Robot-Use Agent») desarrollado por RLinf y postentrenado a partir de Qwen/Qwen3.8-27B. Se entrena exclusivamente mediante aprendizaje por refuerzo online a gran escala sobre simuladores heterogéneos, sin demostraciones de robots ni ajuste supervisado (SFT). El modelo resuelve el problema de la generalización física en manipulación robótica: aprender habilidades de control desde percepción visual y lenguaje sin datos de trayectorias humanas.

Su relevancia radica en que obtiene un 57,3 % de media en nueve benchmarks de robótica con pesos abiertos, frente al 19,7 % de su base sin ajustar, y logra transferencia zero-shot a cuatro plataformas físicas. El entrenamiento abarca 13.890 escenarios interactivos, 7 simuladores, 5 stacks de simulación y 10 morfologías de robot, e integra el arnés RUA-Harness, el algoritmo DAGPO y la infraestructura RUA-Infra.

Es un modelo multimodal de 27.356.728.560 parámetros (no MoE), con pesos en safetensors (54,7 GB en el repositorio), licencia Apache 2.0 y soporte únicamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje-acción) basado en Qwen/Qwen3.8-27B; no MoE |
| Parámetros totales | 27.356.728.560 (~27,4 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el presupuesto de test-time evaluado llega a 128k tokens / 100 turnos |
| Tipos de cuantización | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento
RUA-R1 parte de Qwen/Qwen3.8-27B y se postentrena con RL online asíncrono puro (DAGPO, Decoupled Asynchronous Group Policy Optimization) durante 200 pasos totales: 65 en la etapa 1 (5 simuladores) y 135 en la etapa 2 (7 simuladores). No hay SFT ni demostraciones. El algoritmo desacopla ratios de tres políticas para estabilizar la optimización multi-turno asíncrona, equilibra cuotas de batch entre simuladores y dentro de cada simulador, y la infraestructura RUA-Infra gestiona colocación híbrida de GPU, liberación temprana de slots por episodio y backpressure con variación de 20× en la duración de episodios.

El arnés RUA-Harness unifica percepción RGB-D calibrada (`view_env`, `segment`, `back_project`), coordenadas canónicas de base de montaje, TCP de agarre en la almohadilla interior, chunking de acciones no bloqueante (`execute_actions`, K_max = 4) y compactación dinámica de contexto para robots de uno y dos brazos. El entrenamiento cubre LIBERO, RoboLab-120, ManiSkill 3, Meta-World, ArkPaint, RoboTwin 2.0 y RoboDojo; la evaluación abarca 9 benchmarks, 8 simuladores y 11 morfologías.

## Capacidades
- Manipulación robótica visual-lenguaje-acción en entornos simulados y físicos, con brazos simples y duales.
- Percepción 3D calibrada RGB-D: segmentación, retroproyección y estimación de poses de agarre.
- Ejecución de acciones por chunks con K_max = 4, con reintentos de esquema inferiores al 0,1 %.
- Razonamiento multi-turno con compactación de contexto y presupuestos de test-time escalables (hasta 128k tokens / 100 turnos).
- Recuperación de errores en bucle cerrado y estrategias emergentes de agarre lateral horizontal sin rotación.
- Mantiene capacidades generales del VLM base: multimodalidad, espacial, matemáticas y código (81,96 % de media en 7 benchmarks, frente a 81,82 % del base).
- Tool calling y function calling: no documentado explícitamente en la información disponible.
- Multilingüe: solo inglés.

## Casos de uso
- Automatización de almacenes con brazos duales: el modelo planifica y ejecuta agarres y colocaciones desde observaciones RGB-D, con chunking de K_max = 4 y recuperación en bucle cerrado ante fallos de agarre.
- Robótica de laboratorio con Franka FR3 (simple o dual): despliegue zero-shot desde simulación sin conjuntos de demostraciones, con una tasa de éxito real del 82,0 % (41/50) y tiempo medio de 64,9 s.
- Inspección y pintura en ArkPaint o Meta-World: reutiliza políticas entrenadas en simuladores heterogéneos para tareas de precisión con perturbaciones de cámara y objeto.
- Benchmarking de investigación en embodied AI: sirve como referencia de pesos abiertos (57,3 % en 9 benchmarks) para comparar políticas VLA y evaluar transferencia OOD en LIBERO-PRO y RoboUniverse.
- Control bimanual con ARX X5 y YAM: el arnés resuelve coordenadas de montaje y TCP de agarre para morfologías de uno y dos brazos sin retraining.
- Generación de trayectorias sintéticas para entrenar otros modelos: las políticas con RL permiten producir episodios exitosos en simulador que alimenten pipelines de destilación o evaluación.
- Asistencia multimodal general en inglés: conserva el 81,96 % del base en razonamiento matemático, espacial y de código, por lo que puede usarse como VLM combinado con el módulo robótico.

## Benchmarks y rendimiento

| Benchmark | RUA-R1 (etapa 2) | RUA-R1 Stage1 | Qwen3.8-27B base (mismo arnés) | Lento 1.0 (trajectory-supervised) |
|---|---|---|---|---|
| Media 9 benchmarks (%) | 57,3 | 52,2 | 19,7 | 43,5 |
| LIBERO-PRO (%) | 83,8 | 73,2 | no disponible | no disponible |
| RoboUniverse (%) | 26,5 | 24,0 | no disponible | no disponible |
| LIBERO in-domain (%) | 89,0 | no disponible | no disponible | no disponible |

Datos adicionales reportados: transferencia zero-shot a LIBERO-PRO con −5,2 pp respecto a dominio frente a −43,6 pp de π0.5; AgileX Piper bimanual no visto 17,0 %; media en 7 benchmarks generales 81,96 % (base 81,82 %, Lento 1.0 79,23 %); éxito real en robot físico 82,0 % (40/50 para GPT-6 Astra, 80,0 %, con 3,0×–5,6× de aceleración); coste de tokens por episodio en LIBERO-PRO reducido 3,0× (40,8k → 13,8k, 498 tokens/turno). Aumentar el presupuesto de test-time de 64k/40 turnos a 128k/100 añade +9,8 pp en LIBERO-PRO y +10,0 pp en RoboLab-120.

## Requisitos de hardware
- Inferencia en BF16: ~55 GB de pesos más KV cache; requiere GPU de 80 GB (A100 80 GB, H100 80 GB) o repartir en varias GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; necesitaría cuantización a 4 bits no publicada en la información disponible.
- Despliegue: transformers (librería declarada); otros servidores como vLLM, TGI u Ollama no están confirmados para esta pipeline de robótica.
- Entrenamiento: RUA-Infra coordina placement híbrido de GPU y soporta episodios de duración con variación 20×; requisitos exactos de VRAM para RL no disponibles.
- Latencia: 64,9 s de media por tarea real frente a 232,0 s del punto de comparación; throughput de tokens por episodio reducido a 498 tokens/turno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUA-R1 | 27,4 B | hasta 128k en test-time | 57,3 % media 9 benchmarks; 82,0 % real | Apache 2.0 | Hugging Face (RLinf/RUA-R1) |
| Qwen3.8-27B (base) | ~27,4 B | no disponible | 19,7 % con mismo arnés | no disponible aquí | Hugging Face (Qwen) |
| Lento 1.0 | no disponible | no disponible | 43,5 % media 9 benchmarks | no disponible | no disponible |
| π0.5 (VLA especialista) | no disponible | no disponible | caída OOD −43,6 pp vs. −5,2 pp de RUA-R1 | no disponible | no disponible |
| GPT-6 Astra | no disponible | no disponible | 80,0 % real (40/50) | propietaria | API propietaria |

## Limitaciones y advertencias
- Solo entrenado y evaluado en inglés; no hay datos de soporte multilingüe.
- Riesgo de alucinación en planificación de acciones fuera de las distribuciones de los simuladores; la recuperación de errores se limita a perturbaciones vistas o cercanas.
- Rendimiento en dominios estrictamente no vistos sigue siendo bajo (26,5 % en RoboUniverse; 17,0 % en bimanual AgileX Piper), aunque mejora monótonamente con el currículo.
- Alta necesidad de VRAM (~55 GB en BF16) para uso directo; cuantizaciones ligeras no publicadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de Qwen3.8-27B subyacente y del arnés RLinf.
- Requiere software de simulación y el arnés RUA-Harness (view_env, segment, back_project, execute_actions) para funcionar correctamente; no es un VLM genérico autónomo sin herramientas.
- Los benchmarks reportados provienen del autor; no hay replicaciones independientes en la información disponible.
- No se documentan tool calling, visión general fuera de robótica ni soporte de audio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RLinf/RUA-R1
- Checkpoint etapa 1: https://huggingface.co/RLinf/RUA-R1-Stage1
- Colección: https://huggingface.co/collections/RLinf/rua-r1-6b2cfa2f56c128bcc099da37
- Página del proyecto: https://rua-r1.github.io
- Paper (arXiv:2612.41437): https://arxiv.org/abs/2612.41437
- Código RLinf: https://github.com/RLinf/RLinf/tree/reproduce/rua-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
