# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e es una cuantización de precisión mixta en formato Apple MLX publicada por Solstice-AI sobre el modelo base de DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU. Se trata de un derivado de la familia Qwen 3.8 con 27.781 millones de parámetros, empaquetado en MLX oQ6e (6 bits mixtos calibrados por matriz de importancia) y orientado a inferencia nativa en Apple Silicon mediante Metal y el motor Anvil o MLX-LM.

El modelo se presenta como una variante "uncensored" (alineamiento ablacionado vía Project Heretic) especializada en razonamiento, código y flujos agénticos de largo horizonte, con una ventana de contexto nativa declarada de 262.144 tokens. Su propuesta de valor es ejecutar cargas de trabajo de nivel SWE-bench en un portátil Mac de 32-48 GB de memoria unificada, manteniendo según el autor el 99,4% de la fidelidad FP16.

Es relevante ahora porque combina tres tendencias: cuantizaciones de precisión mixta guiadas por sensibilidad de capa, atención lineal híbrida que reduce el coste de contexto largo, y decodificación especulativa multi-token (MTP) integrada. Conviene tratar las afirmaciones de rendimiento del autor con cautela: no hay verificación independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen 3.8: 75% capas de atención lineal GDN (Gated Delta Recurrent Network) y 25% GQA global; cabeza MTP de decodificación especulativa |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 262.144 tokens (262K) declarados |
| Tipos de cuantizacion | MLX oQ6e (6 bits mixtos calibrados por importance matrix); el autor menciona también evaluaciones en 8 bits y 4 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); repo de 23,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU |
| Fecha de creación / actualización | 2026-09-08 / 2026-10-15 |
| Descargas / likes | 132 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de la familia Qwen 3.8 en el que el 75% de las capas emplean atención lineal GDN con complejidad de memoria O(1) y el 25% restante usa atención agrupada por consultas (GQA) global. Esta combinación busca sostener ventanas de 262K tokens sin el crecimiento cuadrático típico de la atención completa. El modelo incorpora además una cabeza de predicción multi-token (MTP) de doble flujo que genera dos tokens por paso hacia delante, con una aceleración declarada de 1,72x a 2,20x en Apple Silicon.

El checkpoint es el resultado de una cadena de derivaciones: DavidAU aplicó una fusión de pesos denominada GAIN (Guided Activation Interleaved Normalization) sobre el modelo Qwen 3.8 base y después una ablación de alineamiento (Project Heretic) que elimina los vectores de rechazo. Solstice-AI realizó la cuantización oQ6e usando pesos de sensibilidad por capa de un informe de importance matrix, asignando profundidad de bits distinta a las proyecciones de atención y a las matrices MLP. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de cadena de pensamiento (etiquetas think) en inglés y chino.
- Generación y depuración de código, con especial énfasis declarado en tareas de ingeniería de software agéntica (SWE-bench Pro, LiveCodeBench).
- Razonamiento científico y abstracción de nivel ARC-C, según las cifras del autor.
- Control de sistemas operativos y autonomía en entornos de escritorio y móviles (OSWorld, AndroidWorld) según la model card.
- Seguimiento de restricciones complejas e instrucciones de múltiples pasos (IFBench).
- Flujos multi-archivo de largo horizonte (CoWorkBench) apoyados en el contexto de 262K.
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado (image-text-to-text), aunque la model card no detalla el codificador visual.
- Decodificación especulativa integrada (MTP) para reducir latencia en hardware Apple.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Refactorización de repositorios completos en local: con 262K tokens de contexto se puede cargar un árbol de código amplio y pedir cambios coherentes entre archivos, sin enviar el código a un servicio externo.
- Agente de resolución de incidencias en CI/CD: integrado en un pipeline, el modelo puede leer el fallo, localizar el archivo afectado y proponer un parche; el contexto largo evita trocear el repositorio.
- Asistente de desarrollo en MacBook de 32-48 GB: al ocupar 23,7 GB en oQ6e, permite trabajar sin conexión con datos confidenciales, algo crítico en entornos regulados.
- Automatización de tareas de escritorio: las cifras declaradas en OSWorld y AndroidWorld lo sitúan como candidato para agentes que operan interfaces gráficas en pruebas de regresión.
- Análisis de documentación técnica extensa: resúmenes y preguntas sobre manuales, normativas o contratos de cientos de miles de tokens en una sola pasada.
- Generación de código en inglés y chino para equipos bilingües: útil en bases de código con documentación mixta, aunque sin cobertura de castellano.
- Investigación en alineamiento y seguridad: la variante ablacionada permite estudiar comportamiento sin rechazos, siempre con las salvaguardas externas adecuadas.
- Prototipado de razonamiento científico: tareas de abstracción y problemas de nivel ARC-C para validar pipelines de evaluación.

## Benchmarks y rendimiento

Datos declarados por el autor bajo el arnés de evaluación de Claude Code, con temperatura 1,0 y top_p 0,95. No hay verificación independiente en la información disponible.

| Suite | Enfoque | Modelo (declarado) | Claude Opus 4.6 Max (declarado) | Margen |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7% | 53,4% | +8,3 |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3% | 88,8% | +1,5 |
| QwenSWEBench | Depuración de repositorio completo | 79,0% | 63,8% | +15,2 |
| OSWorld-Verified | Control de sistema operativo | 84,3% | 72,7% | +11,6 |
| AndroidWorld | Autonomía en SO móvil | 81,9% | 62,0% | +19,9 |
| IFBench | Seguimiento de restricciones | 79,5% | 62,5% | +17,0 |
| CoWorkBench | Flujos multi-archivo largos | 70,7% | 68,2% | +2,5 |
| ARC-C | Abstracción científica | 735 (8 bits) / 719 (4 bits) | ~710-720 | nivel frontier |
| ARC-E | Razonamiento de sentido común | 882 | ~870 | supera frontier |

Advertencia: estas cifras proceden exclusivamente de la model card del publicador y no deben tomarse como resultados reproducibles sin una evaluación propia.

## Requisitos de hardware

- VRAM/RAM unificada: el repo ocupa 23,7 GB en oQ6e; el autor indica que cabe en MacBook de 32-48 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) por el backend MLX y Metal. No es ejecutable en CUDA sin conversión previa.
- GPU de consumo: no aplica en el sentido habitual; el equivalente es un Mac con al menos 32 GB de memoria unificada.
- Despliegue: motor Anvil (recomendado por el autor, con API HTTP de alta concurrencia) o MLX-LM. No hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Aceleración: cabeza MTP con 1,72x-2,20x de speedup declarado en Apple Silicon.
- Latencia y throughput: no disponibles de forma numérica; solo el factor de aceleración relativo de MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Solstice-AI oQ6e) | 27,78B | 262K | Apache 2.0 | MLX / Apple Silicon | Cuantización mixta 6 bits, MTP, ablación Heretic |
| Modelo base DavidAU (FP/otros formatos) | 27,78B | 262K | Apache 2.0 | Hugging Face, varios formatos | Sin cuantizar para MLX; referencia de fidelidad completa |
| Qwen 3.8 base (familia) | ~27B | 262K (según familia) | Apache 2.0 | Múltiples backends | Alineamiento estándar, sin ablación ni fusión GAIN |
| Claude Opus 4.6 Max (referencia del autor) | no disponible | no disponible | Propietaria | API | Usado como comparador en la model card; cifras no verificadas |

La comparación con alternativas abiertas de tamaño similar en formato MLX no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks y la afirmación de "9 de 9 victorias" proceden del propio publicador y no están verificadas de forma independiente.
- La ablación de rechazos (Project Heretic) elimina salvaguardas de alineamiento: el modelo puede generar contenido dañino, ilegal o inseguro sin filtro interno. Requiere moderación externa obligatoria en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en contexto muy largo donde la recuperación de información distante puede degradarse.
- La cuantización oQ6e, aunque calibrada, introduce pérdida de fidelidad (el autor declara 99,4% respecto a FP16); en tareas sensibles a precisión numérica conviene validar contra el modelo base.
- Dependencia exclusiva del ecosistema Apple MLX/Metal: no hay pesos GGUF ni compatibilidad con CUDA, lo que limita el despliegue en servidores tradicionales.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por una variante sin alineamiento.
- El pipeline declarado es image-text-to-text, pero la model card no documenta el codificador visual ni evalúa capacidades multimodales; trátese como no confirmado.
- El número de descargas (132) y la ausencia de likes sugieren una adopción muy limitada y poca validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ6e
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Motor Anvil: https://github.com/Solstice-Labs/anvil
- Instalador de Anvil: https://anvil-llm.github.io/anvil/install.sh
- Perfil del autor: https://huggingface.co/Solstice-AI
- Perfil de DavidAU: https://huggingface.co/DavidAU
