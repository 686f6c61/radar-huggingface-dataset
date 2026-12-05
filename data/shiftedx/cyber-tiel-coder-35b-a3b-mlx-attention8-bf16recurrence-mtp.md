# Shiftedx/Cyber-Tiel-Coder-35B-A3B-MLX-Attention8-BF16Recurrence-MTP

## Resumen

Cyber-Tiel Coder 35B-A3B es una conversión de precisión mixta en formato MLX del modelo Huihui-Ornith-1.5-35B-A3B-abliterated, publicada por el usuario Shiftedx. Está pensada para ejecutarse en Apple Silicon mediante la librería MTPLX, que implementa decodificación especulativa con múltiples cabezas de predicción (MTP, multi-token prediction) nativas. El modelo combina un transformer de mezcla de expertos (MoE) con capacidades de visión (pipeline image-text-to-text), lo que permite entrada de imagen y texto con salida de texto.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantización mixta muy específico (192 módulos en 4 bits afines y 260 en 8 bits afines, con proyecciones recurrentes, tensores de visión y tensores MTP conservados en BF16); por otro, sirve como referencia práctica del ecosistema MLX para modelos MoE de 35B con contexto amplio (65.536 tokens según el comando de ejemplo). El autor reporta métricas locales de velocidad en un M4 Max, pero no publica resultados de benchmarks académicos estándar.

El modelo base es una variante abliterada (es decir, con las direcciones de rechazo eliminadas por el autor original huihui-ai), lo que tiene implicaciones éticas y de seguridad que se detallan en la sección de limitaciones. La licencia declarada es MIT tanto para los pesos como para el código fuente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con proyecciones recurrentes y cabezas MTP nativas; soporte de visión |
| Parámetros totales | 35.107.181.936 (35,1B) |
| Parámetros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la información proporcionada) |
| Longitud de contexto | 65.536 tokens (según el comando de ejemplo de la model card) |
| Tipos de cuantización | Mixta: 192 módulos afines 4-bit, 260 módulos afines 8-bit, proyecciones recurrentes/visión/MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `mlx`), 26,17 GiB en disco, repo de 28,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos identificado con el tag `qwen3_5_moe`, presumiblemente derivado de la familia Qwen 3.5. Incorpora dos elementos distintivos: proyecciones recurrentes (60 tensores que se mantienen en BF16 en esta conversión) y cabezas de predicción multi-token nativas (785 tensores MTP en BF16), que habilitan decodificación especulativa integrada en el modelo en lugar de requerir un modelo borrador separado. También incluye 333 tensores de visión en BF16, lo que confirma el soporte multimodal imagen-texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. La model card de esta conversión tampoco documenta el proceso de cuantización más allá de la enumeración de módulos y la indicación de que la paridad numérica completa con BF16 "permanece sin verificar". El template de chat empleado es el "Sharp" del publicador Cyber-Tiel, distinto del template original del modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento desactivable (`--reasoning off` en el ejemplo de ejecución).
- Generación de código: el autor reporta pruebas específicas de casos de programación en sus benchmarks locales.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con 333 tensores de visión conservados en BF16.
- Decodificación especulativa nativa mediante MTP con profundidades configurables (1 y 2 en los benchmarks reportados).
- Conversación multi-turno (tag `conversational`).
- Soporte de contexto largo de hasta 65.536 tokens.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia de programación en local sobre Apple Silicon: el modelo puede generar y revisar código en un Mac con chip M-series, aprovechando la decodificación MTP para reducir la latencia percibida en autocompletado y generación de funciones.
- Análisis de capturas de pantalla y diagramas técnicos: gracias a los tensores de visión, se le puede pasar una imagen de una interfaz o un esquema y pedirle explicación o extracción de información textual.
- Procesamiento de documentación extensa: con 65.536 tokens de contexto, cabe un repositorio mediano o varios documentos técnicos en una sola pasada para tareas de resumen y preguntas y respuestas.
- Prototipado de pipelines multimodales sin GPU dedicada: útil en entornos de investigación con hardware Apple donde no se dispone de CUDA, usando MTPLX como servidor local.
- Evaluación de técnicas de decodificación especulativa: el modelo sirve como banco de pruebas para comparar decodificación autorregresiva frente a MTP con profundidad 1 y 2 en términos de tokens por segundo y tasa de acierto.
- Experimentación con modelos abliterados: para investigadores que estudian el efecto de la eliminación de direcciones de rechazo sobre el comportamiento del modelo en tareas de código y razonamiento.
- Inferencia de bajo presupuesto de memoria: la cuantización mixta de 26,17 GiB permite cargar el modelo en equipos con 64 GiB de memoria unificada, algo inviable en BF16 completo.

## Benchmarks y rendimiento

Los únicos datos disponibles son benchmarks locales del autor, ejecutados en un M4 Max de 64 GiB con template Sharp, MTPLX 2.11.2, decodificación greedy y modo de pensamiento desactivado, sobre diez casos de código, razonamiento y contexto:

| Modo | Casos superados | Tokens de salida / tiempo total |
|---|---:|---:|
| Autorregresivo | 5/10 | 50,4 tok/s |
| MTP nativo, profundidad 1 | 6/10 | 80,9 tok/s |
| MTP nativo, profundidad 2 | 6/10 | 80,3 tok/s |

Desglose con profundidad 2: 5/8 en casos de código, 0/1 en razonamiento y 1/1 en contexto. Pruebas cortas separadas: 3/3 en código y 2/2 en prompts con imagen. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible, y el autor advierte que la paridad numérica con BF16 no está verificada.

## Requisitos de hardware

- Memoria: el repo ocupa 28,1 GB y los pesos 26,17 GiB; se necesita memoria unificada suficiente para pesos, KV cache sin cuantizar y overhead del runtime. El autor lo ejecuta en un M4 Max de 64 GiB.
- GPU: exclusivamente Apple Silicon (librería MLX); no hay soporte CUDA documentado. No se mencionan A100, H100 ni RTX 4090.
- GPU de consumo: cabe en equipos Apple con memoria unificada de 32 GiB o superior, aunque 64 GiB es el escenario validado por el autor.
- Despliegue: MTPLX 2.11.2 mediante `mtplx serve`, con perfil `sustained`, modo de generación `mtp`, profundidad 2 y ventana de contexto de 65.536. Se recomienda KV cache sin cuantizar.
- Latencia y throughput: 50,4 tok/s en autorregresivo y aproximadamente 80 tok/s con MTP en el hardware de referencia.
- Las imágenes requieren el modo de generación MTP de MTPLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-Tiel Coder 35B-A3B (este) | 35,1B (MoE) | 65.536 | MIT | MLX, Apple Silicon | Cuantización mixta 4/8-bit, MTP nativo |
| huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated | 35B (MoE) | no disponible | no disponible | BF16, safetensors | Modelo base del que deriva esta conversión |
| peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-MLX-oQ4e-MTP | 35B (MoE) | no disponible | no disponible | MLX | Conversión alternativa del mismo linaje con template Sharp |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base está abliterado: se han eliminado las direcciones de rechazo, por lo que puede generar contenido que un modelo alineado rechazaría. No es apto para despliegues orientados al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado; el autor no reporta evaluaciones de fidelidad factual.
- La paridad numérica con BF16 no está verificada, lo que introduce incertidumbre sobre la degradación causada por la cuantización mixta.
- Los benchmarks son locales, con solo diez casos y un único equipo; no son extrapolables a cargas de producción.
- El resultado de razonamiento con profundidad 2 fue 0/1, lo que sugiere posible debilidad en ese tipo de tareas con la configuración probada.
- Dependencia exclusiva del ecosistema MLX y MTPLX: no hay pesos GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI documentado.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano.
- El modelo tiene 101 descargas y 0 likes, por lo que carece de validación comunitaria independiente.
- La licencia MIT permite uso comercial, pero la ausencia de alineación de seguridad traslada al desplegador toda la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Cyber-Tiel-Coder-35B-A3B-MLX-Attention8-BF16Recurrence-MTP
- Pesos en la revisión `1e60254`: https://huggingface.co/Shiftedx/Cyber-Tiel-Coder-35B-A3B-MLX-Attention8-BF16Recurrence-MTP/tree/1e6025469055332ebea7685477fc9a1ae22a6937
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Revisión del modelo base citada: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated/tree/7269f0953054d68b3cacbd9ad729921258732007
- Conversión de referencia con template Sharp: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-MLX-oQ4e-MTP/tree/c1471894c53a204b24fce56d673e9ce52c17310b
