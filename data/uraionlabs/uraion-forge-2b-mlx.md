# UraionLabs/uraion-forge-2b-mlx

## Resumen

Uraion Forge 2B MLX es la release oficial para Apple Silicon del modelo Uraion Forge 2B, desarrollado por Uraion Labs. Se trata de un ajuste fino del modelo base openbmb/MiniCPM5-2B, empaquetado y optimizado para el framework MLX de Apple, lo que permite su ejecución nativa sobre la GPU integrada (Metal) de los procesadores M1, M2, M3, M4, M5 y M6. El modelo está orientado a razonamiento agéntico, tool calling determinista y generación de código en entornos de borde (edge AI).

Con 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) y una ventana de contexto declarada de 16k tokens, ampliable a 131k mediante RoPE, el modelo busca resolver el problema de ejecutar agentes autónomos locales en MacBooks sin depender de la nube, aprovechando la arquitectura de memoria unificada de Apple Silicon para eliminar la latencia de transferencia por PCIe. La model card declara velocidades de generación de 90-120+ tokens por segundo y una fiabilidad de tool calling del 90,5% en su suite de confirmación primaria.

La relevancia actual del modelo reside en su enfoque en eficiencia energética y despliegue local: con cuantización de 4 bits ocupa aproximadamente 1,2 GB de RAM, lo que lo hace viable en Macs con 8 GB de memoria. Su licencia Apache 2.0 facilita el uso comercial, aunque el soporte de idiomas se limita al inglés según los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de MiniCPM5-2B), empaquetado para MLX |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16k tokens nativos; hasta 131k con RoPE |
| Tipos de cuantizacion | 4 bits (~1,2 GB), 8 bits (~2,3 GB), bfloat16 (~4,6 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); no se mencionan GGUF ni otros formatos |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del base openbmb/MiniCPM5-2B, un transformer denso de aproximadamente 2,5 mil millones de parámetros. La release MLX conserva la arquitectura del modelo base y añade el empaquetado nativo para el framework MLX de Apple, lo que permite ejecutar los pesos directamente sobre Metal con memoria unificada. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente se indica que el ajuste está orientado a razonamiento, agentes, function calling y generación de código.

La innovación técnica destacable no está en la arquitectura del transformer en sí, sino en el entorno de ejecución: el uso de la Unified Memory Architecture de Apple Silicon mantiene pesos, caché KV y tensores de activación en memoria compartida de alta velocidad (hasta 800+ GB/s según la model card), eliminando copias y serialización por PCIe. El modelo emplea un formato de prompt con etiquetas `im_start`/`im_end` y está entrenado para emitir llamadas a herramientas como bloques JSON, así como para pedir aclaraciones cuando falta un parámetro. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento encadenado (chain of thought) y modo de pensamiento, con etiquetas think según la model card.
- Tool calling y function calling determinista: emisión de llamadas en bloques JSON, manejo de conflictos de concurrencia (por ejemplo, 409 Conflict) y retrocesos con reintentos.
- Comportamiento agéntico: ejecución de flujos multi-paso y solicitud de aclaración con interrogante cuando falta un parámetro.
- Generación de código, con ejemplos orientados a kernels MLX en Python y computación cuantitativa.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistencia de código local en MacBook: el modelo genera kernels MLX y scripts de análisis cuantitativo directamente en el portátil, sin conexión a la nube, aprovechando los 90-120+ tokens/s declarados para una experiencia interactiva.
- Agentes autónomos de escritorio: integración en flujos que invocan APIs externas mediante tool calling, con gestión de errores y reintentos, adecuado por su fiabilidad declarada del 90,5% en la suite primaria de herramientas.
- Automatización de operaciones financieras: consulta de métricas como volume_vwap o cálculo de medias móviles exponenciales en streaming, un dominio presente en los ejemplos de la model card.
- Copiloto de desarrollo en entornos con restricciones de privacidad: al ejecutarse localmente con licencia Apache 2.0 y cuantización de 4 bits (~1,2 GB), permite desplegar asistencia de código en equipos con 8 GB de RAM sin enviar datos a terceros.
- Prototipado rápido de agentes en investigación: la ventana de 16k tokens (131k con RoPE) permite mantener conversaciones multi-turno con contexto amplio para experimentar con razonamiento y planificación.
- Despliegue en dispositivos de borde con batería: su eficiencia energética declarada lo hace apto para ejecutar flujos agénticos continuos sin conexión eléctrica en MacBook Air o Pro.
- Enrutamiento y aclaración de intenciones en pipelines: el modelo está entrenado para pedir aclaraciones cuando faltan parámetros, lo que resulta útil como primera capa de un sistema de agentes que debe evitar alucinaciones en llamadas a herramientas.

## Benchmarks y rendimiento

Datos declarados en la model card (suite de confirmación sellada de 41 tareas: 21 flujos de herramientas y 20 tareas de código en 6 entornos):

| Evaluación | Dominio | Tasa de éxito | Éxito / Total | Turnos truncados | Latencia |
|---|---|---:|---:|---:|---:|
| Confirmación agéntica de herramientas (primaria) | Flujos de herramientas | 90,5% | 19 / 21 | 2 / 21 | 2.043 s |
| Confirmación agéntica de herramientas (secundaria) | Flujos de herramientas | 61,9% | 13 / 21 | 0 / 21 | 273 s |
| Generación de código concisa (secundaria) | Código directo | 35,0% | 7 / 20 | 2 / 20 | 368 s |
| Codificación con pensamiento sin restricciones (primaria) | Código directo | 15,0% | 3 / 20 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,2 GB en cuantización de 4 bits, ~2,3 GB en 8 bits y ~4,6 GB en bfloat16.
- Hardware objetivo: Apple Silicon M1, M2, M3, M4, M5 y M6 (MacBook Air, MacBook Pro y Mac de escritorio).
- Cabe en equipos de consumo con 8 GB o 16 GB de memoria unificada, incluso junto a otras cargas de desarrollo.
- Despliegue mediante el framework MLX (librería mlx); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI, dado que los pesos están empaquetados para MLX y no se ofrece GGUF.
- Rendimiento declarado: 90-120+ tokens por segundo en MacBooks con Apple Silicon; arranques en frío casi instantáneos gracias a la memoria unificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uraion Forge 2B MLX | ~2,5B | 16k (131k con RoPE) | Apache 2.0 | Hugging Face, formato MLX | Especializado en agentes y tool calling sobre Apple Silicon |
| openbmb/MiniCPM5-2B (base) | ~2,5B | no disponible en la información | no disponible en la información | Hugging Face | Modelo base del que deriva el ajuste |
| Alternativas de ~2-3B para edge | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de inglés, lo que limita su uso en castellano u otros idiomas sin evaluación adicional.
- Alucinación: como todo modelo generativo, puede inventar llamadas a herramientas o parámetros; la model card indica que está entrenado para pedir aclaraciones, pero no elimina el riesgo.
- Rendimiento en código: la tasa de éxito declarada en generación de código es baja (35% en modo conciso y 15% en modo de pensamiento sin restricciones), por lo que no es adecuado como generador de código de producción sin revisión humana.
- Turnos truncados: la suite primaria de herramientas registra 2 de 21 turnos truncados, lo que sugiere posibles fallos en flujos largos.
- Dependencia de plataforma: los pesos están empaquetados para MLX y Apple Silicon; no hay formato GGUF ni soporte documentado para GPU NVIDIA u otros aceleradores.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base MiniCPM5-2B.
- Datos de entrenamiento no documentados: no se especifican tokens, composición del dataset ni técnicas de alineación, lo que dificulta evaluar sesgos y robustez.
- Métricas autodeclaradas: los benchmarks proceden de una suite propia del autor y no de evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/uraion-forge-2b-mlx
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Web de Uraion Labs: https://www.uraionlabs.com/
- Framework MLX: https://github.com/ml-explore/mlx
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
