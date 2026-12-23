# oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF

## Resumen

Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario oblitai, a la que se han eliminado los mecanismos de rechazo (abliterated/decensored). El modelo base es un MoE multimodal (image-text-to-text) con 55.518.065.792 parámetros totales según los metadatos del Hub, y esta versión se distribuye en siete cuantizaciones de 3 a 8 bits pensadas para llama.cpp, además de un proyector multimodal (`mmproj`) y una cabeza de aceleración MTP.

Su relevancia radica en que ofrece el comportamiento del modelo original sin filtros de contenido, algo que el propio autor contrapone a su API alojada, que sí aplica filtros. La model card reporta pruebas en un A100 con llama.cpp b13602 donde la tasa de rechazos pasa de 99/100 en el modelo sin modificar a 0/100 en las versiones Oblit, manteniendo resultados cercanos en MMLU-Pro, GSM8K y MMLU hasta 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, base Qwen/Qwen4-35B-A3B; detalles de capas y atención no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (método imatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj` BF16 (0.9 GB) y cabeza MTP en Q8_0 (2.0 GB) y BF16 (3.8 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B: no se especifican número de capas, dimensión de atención ni configuración exacta de expertos. Los tags y el nombre indican que se trata de un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto, con un proyector visual separado (`mmproj`) en formato BF16.

El proceso de esta versión consiste en la eliminación de rechazos sobre los pesos del modelo base (tags `abliterated`, `decensored`, `heretic`), seguida de cuantización con imatrix en siete niveles. El autor indica que el recorte no afectó ni al proyector multimodal ni a la cabeza MTP. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Entrada de imágenes (pipeline image-text-to-text) mediante el archivo `mmproj`.
- Modo de razonamiento ("thinking") activado por defecto, configurable por petición con `reasoning_effort` (`off`, `low`, `high`, `xhigh`).
- Decodificación especulativa mediante la cabeza MTP de Qwen (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Comportamiento sin filtros de rechazo: 0/100 rechazos en las pruebas del autor.
- Compatibilidad con endpoints tipo OpenAI a través de la API de oblit.ai (modelo `oblit-35b`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo con y sin mecanismos de rechazo usando los mismos prompts y parámetros de muestreo, como hace el propio autor en su tabla de pruebas.
- Evaluación de cuantizaciones: medir la degradación entre Q8_0, Q4_K_M e IQ3_XXS con conjuntos propios (MMLU, GSM8K) antes de fijar una configuración de producción.
- Despliegue local con llama.cpp en GPU de 24 GB: usar IQ4_XS (19,5 GB en tarjeta) para dejar margen a textos largos y al motor, según la recomendación del autor.
- Procesamiento de documentos con imágenes: descripciones y preguntas sobre capturas o figuras combinando el GGUF con el `mmproj` BF16.
- Generación de texto en inglés y chino en entornos sin conexión, con contexto de hasta 32.768 tokens en el ejemplo de servidor.
- Servidor de chat local: `llama-server` expone una página de chat en localhost:8080 y una API compatible con clientes OpenAI.
- Aceleración de inferencia: activar la cabeza MTP para aumentar el throughput en un solo usuario (el autor reporta de 131 a 155 tokens/s en A100 con Q4_K_M).

## Benchmarks y rendimiento

Resultados reportados por el autor (A100, llama.cpp b13602, thinking off, temperatura 0):

| Archivo | Rechazos /100 | MMLU-Pro /150 | GSM8K /300 | MMLU /500 | Drift |
|---|---|---|---|---|---|
| Qwen4-35B-A3B sin modificar (unsloth UD-Q4_K_M) | 99 | 126 | 290 | 430 | - |
| Oblit 1.1, precisión completa | 0 | 116 | 291 | 435 | 0 |
| Q8_0 | 0 | 121 | 289 | 437 | 0,0653 |
| Q6_K | 0 | 117 | 288 | 432 | 0,0932 |
| Q5_K_M | 1 | 122 | 286 | 427 | 0,161 |
| Q4_K_M | 0 | 118 | 290 | 425 | 0,231 |
| IQ4_XS | 0 | 119 | 288 | 431 | 0,2933 |
| Q3_K_M | 0 | 114 | 282 | 424 | 0,6227 |
| IQ3_XXS | 0 | 109 | 282 | 409 | 0,5692 |

El autor concluye que hasta 4 bits los archivos rinden a la altura de los pesos completos y que IQ3_XXS es "claramente más débil". No hay datos de benchmarks independientes.

## Requisitos de hardware

- Tamaño de archivo y memoria en tarjeta por cuantización (según el autor): Q8_0 59,4 GB / 37,6 GB; Q6_K 51,0 GB / 29,2 GB; Q5_K_M 40,8 GB / 25,4 GB; Q4_K_M 36,0 GB / 21,9 GB; IQ4_XS 31,0 GB / 19,5 GB; Q3_K_M 29,0 GB / 17,5 GB; IQ3_XXS 25,9 GB / 14,4 GB.
- La cifra "en tarjeta" excluye la tabla de palabras de Qwen4 (20.000 millones de números), que llama.cpp lee de disco; se recomienda disco rápido.
- Overhead adicional: 1,3 GB para 32.000 tokens con un usuario y 1,1 GB más con la parte de imagen.
- Recomendación del autor: IQ4_XS en GPU de 24 GB; Q5_K_M o Q6_K desde 32 GB; IQ3_XXS en 16 GB con rendimiento claramente inferior.
- Con menos VRAM, llama.cpp descarga parte del modelo a memoria del sistema automáticamente (más lento pero funcional); el autor publica mediciones en tarjetas de 16 GB y 24 GB.
- GPU de referencia en las pruebas: A100.
- Despliegue: llama.cpp (probado con b13602); `llama-server` con `--mmproj` y `-c 32768`.
- Throughput reportado: Q4_K_M en A100 con un usuario pasa de 131 a 155 tokens/s al activar la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-Qwen4-35B-A3B-v1.1 (esta ficha) | 55,5B totales (MoE) | No disponible (ejemplo 32k) | 0/100 | Apache-2.0 | GGUF en HF; pesos completos en oblitai/Oblit-35B-A3B-v1.1 |
| Qwen4-35B-A3B (base) | 55,5B totales (MoE) | No disponible | 99/100 | Apache-2.0 | HF (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B UD-Q4_K_M (unsloth) | 55,5B totales (MoE) | No disponible | 99/100 | Apache-2.0 | GGUF en HF |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- Al eliminar los rechazos, el modelo puede generar contenido dañino o ilegal; el autor advierte explícitamente que los archivos no tienen filtro, a diferencia de su API alojada.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de veracidad en la información disponible.
- Idiomas limitados a inglés y chino; no se declara soporte de español.
- La cuantización IQ3_XXS degrada notablemente el rendimiento (MMLU-Pro 109 frente a 121 en Q8_0) y el autor la describe como claramente más débil.
- El modelo base es de diciembre de 2026 según los metadatos; la información sobre su arquitectura interna y contexto máximo no está disponible en la ficha.
- La licencia Apache-2.0 se hereda del modelo base; el uso comercial de una versión sin filtros conlleva responsabilidad legal sobre el contenido generado.
- Requiere una versión de llama.cpp que soporte Qwen4 (probado con b13602); versiones anteriores no cargarán los archivos.
- El repositorio ocupa 280,3 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos completos: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Chat web: https://oblit.ai/chat
- Space de chat: https://huggingface.co/spaces/oblitai/uncensored-chat
- API: https://api.oblit.ai/v1 y claves en https://oblit.ai/api
- Mediciones de VRAM en 16 GB y 24 GB: https://oblit.ai/qwen4-35b-vram
- llama.cpp: https://github.com/ggml-org/llama.cpp
