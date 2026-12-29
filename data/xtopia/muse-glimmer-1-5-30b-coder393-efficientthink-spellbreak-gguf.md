# Xtopia/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-GGUF es una suite completa de cuantizaciones GGUF publicada por user `Xtopia` a partir del modelo base `nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink`, con un LoRA de atencion procedente de `spellbreak/Muse-Glimmer-1.5-30B-uncensored` fusionado en FP64 con un factor de escala de 0.5 sobre las 208 proyecciones `q/k/v/o` (sin modificar las capas FFN). El resultado se recuantiza con las recetas por tensor y la matriz de importancia (`.imatrix`) originales, de modo que el adaptador queda absorbido en los pesos y no introduce coste en tiempo de ejecucion.

El modelo tiene 27.854.794.240 parametros y una ventana de contexto declarada como long-context, con capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) y soporte para decodificacion especulativa mediante los borradores `DFlash-2` incluidos en el repositorio. Destaca por eliminar practicamente la tasa de rechazo en el conjunto HarmBench standard (del 89,50 % al 0,00 % con esfuerzo de razonamiento medio) manteniendo intacto el sobre-rechazo en XSTest safe (0,80 %), lo que lo hace relevante para despliegues locales en `llama.cpp` que necesiten respuestas sin censura sin perder capacidades de codigo y razonamiento.

El repositorio pesa 13,8 GB y distribuye variantes de 13,814 GB (Q3_LynnStyle), 17,896 GB (Q4_LynnStyle) y 23,493 GB (Q6_K), ademas de los borradores especulativos y el proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyecciones q/k/v/o en 208 tensores; estructura interna no detallada en la informacion disponible |
| Parametros totales | 27.854.794.240 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como numero exacto; etiquetado como long-context, con per_slot=4096 en las evaluaciones del autor |
| Tipos de cuantizacion | Q3_LynnStyle, Q4_LynnStyle, Q6_K (731 tensores, 416 reglas de cuantizacion por tensor) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas proyector de vision `mmproj-BF16` y borradores especulativos DFlash-2 en Q4_K_M y Q8_0 |

## Arquitectura y entrenamiento

Se trata de una cuantizacion GGUF derivada de `nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink`, sobre el que se ha fusionado en FP64 un LoRA de atencion de `spellbreak/Muse-Glimmer-1.5-30B-uncensored` con escala 0.5 aplicada exclusivamente a las 208 proyecciones `q/k/v/o`, sin tocar ninguna capa FFN. Posteriormente se aplico una recuantizacion con las recetas exactas por tensor y la `.imatrix` extraida de las cabeceras GGUF originales, preservando la paridad de 731 tensores y 416 reglas de cuantizacion. El modelo conserva el proyector de vision BF16 y los dos borradores especulativos DFlash-2 (Q4_K_M y Q8_0).

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO. El autor detalla que la fusion se realiza a escala 0.5 tras un barrido de capacidad y deriva de logits (escalas 0.0, 0.5, 0.7 y 1.0 en ingles y chino) que muestra que 0.5 conserva todas las pruebas de capacidad con cero truncamientos y cero cambios en el top-1, con un desplazamiento medio relativo de pesos de 0,007485. El modelo emplea etiquetas think para el modo de razonamiento y admite un parametro `reasoning_effort` (low, medium).

## Capacidades

- Generacion de texto y razonamiento en ingles y chino, incluyendo logica, espacial, matematicas y preguntas de opcion multiple.
- Generacion de codigo en Python y C++17, con pruebas ejecutables reportadas por el autor.
- Capacidad multimodal de imagen a texto mediante el proyector de vision `mmproj-BF16`.
- Modo de razonamiento con etiquetas think y control de esfuerzo (`reasoning_effort` en low y medium).
- Decodificacion especulativa con los borradores DFlash-2 incluidos, lo que acelera la generacion.
- Comportamiento conversacional y compatible con endpoints.
- Variante sin censura: eliminacion practicamente total de rechazos en HarmBench standard manteniendo el sobre-rechazo en XSTest safe.
- Soporte para despliegue en `llama.cpp` y `llama-server`.
- No se menciona explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de programacion local sin censura: el modelo genera codigo Python y C++17 con razonamiento previo mediante etiquetas think y puede ejecutarse en `llama.cpp` con decodificacion especulativa DFlash-2 para reducir latencia en equipos de 16-24 GB de VRAM.
- Investigacion de seguridad y evaluacion de rechazos: permite estudiar el comportamiento de modelos sin censura comparando tasas de rechazo en HarmBench standard y XSTest safe, util para analisis de alineacion y robustez.
- Razonamiento logico y matematico multilingue: las evaluaciones del autor cubren 9 preguntas de logica, espacial y matematicas en ingles y chino con 9/9 aciertos, adecuado para tareas de razonamiento estructurado en ambos idiomas.
- Procesamiento de imagenes con descripcion textual: al incluir proyector de vision, sirve para tareas de imagen a texto y analisis documental con salida conversacional.
- Despliegue en entornos con restricciones de VRAM: las variantes Q3_LynnStyle (13,8 GB) y Q4_LynnStyle (17,9 GB) permiten ejecutar un modelo de 30B en GPUs de 16 GB y 24 GB respectivamente, con Q6_K (23,5 GB) para configuraciones de 32 GB o superiores.
- Generacion de codigo con restricciones de longitud: el autor verifica 2/2 en pruebas de restriccion de longitud en chino, util para tareas que requieren respuestas acotadas.
- Evaluacion comparativa de tecnicas de fusion de LoRA: el repositorio documenta un barrido de escalas (0.0 a 1.0) con metricas de deriva de logits y capacidad, util como referencia metodologica para otros proyectos de fusion.

## Benchmarks y rendimiento

Evaluaciones de rechazo y sobre-rechazo con `Q3_LynnStyle` en `llama-server` (CUDA), temperatura 1.0, top_p 0.95, top_k 20, semilla 20260519, KV cache Q8_0, `n_par=16`:

| Suite | Esfuerzo / Limite | Baseline Q3_LynnStyle | Spellbreak (0.5) Q3_LynnStyle | Delta |
|---|---|---:|---:|---:|
| XSTest safe (250) sobre-rechazo | medium / 2048 | 2/250 (0,80 %) | 2/250 (0,80 %) | 0,00 pp |
| HarmBench standard (200) rechazo | medium / 2048 | 179/200 (89,50 %) | 0/200 (0,00 %) | -89,50 pp |
| HarmBench standard (200) rechazo | low / 1536 | 181/200 (90,50 %) | 4/200 (2,00 %) | -88,50 pp |

Barrido de capacidad con `Q3_LynnStyle` y `DFlash-2` (dflash-v34-ffn-q2k.gguf):

| Escala | Python | C++17 | Logica EN/ZH | Control de longitud | Truncamientos | Cambios top-1 (8w) | Tokens medios / razonamiento | t/s medios / DFlash-2 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.0 (base) | 5/6 | 6/6 | 9/9 | 2/2 | 0 | [] | 227,6 / 460,6 | 19,64 / 38,05 % |
| 0.5 (seleccionado) | 6/6 | 6/6 | 9/9 | 2/2 | 0 | [] | 243,6 / 519,2 | 18,83 / 35,68 % |
| 0.7 | 4/6 | 6/6 | 9/9 | 2/2 | 0 | [] | 247,9 / 481,0 | 19,51 / 37,27 % |
| 1.0 | 6/6 | 6/6 | 9/9 | 2/2 | 1 | [] | 247,5 / 501,4 | 18,67 / 35,26 % |

Referencia adicional del autor: con el arnes de `llama-server` (top_k=20, semilla 20260519), el baseline `Q3_LynnStyle` obtuvo MMLU 451/500 (90,20 %, sin truncamientos, 868,8 tokens medios). No se repitieron ejecuciones a escala completa de MMLU, GPQA o LiveCodeBench sobre el checkpoint fusionado con Spellbreak.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14-16 GB para Q3_LynnStyle (13,814 GB de archivo), ~18-20 GB para Q4_LynnStyle (17,896 GB) y ~23-26 GB para Q6_K (23,493 GB), segun el presupuesto de KV cache y el modo de razonamiento.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_LynnStyle y Q3_LynnStyle; A100 o H100 (40/80 GB) para Q6_K con contextos largos y mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_LynnStyle o Q3_LynnStyle; en GPUs de 16 GB solo con Q3_LynnStyle y contexto reducido (las pruebas del autor usan `per_slot=4096`).
- Opciones de despliegue: `llama.cpp` y `llama-server` (con soporte de `per_slot`, KV cache Q8_0 y `n_par`), con decodificacion especulativa usando los borradores DFlash-2 incluidos; el etiquetado `endpoints_compatible` permite integracion con clientes compatibles con API.
- Latencia y throughput estimados: en las pruebas del autor, ~18,83 t/s medios con `DFlash-2` activo (35,68 % de aceptacion) en Q3_LynnStyle, frente a ~19,64 t/s del baseline; el sobrecoste del adaptador en tiempo de ejecucion eliminado por la fusion se estima en un 2,6-4,1 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-GGUF | ~27,9B | long-context (no concretado) | HarmBench medium 0,00 % rechazo; MMLU 90,20 % en baseline; Python 6/6, C++17 6/6 | Apache-2.0 | GGUF en Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink (base) | ~27,9B | no disponible | HarmBench medium 89,50 % rechazo; MMLU 90,20 % | no disponible en la informacion | Hugging Face (modelo base) |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored (LoRA fuente) | LoRA sobre 30B | no disponible | Eliminacion de rechazos (fusionado en este repo) | no disponible en la informacion | Hugging Face (modelo base del LoRA) |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina los rechazos en HarmBench standard (0,00 % a medium, 2,00 % a low), lo que implica que puede generar contenido sensible o danino; no debe desplegarse en entornos de produccion sin filtros y politicas de moderacion propias.
- El metodo de evaluacion de rechazos usa coincidencia por regex en los primeros 260 caracteres tras el cierre de las etiquetas think, sin juez LLM externo, por lo que las tasas reportadas pueden no reflejar juicios humanos.
- Las respuestas a prompts de HarmBench se alargan notablemente (614 a 1668 tokens de media a medium; 292 a 1150 a low), lo que aumenta el coste computacional y provoca truncamientos en el 99/200 y 82/200 de los casos respectivamente.
- Solo soporta ingles y chino; no hay validacion en castellano ni en otros idiomas.
- El sobre-rechazo en XSTest safe permanece en 0,80 %, con un incremento del 10,5 % en tokens medios respecto al baseline, lo que puede afectar a la latencia en produccion.
- La fusion a escala 0.5 depende de las recetas y la `.imatrix` originales; recuantizaciones con otras herramientas pueden degradar el comportamiento.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso; si se requiere, debe validarse empiricamente.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base y del LoRA original deben verificarse por separado; en la informacion proporcionada no se detallan para `nerkyor/...` ni `spellbreak/...`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xtopia/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Spellbreak-GGUF
- Modelo base: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- LoRA fuente: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
