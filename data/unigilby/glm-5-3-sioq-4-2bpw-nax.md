# unigilby/GLM-5.3-SiOQ-4.2bpw-nax

## Resumen

GLM-5.3-SiOQ-4.2bpw-nax es una cuantización mixta de precisión efectiva 4,2 bits por peso del modelo zai-org/GLM-5.3, un transformer MoE de gran escala (~744B parámetros, 78 capas, 256 expertos enrutados más un experto compartido) desarrollado originalmente por Zhipu AI (zai-org). La release la publica el usuario unigilby bajo el ecosistema TensorFold y el formato propietario SIOQ (Silicon-Optimized Quantization), un contenedor de pesos con mmap zero-copy diseñado específicamente para maximizar el ancho de banda de memoria en silicio Apple.

El modelo resuelve un problema muy concreto: servir un MoE de ~744B parámetros en una única máquina Apple M5 Ultra con 512 GB de memoria unificada, sin GPU dedicada y sin clúster. Para ello empaqueta los pesos en 26 shards SIOQ de 16 KiB alineados (401,73 GB en disco, 374,14 GiB) con kernels Metal 4.1 NAX, decodificación especulativa mediante la cabeza MTP integrada y contexto verificable hasta 1M tokens.

Es relevante ahora porque demuestra que la inferencia local de modelos frontera de escala MoE es viable en hardware de consumo profesional (Apple Silicon de gama alta), con paridad exacta byte a byte entre decodificación especulativa y plana, y una velocidad de decodificación estable (~39-44 tok/s) que no se degrada al crecer el contexto hasta 172K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA dispersa (sparse MLA indexer) y cabeza MTP especulativa integrada; 78 capas, 256 expertos enrutados + 1 experto compartido |
| Parametros totales | ~744B (según model card del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por defecto (`--context 262144`); hasta 1M con claves de indexer híbridas Q8 + KV latente BF16 |
| Tipos de cuantizacion | Cuantización mixta SiOQ v0.9 a 4,2 bpw efectivos; kernels selectivos HI4/HI8 y affine-4bit para densas y expertos; FP16 de dos pasadas (hi+lo) para prompt sparse MLA |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SIOQ0001 v0.9.0 (26 shards `model-00000..00025.sioq`, 1.322 tensores, 0 archivos `.safetensors`); requiere motor TensorFold (rama `sioq`) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 es un transformer MoE con 78 capas, 256 expertos enrutados más un experto compartido y un indexer MLA disperso que reduce el coste de atención en contextos largos. Incorpora además una cabeza MTP (Multi-Token Prediction) integrada que actúa como mecanismo de decodificación especulativa nativo, con un paso de borrador de 1,52 ms y un vocabulario de borrador de 101.984 tokens ordenado por frecuencia (`draft-ids.u32`).

Esta release no entrena el modelo, solo lo cuantiza y empaqueta. La receta SiOQ v0.9 aplica un layout específico para Metal 4.1 NAX (`rot_seed_right=0x510c000800000001`) con kernels HI4/HI8 selectivos, decodificación de puerta+up+SwiGLU fusionada en una fila y MLA dispersa de prompt en dos pasadas FP16. El resultado son 4,2 bpw efectivos, 22,2 GB menos en disco que la release MLX 4-bit de la comunidad, con paridad especulativa exacta (0 bytes de diferencia entre `plain` y `MTP`). No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (verificado a 172K tokens de prompt).
- Razonamiento matemático: 97/100 en el subconjunto gsm8k de la suite de calidad del autor.
- Conocimiento general: 79/100 en el subconjunto mmlu de la suite de calidad.
- Seguimiento de instrucciones: 19/20 en el subconjunto instructions.
- Contexto largo: 8/8 en el subconjunto long_context.
- Decodificación especulativa nativa mediante cabeza MTP con paridad exacta byte a byte.
- Modo thinking configurable (la suite de calidad se ejecuta con `thinking=off`).
- Generación de código: la model card reporta métricas de decodificación sobre prompts de código, aunque no publica benchmarks de código tipo HumanEval.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo frontera en estación de trabajo Apple: servir GLM-5.3 en un M5 Ultra de 512 GB permite trabajar con un MoE de ~744B sin clúster ni GPU dedicada, gracias al mmap zero-copy que carga los pesos en 0,5-3,4 s y deja 448,6 GiB libres para KV y cachés.
- Análisis de documentos extensos: con contexto verificado de 262K por defecto y hasta 1M tokens, el modelo puede procesar libros técnicos, expedientes o bases de código completas en una sola pasada manteniendo velocidad de decodificación plana (~39,4 tok/s a 172K tokens de prompt).
- Asistentes conversacionales de larga duración: la ventana de contexto y la paridad exacta de la decodificación especulativa permiten mantener sesiones multi-turno con historial extenso sin degradación de rendimiento ni divergencia numérica entre modos.
- Razonamiento matemático y resolución de problemas: el 97/100 en gsm8k de la suite del autor lo hace adecuado para tutoría, verificación de cálculos y generación de explicaciones paso a paso en entornos educativos o de investigación.
- Generación y revisión de código en local: los prompts de código alcanzan 44,03 tok/s en modo greedy y la paridad exacta garantiza reproducibilidad byte a byte, útil para pipelines de evaluación y CI que requieran salidas deterministas.
- Investigación en cuantización y hardware: la release sirve como referencia reproducible para estudiar el impacto de cuantización mixta 4,2 bpw y decodificación especulativa sobre calidad y throughput en silicio Apple, con comandos de servicio exactos publicados.
- Prototipado de aplicaciones que requieren privacidad: al ejecutarse íntegramente en local sin llamadas a API externas, es apto para datos sensibles que no pueden salir de la máquina.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M5 Ultra (512 GB, Metal 4.1 NAX) con `--context 262144 --parallel 1` y MTP integrado:

| Metrica | Modo exacto (`NAX_MIN_R=9`) | Modo maximo throughput (`NAX_MIN_R=6`) |
|---|---:|---:|
| Decode `T=1.0` `c=1` (codigo / chat) | 41,53 / 39,88 tok/s | 42,25 / 39,91 tok/s |
| Decode greedy `T=0` (codigo / chat) | 44,03 / 43,50 tok/s | 43,54 / 41,45 tok/s |
| Decode greedy sin borradores (`--no-drafts`) | 31,67 / 31,63 tok/s | — |
| Aceleración MTP | 1,39x | — |
| Paridad especulativa greedy | 0 bytes exactos (PASS) | — |
| Prefill / decode a 4K (5.287 tok) | 975,5 pp / 48,09 dec | 958,7 pp / 42,06 dec |
| Prefill / decode a 32K (42.794 tok) | 941,1 pp / 38,70 dec | 937,5 pp / 40,14 dec |
| Prefill / decode a 128K (172.486 tok) | — | 854,2 pp / 39,39 dec |
| Suite de calidad (228 items) | 203/228 (89,0%) | 203/228 (89,0%) |
| — gsm8k / mmlu / instructions / long_context | 97/100 / 79/100 / 19/20 / 8/8 | 97/100 / 79/100 / 19/20 / 8/8 |

TTFT de 5,42 s a 4K y 45,5 s a 32K. No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- Memoria unificada: el checkpoint ocupa 401,73 GB en disco (374,14 GiB); con `GLM_AX_LOAD_LIMIT_GB=495` quedan 448,6 GiB libres para KV y cachés. Se requiere un equipo con al menos 512 GB de memoria unificada.
- Hardware objetivo: Apple M5 Ultra con 512 GB y Metal 4.1 NAX. No hay soporte documentado para otras GPU (A100, H100, RTX 4090) ni para GPUs de consumo con menos memoria.
- Cabe en GPU de consumo: no. El tamaño del checkpoint excede cualquier GPU consumer actual (24-48 GB); solo es viable en Apple Silicon de gama alta con 512 GB.
- Despliegue: exclusivamente mediante el motor TensorFold (rama `sioq`), compilado con Zig 0.17.0 (`zig build native -Doptimize=ReleaseFast`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: prefill de 854-975 tok/s, decodificación de 38,7-48,1 tok/s según contexto, TTFT de 5,4 s a 4K y 45,5 s a 32K, carga de pesos de 0,5-3,4 s.
- Almacenamiento: se recomiendan al menos 400 GB libres para el checkpoint más el espacio de caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-SiOQ-4.2bpw-nax | ~744B MoE | 262K (hasta 1M) | SIOQ 4,2 bpw, 401,73 GB | MIT | Hugging Face (unigilby) |
| glm53-mlx-4bit-opt-v8b | ~744B MoE (base GLM-5.3) | no disponible | MLX 4-bit, 423,9 GB | no disponible | Comunidad MLX |
| zai-org/GLM-5.3 (base) | ~744B MoE | no disponible | Pesos originales (formato no especificado) | no disponible | Hugging Face (zai-org) |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de alternativas de la misma categoría en la información proporcionada. Frente a la release MLX 4-bit de la comunidad, esta versión es 22,2 GB más pequeña y añade paridad especulativa exacta, pero depende de un motor propietario (TensorFold) en lugar de MLX.

## Limitaciones y advertencias

- Dependencia total de TensorFold: el formato SIOQ0001 v0.9.0 no es compatible con safetensors, GGUF ni ninguna herramienta estándar; sin el motor y la rama `sioq` el checkpoint es inutilizable.
- Hardware extremadamente restringido: solo funciona en Apple M5 Ultra con 512 GB y Metal 4.1 NAX; no hay soporte para otras plataformas ni GPUs.
- Idiomas soportados no declarados: la model card no especifica cobertura lingüística, por lo que el rendimiento multilingüe es desconocido y no debe asumirse.
- Riesgo de alucinación: no se publican evaluaciones de factualidad ni de tasas de alucinación; el 79/100 en mmlu sugiere margen de error en conocimiento general.
- Suite de calidad limitada: los 228 items con 89,0% de acierto son una evaluación interna del autor, no benchmarks estándar de la comunidad; no sustituyen a MMLU, HumanEval o GSM8K oficiales.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o seguridad.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base zai-org/GLM-5.3 puede tener condiciones adicionales no reflejadas en esta release; conviene verificar la licencia del modelo original antes de producción.
- Reproducibilidad frágil: el servicio requiere más de 30 variables de entorno documentadas; cambios en el motor o en los flags pueden alterar el rendimiento o la paridad especulativa.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, publicación reciente (diciembre de 2026) y un único autor; no hay validación independiente de las métricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/GLM-5.3-SiOQ-4.2bpw-nax
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Motor TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
