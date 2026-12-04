# Snortle-AI/Snortle-Pancake-2-ONNX

## Resumen

Snortle Pancake 2 es un modelo de lenguaje pequeno de aproximadamente 200,9 millones de parametros desarrollado por Snortle-AI (Hiram Jiang). A diferencia de los transformers clasicos, su arquitectura se basa en bloques xLSTM (concretamente mLSTM), una familia de redes recurrentes con compuertas matriciales que busca combinar la eficiencia de las RNN con la capacidad de modelado de los transformers. El modelo esta disenado explicitamente para ejecutarse en CPU convencional, y este repositorio ofrece los pesos en formato ONNX para su uso en navegador o en maquina local.

El repositorio contiene el modelo base preentrenado con un ajuste fino conversacional. Esta pensado como un modelo de proposito general de muy bajo coste computacional: generacion de texto, conversacion basica y tareas educativas sencillas, sin requerir GPU. Su ventana de contexto es reducida (512 tokens en entrenamiento) y su vocabulario es de 12.288 tokens con tokenizador BPE a nivel de byte.

Es relevante ahora por su enfoque en inferencia en dispositivo (on-device) y en navegador mediante ONNX, con una variante int8 que acelera la ejecucion en CPU. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica que es un proyecto muy reciente y sin adopcion publica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xLSTM (bloques mLSTM) |
| Parametros totales | 200.853.828 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | fp32 (`model.onnx`) e int8 (`model_i8.onnx`) |
| Idiomas soportados | ingles (en) |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | ONNX |
| Bloques | 27 |
| d_model | 768 |
| Cabezas de atencion | 6 (tamano de cabeza 128) |
| Vocabulario | 12.288 tokens (BPE a nivel de byte) |
| Formato de chat | marcadores de rol `<mask>` (usuario) y `<unk>` (asistente), fin de respuesta `</s>` |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo emplea 27 bloques xLSTM de tipo mLSTM, con una dimension de modelo de 768 y 6 cabezas de tamano 128. xLSTM sustituye la atencion cuadratica de los transformers por recurrencia con compuertas matriciales, lo que reduce el coste de memoria y computo en secuencias y facilita la inferencia en CPU. El tokenizador es un BPE a nivel de byte con 12.288 tokens.

El preentrenamiento uso una mezcla ponderada de datos: Cosmopedia-v2 (38%, texto sintetico estilo libro de texto), FineWeb-Edu deduplicado (56,5%, texto web educativo), Python-Edu (4%, codigo Python) y GSM8K (0,5%, problemas matematicos de primaria, licencia MIT). Se ejecutaron aproximadamente 2,1 millones de batches, lo que equivale a unos 43 mil millones de tokens. Posteriormente se aplico un ajuste fino conversacional durante 1 epoca sobre el subconjunto "smol-smoltalk" de SmolTalk (Apache 2.0), complementado con un pequeno conjunto propio de conversaciones de identidad y de politica matematica. La model card no menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con estilo conversacional tras el ajuste fino.
- Razonamiento basico y resolucion de problemas matematicos de primaria (entrenado con GSM8K), aunque con errores frecuentes en calculos multi-paso.
- Generacion de codigo Python limitada, derivada del 4% de Python-Edu en el preentrenamiento.
- Formato de chat con marcadores de rol definidos (`<mask>` para usuario, `<unk>` para asistente, `</s>` de cierre).
- Inferencia en CPU y en navegador gracias al formato ONNX y a la variante int8.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistente conversacional local en navegador: al distribuirse en ONNX, puede ejecutarse con WebAssembly o runtime ONNX en el cliente, sin envio de datos a servidores, adecuado para demos educativas o prototipos de privacidad.
- Generacion de texto en dispositivos de bajos recursos: su tamano de 200M parametros y la variante int8 permiten desplegarlo en CPU de portatiles o mini-PC donde no hay GPU disponible.
- Filtrado y clasificacion de texto ligera: puede usarse como generador de etiquetas o resumenes cortos en pipelines de datos, siempre con validacion posterior.
- Educacion y tutoria basica: entrenado con FineWeb-Edu y Cosmopedia-v2, puede generar explicaciones sencillas de conceptos, aunque requiere supervision por su tendencia a la alucinacion.
- Prototipado rapido de interfaces de chat: sirve para validar flujos de conversacion multi-turno (dentro del limite de 512 tokens) antes de migrar a modelos mayores.
- Generacion de ejercicios de matematicas de primaria: util para crear enunciados y problemas basicos, con revision humana obligatoria por los errores aritmeticos documentados.
- Pruebas de integracion de xLSTM en produccion: como referencia para equipos que evaluan arquitecturas recurrentes frente a transformers en entornos con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de velocidad: en un Intel i5-9600K (solo CPU, 4 hilos, decodificacion greedy, ONNX int8), las ejecuciones en caliente promediaron entre 68 y 72 tokens/s sobre 256 tokens generados. El autor advierte que los resultados varian segun la maquina.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, los pesos fp32 de unos 200M parametros ocupan aproximadamente 0,8 GB y la variante int8 alrededor de 0,2 GB, mas overhead de activaciones.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU. Cualquier GPU con al menos 2 GB de memoria podria ejecutarlo, pero no es el objetivo declarado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.), aunque su ventaja esta en CPU.
- Opciones de despliegue: runtime ONNX (onnxruntime), ONNX Runtime Web / WebAssembly para navegador, y cualquier framework compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 68-72 tokens/s en Intel i5-9600K con int8 y 4 hilos (dato del autor).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| Snortle Pancake 2 | ~200M | 512 | xLSTM (mLSTM) | other | ONNX |
| SmolLM-135M (HuggingFace) | 135M | 2048 | Transformer | Apache 2.0 | safetensors, GGUF, ONNX |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer | Apache 2.0 | safetensors, GGUF, ONNX |
| TinyLlama-1.1B | 1.1B | 2048 | Transformer | Apache 2.0 | safetensors, GGUF |

Los datos de los modelos alternativos corresponden a conocimiento general de la familia y no a informacion proporcionada en esta consulta; conviene verificarlos en sus respectivas model cards. Snortle Pancake 2 destaca por su arquitectura xLSTM y su orientacion a CPU, pero ofrece un contexto muy inferior y una licencia "other" menos clara que las alternativas Apache 2.0.

## Limitaciones y advertencias

- Debil en matematicas multi-paso: suele plantear bien el problema y luego cometer errores aritmeticos o de unidades.
- Puede repetir frases en salidas largas, especialmente sin penalizacion de repeticion.
- Es sensible a errores tipograficos en el prompt, que a veces reproduce en la respuesta.
- Modelo pequeno: las respuestas pueden ser genericas o desviarse del tema.
- No es una fuente fiable de hechos; cualquier dato importante debe verificarse.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles.
- Licencia "other" sin terminos detallados en la model card: es necesario contactar con el autor antes de un uso comercial.
- Sin descargas ni likes registrados: no hay evidencia publica de validacion por la comunidad.
- El sistema de "Snortz Coins" descrito por el autor implica un mecanismo de conteo de uso cuyo funcionamiento y condiciones no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snortle-AI/Snortle-Pancake-2-ONNX
- Sitio web del autor: https://snortle.net
- Dataset Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
