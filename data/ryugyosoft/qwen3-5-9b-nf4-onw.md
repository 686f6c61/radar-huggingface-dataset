# ryugyosoft/Qwen3.5-9B-nf4-onw

## Resumen

Qwen3.5-9B-nf4-onw es una conversión cuantizada en NF4 del modelo Qwen/Qwen3.5-9B, publicada por el usuario ryugyosoft, destinada a ejecutarse en las NPU de Intel Lunar Lake (Core Ultra serie 2, NPU 4000) y posteriores a través del motor open source onw (OpenVINO Native Web). El modelo conserva la arquitectura Gated DeltaNet de Qwen3.5, con 9 000 millones de parámetros aproximados y capacidades multimodales de imagen-a-texto, pero reduce los pesos a 4 bits con cuantización NormalFloat4 por canal, lo que permite inferencia local en PC con 16 GB de memoria sin GPU dedicada.

La relevancia de esta versión radica en su rendimiento específico sobre NPU: según el autor, alcanza unos 15 tokens por segundo con decodificación especulativa MTP en Lunar Lake, frente a los 7,1 tokens por segundo de la versión INT4 agrupada, con un consumo de memoria aproximadamente un 15 % menor (5,5 GB frente a 6,6 GB). Además, se ha reconstruido con GPTQ para reducir el error de redondeo respecto al modelo original en bf16: la coincidencia del token más probable sube del 86,3 % al 92,0 %.

El modelo está bajo licencia Apache-2.0 y se distribuye en formato OpenVINO, orientado a un caso de uso muy concreto: inferencia local de un LLM multimodal de 9B en hardware Intel con NPU. No es una versión entrenada, sino una re-quantización del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet (según etiquetas y model card); multimodal imagen-texto |
| Parámetros totales | 9 000 millones aproximadamente (modelo base Qwen3.5-9B) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NF4 por canal para pesos de bloque, INT8 para capa de salida y codificador de imagen, INT4 para embeddings, MTP en INT8 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO (IR); no se publican safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-9B, un transformer de 9 000 millones de parámetros con arquitectura Gated DeltaNet (una variante de atención lineal con estado recurrente que reduce el coste de atención a contexto largo). El pipeline declarado es image-text-to-text, lo que indica que el repositorio incluye un codificador de imagen (cuantizado a INT8) además del componente lingüístico. No se ha realizado entrenamiento adicional: la model card indica explícitamente que los pesos son una re-cuantización y reconstrucción del modelo original.

La innovación técnica principal es la cuantización NF4 por canal (tipo `nf4` de OpenVINO, con patrón Constant → Convert → Multiply equivalente a NNCF), elegida porque la NPU de Intel la calcula con menor coste al requerir una única escala por fila. Además, el repositorio incluye capas MTP (Multi-Token Prediction) en INT8 de unos 0,25 GB y grafos de 4 y 64 tokens para decodificación especulativa y procesamiento de prompts agrupado. Según el autor, la reconstrucción con GPTQ sobre 10 textos de calibración (8 conversacionales y 2 documentales, 400 puntos evaluados) mejora la fidelidad respecto al bf16 original: coincidencia del token más probable del 86,3 % al 92,0 %, y divergencia KL media de 0,128 a 0,048.

## Capacidades

- Generación de texto y razonamiento conversacional en japonés e inglés.
- Razonamiento con modo de pensamiento (etiquetas think), activable o desactivable.
- Generación de código: en pruebas de 64 tokens el autor reporta 63/64 coincidencias frente al modelo bf16.
- Capacidades multimodales de imagen-a-texto (codificador de imagen INT8 incluido).
- Soporte de llamadas a herramientas (tool calling), según la model card.
- Decodificación especulativa mediante capas MTP con grafos de 4 tokens.
- Procesamiento de prompts agrupado en bloques de 64 tokens (unos 220 tok/s en prompts de 2 000 tokens).
- Integración con el servidor local de onw (`onw serve`).

## Casos de uso

- Asistente conversacional local en portátiles con Intel Lunar Lake: el modelo cabe en unos 5,5 GB de memoria incrementales y funciona sin GPU dedicada, lo que permite asistentes privados que no envían datos a la nube.
- Automatización de tareas con tool calling en escritorio: la model card indica soporte de llamadas a herramientas, por lo que puede integrarse en agentes locales que consulten ficheros, calendarios o APIs internas desde el propio PC.
- Análisis de documentos e imágenes en local: al ser un modelo image-text-to-text, puede describir capturas, diagramas o fotografías y responder preguntas sobre ellos sin conexión.
- Generación de código en entornos de desarrollo con NPU: la coincidencia de 63/64 tokens en pruebas de código sugiere utilidad para autocompletado y explicación de fragmentos, aunque con verificación posterior.
- Procesamiento de prompts largos en lotes de 64 tokens (unos 220 tok/s a 2 000 tokens), adecuado para resumir documentos extensos o clasificar correos en local.
- Evaluación y desarrollo de aplicaciones OpenVINO/NPU: sirve como referencia para desarrolladores que quieran medir decodificación especulativa y cuantización NF4 sobre la NPU de Intel.
- Razonamiento con modo de pensamiento para tareas matemáticas o de planificación de varios pasos, desactivable cuando se prioriza la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad frente al modelo original y de velocidad en hardware concreto:

| Métrica | Valor |
|---|---|
| Coincidencia del token más probable frente a bf16 (400 puntos, GPTQ) | 92,0 % (86,3 % antes del ajuste GPTQ) |
| Divergencia KL media / mediana | 0,048 / 0,0158 |
| Coincidencia en 400 tokens (texto japonés "las cuatro estaciones") | 340/400 sin pensamiento; 358/400 con pensamiento |
| Diferencia media de logits (top 5) | 1,07 |
| Coincidencia a 64 tokens (japonés / inglés / código) | 62 / 62 / 63 de 64 |
| Velocidad de generación en Lunar Lake (NPU 4000, 16 GB, MTP) | ~15 tok/s (frente a 7,1 tok/s de la versión INT4) |
| Procesamiento de prompt de ~28 tokens | ~420 ms (frente a ~980 ms de la versión INT4) |
| Procesamiento de prompt largo (~2 000 tokens) | ~220 tok/s en bloques de 64 tokens |

## Requisitos de hardware

- Memoria incrementales en inferencia: ~5,5 GB en Lunar Lake con 16 GB de RAM (frente a ~6,6 GB de la versión INT4).
- Hardware obligatorio: NPU 4000 (Intel Core Ultra serie 2, Lunar Lake) o posterior; el repositorio no funciona en Meteor Lake ni Arrow Lake (NPU 3720) porque NF4 requiere NPU 4 o superior.
- Tamaño del repositorio: 12,9 GB; descarga de 5,6 GB según el autor.
- No está pensado para GPU: es un formato OpenVINO orientado a NPU, por lo que A100, H100 o RTX 4090 no son el objetivo de despliegue.
- Opciones de despliegue: motor onw versión 1.4.0 o superior (imprescindible para MTP y procesamiento de 64 tokens), que expone un servidor local mediante `onw serve <carpeta>`. Otras herramientas OpenVINO están soportadas siempre que se compile el grafo para NPU.
- Tiempo de carga: ~15 segundos a 1 minuto la primera vez (compilación para NPU) y ~9 segundos en cargas posteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryugyosoft/Qwen3.5-9B-nf4-onw | ~9B | no disponible | NF4 por canal, INT8 salida/imagen, INT4 embeddings | Apache-2.0 | Hugging Face, formato OpenVINO |
| ryugyosoft/Qwen3.5-9B-onw | ~9B | no disponible | INT4 grupo 128 | Apache-2.0 | Hugging Face, formato OpenVINO |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | bf16 | Apache-2.0 | Hugging Face, safetensors |
| Alternativas de 9B para NPU de Intel | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restricción de hardware estricta: solo funciona en NPU 4000 o posterior (Lunar Lake en adelante); no es utilizable en Meteor Lake, Arrow Lake ni en equipos sin NPU Intel.
- Idiomas limitados al japonés y al inglés; el rendimiento fuera de esos idiomas no está verificado.
- Contexto máximo no documentado en la model card, lo que impide planificar aplicaciones que dependan de ventanas muy largas sin consultar el modelo base.
- Riesgo de alucinación inherente a un modelo de 9B; la fidelidad del 92 % frente al bf16 indica que el ~8 % de los tokens predichos difieren del original, por lo que conviene verificar salidas críticas.
- La cuantización NF4 introduce una pérdida de precisión frente al modelo bf16, especialmente en el modo sin razonamiento (340/400 frente a 345/400 de la versión INT4 con grupo 128).
- El repositorio depende del motor onw: sin él, el uso en otras herramientas OpenVINO exige compilación manual para NPU.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y esta versión comparten esa licencia; conviene revisar los términos del modelo Qwen3.5-9B original por si hay condiciones adicionales de atribución.
- Los datos de rendimiento proceden del autor sobre hardware concreto (Panther Lake y Lunar Lake) y no han sido replicados de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/Qwen3.5-9B-nf4-onw
- Versión no cuantizada en NF4 (INT4): https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
