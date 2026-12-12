# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit

## Resumen

OpenInline Go FIM 1.5B · MLX-4bit es una conversión cuantizada a 4 bits del modelo OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16, un ajuste fino de Qwen2.5-Coder-1.5B Base especializado en completado de código Go mediante fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto experimental (v0.1.0) centrado en completado de código autónomo para editores, y está pensado para ejecutarse en silicio de Apple mediante MLX-LM. El modelo resuelve el problema de autocompletar expresiones Go en el cursor de un editor, recibiendo el prefijo y el sufijo del contexto mediante los tokens FIM de Qwen.

La relevancia de esta variante concreta es su tamaño reducido (1.543.714.304 parámetros, repo de 0,9 GB) y su cuantización affine en grupos de 64 pesos, que permite ejecutar un modelo de completado en un Mac con memoria limitada. El autor recomienda MLX 8-bit para calidad y sitúa esta versión 4-bit como opción cuando la memoria es escasa. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors para la librería MLX.

No se trata de un modelo conversacional general: la model card indica explícitamente que debe usarse con decodificación greedy y sin plantilla de chat, alimentándolo con los tokens de prefijo, sufijo y middle de FIM. Los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste LoRA para fill-in-the-middle en Go |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (quantizacion affine en grupos de 64 pesos); existen variantes MLX 8-bit, BF16 y GGUF (Q8_0, Q4_K_M) del mismo modelo |
| Idiomas soportados | no disponible (especializado en codigo Go; el modelo base Qwen2.5-Coder es multilingue en codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 868,6 MB), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base, congelado en BF16, sobre el que OpenInline entrenó factores LoRA en FP32 (rank 16, alpha 32, una pasada) aplicados a las proyecciones Q, K, V y output de las capas 16 a 27. El paso 320 fue seleccionado por menor pérdida sobre 453 ejemplos de validación. Posteriormente se fusionaron los pesos y se cuantizaron en `model.safetensors` con MLX-LM 0.32.3.dev8+g0d4d3d04f, añadiendo índice de pesos y reserializando los ficheros del tokenizer.

El conjunto de entrenamiento, G06, se construye a partir de 20.000 huecos (gaps) extraídos de 16.024 ficheros de 1.213 proyectos del dataset Go Fix SFT. Se excluyeron 73 ficheros marcados junto con sus grupos duplicados, se reemplazaron 100 ejemplos y se entrenó desde el modelo base original. Las licencias registradas de los repositorios de origen son Apache-2.0, MIT, ISC y BSD 2 y 3 cláusulas, con la advertencia de que el cribado automatizado puede omitir términos a nivel de fichero o de terceros. El adaptador original tiene SHA-256 `bd67abc69e862a2b96d9c6f27d642cf16d0afa7a6f30bb1a439183614466d702` y el modelo BF16 fusionado `bcb9ba88c87b64b2df8828761be67c554893934e60564d2f9676cd1d44f4b3d6`.

## Capacidades

- Completado de código Go mediante fill-in-the-middle: recibe prefijo y sufijo con los tokens FIM de Qwen y genera el fragmento intermedio.
- Generación de expresiones y sentencias cortas de Go en contexto de editor.
- Uso recomendado con decodificación greedy y sin plantilla de chat.
- Decodificación de IDs de token directamente para preservar espacios en blanco iniciales (el streaming de texto por defecto los recortaba en las pruebas del autor).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- Capacidades multilingües: no disponibles como dato declarado; el modelo está especializado en Go.
- No dispone de modo thinking documentado.

## Casos de uso

- Autocompletado en el editor para Go: integrado en un plugin de editor, el modelo recibe el texto antes y después del cursor con los tokens FIM y devuelve la expresión que falta, con una latencia medida de 78 ms de mediana y 160 ms de p95 en Mac Studio.
- Relleno de operandos y expresiones en refactorizaciones: útil para completar fragmentos donde el programador ya conoce el sufijo, como el segundo operando de una suma o los argumentos de una llamada.
- Asistencia en entornos con memoria limitada: la cuantización 4-bit (868,6 MB de pesos) permite ejecutar el modelo en Mac con poca RAM, a costa de una pérdida de exactitud frente a 8-bit (101 frente a 117 aciertos exactos sobre 200 huecos frescos).
- Prototipado local de herramientas de completado: al ser un modelo pequeño y con licencia Apache-2.0, sirve para validar pipelines de FIM en MLX-LM antes de pasar a variantes de mayor calidad.
- Evaluación comparativa de precisiones: las variantes MLX 4-bit, MLX 8-bit, BF16 y GGUF del mismo modelo permiten medir el compromiso entre memoria, latencia y exactitud en el mismo hardware.
- Completado en flujos de edición con verificación posterior: dado que el modelo puede inventar APIs y generar código incorrecto que compila, encaja en un pipeline donde las inserciones se inspeccionan y se pasan tests automáticos antes de aceptarse.
- Investigación sobre completado de código en Go: el modelo y sus métricas publicadas (conjuntos fresh, regression, behavioral y HumanEval-X Go) sirven como línea base reproducible para experimentos de FIM.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La medición se realizó en un Mac Studio, con oMLX en build de desarrollo local para las cinco primeras filas y llama.cpp v1.1.1 para las filas GGUF. La columna de latencia mide tiempo extremo a extremo sobre 512 casos de editor en Go.

| Modelo | Fresh exacto /200 | Regression exacto /582 | Behavioral passes /107 | Passes <250 ms /107 | HumanEval-X Go /146 | Mediana / p95 ms |
|---|---:|---:|---:|---:|---:|---:|
| Base Q8 | 100 | 221 | 48 | 45 | 129 | 157 / 462 |
| Base Q8 + LoRA | 118 | 280 | 53 | 53 | 129 | 85 / 185 |
| Fused BF16 | 114 | 275 | 53 | 53 | 129 | 95 / 229 |
| MLX 8-bit | 117 | 279 | 54 | 54 | 130 | 83 / 180 |
| MLX 4-bit | 101 | 252 | 49 | 49 | 126 | 78 / 160 |
| GGUF Q8_0 | 116 | 294 | 54 | 54 | 129 | 126 / 237 |
| GGUF Q4_K_M | 113 | 289 | 50 | 50 | 131 | 114 / 227 |

El autor señala que la diferencia de MLX 4-bit frente a su base Q8 es de +0,5 puntos porcentuales en el conjunto fresh, con intervalo de confianza del 95 % de −5 a +6 puntos, es decir, sin ventaja clara. El conjunto fresh usa dos huecos por proyecto de 100 repositorios Go adicionales sin solapamiento con el conjunto de ajuste fino; el autor advierte que estos huecos cortos y seleccionados pueden ser más fáciles que tareas reales de edición. En el conjunto de regresión, 18 de los 20 casos que solo acertaba Q8_0 frente a MLX 8-bit diferían únicamente en espacios en blanco circundantes. Los pases de HumanEval-X son cotas inferiores; para MLX 4-bit quedaron sin resolver 4 casos en la suite behavioral y 1 en HumanEval-X. No hay medición de campo de aceptación por parte de desarrolladores.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos 4-bit ocupan 868,6 MB; el repo completo son 0,9 GB. La memoria total necesaria para inferencia es mayor por el contexto y los buffers de MLX, pero no se publica una cifra concreta.
- Hardware objetivo: Apple silicon con MLX-LM; las mediciones se hicieron en un Mac Studio.
- GPU recomendadas: no disponibles para CUDA; el formato es específico de MLX, no de CUDA. Para GPUs NVIDIA habría que usar las variantes GGUF o BF16.
- ¿Cabe en GPU de consumo? No hay datos para GPUs de consumo; el modelo está orientado a Mac. Por tamaño, un modelo de 1,5B en 4-bit es compatible con equipos de gama media, pero no se aportan cifras de VRAM para GPU.
- Opciones de despliegue: MLX-LM (`mlx_lm.load` y `stream_generate`) para esta variante; llama.cpp para las variantes GGUF; el autor menciona oMLX como build de desarrollo usado en las pruebas.
- Latencia y throughput: mediana de 78 ms y p95 de 160 ms sobre 512 casos de editor en Go en Mac Studio. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

Comparación entre las variantes del mismo modelo publicadas por el autor, que comparten arquitectura y datos de entrenamiento y difieren en precisión y formato.

| Modelo | Parámetros | Formato | Fresh exacto /200 | HumanEval-X Go /146 | Mediana ms | Licencia |
|---|---|---:|---:|---:|---:|---|
| MLX 4-bit (este) | 1,5B | MLX safetensors | 101 | 126 | 78 | Apache-2.0 |
| MLX 8-bit | 1,5B | MLX safetensors | 117 | 130 | 83 | Apache-2.0 |
| Fused BF16 | 1,5B | safetensors | 114 | 129 | 95 | Apache-2.0 |
| GGUF Q4_K_M | 1,5B | GGUF | 113 | 131 | 114 | Apache-2.0 |
| GGUF Q8_0 | 1,5B | GGUF | 116 | 129 | 126 | Apache-2.0 |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores de la misma categoría (por ejemplo, otros modelos de completado Go de 1-2B); ese dato figura como no disponible.

## Limitaciones y advertencias

- El modelo puede duplicar rutas o delimitadores, inventar APIs y producir código incorrecto que compila; el autor recomienda inspeccionar las inserciones y ejecutar tests antes de confiar en ellas.
- La cuantización 4-bit pierde exactitud frente a 8-bit: 101 frente a 117 aciertos exactos en el conjunto fresh, sin ventaja estadísticamente clara sobre la base Q8.
- El streaming de texto por defecto recortaba espacios en blanco iniciales en las pruebas del autor; hay que decodificar IDs de token directamente y preservar el whitespace al insertar la respuesta.
- El conjunto de evaluación fresh puede ser más fácil que tareas reales de edición, según el propio autor; no hay medición de aceptación en campo.
- El adaptador LoRA solo es compatible con el modelo Base 1,5B sin adaptar; aplicarlo a un checkpoint fusionado duplicaría la especialización, y los checkpoints Instruct y 7B son incompatibles.
- Riesgo de sesgos: no se documentan sesgos específicos en la información disponible.
- El cribado de licencias del dataset de entrenamiento es automatizado y puede omitir términos a nivel de fichero o de terceros; conviene revisar las licencias y avisos de terceros del dataset Go Fix SFT.
- La licencia del modelo es Apache-2.0, pero el uso comercial debe considerar también las licencias del código de entrenamiento y del modelo base.
- No se declaran idiomas soportados ni longitud de contexto; el uso previsto es completado de código Go, no conversación general.
- Modelo experimental v0.1.0 con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Modelo BF16 base de la cuantización: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Modelo base Qwen2.5-Coder-1.5B (revisión usada): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset Go Fix SFT (revisión usada): https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Licencias y avisos de terceros del dataset: https://huggingface.co/datasets/sumpterc/go-fix-sft/blob/2437eac046ed6318d9b42d332b54ca516bdb5959/third_party/THIRD_PARTY_LICENSES.txt
- Repositorio del proyecto OpenInline: https://github.com/OpenInline/OpenInline
