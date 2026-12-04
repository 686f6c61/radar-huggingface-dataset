# Xylolabs/Phi-4-reasoning-MLX-8bit

## Resumen

Phi-4-reasoning-MLX-8bit es una cuantización en 8 bits del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs mediante su herramienta tensix-bfp-gptq y empaquetada en el formato nativo de Apple MLX. El modelo base es un transformer denso de la familia Phi-4 orientado a razonamiento de varios pasos, y esta versión cuantizada conserva los pesos en safetensors con normas, escalas y sesgos en BF16 para minimizar la degradación respecto al original.

El interés de esta ficha es doble: por un lado, permite ejecutar un modelo de razonamiento de aproximadamente 14.660 millones de parámetros en hardware Apple Silicon con memoria unificada, algo que en BF16 requeriría alrededor de 29 GB solo para pesos; por otro, el autor publica métricas de fidelidad (divergencia KL y acuerdo top-1 frente a la referencia BF16) que permiten evaluar la pérdida real introducida por la cuantización.

La relevancia práctica está en el despliegue local sobre Mac: con 24 GB de memoria unificada se puede ejecutar a 8K de contexto, y con 36 GB o más se alcanza el contexto completo de 32K documentado por el autor. La licencia MIT facilita su uso comercial, aunque el modelo base procede de Microsoft y conviene revisar sus términos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-4, tag `phi3` en Hugging Face) |
| Parámetros totales | 14.659.507.200 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K documentado por el autor; 8K en configuraciones de 24 GB |
| Tipos de cuantización | 8 bits affine con grupo de 64, normas/escalas/sesgos en BF16 (existe versión hermana de 4 bits OBS mixta 4/6/8 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning es un transformer denso de la familia Phi-4, ajustado específicamente para tareas de razonamiento. Esta versión es una cuantización, no un reentrenamiento: los pesos originales (commit `1de18ec9`) se transforman mediante cuantización affine de 8 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor indica que la calibración de la versión de 4 bits emplea OBS basado en Hessiano; para la versión de 8 bits no se detalla el método de calibración más allá de la propia cuantización affine.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base. La innovación técnica destacable de esta publicación es la evaluación de fidelidad: el autor reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la degradación de la cuantización.

## Capacidades

- Generación de texto y razonamiento de varios pasos, heredado del ajuste específico para razonamiento de Phi-4-reasoning.
- Razonamiento matemático y resolución de problemas, presumiblemente con modo de razonamiento extendido (no confirmado en la documentación disponible).
- Generación y comprensión de código, como capacidad típica de la familia Phi-4 (no verificado en la información proporcionada).
- Conversación multi-turno, dado el pipeline `text-generation` y la etiqueta `conversational`.
- Soporte de contexto largo de hasta 32K tokens en hardware con memoria suficiente.
- Capacidades multilingües: no disponibles en la documentación.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y visión: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro o Mac Studio para tareas de razonamiento de varios pasos sin depender de la nube, aprovechando la cuantización de 8 bits y la fidelidad de 98,29 % top-1 en WikiText-2.
- Asistente de análisis con contexto largo: procesar documentos de hasta 32K tokens (informes, actas, código) en equipos con 36 GB o más de memoria unificada, manteniendo la coherencia conversacional en múltiples turnos.
- Prototipado de pipelines de razonamiento: validar prompts y cadenas de razonamiento en local antes de desplegar en infraestructura mayor, usando la versión de 8 bits como aproximación fiable al BF16.
- Educación e investigación: estudiar el comportamiento de modelos de razonamiento en un entorno reproducible y de bajo coste, con métricas de fidelidad publicadas para comparar cuantizaciones.
- Generación de código asistida en el escritorio: integrar el modelo en editores o scripts locales mediante MLX para autocompletado y explicación de fragmentos, siempre que se validen los resultados.
- Evaluación comparativa de cuantizaciones: usar el par 4 bits/8 bits del mismo autor para medir el compromiso entre tamaño (8,57 GB frente a 15,58 GB) y fidelidad (93,70 % frente a 98,29 % top-1 en WikiText-2).
- Desarrollo offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en flujos con información sensible.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), sino métricas de fidelidad de la cuantización frente a la referencia BF16.

| Métrica | MLX 8-bit | MLX 4-bit OBS | Referencia |
|---|---:|---:|---|
| Tamaño | 15,58 GB | 8,57 GB | No disponible |
| KL WikiText-2 | 0,000518 | 0,016709 | 0 (BF16) |
| Top-1 WikiText-2 | 98,29 % | 93,70 % | 100 % (BF16) |
| KL held-out | 0,000409 | 0,009729 | 0 (BF16) |
| Top-1 held-out | 98,58 % | 95,21 % | 100 % (BF16) |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 24 GB para ejecutar la versión de 8 bits con 8K de contexto.
- 36 GB, 48 GB, 64 GB, 128 GB o 256 GB: contexto de 32K según la tabla del autor.
- GPU: Apple Silicon (M-series); no está pensado para GPU NVIDIA ni CUDA.
- No cabe en GPUs de consumo tipo RTX 4090 por formato y librería (MLX), aunque el tamaño de pesos (15,58 GB) sí cabría en 24 GB de VRAM si existiera una versión compatible.
- Despliegue: `mlx_lm.generate` y el ecosistema MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-8bit | 14,66B | 32K | 8 bits MLX | MIT | Hugging Face (MLX) |
| Xylolabs/Phi-4-reasoning-MLX-4bit | 14,66B | 32K | 4/6/8 bits mixta MLX | MIT | Hugging Face (MLX) |
| microsoft/Phi-4-reasoning (BF16) | 14,66B | 32K (según base) | BF16 | Ver licencia de Microsoft | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros fabricantes; la comparación se limita a tamaño, contexto, licencia y formato.

## Limitaciones y advertencias

- La cuantización introduce degradación: 98,29 % de acuerdo top-1 en WikiText-2 implica que aproximadamente 1,7 de cada 100 tokens predichos difieren del BF16, con impacto potencial en tareas de razonamiento sensible.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de esta versión.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- La licencia MIT se aplica a esta publicación, pero el modelo base procede de Microsoft y conviene verificar los términos aplicables al uso comercial del modelo derivado.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no hay pesos GGUF ni compatibilidad con CUDA.
- El contexto de 32K solo es alcanzable con 36 GB o más de memoria unificada; en 24 GB se limita a 8K.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- No se documentan capacidades de tool calling, visión ni modo de agente; no deben asumirse en producción sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Versión de 4 bits: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
