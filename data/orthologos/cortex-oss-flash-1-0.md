# Orthologos/Cortex-OSS-Flash-1.0

## Resumen

Cortex-OSS-Flash-1.0 es un modelo de lenguaje fundacional de código abierto desarrollado por Orthologos Research, disenado en torno a la eficiencia extrema de parametros y una arquitectura consciente del hardware. El modelo combina un nucleo recurrente de profundidad variable (recurrent-depth) basado en GDN-2, GQA y MoLA-16 con modulos de memoria dispersos Engram y UltraMemV2, lo que da un total de 11,67B parametros con solo 170M activos por token.

El repositorio contiene unicamente los pesos densos del nucleo en formato safetensors (230,9 MB, 133 tensores) junto con los artefactos del tokenizer (vocabulario de 49.152 tokens). Las tablas dispersas completas de Engram y UltraMemV2 permanecen en el checkpoint de entrenamiento original y aun no se han exportado como pesos de solo inferencia, por lo que el modelo tal como esta publicado no es funcional de extremo a extremo.

Es relevante ahora porque representa un snapshot de preentrenamiento (etapa 1, paso 270.501) tras 70,91B tokens, con metricas de perdida lm_loss = 2,285 y perplejidad 9,825, y porque su diseno de parametros activos muy reducidos (170M) apunta a escenarios de inferencia de bajo coste, aunque su estado actual es el de un artefacto de investigacion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: nucleo recurrente de profundidad variable GDN-2 + GQA + MoLA-16, con modulos de memoria dispersos Engram y UltraMemV2 |
| Parametros totales | 11,67B (170M activos; 111M nucleo con bucle + 1,5B Engram + 10,0B UltraMemV2) |
| Parametros activos | 170M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 133 tensores, 230,9 MB) + tokenizer.json |
| Vocabulario | 49.152 tokens |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida con un nucleo recurrente de profundidad variable (recurrent-depth) que combina GDN-2 (una variante de atencion lineal/gated delta), atencion GQA y MoLA-16 (mecanismo de mezcla por capas con 16 componentes). Sobre ese nucleo se anaden dos modulos de memoria dispersos: Engram (1,5B parametros) y UltraMemV2 (10,0B parametros), que concentran la mayor parte del total de parametros pero solo una fraccion minima se activa por token, resultando en 170M parametros activos. El tokenizer usa un vocabulario de 49.152 tokens.

El entrenamiento corresponde a un snapshot de la etapa 1 (paso 270.501) con 70,91B tokens vistos. La composicion del dataset es: fineweb_edu (30,92B), ultradata_stack_v3_l2 (15,46B), nemotron_cc_math_4plus (9,64B), scibase_filtered (6,45B), sangraha_ver_rom (4,54B) y wikipedia_en (3,90B). En el paso 270.500 las metricas registradas son lm_loss = 2,285, ppl = 9,825, router_entropy = 0,996 y mean_loops = 9,914 (numero medio de bucles del nucleo recurrente). No se documenta si hubo RLHF, DPO u otra fase de alineamiento posterior.

## Capacidades

- Generacion de texto en ingles a partir de un snapshot de preentrenamiento; no se documenta un modo de instrucciones ni fine-tuning de chat.
- Razonamiento y matematicas: el dataset incluye nemotron_cc_math_4plus (9,64B tokens), lo que sugiere exposicion a contenido matematico, aunque no hay evaluaciones publicadas.
- Codigo: no se documenta de forma explicita; el dataset incluye ultradata_stack_v3_l2, pero no hay evidencia de rendimiento en generacion de codigo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas (en).
- Capacidad especial: nucleo recurrente de profundidad variable (mean_loops ~9,9), con modulos de memoria dispersos Engram y UltraMemV2; no se documenta thinking mode, vision ni audio.

## Casos de uso

- Investigacion de arquitecturas eficientes: el modelo sirve como referencia reproducible para estudiar nucleos recurrentes de profundidad variable y modulos de memoria dispersos, gracias a que el repo publica pesos limpios (sin estados de optimizador) y metadatos de entrenamiento detallados (paso, tokens, metricas).
- Experimentos de bajo coste de inferencia: con 170M parametros activos, el nucleo denso (230,9 MB) puede cargarse en GPUs de consumo para probar el comportamiento del bucle recurrente, siempre que se complete la exportacion de los modulos dispersos.
- Analisis de enrutamiento y entropia: los valores de router_entropy (0,996) y mean_loops (9,914) permiten estudiar la dinamica del enrutador MoLA-16 y del bucle en tareas de lenguaje.
- Generacion de texto en ingles para prototipos academicos: util como baseline de preentrenamiento en tareas de continuacion de texto y evaluacion de perplejidad.
- Estudio de memorizacion y recuperacion: los modulos Engram y UltraMemV2 estan pensados para memoria dispersa, por lo que el modelo es candidato para investigar recuperacion de conocimiento factual una vez exportados los pesos completos.
- Benchmarking de eficiencia parametro-activo: comparar el rendimiento por parametro activo frente a transformers densos de tamano similar en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son de entrenamiento (paso 270.500): lm_loss = 2,285, ppl = 9,825, router_entropy = 0,996 y mean_loops = 9,914.

## Requisitos de hardware

- VRAM estimada para inferencia: el nucleo denso publicado ocupa 230,9 MB en safetensors (aproximadamente 0,23 GB en fp32/bf16 segun el tipo de tensor, no especificado). Los modulos dispersos Engram (1,5B) y UltraMemV2 (10,0B) no estan exportados, por lo que no se puede estimar la VRAM total real de inferencia.
- GPU recomendadas: no disponible; al no estar completos los pesos, no se puede recomendar un perfil de GPU con rigor.
- Cabe en GPU de consumo: el nucleo denso si cabria en cualquier GPU con mas de 1 GB de VRAM, pero el modelo completo no es ejecutable con los artefactos publicados.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura hibrida recurrente con modulos dispersos probablemente requiera un runtime especifico no publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible, y el estado incompleto de los pesos impide una comparacion funcional con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo incompleto: las tablas dispersas de Engram y UltraMemV2 no estan exportadas; el repositorio solo contiene el nucleo denso (230,9 MB), por lo que el modelo no puede ejecutarse de extremo a extremo tal como esta publicado.
- Es un snapshot de preentrenamiento (etapa 1, paso 270.501), sin fase de instrucciones ni alineamiento documentada; no es adecuado para uso conversacional directo.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Riesgo de alucinacion: al ser un modelo de preentrenamiento sin alineamiento, la probabilidad de generar contenido factualmente incorrecto es alta.
- Sesgos conocidos: no documentados, pero el dataset (fineweb_edu, wikipedia_en, nemotron_cc_math_4plus, etc.) puede introducir sesgos propios de corpus web en ingles.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas downstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Orthologos/Cortex-OSS-Flash-1.0
- Organizacion Orthologos Research: https://huggingface.co/Orthologos
- Dataset Scibase-filtered: https://huggingface.co/datasets/Orthologos/Scibase-filtered
