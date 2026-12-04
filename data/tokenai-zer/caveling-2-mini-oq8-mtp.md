# TokenAI-zer/caveling-2-mini-oQ8-mtp

## Resumen

caveling-2-mini-oQ8-mtp es una cuantizacion no oficial en formato MLX del modelo Caveling-2-Mini, un fine-tune de razonamiento conciso del Inkling 2 Mini de Thinking Machines. El modelo base es un transformer multimodal de tipo mezcla de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones activos, que acepta texto e imagen como entrada y declara hasta 1.048.576 tokens de contexto en su configuracion. Esta variante la publica el usuario TokenAI-zer y esta pensada exclusivamente para Apple Silicon mediante la libreria oMLX, version 0.8.1 o superior.

La relevancia de esta ficha esta en que el checkpoint original ya distribuye sus expertos en formatos cuantizados de origen (NVFP4 en las capas 0 a 19 y MXFP8 en las 20 a 23), de modo que esta cuantizacion oQ8 no vuelve a codificar esos tensores y conserva intactos los expertos enrutados. Solo se cuantizan a 8 bits afines con grupo 64 las proyecciones de atencion, los embeddings y la cabeza de vocabulario, ademas de mantener en BF16 el codificador de vision y el borrador DSpark que habilita la decodificacion especulativa.

El resultado es un directorio de 17,49 GiB (18,78 GB) con 5,494 bits efectivos por peso en lenguaje y vision, y 5,619 si se incluye el borrador. Incorpora el encoder de vision y el borrador MTP empaquetado, lo que permite usar decodificacion especulativa en oMLX Lightning. No es un repositorio GGUF ni PyTorch: es safetensors para MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (transformer MoE con bucle de capas), 24 capas, hidden size 2304, 128 expertos enrutados con top-8 |
| Parametros totales | 26.388.646.400 (26,39B) |
| Parametros activos | 3,4B (segun la model card del modelo base) |
| Longitud de contexto | 1.048.576 tokens en configuracion; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oQ8: expertos NVFP4 (capas 0-19) y MXFP8 (capas 20-23) sin recodificar; atencion, embeddings y cabeza de vocabulario en affine 8-bit grupo 64; vision y borrador en BF16; router y controladores de bucle en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (4 shards de pesos mas mtp.safetensors); no es GGUF ni PyTorch |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 24 capas en el que las capas 6 a 17 se ejecutan tres veces por token, un esquema de bucle que incrementa la profundidad computacional efectiva sin aumentar el numero de parametros. Dispone de 128 expertos enrutados con seleccion top-8 y un tamano oculto de 2304. El checkpoint de origen ya entrega los expertos cuantizados: NVFP4 con grupo 16 en las capas 0 a 19 (20,384B de pesos logicos, 77,25 % del total) y MXFP8 con grupo 32 en las capas 20 a 23 (4,077B, 15,45 %). Caveling-2-Mini conserva esos tensores byte a byte y solo entrena 168 tensores BF16 de proyecciones de atencion, que MLX fusiona en 56 matrices.

Esta variante oQ8 mantiene los expertos NVFP4 y MXFP8 exactamente como se publicaron, de modo que no anade error de cuantizacion a los expertos enrutados. Las 56 matrices de atencion afinadas por caveman-so se almacenan en affine 8-bit con grupo 64 (1,572B de pesos logicos, 5,96 %), lo que supone un paso de redondeo pequeno pero no sin perdida. El codificador de vision (0,318B) y el borrador DSpark (0,318B, 3 capas, 54 tensores) permanecen en BF16, y el router y los controladores de bucle en FP32 (0,036B). La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el fine-tune de caveman-so se describe como una reduccion de la autoverificacion repetitiva y de los bucles sin salida durante el razonamiento.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort`, por ejemplo `low`).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision incluido.
- Razonamiento conciso: el fine-tune reduce la autoverificacion repetitiva y los bucles de razonamiento sin salida.
- Decodificacion especulativa mediante el borrador DSpark empaquetado en `mtp.safetensors`, con profundidad adaptativa en oMLX Lightning MTP.
- Contexto largo declarado de hasta 1.048.576 tokens, sujeto a la memoria disponible.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Razonamiento asistido en local sobre Apple Silicon: el modelo cabe en un directorio de 17,49 GiB y se ejecuta con oMLX 0.8.1 o superior, lo que permite desplegar un MoE de 26,4B en un Mac de gama alta sin GPU dedicada.
- Analisis de documentos e imagenes: al aceptar entrada image-text-to-text, puede describir capturas, diagramas o graficos y responder preguntas sobre ellos en una misma conversacion.
- Procesamiento de contextos muy largos: con hasta 1.048.576 tokens declarados, es adecuado para resumir o consultar repositorios de documentacion extensos, siempre que la memoria del equipo lo permita.
- Generacion de codigo con baja latencia: la decodificacion especulativa con el borrador DSpark alcanza 110,2 tok/s en un M5 Max de 128 GB en una prueba corta con prompt de codigo, lo que lo hace util para autocompletado interactivo.
- Prototipado de agentes de razonamiento: el modo `reasoning_effort` permite ajustar el coste computacional por consulta, util para iterar rapidamente en entornos de desarrollo.
- Investigacion sobre eficiencia de razonamiento: al ser un fine-tune orientado a reducir bucles y autoverificacion, sirve para estudiar como afecta la concision al consumo de tokens en tareas de razonamiento.
- Evaluacion de cuantizacion en MLX: la variante oQ8 conserva los expertos de origen y permite comparar su comportamiento frente a la oQ4-mtp del mismo autor, que recodifica los expertos de las capas 20 a 23 a 4 bits afines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion aportada es una prueba corta de velocidad de decodificacion:

| Metrica | oQ8-mtp | oQ4-mtp |
|---|---|---|
| Tamano del directorio | 17,49 GiB (18,78 GB) | 15,71 GiB (16,87 GB) |
| Bits efectivos por peso (LM + vision) | 5,494 | 4,915 |
| Velocidad de decodificacion (media de 3 ejecuciones) | 110,2 tok/s | 119,3 tok/s |

La prueba se realizo en un Apple M5 Max con 128 GB, oMLX 0.8.4, Lightning MTP (DSpark, profundidad adaptativa) activado, un prompt de codigo de 49 tokens y entre 757 y 1.222 tokens generados con `reasoning_effort: low`, con una tasa de aceptacion de tokens redactados del 80 % al 93 %. El autor advierte que son ejecuciones de contexto corto y no un benchmark: la velocidad cae a medida que crece el contexto y varia con el prompt y la aceptacion del borrador.

## Requisitos de hardware

- VRAM o memoria unificada: el directorio completo ocupa 17,49 GiB (18,78 GB); se recomienda al menos 24 GB de memoria unificada y, para contextos largos, bastante mas.
- Hardware objetivo: Apple Silicon exclusivamente, ya que el formato es MLX safetensors y requiere oMLX 0.8.1 o superior (el build se hizo con 0.8.4).
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no es compatible con CUDA ni con llama.cpp en su formato actual.
- Opciones de despliegue: oMLX con soporte de Lightning MTP para la decodificacion especulativa. Para llama.cpp, LM Studio u Ollama debe usarse la version GGUF oficial de caveman-so.
- Latencia y throughput: 110,2 tok/s medidos en un M5 Max de 128 GB con contexto corto y MTP activado; el rendimiento decae con contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| caveling-2-mini-oQ8-mtp (esta ficha) | 26,39B totales, 3,4B activos | 1.048.576 tokens | MLX safetensors | Apache 2.0 | Expertos de origen intactos, borrador DSpark incluido |
| caveling-2-mini-oQ4-mtp | 26,39B totales, 3,4B activos | 1.048.576 tokens | MLX safetensors | Apache 2.0 | Expertos de capas 20-23 recodificados a 4 bits; 15,71 GiB; 119,3 tok/s |
| caveling-2-mini (checkpoint original) | 26,39B totales, 3,4B activos | 1.048.576 tokens | safetensors (NVFP4/MXFP8/BF16) | Apache 2.0 | Referencia sin cuantizacion adicional de atencion |
| caveling-2-mini-GGUF | 26,39B totales, 3,4B activos | 1.048.576 tokens | GGUF | Apache 2.0 | Atencion en BF16; para llama.cpp, LM Studio y Ollama |
| mlx-community/Inkling-2-Mini-oQ4e-mtp | 26,4B totales, 3,4B activos | 1.048.576 tokens | MLX safetensors | no disponible en la informacion | Modelo original sin el fine-tune de caveman-so |

## Limitaciones y advertencias

- Cuantizacion con perdida: las 56 matrices de atencion afinadas por caveman-so se almacenan en affine 8-bit con grupo 64, un redondeo pequeno pero no sin perdida; el GGUF oficial las conserva en BF16.
- Sin resultados de benchmarks posteriores a la cuantizacion, por lo que no se puede verificar la degradacion real frente al checkpoint original.
- Idiomas: la model card solo declara ingles, sin soporte documentado de castellano.
- Contexto usable limitado por la memoria: aunque la configuracion declara 1.048.576 tokens, el contexto real depende de la memoria disponible en el equipo.
- Dependencia de plataforma: requiere oMLX 0.8.1 o superior y Apple Silicon; no es utilizable en CUDA ni con llama.cpp en este formato.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un fine-tune de razonamiento conciso, la reduccion de autoverificacion podria aumentar la probabilidad de respuestas erroneas sin comprobacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no esta afiliado a Thinking Machines ni a caveman-so y no ofrece garantias sobre el modelo.
- Capacidades de agente y tool calling no documentadas: no conviene asumir soporte de function calling en produccion sin validacion previa.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/TokenAI-zer/caveling-2-mini-oQ8-mtp
- Variante oQ4-mtp del mismo autor: https://huggingface.co/TokenAI-zer/caveling-2-mini-oQ4-mtp
- Checkpoint original de caveling-2-mini: https://huggingface.co/caveman-so/caveling-2-mini
- Cuantizaciones GGUF oficiales: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Inkling 2 Mini original en oMLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Modelo base de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor del fine-tune: https://huggingface.co/caveman-so
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
