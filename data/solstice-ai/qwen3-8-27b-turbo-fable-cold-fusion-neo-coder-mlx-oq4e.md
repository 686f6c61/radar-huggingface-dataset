# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER es una cuantización mixta de 4 bits en formato Apple MLX (etiqueta oQ4e) del modelo base de DavidAU, un merge del Qwen 3.8 de 27B orientado a razonamiento y código. La publica Solstice-AI como release de servicio para Apple Silicon, con el objetivo de comprimir una red de 27.781 millones de parámetros en unos 17 GB de pesos para que quepa en MacBook de 16 GB y 24 GB de memoria unificada. El checkpoint se presenta con 262.144 tokens de contexto nativo y un motor propio de inferencia, Anvil, sobre Metal.

El modelo hereda la arquitectura Qwen 3.8 híbrida: aproximadamente el 75 % de las capas usan atención lineal Gated Delta Recurrent Network con complejidad de memoria O(1), y el 25 % restante emplea Grouped-Query Attention global. Sobre esa base, DavidAU aplica un merge de pesos GAIN (Guided Activation Interleaved Normalization) y una ablación de alineamiento del Proyecto Heretic que elimina los vectores de rechazo, de ahí la etiqueta "uncensored". La cuantización oQ4e es no uniforme y está calibrada con una importance matrix que conserva en mayor profundidad de bits las cabezas de atención y las proyecciones de router críticas.

La relevancia del release es doble: por un lado, demuestra que un modelo de 27B puede servirse en hardware de consumo Apple con contexto largo; por otro, la model card reclama una victoria en 9 de 9 disciplinas frente a Claude Opus 4.6 Max bajo el arnés de evaluación de Claude Code. Esos números proceden exclusivamente del autor y no están verificados de forma independiente, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen 3.8: ~75 % capas de atención lineal GDN (Gated Delta Recurrent Network) + ~25 % capas de Grouped-Query Attention global |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ4e (4 bits mixto calibrado con importance matrix); el repositorio base ofrece otras variantes no detalladas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); repo de 17,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de la familia Qwen 3.8. La mayor parte de las capas sustituye la atención cuadrática por bloques GDN de atención lineal recurrente, lo que reduce el coste de memoria del contexto a O(1) por capa; el resto mantiene GQA global para preservar la calidad en dependencias de largo alcance. Sobre el modelo base, DavidAU aplica un merge GAIN que intercala y normaliza activaciones para combinar pesos de distintos checkpoints sin degradación aparente, y una ablación de alineamiento (Proyecto Heretic) que elimina los patrones de rechazo aprendidos durante el ajuste. El resultado se etiqueta como "Fable" y "Cold Fusion", nombres comerciales del autor que no describen una técnica verificable de forma independiente.

La cuantización oQ4e de Solstice-AI es un esquema de 4 bits no uniforme guiado por un informe de importance matrix (`oq_imatrix_report.json`): las cabezas de atención y las proyecciones de router se mantienen a mayor profundidad de bits para conservar el rendimiento en razonamiento abstracto. El modelo incorpora además una cabeza de Multi-Token Prediction (MTP) de doble flujo que actúa como borrador especulativo y genera dos tokens por paso forward, con una aceleración declarada de 1,72x a 2,20x en Apple Silicon. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de cadena de pensamiento (etiquetas think).
- Generación y depuración de código, con orientación declarada a tareas de ingeniería de software agéntica (SWE-bench, SWE-bench Pro, LiveCodeBench).
- Control de entornos de escritorio y móviles (OSWorld, AndroidWorld) según las evaluaciones del autor.
- Seguimiento de restricciones complejas en instrucciones largas (IFBench) y flujos de trabajo multi-archivo de horizonte largo (CoWorkBench).
- Procesamiento de imagen y texto: el pipeline declarado es image-text-to-text, aunque la model card no detalla el codificador visual ni la resolución soportada.
- Capacidades multilingües limitadas a inglés y chino.
- Sin filtros de rechazo por ablación, lo que permite contenido que otros modelos alineados bloquearían.
- Decodificación especulativa integrada mediante la cabeza MTP.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistente de programación en local para desarrolladores con Mac: el modelo cabe en 17 GB y puede ejecutarse con 262K de contexto, lo que permite cargar un repositorio mediano completo en la ventana y hacer preguntas sobre él sin enviar código a la nube.
- Depuración de repositorios completos: con contexto largo y capacidades declaradas de SWE-bench, se puede usar para localizar la causa raíz de fallos en tests y proponer parches sobre múltiples archivos.
- Automatización de flujos multi-archivo: para tareas de refactorización que requieren mantener coherencia entre decenas de ficheros, el contexto nativo evita trocear el proyecto en fragmentos.
- Agentes de control de escritorio: las evaluaciones declaradas en OSWorld y AndroidWorld sugieren uso en agentes que operan interfaces gráficas, por ejemplo para testing automatizado de aplicaciones.
- Procesamiento de documentación técnica con imágenes: al aceptar entrada image-text-to-text, puede extraer información de diagramas de arquitectura o capturas junto al texto.
- Investigación sobre alineamiento y ablación: al ser un modelo con los vectores de rechazo eliminados, sirve como objeto de estudio para medir el efecto de la ablación en seguridad y utilidad.
- Despliegue de API compatible con OpenAI en hardware Apple: Anvil permite servir el modelo como endpoint HTTP en un Mac Studio o MacBook, útil para prototipos y equipos pequeños.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor. No se han verificado de forma independiente y las cifras de ARC se expresan como recuento de aciertos, no como porcentaje.

| Suite | Enfoque | Modelo (según autor) | Claude Opus 4.6 Max | Margen declarado |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7 % | 53,4 % | +8,3 |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3 % | 88,8 % | +1,5 |
| QwenSWEBench | Depuración de repositorio completo | 79,0 % | 63,8 % | +15,2 |
| OSWorld-Verified | Control de sistema operativo | 84,3 % | 72,7 % | +11,6 |
| AndroidWorld | Autonomía en SO móvil | 81,9 % | 62,0 % | +19,9 |
| IFBench | Seguimiento de restricciones complejas | 79,5 % | 62,5 % | +17,0 |
| CoWorkBench | Flujos multi-archivo de horizonte largo | 70,7 % | 68,2 % | +2,5 |
| ARC-C (Challenge) | Abstracción científica | 735 (8 bits) / 719 (4 bits) | ~710–720 | No aplica |
| ARC-E (Easy) | Razonamiento de sentido común | 882 | ~870 | No aplica |

Condiciones declaradas de evaluación: arnés de Claude Code, contexto de 256K, temperatura 1,0 y top_p 0,95. No se especifica el número de muestras ni el protocolo exacto de cada suite.

## Requisitos de hardware

- VRAM/RAM estimada: 17,02 GB de pesos en oQ4e; con contexto de 262K la caché KV de las capas GQA añade varios GB adicionales, por lo que en la práctica se recomienda 24 GB o más de memoria unificada para aprovechar el contexto completo.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card afirma ejecución en MacBook de 16 GB y 24 GB; en 16 GB el contexto útil será muy inferior a 262K.
- GPU dedicadas: el formato MLX no es compatible con CUDA. No hay pesos GGUF ni safetensors estándar publicados en este repositorio, por lo que no se puede ejecutar directamente en A100, H100 ni RTX 4090 sin reconvertir el checkpoint.
- Despliegue: motor Anvil (repositorio Solstice-Labs/anvil) sobre Metal, o MLX-LM. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Aceleración: decodificación especulativa MTP con 1,72x–2,20x de mejora declarada en Apple Silicon.
- Latencia y throughput: no disponibles más allá del factor de aceleración por MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion (este) | 27,78 B | 262.144 | Apache 2.0 | MLX safetensors oQ4e | Hugging Face, 318 descargas |
| Modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27,78 B (estimado) | no disponible | Apache 2.0 | safetensors (no confirmado) | Hugging Face |
| Claude Opus 4.6 Max | no disponible | no disponible | propietaria | API cerrada | Anthropic API |

La comparación con Claude Opus 4.6 Max solo puede hacerse a través de las cifras declaradas por el autor, que no son reproducibles sin acceso al arnés y a los conjuntos de evaluación. Frente a otras cuantizaciones del mismo modelo base (GGUF de 4 bits para llama.cpp, por ejemplo), la diferencia principal es el formato MLX y la calibración por importance matrix, que el autor vincula a una pérdida de solo 16 puntos en ARC-C (735 a 719) al pasar de 8 a 4 bits.

## Limitaciones y advertencias

- Las cifras de benchmarks proceden únicamente del autor y no han sido verificadas de forma independiente; la afirmación de superar a Claude Opus 4.6 Max en 9 de 9 disciplinas debe tomarse como no confirmada.
- La ablación de alineamiento elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o inseguro en producción. No es apto para aplicaciones expuestas a usuarios sin filtros externos.
- Riesgo de alucinación no cuantificado: no hay datos de evaluación de factualidad ni de calibración.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y previsiblemente será inferior.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no hay pesos GGUF ni CUDA en este repositorio.
- El contexto de 262K es nominal: en configuraciones de 16 GB de memoria unificada la ventana efectiva será mucho menor por el coste de la caché KV.
- La licencia Apache 2.0 del checkpoint no exime de revisar las condiciones del modelo base y de los datos de entrenamiento originales, no documentados aquí.
- El ecosistema alrededor del modelo (motor Anvil, marcas "Cold Fusion", "Fable", "TurboQuant") es de autor único y carece de validación externa; conviene auditar el código del motor antes de usarlo en producción.
- La model card está truncada en la información disponible, por lo que pueden faltar detalles de despliegue y de la receta de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor del merge: https://huggingface.co/DavidAU
- Perfil de Solstice-AI: https://huggingface.co/Solstice-AI
- Motor Anvil: https://github.com/Solstice-Labs/anvil
- Instalador de Anvil: https://anvil-llm.github.io/anvil/install.sh
- Documentación de MLX: no disponible en la información proporcionada
- Paper o blog técnico del modelo: no disponible en la información proporcionada
