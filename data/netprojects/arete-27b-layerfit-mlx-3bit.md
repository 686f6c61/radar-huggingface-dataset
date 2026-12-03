# netprojects/Arete-27B-LayerFit-MLX-3bit

## Resumen

Arete-27B LayerFit MLX 3-bit es una cuantización de precisión mixta del modelo NousResearch/Arete-27B (un fine-tune de Qwen3.8-27B publicado por Nous Research), empaquetada en formato MLX para su ejecución nativa en Apple Silicon. La desarrolla NetProjects (Paris Michalas) mediante una técnica propia denominada LayerFit, que asigna distintos números de bits a cada bloque del modelo (MLP, atención, atención lineal, embeddings y cabeza de salida) en función de su sensibilidad a la cuantización, en lugar de aplicar una profundidad de bits uniforme a todas las capas.

El resultado es un artefacto de 13,1 GB en disco pensado para Macs de 24 GB de memoria unificada, que conserva la torre de visión en bf16 y el cabezal de predicción multi-token (MTP) en 8 bits para acelerar la decodificación. Frente a una cuantización estándar de 3 bits del mismo tamaño, el autor reporta una mejora de la concordancia top-1 con bf16 del 84,6 % al 88,4 % y una reducción del 37 % en la divergencia KL (0,1312 a 0,0821).

Es relevante porque permite ejecutar un modelo multimodal de aproximadamente 28.200 millones de parámetros en hardware de consumo Apple con un pipeline estándar (mlx-lm, mlx-vlm, LM Studio), sin necesidad de GPUs dedicadas ni de infraestructura en la nube, manteniendo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (imagen-texto a texto) basado en Qwen3.8-27B, con atención lineal y cabezal de predicción multi-token (MTP); pesos cuantizados con LayerFit (precisión mixta por capa) |
| Parametros totales | 28.206.101.232 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits con receta LayerFit por capa; torre de visión en bf16; cabezal MTP en 8 bits. La familia incluye variantes 2-bit, 2.5-bit, 3-bit, 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 13,2 GB; 13,1 GB en disco) |

## Arquitectura y entrenamiento

El modelo subyacente, NousResearch/Arete-27B, es un fine-tune de Qwen3.8-27B, un transformer denso con bloques de atención estándar y de atención lineal, y una torre de visión que lo habilita como modelo imagen-texto a texto. Esta ficha corresponde exclusivamente al proceso de cuantización: no se ha reentrenado ningún peso, sino que se ha aplicado una búsqueda por capas que mide la degradación de cada componente (MLP, atención, atención lineal, embeddings y cabeza de salida) a baja precisión y distribuye el presupuesto de bits donde más impacta. La receta de bits es la que LayerFit encontró para la base Qwen3.8-27B y se revalidó sobre este modelo; está documentada en el archivo `layerfit-recipe.json` del repositorio.

El artefacto conserva el cabezal de predicción multi-token (MTP) de Qwen3.8-27B cuantizado a 8 bits, lo que permite decodificación especulativa usando el propio modelo como draft model (`--draft-kind mtp`). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking) activable; el autor reporta 2/2 pruebas superadas con thinking activado.
- Generación de código: 3/3 pruebas de coding superadas según el autor.
- Matemáticas: 46/50 en GSM8K-50 con thinking desactivado.
- Tool calling / function calling: prueba de llamada a herramienta superada.
- Comprensión de imágenes (image-text-to-text) mediante la torre de visión conservada en bf16.
- Decodificación especulativa con el cabezal MTP para reducir latencia.
- Capacidades multilingües: no disponible el detalle de idiomas soportados.

## Casos de uso

- Asistente local en Mac: ejecutar un chatbot multimodal en un Mac de 24 GB mediante LM Studio o mlx-lm, sin conexión a internet, aprovechando que el build cabe en memoria unificada con margen para macOS y prompts largos.
- Análisis de imágenes en local: describir o extraer información de fotografías y capturas con `mlx_vlm.generate --image`, útil para flujos de trabajo que no pueden enviar imágenes a servicios en la nube por privacidad.
- Generación de código en el editor: el soporte de tool calling y las pruebas de coding superadas permiten integrarlo en asistentes de programación locales que invocan herramientas (ejecutar tests, consultar documentación) sin salir del equipo.
- Razonamiento matemático asistido: con el modo thinking activado, resolver problemas de varios pasos; el rendimiento medido en GSM8K-50 (46/50) sirve como referencia para tareas de aritmética y álgebra básica.
- Prototipado de agentes multi-paso: la combinación de tool calling y decodificación especulativa MTP permite construir agentes que encadenan llamadas a funciones con latencia reducida en hardware Apple.
- Evaluación de cuantizaciones: investigadores pueden comparar esta receta LayerFit de 3 bits con la cuantización estándar del mismo tamaño usando el harness del autor (concordancia top-1 y KL frente a bf16) para decidir qué build desplegar.
- Procesamiento por lotes en estaciones de trabajo Mac: con 32 GB o más, usar el build de 4 bits o superiores de la misma familia para tareas de mayor exigencia, reservando el de 3 bits para Macs de 24 GB.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Concordancia top-1 con bf16 (LayerFit 3-bit) | 88,4 % |
| Concordancia top-1 con bf16 (3-bit estándar) | 84,6 % |
| Divergencia KL (LayerFit 3-bit) | 0,0821 |
| Divergencia KL (3-bit estándar) | 0,1312 |
| GSM8K-50, thinking off | 46/50 |
| Coding | 3/3 |
| Tool call | Pass |
| Thinking | 2/2 |
| Entrada de imagen | Verificada en el build de 4 bits (misma torre de visión) |

El harness de comparación cubre solo pesos de lenguaje, frente al build bf16 propio del autor, con pasajes en inglés, otros idiomas, código, tool calls y matemáticas. Para los resultados de benchmarks del publicador original, la model card remite a la ficha de NousResearch/Arete-27B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,1 GB de pesos; el autor recomienda un Mac de 24 GB, dejando margen para macOS y prompts largos (la descarga es como máximo el 60 % de la memoria).
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB (build de 3 bits); 16 GB para el build de 2 bits (9,3 GB, solo texto) o 2.5 bits (11,5 GB); 32 GB para el de 4 bits (16,5 GB); 48 GB o más para los builds de 6 y 8 bits.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon; no está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (imagen-texto), LM Studio. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajuste de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` como modo stretch en equipos de 16 GB, cerrando otras aplicaciones y limitando los prompts a unos miles de tokens.
- Latencia y throughput: no disponibles cifras concretas; la decodificación especulativa con el cabezal MTP en 8 bits está orientada a reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B LayerFit MLX 3-bit (esta ficha) | 28,2 B | No disponible | MLX, Apple Silicon 24 GB | Apache-2.0 | Hugging Face |
| Arete-27B LayerFit MLX 2-bit | 28,2 B (misma base) | No disponible | MLX, Apple Silicon 16 GB, solo texto | Apache-2.0 | Hugging Face |
| Arete-27B LayerFit MLX 4-bit | 28,2 B (misma base) | No disponible | MLX, Apple Silicon 32 GB | Apache-2.0 | Hugging Face |
| NousResearch/Arete-27B (base) | No disponible | No disponible | Pesos completos (bf16) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación respecto a bf16: la concordancia top-1 medida es del 88,4 %, por lo que aproximadamente una de cada nueve predicciones difiere del modelo original.
- Las pruebas reportadas por el autor son de tamaño reducido (GSM8K-50, 3 pruebas de coding, 2 de thinking) y no constituyen una evaluación exhaustiva.
- La verificación de la entrada de imagen se realizó en el build de 4 bits, no directamente en este de 3 bits, aunque comparte la misma torre de visión.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.8-27B, hereda los del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; previsible en tareas de razonamiento abierto, agravado por la pérdida de precisión de la cuantización.
- Idiomas soportados: no detallados; el harness de evaluación menciona pasajes en inglés y otros idiomas sin especificarlos.
- Longitud de contexto: no disponible; el autor advierte que en configuraciones stretch conviene limitar los prompts a unos miles de tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los archivos LICENSE y NOTICE del repositorio; LayerFit es una marca registrada de NetProjects y el autor no está afiliado al publicador de NousResearch/Arete-27B.
- Compatibilidad limitada a Apple Silicon y al ecosistema MLX; no es desplegable en GPUs NVIDIA con vLLM ni en llama.cpp/Ollama sin conversión adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Build de 2 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Otros modelos del autor: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
