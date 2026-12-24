# Xylolabs/Qwen3-1.7B-MLX-4bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3-1.7B de Alibaba, empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer causal de 1.700 millones de parametros optimizado para generacion de texto, conversacion, razonamiento y codigo, con soporte nativo de modo pensamiento (etiquetas think) y ventana de contexto de 32K tokens. La cuantizacion ha sido realizada por Xylolabs con un presupuesto inferior a 4,5 bits por peso (bpw), lo que reduce el repositorio a aproximadamente 1,0 GB.

La relevancia de esta variante radica en que permite ejecutar un modelo de 1.7B en portatiles y equipos de sobremesa con Apple Silicon y solo 16 GB de memoria unificada manteniendo una ventana completa de 32K. Los datos publicados por el autor muestran una divergencia KL media de 0,095 frente a la referencia en BF16 sobre WikiText-2 y una coincidencia top-1 del 85,87 %, lo que orienta su uso hacia escenarios limitados por memoria donde se acepta una perdida de fidelidad respecto a la version de 8 bits.

Es importante senalar que la cuantizacion 4-bit de Xylolabs exhibit una degradacion notable mayor que sus variantes 6-bit y 8-bit (KL de 0,0059 y 0,0036 respectivamente), por lo que conviene reservarla para entornos con restricciones estrictas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) del modelo base Qwen3-1.7B, cuantizado en 4 bits mediante MLX |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); recuento exacto del checkpoint cuantizado no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.000 tokens (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit MLX con presupuesto inferior a 4,5 bpw; el autor publica variantes hermanas en 3, 6 y 8 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion directa del checkpoint Qwen/Qwen3-1.7B (revision `70d244cc`), un transformer causal de 1.700 millones de parametros entrenado por Alibaba. La transformacion a MLX 4-bit consiste en una cuantizacion post-entrenamiento que reduce el peso de cada tensor por debajo de 4,5 bits, sin reentrenamiento adicional documentado en la informacion disponible. No se publican detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens consumidos ni la composicion del corpus en esta ficha.

Xylolabs acompanha esta variante de una evaluacion de fidelidad frente al modelo en BF16: la divergencia KL media sobre WikiText-2 es 0,095176 y la coincidencia top-1 es 85,87 %; en el conjunto de chat, KL 0,085936 y top-1 87,73 %. El autor compara estos numeros con sus propias cuantizaciones de 3, 6 y 8 bits, lo que permite calibrar la perdida de calidad frente a la memoria ocupada. No se documentan tecnicas como decodificacion especulativa ni atencion lineal en esta variante.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte del formato chat de Qwen3.
- Razonamiento explicito mediante modo pensamiento (etiquetas think), heredado del modelo base.
- Generacion de codigo y resolucion de problemas matematicos propios de Qwen3-1.7B.
- Contexto de hasta 32.000 tokens, suficiente para documentos largos y conversaciones extensas.
- Capacidades multilingues del modelo base no documentadas especificamente en esta ficha.
- Soporte de tool calling y function calling: no confirmado de forma explicita en la informacion disponible; debe verificarse contra la model card de Qwen/Qwen3-1.7B.
- Capacidades de agente y razonamiento multi-paso: dependen del modelo base y no estan verificadas en esta variante cuantizada.
- Ejecucion local en Apple Silicon mediante `mlx` y `mlx-lm`.

## Casos de uso

- Asistente local en portatil Mac con 16 GB de memoria unificada: la cuantizacion de 4 bits ocupa ~1,0 GB en disco y cabe holgadamente en el presupuesto de memoria, permitiendo ejecutar conversaciones con 32K tokens de contexto sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: con `mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-4bit` se puede validar el comportamiento del modelo en minutos sobre un MacBook Air, antes de decidir si se necesita la variante de 8 bits para produccion.
- Resumen de documentos medianos en local: la ventana de 32K permite procesar articulos tecnicos o informes de decenas de paginas en una sola pasada sin infraestructura externa.
- Generacion asistida de codigo en entornos con restricciones de memoria o sin conexion a Internet, integrada como plugin en un editor via llamadas locales al motor MLX.
- Evaluacion comparativa de cuantizaciones en un pipeline interno: el autor publica KL y top-1 frente a BF16, de modo que un equipo puede reproducir su propia bateria de pruebas para decidir entre las variantes 3, 4, 6 y 8 bits.
- Educational demos y talleres sobre IA open source en Apple Silicon: un modelo de 1.7B en 4 bits se carga rapidamente en Macs modestos y permite ilustrar cuantizacion, formato MLX y calidad de inferencia.
- Procesamiento por lotes de texto en un Mac Studio o Mac mini con 48-256 GB: la baja huella de memoria permite mantener varias instancias en paralelo para tareas de clasificacion, extraccion o generacion masiva.

## Benchmarks y rendimiento

El autor publica una tabla de fidelidad respecto al modelo BF16 del mismo Qwen3-1.7B en tres conjuntos (WikiText-2, chat y prosa reservada), con divergencia KL media, coincidencia top-1 y una "answer check" de 7 preguntas:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta) | 0,990 | 0,095176 | 85,87 % | 0,085936 | 87,73 % | 0,095957 | 85,58 % | 6/7 |
| Xylolabs MLX 6-bit | 1,504 | 0,005933 | 96,69 % | 0,005041 | 96,99 % | 0,006148 | 96,39 % | 6/7 |
| Xylolabs MLX 8-bit | 1,828 | 0,003646 | 97,16 % | 0,002889 | 97,57 % | 0,003697 | 97,17 % | no publicado |
| Xylolabs MLX 3-bit | 0,749 | 0,379982 | 74,52 % | 0,350496 | 76,42 % | 0,388331 | 72,34 % | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada minima: la tabla del autor reporta que cabe en un MacBook Air o Mac mini con 16 GB y deja margen para 32K de contexto. El repositorio ocupa ~1,0 GB.
- GPUs recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) por el formato MLX; no es ejecutable directamente en GPUs NVIDIA con vLLM o TGI sin conversion a otro formato.
- Equipos donde cabe: MacBook Air / Mac mini 16 GB, MacBook Pro 24/36/48/64 GB, Mac Studio 64/128 GB, Mac Studio Ultra 256 GB, segun la tabla del autor.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), y presumiblemente servidores compatibles con `mlx-lm` como `mlx_lm.server`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en el formato MLX.
- Throughput y latencia: no se publican cifras de tokens por segundo en la informacion disponible.
- Consumo de memoria durante la inferencia: no se cuantifica de forma explicita; el autor indica el ajuste con 32K de contexto en 16 GB, sin desglose.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente a BF16 (WikiText-2 KL / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7B (cuantizado 4-bit) | 32K | 0,095 / 85,87 % | Apache 2.0 | Repositorio HF, 256 descargas, formato MLX |
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7B (cuantizado 6-bit) | 32K | 0,0059 / 96,69 % | Apache 2.0 | Repositorio HF, mismo autor |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7B (cuantizado 8-bit) | 32K | 0,0036 / 97,16 % | Apache 2.0 | Repositorio HF, mismo autor |
| Qwen/Qwen3-1.7B (BF16, base) | 1,7B | 32K (por confirmar en model card) | referencia | Apache 2.0 | Repositorio HF oficial |

Alternativas comparables de otros autores (p. ej. otras cuantizaciones 4-bit de Qwen3-1.7B en GGUF o MLX): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La degradacion frente al modelo BF16 es notable en la variante 4-bit (KL de ~0,095), considerablemente mayor que en las variantes 6-bit y 8-bit del mismo autor (~0,004-0,006). Para tareas sensibles a la fidelidad, se recomienda valorar 6 u 8 bits.
- El "answer check" de 7 preguntas es una prueba muy pequena (6/7 aciertos) y no constituye una evaluacion robusta de calidad.
- Solo se ejecuta en Apple Silicon con el runtime MLX; no es portable directamente a GPUs NVIDIA ni a entornos CUDA sin conversion a otro formato (GGUF, safetensors estandar, etc.).
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento en la informacion disponible; las limitaciones del modelo base Qwen3-1.7B (alucinacion, sesgos de idioma, conocimiento con fecha de corte) se heredan y pueden verse acentuadas por la cuantizacion.
- La ventana de 32K es una afirmacion del autor en la tabla de hardware; conviene verificarla contra la model card oficial de Qwen/Qwen3-1.7B.
- El recuento de parametros de la ficha de Hugging Face aparece sin verificar por el autor; no deben inferirse tamanos de peso ni VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones de redistribucion del propio cuantizador.
- El repositorio tiene un numero bajo de descargas (256) y 0 likes, lo que sugiere poca validacion por parte de la comunidad; aplicar pruebas propias antes de adoptarlo en produccion.
- El campo de idiomas no esta declarado en la ficha; si el caso de uso es en castellano, debe verificarse el rendimiento del modelo base en este idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B (revision `70d244cc`)
- Variante hermana 8-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Guia del Model Zoo del autor: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-4bit/
- Motor de inferencia `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados del autor: archivo `BENCHMARKS.md` en la raiz del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
