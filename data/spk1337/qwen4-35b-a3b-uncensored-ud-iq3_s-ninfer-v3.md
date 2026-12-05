# SPK1337/Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3

## Resumen

Qwen4-35B-A3B Uncensored UD-IQ3_S NInfer-v3 es una conversión comunitaria del modelo Qwen4-35B-A3B en su variante Heretic (abliterated), publicada por el usuario SPK1337. Se distribuye empaquetada en el formato propietario `.ninfer` para el runtime NInfer-all RTX 4090, un proyecto de inferencia en C++/CUDA derivado de WaveCut's NInfer-all y optimizado para los kernels nativos SM89 de las GPU Ada Lovelace. No es un checkpoint cargable en Transformers ni un GGUF estándar: requiere el runtime NInfer para ejecutarse.

El modelo parte de una arquitectura Mixture of Experts (MoE) de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token (de ahí el sufijo A3B), orientada a generación de texto, código, razonamiento agéntico y contexto largo. La build incluye una torre de visión, decodificación especulativa nativa mediante MTP y DFlash2 Q8_0, y una tabla Engram separada de 11,52 GB en IQ4_NL que se descarga aparte. El artefacto principal pesa 19,73 GB, de modo que el conjunto completo ocupa unos 31,3 GB en disco.

La relevancia de esta ficha es doble: por un lado, documenta una variante "uncensored" (abliterated) que elimina las capas de rechazo del modelo base, con las implicaciones éticas y de licencia que ello conlleva; por otro, muestra un caso de empaquetado vertical muy específico (runtime + pesos + drafter + tabla de ngramas) pensado para exprimir una única RTX 4090 de 24 GB con 64 GB de RAM de sistema y servir una API compatible con OpenAI para clientes de código como Qwen Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con torre de vision y MTP |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | Hasta 204.800 tokens configurados en el runtime; 200.000 tokens de entrada probados |
| Tipos de cuantizacion | UD-IQ3_S (pesos principales), Q8_0 (drafter DFlash2), IQ4_NL (tabla Engram), KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-component-licensing (no comercial clara; requiere revisión) |
| Formato de pesos | `.ninfer` propietario (no GGUF ni safetensors cargables en Transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un throughput alto con un coste computacional por token relativamente bajo. El modelo incorpora una torre de visión, lo que habilita entrada multimodal, y soporta decodificación especulativa mediante dos mecanismos seleccionables en tiempo de ejecución: MTP (Multi-Token Prediction) nativo y un drafter DFlash2 cuantizado en Q8_0. Adicionalmente, la build utiliza una tabla Engram externa en IQ4_NL que reside en RAM del sistema, un mecanismo de memoria auxiliar que el runtime explota para el modo de contexto largo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos ni si hubo fases de RLHF o DPO. El modelo base es `synthetic0x/Qwen4-35B-A3B-Heretic`, una variante "abliterated" que elimina las capas de rechazo del Qwen4 original; esta conversión de SPK1337 se limita a recuantizar y reempaquetar ese base en formato `.ninfer`, por lo que las decisiones de entrenamiento corresponden al autor del modelo Heretic, no a esta ficha. La innovación técnica destacable aquí es de despliegue, no de entrenamiento: kernels nativos SM89, offloading de expertos a host, KV cache int8 y decodificación especulativa configurable.

## Capacidades

- Generación de texto y razonamiento de propósito general, con modo "thinking" habilitable (etiquetas think).
- Generación de código y soporte para flujos de coding agéntico (tags `coding`, `agentic-coding`, `qwen-code`).
- Tool calling / function calling a través de la API compatible con OpenAI que expone el runtime.
- Razonamiento multi-paso y uso como agente en clientes como Qwen Code.
- Capacidades de visión gracias a la torre incluida en el artefacto principal.
- Contexto largo: probado con 200.000 tokens de entrada reales.
- Salida estructurada (`--structured-output` en la configuración recomendada).
- Comportamiento "uncensored": el abliterated elimina las capas de rechazo, por lo que no aplica filtros de contenido del modelo original.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en una RTX 4090: servir el modelo con `ninfer-serve` y conectarlo a Qwen Code u otro cliente compatible con OpenAI en `http://127.0.0.1:8080/v1`; el throughput medido (314,2 tok/s en prompt corto de código con thinking) lo hace viable para iteración interactiva.
- Análisis de repositorios grandes: con 200.000 tokens de contexto probados, se puede cargar un árbol de código extenso o documentación completa en una sola pasada sin trocear.
- Procesamiento de documentos largos con visión: la torre de visión permite pasar capturas, diagramas o páginas escaneadas junto con texto extenso en la misma ventana.
- Pipelines de CI/CD con salida estructurada: el flag `--structured-output` y la API OpenAI permiten generar JSON validable para tareas de revisión automática o generación de parches.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el base.
- Despliegue local air-gapped: al ejecutarse íntegramente en una sola GPU consumer con runtime propio, encaja en entornos sin acceso a la nube.
- Prototipado de agentes multi-paso: la combinación de tool calling, contexto largo y decodificación especulativa permite bucles agénticos con latencia contenida.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de throughput del runtime, no de calidad:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificación pico | 319,2 tok/s | RTX 4090 24 GB, NInfer v0.1.12 |
| Decodificación a 200.000 tokens de entrada | 238,4 tok/s | contexto real de 200K |
| Prompt corto de código con thinking | 314,2 tok/s | CLI, thinking habilitado |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores son medidas de velocidad del CLI, no puntuaciones de capacidad ni productividad agéntica garantizada.

## Requisitos de hardware

- VRAM: pensado para una única RTX 4090 de 24 GB; el artefacto principal son 19,73 GB y la tabla Engram (11,52 GB) reside en RAM del sistema.
- RAM de sistema recomendada: 64 GB (los 11,52 GB de Engram más el offloading de expertos a host).
- GPU recomendadas: RTX 4090 (SM89, Ada Lovelace) es el objetivo declarado; otras GPU Ada Lovelace con suficiente VRAM podrían funcionar, pero no se documentan.
- GPU consumer: sí, cabe en una RTX 4090; no se garantiza en GPU con menos de 24 GB.
- Opciones de despliegue: exclusivamente el runtime NInfer-all RTX 4090 (v0.1.12 Stable), instalable vía `npm install -g ninfer-rtx4090` o `pip install ninfer-rtx4090`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 319,2 tok/s pico, 238,4 tok/s a 200K de contexto, 314,2 tok/s en prompt corto de código (mediciones del autor en RTX 4090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Uncensored UD-IQ3_S NInfer-v3) | 35B totales / ~3B activos | hasta 204.800 | `.ninfer` | other / mixed-component | Requiere runtime NInfer; abliterated; visión |
| Qwen4-35B-A3B (base original) | 35B / ~3B | no disponible | safetensors/GGUF | según Qwen | Modelo de referencia sin abliterar |
| synthetic0x/Qwen4-35B-A3B-Heretic | 35B / ~3B | no disponible | no disponible | no disponible | Base directo de esta conversión |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): no aplica filtros de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado sin salvaguardas. No apto para producción orientada a usuarios finales sin moderación externa.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos de evaluación de fiabilidad en la información disponible.
- Licencia `mixed-component-licensing`: requiere revisión jurídica antes de cualquier uso comercial; no está claro qué componentes (base, cuantización, runtime) imponen qué restricciones.
- Formato propietario `.ninfer`: dependencia total del runtime NInfer-all RTX 4090, mantenido por un único autor comunitario. Riesgo de abandono del proyecto y de incompatibilidad futura.
- Hardware muy específico: optimizado para SM89 (Ada Lovelace); no hay garantías en otras arquitecturas.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Las cifras de throughput son mediciones del autor en su propio hardware y no han sido replicadas de forma independiente.
- El contexto máximo práctico es menor que 204.800 tokens: hay que reservar espacio para la respuesta y el overhead de la plantilla de chat (un input de 200K no deja sitio para 16.384 tokens de salida).
- El modelo base Heretic es de origen comunitario (`synthetic0x`), sin documentación pública sobre su proceso de entrenamiento o evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-UD-IQ3_S-NInfer-v3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- GitHub del runtime: https://github.com/spk-c/ninfer-all-rtx4090
- Web del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Guía de configuración Qwen4: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Release v0.1.12 Stable: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.12
- Guía de gestores de paquetes: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/package-managers.md
- Issues del proyecto: https://github.com/spk-c/ninfer-all-rtx4090/issues
- npm: https://www.npmjs.com/package/ninfer-rtx4090
- PyPI: https://pypi.org/project/ninfer-rtx4090/
- NInfer-all original (WaveCut): https://github.com/iamwavecut/ninfer-all
