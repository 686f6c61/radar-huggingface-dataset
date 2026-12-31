# xThr45hx/VoidInput-Qwen3-0.6B-Tensor_G6-int4

## Resumen

VoidInput-Qwen3-0.6B-Tensor_G6-int4 es una version cuantizada a 4 bits de Qwen3-0.6B, desarrollada por xThr45hx y compilada especificamente para el TPU del Google Tensor G6 que equipa el Pixel 11. El modelo se distribuye en formato LiteRT/TFLite y esta pensado como reemplazo directo de los archivos de 8 bits del teclado chino VoidInput, manteniendo firmas, nombres, formas y orden de los tensores.

La propuesta resuelve la inferencia local de un modelo de lenguaje pequeno en el NPU de un telefono movil: tres ficheros TFLite (prefill de 16 y 32 tokens, y decode de un token) con pesos de 4 bits, rotacion Walsh-Hadamard en bloques de 512 y cuantizacion GPTQ con escalas OCTAV. La cache de contexto llega a 512 tokens.

Es relevante porque demuestra que una cuantizacion agresiva a 4 bits con rotacion y GPTQ puede igualar en calidad al modelo original (94,3% de acierto en caracteres homofonos frente al 95,0% de esta version) y multiplicar por cinco la velocidad de prefill respecto a la version de 8 bits en el mismo dispositivo (37 ms frente a 184 ms). No obstante, es un build independiente, no oficial, y solo funciona en Tensor G6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado con rotacion Walsh-Hadamard y GPTQ |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (cache del modelo compilado) |
| Tipos de cuantizacion | 4 bits (pesos), incluyendo la matriz de salida; escalas OCTAV, una por fila |
| Idiomas soportados | zh, en (pesos preparados mayoritariamente con texto chino; otros idiomas no probados) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (tres ficheros: prefill_16, prefill_32 y decode) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 0,6 mil millones de parametros. Sobre esa base se aplica una rotacion Walsh-Hadamard en bloques de 512 delante de cada grupo de matrices y delante de la matriz de salida; la rotacion forma parte del grafo y no altera el resultado del modelo sin cuantizar. A continuacion se cuantiza a 4 bits con GPTQ sobre escalas OCTAV (una escala por fila), incluyendo tambien la matriz de salida en 4 bits.

El proceso de cuantizacion uso 240 fragmentos de 512 tokens: frases tal y como las ve un teclado, Wikipedia en chino, conversaciones en chino y algo de ingles. La exportacion se hizo con `litert-torch` 0.12 y la extension de exportacion de VoidInput, y la compilacion con Google Tensor SDK 2.3 (beta) con ajustes por defecto. No hubo entrenamiento adicional: el autor indica explicitamente que los pesos solo se rotaron y redondearon a 4 bits.

La ablation publicada en la model card muestra el impacto de cada tecnica sobre 300 frases: el modelo original obtiene 94,3% de acierto y perplejidad 31,1; solo con OCTAV a 4 bits baja a 86,3% y perplejidad 63,6; anadiendo la rotacion Hadamard sube a 93,7% y 49,7; con GPTQ llega a 94,7% y 34,2; y la version final (matriz de salida en 4 bits, mas texto y mejores escalas) alcanza 95,0% y 33,8.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de 512 tokens.
- Prediccion de siguiente token y logits completos por token, orientada a tareas de teclado predictivo y conversion de pinyin a caracteres chinos.
- Manejo de caracteres homofonos en chino: 95,0% de acierto entre cuatro candidatos que suenan igual en 300 frases de Wikipedia.
- Soporte bilingue zh/en, con pesos calibrados principalmente en chino.
- Inferencia en tres modos: prefill de 16 tokens, prefill de 32 tokens y decode de un token, todos compilados para el NPU del Tensor G6.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Teclado chino predictivo en dispositivo: el modelo sustituye a los ficheros de 8 bits de VoidInput para sugerir el caracter correcto entre homofonos, con 95,0% de acierto y latencias de 37 ms en prefill_32 y 20 ms en decode sobre Pixel 11 Pro XL.
- Autocompletado de frases en movil sin conexion: al ejecutarse integramente en el NPU del Tensor G6, no requiere red ni envio de datos a servidores, lo que resulta adecuado para texto personal del usuario.
- Entrada de texto asistida en aplicaciones de mensajeria: la ventana de 512 tokens permite mantener contexto de la conversacion reciente para desambiguar caracteres y predecir la siguiente palabra.
- Prototipado de inferencia en NPU movil: los tres ficheros TFLite con firmas identicas a las de VoidInput permiten experimentar con cuantizacion a 4 bits en hardware Tensor sin reescribir la integracion.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye scripts en `recipe/` (q1.py, q2.py) ejecutados en Google Colab que reproducen el pipeline de rotacion Hadamard, GPTQ y compilacion, utiles como referencia para otros modelos pequenos.
- Sustitucion de runtime en pruebas de rendimiento: el autor compara su propio runtime (23 ms en prefill_32, 11 ms en decode) con LiteRT y verifica que los 4,86 millones de valores de salida son identicos, lo que sirve para validar implementaciones alternativas.

## Benchmarks y rendimiento

Resultados medidos en un Pixel 11 Pro XL el 31 de diciembre de 2026, comparando con los ficheros de 8 bits de VoidInput y con el modelo original:

| Metrica | Original | VoidInput 8 bits | Este modelo 4 bits |
|---|---|---|---|
| Caracter correcto entre 4 homofonos (300 frases) | 94,3% | 94,0% | 95,0% |
| 6 preguntas de prueba de VoidInput | no disponible | 6 de 6 | 6 de 6 |
| prefill_32 via LiteRT, sin root | no disponible | 184 ms | 37 ms |
| prefill_16 via LiteRT, sin root | no disponible | no medido | 31 ms |
| decode via LiteRT, sin root | no disponible | no medido | 20 ms |
| Perplejidad en 2.048 tokens de Wikipedia china | 31,1 | no disponible | 33,8 |
| Coincidencia de siguiente token mas probable | no disponible | no disponible | 80% |

Ablation de cuantizacion sobre las mismas 300 frases:

| Pesos | Caracter correcto | Perplejidad |
|---|---|---|
| Original | 94,3% | 31,1 |
| 8 bits | 94,7% | 31,2 |
| 4 bits, solo OCTAV | 86,3% | 63,6 |
| + rotacion Hadamard | 93,7% | 49,7 |
| + GPTQ | 94,7% | 34,2 |
| + matriz de salida en 4 bits, mas texto, mejores escalas (esta version) | 95,0% | 33,8 |

Con el runtime propio del autor (pixel-tensor-npu) los tiempos bajan a 23 ms en prefill_32 y 11 ms en decode, con salida identica bit a bit a LiteRT.

## Requisitos de hardware

- VRAM/RAM: no aplica en el sentido habitual; el modelo se ejecuta en el NPU del Tensor G6. El repositorio ocupa 1,7 GB y los tres ficheros TFLite pesan 314 MB, 315 MB y 309 MB respectivamente.
- GPU recomendadas: no disponible; el modelo no esta pensado para GPU.
- Compatibilidad: solo Tensor G6 (Pixel 11). Los ficheros no se ejecutan en otras chips ni en CPU, segun indica el autor.
- Despliegue: LiteRT (sin root) o el runtime propio pixel-tensor-npu. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 37 ms (prefill_32) y 20 ms (decode) con LiteRT; 23 ms y 11 ms con el runtime propio. El throughput no se reporta.
- Ajustes de compilador: por defecto y `bfloat16` generan el mismo fichero; `half` devuelve solo NaN; `sharding_intensity=extensive` da las mismas respuestas pero tarda mas del doble; una matriz de salida en 8 bits anade unos 60 ms por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (VoidInput-Qwen3-0.6B-Tensor_G6-int4) | 0,6B, 4 bits | 512 tokens | TFLite/LiteRT para Tensor G6 | Apache-2.0 | Hugging Face, build independiente |
| tgeng7/VoidInput-Qwen3-0.6B-LiteRT | 0,6B, 8 bits | no disponible | LiteRT | no disponible en la informacion | Hugging Face, oficial de VoidInput |
| Qwen/Qwen3-0.6B | 0,6B, precision original | no disponible en la informacion | safetensors | Apache-2.0 | Hugging Face, oficial |

Frente a la version de 8 bits de VoidInput, este modelo reduce el tamano de cada fichero a unos 310 MB y multiplica por aproximadamente cinco la velocidad de prefill_32 (37 ms frente a 184 ms) con calidad equivalente. Frente al Qwen3-0.6B original, pierde algo de perplejidad (33,8 frente a 31,1) pero gana ejecucion en NPU movil, algo que el modelo original no ofrece.

## Limitaciones y advertencias

- No es el modelo original: la perplejidad sube de 31,1 a 33,8 en 2.048 tokens de Wikipedia china y el siguiente token mas probable coincide solo en el 80% de las posiciones.
- Los pesos se prepararon mayoritariamente con texto chino; el comportamiento en otros idiomas no esta probado.
- Solo funciona en Tensor G6 (Pixel 11); no se ejecuta en otras chips ni en CPU.
- Es un build independiente, no oficial de VoidInput, y el autor indica que no se ha probado dentro de la aplicacion.
- La compilacion requiere el Google Tensor SDK 2.3 (beta), que no se distribuye con el repositorio y exige acceso propio.
- El contexto maximo de 512 tokens limita tareas que necesiten ventanas mas largas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; al ser un modelo de 0,6B cuantizado a 4 bits, la fidelidad de la generacion libre es limitada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; el autor indica que los cambios respecto al original son rotacion y redondeo a 4 bits, sin entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xThr45hx/VoidInput-Qwen3-0.6B-Tensor_G6-int4
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- VoidInput-Qwen3-0.6B-LiteRT (8 bits, oficial): https://huggingface.co/tgeng7/VoidInput-Qwen3-0.6B-LiteRT
- Repositorio VoidInput: https://github.com/tgeng/VoidInput
- Extension de exportacion de VoidInput: https://github.com/tgeng/VoidInput/blob/06069ef/scripts/qwen3_system1_extension.py
- Runtime propio del autor: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Scripts de receta: carpeta `recipe/` del repositorio del modelo (q1.py, q2.py)
