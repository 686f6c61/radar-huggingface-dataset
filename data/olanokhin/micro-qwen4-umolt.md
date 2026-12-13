# olanokhin/micro-qwen4-umolt

## Resumen

micro-qwen4-UMoLT es un modelo de lenguaje hibrido de 15.220.082 parametros (aproximadamente 3 millones activos por token) desarrollado por el usuario olanokhin. Su proposito es generar micro-relatos cortos a partir de una orden estructurada: hasta tres palabras clave y una serie de modificadores (dialogo, final tragico, moraleja, giro argumental). Esta disenado especificamente para ejecutarse en un microcontrolador ESP32-S3 y en el navegador a traves de la plataforma TensorLupa, lo que lo convierte en un caso de estudio de inferencia en el borde (edge inference).

La arquitectura parte de la familia Qwen (concretamente de Qwen3.8-Flash-Next, cuyo codigo figura en transformers como el experimental Qwen4), pero no es una copia reducida: el autor elimino la capa de n-gramas del diseno original y la sustituyo por bucles del Mixture-of-Loops Transformer en una forma en U que Qwen no emplea, de ahi el sufijo UMoLT. Combina capas Gated DeltaNet, atencion y una mezcla de expertos en cada capa, sobre un vocabulario de 4.096 tokens y un contexto de 512 tokens.

Es relevante ahora porque demuestra que un modelo con mezcla de expertos, capas de estado lineal y atencion hibrida puede caber en 8 MB en formato de 4 bits y ejecutarse en hardware de menos de un euro, manteniendo una fidelidad alta en la tarea para la que fue entrenado. La publicacion incluye pesos base, instruct, instruct con entrenamiento consciente de cuantizacion (QAT) y los binarios empaquetados para navegador y placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + atencion + Mixture-of-Experts con bucles U-MoLT 3+2 |
| Parametros totales | 15.220.082 |
| Parametros activos | Aproximadamente 3 millones por token |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | f32 (original), 8 bits (navegador), 4 bits W4R (placa), con variante QAT |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, f32), .mq4w (binario del motor C, 8 bits y 4 bits W4R) |

## Arquitectura y entrenamiento

El modelo tiene 5 capas de 192 dimensiones: Gated DeltaNet, atencion, Gated DeltaNet, Gated DeltaNet y una capa final que lee la memoria de bucle. La Gated DeltaNet usa 3 cabezas de valor de 32x32 con una cabeza de clave compartida. La capa de atencion (capa 2) tiene 4 cabezas de 64 con una sola cabeza clave-valor y sin codificacion posicional; la capa 5 lee unicamente la memoria de bucle. Cada capa incorpora una mezcla de expertos con un experto compartido y 24 expertos de 192 neuronas, activando 2 por token.

Los bucles U-MoLT 3+2 funcionan asi: las capas 1 a 3 actuan como codificador y su salida normalizada constituye la memoria de bucle del token; las capas 2 y 5 leen la memoria de bucle de los tokens anteriores. En generacion se realiza una sola pasada por token. El vocabulario consta de 4.096 tokens de texto, el token `<|endoftext|>` (id 0) y 31 ranuras para marcadores de orden (13 en uso). El modelo base se entreno desde cero con 514 millones de tokens de TinyStories V2; la version instruct se entreno sobre el base con 120 millones de tokens de TinyStoriesInstruct; la version QAT anadio 30 millones de tokens de entrenamiento consciente de cuantizacion para los pesos de 4 bits. Las ordenes se representan como secuencias de tokens con marcadores como `[USER]`, `[WORDS]`, `[FEATURES]`, `[DIALOGUE]`, `[BAD_ENDING]`, `[MORAL]`, `[TWIST]` y `[ASSISTANT]`.

## Capacidades

- Generacion de micro-relatos cortos (hasta tres palabras clave) en ingles.
- Control condicional mediante marcadores de orden: dialogo, final tragico, moraleja y giro argumental.
- Cierre autonomo del relato con `<|endoftext|>` en el 99,9% de los casos.
- Tokenizacion byte-level BPE con 4.096 tokens de texto.
- Inferencia en microcontrolador ESP32-S3 con pesos de 4 bits W4R (8 MB).
- Inferencia en navegador mediante TensorLupa con pesos de 8 bits (15,6 MB).
- Inspeccion paso a paso de la generacion en el estudio de TensorLupa.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Demostracion educativa de inferencia en el borde: el modelo cabe en 8 MB y se ejecuta en un ESP32-S3, lo que permite ilustrar en un aula o taller como funciona un transformer hibrido con MoE en hardware embebido.
- Generacion de cuentos infantiles controlados: con tres palabras y un modificador (por ejemplo, moraleja o giro), el modelo produce micro-relatos coherentes, util para juguetes interactivos o dispositivos sin conectividad.
- Prototipado de interfaces creativas: la orden estructurada con marcadores permite construir una UI simple (tres campos de texto y cuatro interruptores) que se mapea directamente a tokens de entrada.
- Estudio de arquitecturas hibridas: al publicar los registros de decisiones (ADR) y los scripts de entrenamiento, sirve para comparar Gated DeltaNet frente a atencion pura a escala tiny.
- Evaluacion de QAT en modelos diminutos: la comparacion entre f32, 4 bits sin QAT y 4 bits con QAT (bpb 0,4360 frente a 0,4670 frente a 0,4467) es un caso practico para medir el impacto de la cuantizacion.
- Juguete o dispositivo offline con narrativa generativa: un ESP32-S3 con el modelo de 4 bits puede generar un cuento nuevo por pulsacion sin conexion a red.
- Docencia sobre mezcla de expertos: con 24 expertos de 192 neuronas y 2 activos por token, el modelo permite visualizar el enrutamiento de expertos en un panel de TensorLupa.

## Benchmarks y rendimiento

Resultados publicados en la model card. Bits per byte (bpb) sobre historias reservadas de TinyStories V2 (menor es mejor):

| Modelo | bpb |
|---|---|
| base sin bucles, mismo tamano y tokens | 0,4264 |
| base (U-MoLT 3+2) | 0,4201 |
| instruct, media de 3 semillas | 0,4371 ± 0,0001 |

Generacion bajo orden (receta de instruct, 3 semillas, 2.000 ordenes reservadas por semilla, temperatura 0,6, top-k 40, min-p 0,02):

| Metrica | Muestreo simple | Con bonus de palabras del estudio |
|---|---|---|
| Palabras solicitadas encontradas | 79,8 ± 1,1% | 99,8% |
| Las tres palabras en un mismo relato | 48,6 ± 2,4% | 99,4 a 99,6% |
| El modelo cerro el relato por si mismo | 99,9% | 99,9% |

Cuantizacion de 4 bits (bpb del motor C sobre 2.000 historias reservadas):

| | Pesos f32 | W4R, 4 bits |
|---|---|---|
| instruct, sin QAT | 0,4360 | 0,4670 (+7,1%) |
| instruct-qat | 0,4476 | 0,4467 |

Ordenes sobre el modelo de 4 bits (2.000 ordenes reservadas, semillas 0, 1 y 2):

| Metrica | instruct f32 | instruct-qat W4R |
|---|---|---|
| Palabras solicitadas encontradas, sin bonus | 78,9 ± 0,4% | 78,4 ± 0,6% |
| Las tres palabras, sin bonus | 46,3 ± 1,4% | 45,6 ± 1,1% |
| Palabras encontradas, con bonus | 99,8% | 99,9% |
| El modelo cerro el relato | 99,9% | 99,6 a 99,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en f32 (modelo de 15,2 M de parametros); aproximadamente 15,6 MB en 8 bits y 8,0 MB en 4 bits W4R.
- GPU recomendadas: no requiere GPU; el modelo esta pensado para CPU y microcontrolador. Cualquier GPU moderna puede ejecutarlo con holgura.
- Cabe en GPU de consumo: si, en cualquier GPU con mas de 1 GB de memoria; tambien en CPU y en ESP32-S3.
- Opciones de despliegue: MLX (pesos safetensors), motor C propio con formato .mq4w, TensorLupa en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| micro-qwen4-UMoLT | 15,2 M (3 M activos) | 512 | Apache-2.0 | Hugging Face, GitHub |
| TinyStories-1M (modelos de referencia del dataset) | aproximadamente 1 M | variable | variable | Hugging Face |
| Modelos GPT-2 small | 124 M | 1.024 | MIT | Hugging Face |

La comparacion directa con TinyStories-1M y GPT-2 small es orientativa: el primero es un transformer denso de un orden de magnitud menor, y el segundo es un transformer denso convencional sin MoE ni capas de estado. No se dispone de benchmarks cruzados publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo con TinyStories, hereda el sesgo de ese corpus sintetico.
- Riesgo de alucinacion: bajo en el dominio de TinyStories, pero el modelo no esta disenado para generar contenido factual ni para responder preguntas.
- Limitacion de contexto: 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Limitacion de idioma: solo ingles; no se ha entrenado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no es afiliado a Qwen ni a Alibaba Cloud y el autor lo declara explicitamente.
- Caveat para produccion: la generacion fiable de las tres palabras depende del bonus de logits que anade TensorLupa; sin ese bonus, la tasa de exito baja al 48,6% en instruct y al 45,6% en la version de 4 bits.
- Los marcadores de anticipacion y conflicto estan reservados pero nunca vistos en entrenamiento, por lo que no deben usarse en produccion.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/olanokhin/micro-qwen4-umolt
- Repositorio GitHub: https://github.com/olanokhin/micro-qwen4-umolt
- Registros de decisiones (ADR): https://github.com/olanokhin/micro-qwen4-umolt/tree/main/docs/adr
- Paper Mixture-of-Loops Transformer: https://arxiv.org/abs/2611.34923
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset TinyStoriesInstruct: https://huggingface.co/datasets/roneneldan/TinyStoriesInstruct
- Estudio TensorLupa: https://tensorlupa.com
- Arquitectura de referencia Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
