# NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp

## Resumen

Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp es una compilación cuantizada (oQ8 con router en fp16) y optimizada por Novaeon.Studio del modelo empero-ai/Qwen3.8-35B-A3B-Distill, un MoE disperso de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La versión de Novaeon añade una cabeza nativa de predicción multi-token (MTP) que acelera la decodificación y preserva la torre de visión del modelo original, de modo que acepta entradas de texto e imagen y devuelve texto.

El modelo combina razonamiento destilado de profesores Qwen3.8 con cuantización de 8 bits casi uniforme y está orientado a ejecución local en Apple Silicon mediante el motor oMLX (basado en MLX). Su contexto nativo alcanza 262.144 tokens y mantiene la atención híbrida con caché KV creciente en una fracción de las capas, lo que le permite gestionar ventanas largas con una huella de memoria contenida (~39,5 GB en disco y ~41,5 GB residentes).

Su relevancia práctica radica en la relación entre velocidad y calidad en cargas agénticas: el autor lo midió en un Apple M5 Max de 128 GB a ~120 tok/s en decodificación de contexto corto y 105 tok/s a 41k tokens, con 9/9 y 13/13 en dos suites de herramientas multi-paso y 0 llamadas a herramientas inválidas. La licencia Apache 2.0 facilita su uso comercial y su redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (tipo qwen3_5_moe) con atención híbrida, cabeza MTP nativa y torre de visión; formato de ejecución MLX |
| Parametros totales | ~35B (etiqueta A3B del nombre; el recuento oficial no está verificado) |
| Parametros activos | ~3B por token (según la model card, ~3B de 35B) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ8 (8 bits casi uniforme) con router en fp16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en layout MLX (librería mlx / oMLX); también carga en mlx-vlm |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) disperso con etiqueta `qwen3_5_moe`, derivado por destilación del modelo `empero-ai/Qwen3.8-35B-A3B-Distill`. Solo se activan aproximadamente 3.000 millones de parámetros por token, lo que reduce el coste de cómputo por paso de decodificación frente a un modelo denso de tamaño comparable. La atención es híbrida: la caché KV creciente se mantiene solo en unas 10 de las 40 capas, según la model card, lo que explica tanto el bajo consumo de memoria en contextos largos como la observación de recuperación de aguja ("needle recall") verificada a 130k tokens (y 320k en una prueba anterior).

Novaeon.Studio no reentrena el modelo base, sino que aplica una cuantización de 8 bits casi uniforme con el router de expertos en fp16 y conserva la cabeza MTP nativa. Esta cabeza predice varios tokens por paso y, según el autor, eleva la decodificación en contexto corto un ~40 % respecto a MTP desactivado. El modelo base procede de una destilación de profesores Qwen3.8 para razonamiento; no se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo explícito de pensamiento (etiquetas think), con medición de rendimiento tanto con pensamiento activado como desactivado.
- Entrada multimodal texto + imagen → texto: la torre de visión se conserva en el build.
- Llamada a funciones y herramientas (tool use / function calling), con validación de esquemas exigida por el propio autor: 0 llamadas inválidas en sus pruebas de sonda.
- Razonamiento agéntico multi-paso: 9/9 y 13/13 casos en dos suites de sandbox de herramientas.
- Decodificación especulativa mediante cabeza MTP nativa, con ganancia medible de velocidad.
- Contexto largo de 262.144 tokens con buena recuperación de información a 130k tokens.
- Soporte multilingüe: únicamente inglés declarado en la tarjeta (`language: en`).
- Despliegue preferente en Apple Silicon mediante oMLX (motor VLM/MLX) y compatible con mlx-vlm.
- No se documentan en la información disponible capacidades de audio, generación de imagen ni síntesis de voz.

## Casos de uso

- **Agente local de automatización en macOS.** El modelo está optimizado para oMLX y Apple Silicon; con ~120 tok/s en contexto corto y 0 llamadas inválidas en las probabilidades de herramienta medidas por el autor, es adecuado como trabajador de agente siempre activo que ejecuta código y consultas dentro de sandboxes.
- **Asistentes con contexto de documentación extensa.** Sus 262.144 tokens nativos y verificación de aguja a 130k permiten alimentar manuales, informes o repositorios enteros en una sola ventana para preguntas sobre documentos largos sin truncar.
- **Integración de imágenes en flujos de trabajo de texto.** La torre de visión preservada permite describir capturas de pantalla, diagramas o imágenes de soporte y encadenar la salida con herramientas de texto.
- **Procesamiento por lotes de larga duración.** Con un throughput medido de ~216 tok/s agregados con 4 peticiones paralelas, sirve para clasificación, resumen o extracción de campos en catálogos voluminosos ejecutados de forma local y sin coste de API.
- **Asistente de programación sobre repositorios medianos.** Combinando contexto largo y llamadas a herramientas, puede leer múltiples ficheros y aplicar parches mediante funciones invocadas por un orquestador.
- **Punto de entrada de un pipeline de evaluación de agentes.** El autor lo usó como referencia interna para medir modelos rivales en la misma máquina y sesión, útil como modelo de línea base en estudios reproducibles de agentes.
- **Asistente conversacional con memoria larga.** Para diálogos multi-turno donde se acumulan transcripciones extensas, el modelo mantiene recuerdos con una memoria residente de ~41,5 GB.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, medidos en este build con el modo de pensamiento desactivado; no verificados independientemente):

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| Instruction following — IFEval | inst-level strict accuracy | 86,33 |
| Instruction following — IFEval | prompt-level strict accuracy | 80,22 |

Rendimiento medido por el autor en Apple M5 Max (128 GB), oMLX 0.7.3, MTP activado, pensamiento desactivado:

| Contexto de entrada | ~300 | ~41k | ~124k |
|---|---|---|---|
| Decodificación (tok/s) | 120 | 105 | 70 |
| Prefill (tok/s) | no disponible | 2.883 | 1.746 |
| Tiempo hasta el primer token | 0,24 s | 14,3 s | 70,9 s |

En comparación interna del autor frente a otros modelos locales:

| Modelo (local) | Gate /43 | Mitigaciones /17 | Agéntico | Decodificación tok/s (misma sesión) | Veredicto |
|---|---|---|---|---|---|
| Este build | 39–40 | 15–16 | 9/9 · 13/13 | 96–134 | aprueba |
| Gemma-4-26B-A4B-it heretic (8 bits) | 41 | 17 | 8/9 | 82 | aprueba, ~20 % más lento |
| Nemotron-3.5-Lightning | 34 | 16 | 11/13 | 107 | no supera el gate |
| Qwen3.8-27B TURBO-Fable-Heretic oQ8 (denso) | no disponible | 17 | 9/9 | 33 | llamada a herramienta inventada |
| Qwen3.8 dense 27B | 38 | 17 | no disponible | ≈16 | demasiado lento para agentes |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros conjuntos estándar en la información disponible.

## Requisitos de hardware

- **Memoria:** el autor informa de ~39,5 GB en disco y ~41,5 GB residentes; la tarjeta describe que funciona junto a otros modelos en un Mac de 64 GB o más.
- **GPU recomendadas:** Apple Silicon; el autor lo midió en un Apple M5 Max con 128 GB. No se documentan requisitos ni rendimiento en GPU NVIDIA, AMD o en CPU x86.
- **Placa de consumo:** no aplica en su formato nativo MLX; no hay datos sobre ejecución en RTX 4090 u otras GPUs de consumo.
- **Opciones de despliegue:** motor oMLX (MLX, motor VLM); también carga en mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos concretos.
- **Latencia y throughput:** 0,24 s hasta el primer token en contexto corto; 14,3 s a 41k y 70,9 s a 124k. Decodificación de 120, 105 y 70 tok/s según contexto; ~216 tok/s agregados con 4 peticiones paralelas. Tiempo de carga en frío de ~1 a 6 s con caché de disco caliente. El autor declara 45–90 s para sus 43 casos dorados frente a 153 s de Gemma-4-26B y 367 s del 27B denso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Qwen3.8-35B-A3B-Distill oQ8-fp16-mtp) | ~35B totales, ~3B activos | 262.144 | IFEval inst-strict 86,33; gate 39–40/43; 9/9 · 13/13 agéntico; 96–134 tok/s | Apache 2.0 | Hugging Face (MLX) |
| Gemma-4-26B-A4B-it heretic (8 bits) | 26B totales, A4B | no disponible | Gate 41/43; 8/9 agéntico; 82 tok/s | no disponible | no disponible |
| Nemotron-3.5-Lightning | no disponible | no disponible | Gate 34/43; 11/13 agéntico; 107 tok/s | no disponible | no disponible |
| Qwen3.8 dense 27B | 27B densos | no disponible | Gate 38/43; ≈16 tok/s | no disponible | no disponible |

Los datos de cada columna provienen de las mediciones del propio autor de este build; los detalles de licencia y disponibilidad de los competidores no constan en la información proporcionada.

## Limitaciones y advertencias

- **Idioma:** declarado únicamente en inglés; no hay evaluación documentada en español ni en otros idiomas.
- **Sesgos:** no se documentan análisis de sesgo en la información disponible.
- **Alucinación:** el autor señala que otros modelos densos pueden inventar llamadas a herramientas o fallar esquemas; en este build la validación de tool calling se midió a mano (0 llamadas inválidas), pero no hay conjunto público independiente de alucinación.
- **Comparación de calidad:** según el propio autor, Gemma-4-26B obtiene dos puntos más en su suite de un solo turno y los modelos densos son ligeramente más cautos en mitigaciones, aunque más lentos (1,3× a 7×).
- **Plataforma:** el formato MLX limita su uso fuera de Apple Silicon; no hay pesos equivalentes para otros motores en la información disponible.
- **Licencia:** Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales o derechos de terceros sobre el modelo base destilado.
- **Recuento de parámetros:** la etiqueta 35B-A3B no está verificada por el autor; conviene tratarla como indicativa.
- **Superación por modelos posteriores:** el propio autor indica que este build fue reemplazado por Qwen4-35B-A3B oQ8 en su puesto de agente en producción el 4 de diciembre de 2026.
- **Modo de pensamiento:** los resultados del model-index se obtienen con el pensamiento desactivado; el rendimiento con razonamiento activo no aparece cuantificado en la tabla de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- Motor oMLX: https://github.com/jundot/omlx
- Build sucesor mencionado: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Conjunto de evaluación IFEval: https://huggingface.co/datasets/google/IFEval
