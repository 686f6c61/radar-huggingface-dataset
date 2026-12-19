# olanokhin/micro-qwen4-umolt

## Resumen

micro-qwen4-UMoLT es un modelo de lenguaje hibrido de 15.220.082 parametros desarrollado por olanokhin, disenado para generar historias cortas a partir de una orden estructurada de hasta tres palabras y una serie de interruptores (dialogo, final triste, moraleja, giro argumental). Su objetivo es ejecutarse en un microcontrolador ESP32-S3 y en el navegador a traves de TensorLupa, lo que lo convierte en una pieza de investigacion sobre arquitecturas eficientes a escala minima.

El modelo parte de la arquitectura de Qwen3.8-Flash-Next (conocida como Qwen4 en transformers) y sustituye la capa de n-gramas por bucles del Mixture-of-Loops Transformer en forma de U, de ahi el sufijo UMoLT. Combina capas Gated DeltaNet con atencion y una mezcla de expertos en cada capa, con un total de unos 3 millones de parametros activos por token. Se distribuye en varias variantes: base preentrenada, instruct, instruct con entrenamiento consciente de cuantizacion (QAT) y formatos empaquetados para navegador y placa.

Es relevante porque demuestra que un modelo de 15M de parametros puede aprender a seguir instrucciones estructuradas y caber en 8 MB de flash, con evaluaciones publicadas de bits por byte y de cumplimiento de orden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + atencion + Mixture-of-Experts, con bucles U-MoLT 3+2 |
| Parametros totales | 15.220.082 |
| Parametros activos | Aproximadamente 3 millones por token |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | f32, 8 bits (formato mq4w para navegador), 4 bits W4R (para placa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, f32) y mq4w (imagen del motor C con merges del tokenizer) |

## Arquitectura y entrenamiento

La arquitectura consta de 5 capas de 192 neuronas de ancho: Gated DeltaNet, atencion, Gated DeltaNet, y despues Gated DeltaNet mas una capa que lee la memoria de bucle. La Gated DeltaNet usa 3 cabezas de valor de 32 x 32 con una cabeza de clave compartida. La capa de atencion (capa 2) tiene 4 cabezas de 64 y una cabeza clave-valor, sin codificacion posicional; la capa 5 solo lee la memoria de bucle. Cada capa incluye una mezcla de expertos con un experto compartido y 24 expertos de 192 neuronas, activando 2 por token. Los bucles U-MoLT 3+2 hacen que las capas 1 a 3 actuen como codificador y su salida normalizada sea la memoria de bucle del token; las capas 2 y 5 leen la memoria de bucle de tokens anteriores. En generacion se realiza una pasada por token.

El preentrenamiento (`base/`) se hizo desde cero sobre 514 millones de tokens de TinyStories V2. La variante `instruct/` se entreno desde `base/` sobre 120 millones de tokens de TinyStoriesInstruct. La variante `instruct-qat/` anadio 30 millones de tokens de entrenamiento consciente de cuantizacion para los pesos de 4 bits de la placa. El vocabulario es un BPE a nivel de byte con 4.096 tokens de texto, el token `<|endoftext|>` (id 0) y 31 slots para marcadores de orden (13 usados). La orden se expresa como secuencia de tokens con marcadores como `[USER]`, `[WORDS]`, `[FEATURES]`, `[DIALOGUE]`, `[TWIST]`, `[ASSISTANT]`, no como texto de chat.

## Capacidades

- Generacion de texto: escribe historias cortas en ingles a partir de una orden de hasta tres palabras.
- Seguimiento de orden estructurada: respeta marcadores de palabras y caracteristicas (dialogo, final triste, moraleja, giro).
- Control de finalizacion: cierra la historia con `<|endoftext|>` de forma autonoma en el 99,9% de los casos.
- Razonamiento y codigo: no disponibles; el modelo esta especializado en narracion breve.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de orden con marcadores reservados (foreshadowing y conflicto existen como marcadores pero no se entrenaron), y ejecucion en microcontrolador ESP32-S3 y en navegador via TensorLupa.

## Casos de uso

- Generacion de cuentos infantiles personalizados: el modelo recibe tres palabras y caracteristicas opcionales y produce una historia breve en ingles, adecuada para aplicaciones educativas o de entretenimiento en dispositivos de bajo coste.
- Demostracion de inferencia en microcontrolador: al caber en 8 MB en formato W4R, permite ejecutar generacion de texto en un ESP32-S3 sin conexion, util para prototipos de dispositivos interactivos.
- Experimento educativo en navegador: la variante de 8 bits (15,6 MB) se ejecuta en TensorLupa y permite inspeccionar cada paso del modelo, ideal para docencia sobre arquitecturas hibridas y cuantizacion.
- Investigacion sobre arquitecturas eficientes: sirve como banco de pruebas para comparar Gated DeltaNet, atencion y bucles U-MoLT a escala minima con metricas de bits por byte.
- Evaluacion de QAT: la variante `instruct-qat/` permite estudiar como el entrenamiento consciente de cuantizacion recupera calidad en 4 bits frente a f32.
- Generacion de datos sinteticos de texto corto: puede producir historias etiquetadas con caracteristicas controladas para aumentar datasets de narracion breve en ingles.
- Pruebas de seguimiento de instrucciones en modelos diminutos: la metrica de palabras solicitadas encontradas (79,8% sin bonus, 99,8% con bonus) sirve para validar tecnicas de decodificacion guiada.

## Benchmarks y rendimiento

Bits por byte (bpb) en historias retenidas de TinyStories V2 (menor es mejor):

| Modelo | bpb |
|---|---|
| base sin bucles, mismo tamano y tokens | 0,4264 |
| `base/` (U-MoLT 3+2) | 0,4201 |
| `instruct/`, media de receta sobre 3 semillas | 0,4371 ± 0,0001 |

Escritura a partir de orden (`instruct/`, 3 semillas, 2.000 ordenes retenidas por semilla, temperatura 0,6, top-k 40, min-p 0,02):

| Metrica | Muestreo simple | Con bonus de palabras del studio |
|---|---|---|
| Palabras solicitadas encontradas en la historia | 79,8 ± 1,1% | 99,8% |
| Las tres palabras en una misma historia | 48,6 ± 2,4% | 99,4 a 99,6% |
| El modelo termino la historia por si mismo | 99,9% | 99,9% |

Cuantizacion de 4 bits para la placa (bpb del motor C en 2.000 historias retenidas):

| Variante | f32 | W4R, 4 bits |
|---|---|---|
| `instruct/`, sin QAT | 0,4360 | 0,4670 (+7,1%) |
| `instruct-qat/` | 0,4476 | 0,4467 |

Ordenes en el modelo de 4 bits (`instruct-qat/` con pesos W4R, mismas 2.000 ordenes retenidas, semillas 0, 1 y 2, media ± mitad del rango):

| Metrica | `instruct/`, f32 | `instruct-qat/`, W4R |
|---|---|---|
| Palabras solicitadas encontradas, sin bonus | 78,9 ± 0,4% | 78,4 ± 0,6% |
| Las tres palabras, sin bonus | 46,3 ± 1,4% | 45,6 ± 1,1% |
| Palabras solicitadas encontradas, con bonus | 99,8% | 99,9% |
| El modelo termino la historia por si mismo | 99,9% | 99,6 a 99,8% |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en f32 para los pesos (el repo completo ocupa 0,2 GB); 15,6 MB en formato de 8 bits y 8,0 MB en W4R de 4 bits.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo esta pensado para ejecucion en CPU, navegador y microcontrolador, no requiere GPU dedicada.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: MLX (libreria declarada), motor C propio para el formato mq4w, TensorLupa en navegador, y firmware para ESP32-S3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| micro-qwen4-UMoLT | 15,2M (3M activos) | 512 tokens | Apache 2.0 | Hugging Face, GitHub, TensorLupa |
| Modelos TinyStories tipicos (p. ej. GPT-Neo pequeno) | 10M-125M | 256-512 tokens | Variable | Hugging Face |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Hugging Face (arquitectura de partida) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Especializado en historias cortas de TinyStories; no es adecuado para codigo, matematicas, razonamiento general ni tareas de agente.
- Riesgo de alucinacion y de deriva narrativa fuera del dominio de entrenamiento.
- Los marcadores de foreshadowing y conflicto estan reservados pero no se entrenaron, por lo que no deben usarse.
- El bonus de palabras del studio es una tecnica de decodificacion externa; sin el, la tasa de inclusion de las tres palabras cae al 48,6%.
- La cuantizacion a 4 bits sin QAT degrada el bpb un 7,1%; se recomienda usar `instruct-qat/` para la placa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta afiliado a Qwen ni a Alibaba Cloud; "Qwen" solo designa la arquitectura de partida.
- No se han publicado benchmarks estandar, por lo que la evaluacion se limita a metricas propias del autor.

## Enlaces

- Hugging Face: https://huggingface.co/olanokhin/micro-qwen4-umolt
- GitHub (codigo, scripts de entrenamiento y decisiones de diseno): https://github.com/olanokhin/micro-qwen4-umolt
- Registros de decisiones de arquitectura: https://github.com/olanokhin/micro-qwen4-umolt/tree/main/docs/adr
- TensorLupa (demo en navegador): https://tensorlupa.com
- Paper Mixture-of-Loops Transformer: https://arxiv.org/abs/2611.34923
- Paper de referencia (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset TinyStoriesInstruct: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
- Arquitectura de partida Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
