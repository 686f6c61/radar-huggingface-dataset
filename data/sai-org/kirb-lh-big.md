# sai-org/Kirb-LH-Big

## Resumen

Kirb-LH-Big es un modelo de lenguaje causal de aproximadamente 7.000 millones de parametros desarrollado por sai-org, construido sobre la arquitectura Qwen2 y presentado como un checkpoint de ingenieria orientado a razonamiento matematico, investigacion, tareas de horizonte largo y benchmarks en ingles. Su contexto configurado alcanza los 131.072 tokens y se distribuye bajo licencia MIT en formato safetensors fragmentado, con pesos en float16.

El modelo deriva de `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` y ha sido sometido a una edicion en el espacio de pesos (WSP v1) documentada por el autor: los pesos del repositorio se reemplazaron el 17 de diciembre de 2026 mediante una interpolacion adaptativa en float32 entre el modelo base en BF16 y los pesos fusionados originales en F16, con coeficientes alpha distintos para proyecciones MLP (0,25 a 0,65) y de atencion (0,5 a 0,85) segun el delta L2 relativo por capa. Las componentes invariantes (embeddings, lm_head, normas) se copiaron directamente del checkpoint fusionado.

La relevancia de esta ficha radica en su transparencia metodologica: el autor publica tanto una puerta de ingenieria con mejoras (GSM8K-style +4, ARC-Challenge-style +9) como una auditoria pareada con regresiones notables en razonamiento muestreado (MATH-500 de 61/120 a 46/120). Es un ejemplo de checkpoint experimental cuyo uso en produccion exige evaluacion propia y revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM basada en Qwen2 (transformer decoder-only) |
| Parametros totales | ~7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configurado) |
| Tipos de cuantizacion | float16 en repositorio; evaluaciones realizadas en 4-bit NF4; cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors fragmentado (sharded), float16 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, mecanismos de atencion con query/key/value projections, MLP con activacion SwiGLU y normalizacion RMSNorm. El contexto configurado de 131.072 tokens sugiere el uso de tecnicas de extension de contexto propias de la familia Qwen2 (como RoPE scaling), aunque la model card no detalla la configuracion exacta de atencion ni el esquema de posiciones.

El entrenamiento parte de `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, un modelo destilado de DeepSeek-R1 sobre Qwen2-7B, y se ha complementado con un ajuste adicional realizado por el autor bajo restricciones de computo en GPU T4, lo que limito el numero de pasos, el tamano de batch efectivo, el regimen de learning rate y la cantidad de datos nuevos absorbidos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la edicion en el espacio de pesos (WSP v1): un proceso de interpolacion adaptativa por capa entre el modelo base y los pesos fusionados, almacenado en float16 con redondeo round-to-nearest-even, ejecutado mediante peticiones HTTP Range en streaming sobre Kaggle. El autor trata estas ediciones como artefactos de auditoria y no como mejoras automaticas.

## Capacidades

- Generacion de texto en ingles con modo conversacional (chat template con roles system/user/assistant).
- Razonamiento matematico paso a paso, con soporte para respuestas en formato `\boxed{}`.
- Razonamiento de multiples pasos orientado a tareas de horizonte largo y research.
- Capacidad de seguir formatos de prompt especificos (identidad, formato de respuesta), aunque sensible al formato.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de vision, audio u otras modalidades.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documenta un modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Evaluacion de investigacion en razonamiento: el modelo esta pensado como checkpoint de ingenieria para experimentar con formatos de prompt, puertas de evaluacion y parcheo en el espacio de pesos, con resultados revisados por el investigador.
- Prototipado de asistentes matematicos: su entrenamiento orientado a problemas tipo GSM8K y MATH permite usarlo en prototipos de resolucion paso a paso con verificacion humana de las respuestas finales en `\boxed{}`.
- Experimentos de destilacion y edicion de pesos: al derivar de DeepSeek-R1-Distill-Qwen-7B con una WSP documentada, sirve como caso de estudio reproducible para quienes investigan tecnicas de merging e interpolacion de checkpoints.
- Generacion de codigo en entornos controlados: el checkpoint incluye evaluaciones tipo LiveCodeBench (2/16 en base y 0/16 tras la edicion), por lo que solo es adecuado para prototipos con revision y no para pipelines de CI/CD sin validacion.
- Analisis de documentos largos en ingles: el contexto de 131.072 tokens permite alimentar articulos, informes o repositorios extensos, aunque la calidad en tareas de razonamiento muestreado esta degradada tras la edicion.
- Banco de pruebas de robustez y sensibilidad a prompt: su comportamiento dependiente del formato (identidad 14/20 a 20/20 en formato entrenado, 0/20 en prompt crudo) lo hace util para estudiar sensibilidad a plantillas y decodificacion.

## Benchmarks y rendimiento

El autor publica dos conjuntos de mediciones. Ninguno corresponde a resultados oficiales de leaderboard.

Puerta de ingenieria (prompts cortos, decodificacion greedy, 4-bit NF4):

| Categoria | Base (4-bit) | Kirb-LH-Big | Delta |
|---|---:|---:|---:|
| GSM8K-style | 42/60 | 46/60 | +4 |
| ARC-Challenge-style | 31/60 | 40/60 | +9 |
| HotpotQA-style | 4/30 | 5/30 | +1 |
| Identity-engineering (solapamiento con entrenamiento) | 12/20 | 20/20 | +8 |

Auditoria pareada estilo oficial (temperatura 0,6, top-p 0,95, 2048 tokens maximos, 2 muestras por pregunta, `official_protocol = false`):

| Benchmark | Base | Merged | Delta | Truncados (base a merged) |
|---|---:|---:|---:|---:|
| AIME 2024 (30) | 2/60 | 0/60 | -2 | 60 a 47 |
| MATH-500 (60) | 61/120 | 46/120 | -15 | 67 a 17 |
| GPQA Diamond (30) | 8/60 | 8/60 | 0 | 49 a 3 |
| LiveCodeBench (8) | 2/16 | 0/16 | -2 | 13 a 9 |

Sonda de identidad held-out: la celda con preguntas nuevas en formato entrenado paso de 14/20 a 20/20; el prompt crudo held-out se mantuvo en 0/20 en ambos checkpoints y una celda solapada con prompt crudo regreso de 4/20 a 3/20.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 15-16 GB para los ~7,6B parametros mas overhead de activaciones y cache KV.
- VRAM estimada en 4-bit NF4: aproximadamente 5-6 GB, configuracion usada por el autor en sus evaluaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para float16 con contexto largo; RTX 3090/4080 y GPUs de 8-12 GB para cuantizacion 4-bit con contextos reducidos.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con float16 y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kirb-LH-Big | ~7,6B | 131.072 | MIT | Derivado de DeepSeek-R1-Distill-Qwen-7B con WSP v1; evaluaciones de ingenieria con regresiones en razonamiento muestreado |
| DeepSeek-R1-Distill-Qwen-7B | ~7,6B | 131.072 (segun configuracion Qwen2) | MIT | Modelo base del que deriva; referencia directa en las evaluaciones pareadas del autor |
| Qwen2.5-7B | ~7,6B | 131.072 | Apache 2.0 | Alternativa generalista de la misma familia arquitectonica |
| Qwen2.5-Math-7B | ~7,6B | 4.096 (ampliable) | Apache 2.0 | Especializado en matematicas, sin edicion de pesos |

Los datos de rendimiento de los modelos comparables no se incluyen en la informacion disponible, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Regresiones medidas tras la edicion de pesos: MATH-500 cae de 61/120 a 46/120 y AIME 2024 de 2/60 a 0/60 en la auditoria pareada; los truncados aumentan de forma marcada (MATH-500 de 67 a 17 completados).
- Las mejoras de la puerta de ingenieria no se transfieren de forma uniforme al razonamiento muestreado con decodificacion no greedy.
- Entrenamiento limitado por computo en T4: pasos, batch, learning rate y datos nuevos absorbidos son reducidos.
- Sensibilidad al formato de prompt: la identidad pasa de 14/20 a 20/20 solo en formato entrenado y se mantiene en 0/20 con prompt crudo.
- Muestras de evaluacion pequenas (HotpotQA-style con 30 items, LiveCodeBench con 8), por lo que los deltas deben interpretarse con cautela.
- Solo ingles; sin soporte documentado de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion y de salidas incorrectas, sesgadas o inseguras; el autor desaconseja usos no supervisados en ambitos medicos, legales, financieros o de seguridad critica.
- Licencia MIT permisiva para uso comercial, pero el modelo se presenta como checkpoint de ingenieria y no como producto listo para produccion.
- La evaluacion del checkpoint editado esta pendiente segun la propia model card; las tablas describen el checkpoint previo a la edicion.

## Enlaces

- Hugging Face: https://huggingface.co/sai-org/Kirb-LH-Big
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
