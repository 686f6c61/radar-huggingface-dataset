# Studio-Research-M1/Qwen4-35B-A3B-Abliterated-oQ4e-FP16-MTP-MLX

## Resumen

Qwen4-35B-A3B-Abliterated-oQ4e-FP16-MTP-MLX es una cuantizacion de precision mixta en formato MLX del modelo w3joe/Qwen4-35B-A3B-abliterated, que a su vez es una version "abliterated" (con las capas de rechazo eliminadas) del Qwen4-35B-A3B original. El modelo subyacente es un mixture-of-experts multimodal de aproximadamente 35B parametros totales con unos 3B activos por token, una tabla de embeddings n-gram de unos 20,5B parametros, un encoder de vision y una cabeza de prediccion multi-token (MTP). Lo publica el usuario Studio-Research-M1 y esta empaquetado especificamente para Apple Silicon.

El interes de esta ficha concreta no esta en el modelo base sino en el trabajo de cuantizacion: el autor ha generado dos builds (FP16 y BF16) con identico plan de bits (4,79 bits por peso, 625 modulos reforzados) y solo cambia el dtype de almacenamiento. Este build FP16 esta pensado para Macs M1 y M2, cuyos GPU calculan FP16 de forma nativa y emulan BF16, y segun el autor consigue un 33,5 % mas de velocidad en lectura de prompt (prefill) frente al build BF16 en un M1 Max.

La relevancia es de nicho pero clara: quien quiera ejecutar un MoE multimodal de ~35B en un Mac con Apple Silicon dispone aqui de una receta de cuantizacion probada, con la cabeza MTP conservada para decodificacion especulativa y la torre de vision en FP32. La licencia es Apache 2.0, aunque conviene tener presente que el modelo base es "abliterated" y "uncensored", lo que tiene implicaciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal con encoder de vision y cabeza de prediccion multi-token (MTP); formato MLX |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor describe el modelo base como ~35B, con ~20,5B en la tabla de embeddings n-gram |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e de precision mixta (4,79 bits por peso, 625 modulos reforzados); builds FP16 y BF16 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal: segun la model card, unos 35B parametros con aproximadamente 3B activos por token, una tabla de embeddings n-gram de unos 20,5B parametros, un encoder de vision y una cabeza de prediccion multi-token. Esta ficha concreta no aporta detalles sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion corresponderia a la model card del Qwen4-35B-A3B original, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion oQ4e: un plan de precision mixta con 4,79 bits por peso de media, una matriz de importancia y un mapa de sensibilidad de 40 capas que determina que 625 modulos reciben mas bits. Los dos builds (FP16 y BF16) comparten exactamente ese plan y solo difieren en el dtype de almacenamiento, de modo que la comparacion aisla el efecto del formato. Se conserva la cabeza MTP (denominada "Lightning MTP" en oMLX) para decodificacion especulativa, y la torre de vision se mantiene en FP32. El autor indica que la tabla n-gram se puede descargar a SSD ("SSD N-gram Offload").

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes mediante la torre de vision incluida en FP32.
- Generacion de codigo, con la cabeza MTP activa para acelerar la decodificacion (56 tok/s reportados en generacion de codigo).
- Decodificacion especulativa mediante la cabeza de prediccion multi-token (Lightning MTP en oMLX).
- Capacidades multilingues limitadas a ingles y frances segun los metadatos del repo.
- Comportamiento "abliterated" y "uncensored": el modelo base ha sido modificado para eliminar las capas de rechazo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac M1/M2: el build esta optimizado para GPU Apple que calculan FP16 de forma nativa; con 36,1 GB de pesos encaja en configuraciones de memoria unificada alta (M1 Max y superiores) y evita depender de servicios en la nube.
- Procesamiento de prompts largos en local: el autor reporta 643 tok/s de prefill frente a 482 tok/s del build BF16 en un M1 Max, lo que lo hace adecuado para tareas de resumen o analisis de documentos extensos donde el coste dominante es la lectura del prompt.
- Generacion de codigo asistida en el editor: con la cabeza MTP activa y 56 tok/s reportados, es viable para autocompletado y generacion de funciones en un flujo de desarrollo sobre Mac.
- Analisis de imagenes y documentos escaneados: al incluir torre de vision, puede emplearse para describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes, todo en local.
- Experimentacion en investigacion sobre alineacion y seguridad: el caracter "abliterated"/"uncensored" lo convierte en una pieza util para estudiar el efecto de eliminar capas de rechazo, siempre en entornos controlados.
- Prototipado de asistentes conversacionales en frances e ingles: los dos idiomas declarados cubren casos de atencion al cliente o asistencia interna en esos mercados.
- Evaluacion de tecnicas de cuantizacion: al existir dos builds con identico plan de bits y distinto dtype, sirve como banco de pruebas para medir el impacto del formato de almacenamiento en calidad y velocidad.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son mediciones de velocidad del autor en un Apple M1 Max, no benchmarks de calidad:

| Metrica | oQ4e FP16 (este build) | oQ4e BF16 (build Apple) | Contexto |
|---|---|---|---|
| Prefill, prompt de 8k tokens | 643 tok/s | 482 tok/s | M1 Max; +33,5 % para FP16 |
| Tiempo hasta el primer token | 12,7 s | 17,0 s | Prompt de 8k tokens |
| Generacion de codigo | 56 tok/s | no disponible | Con Lightning MTP |
| Tamano del repo | 36,1 GB | 35,2 GB | Pesos en disco |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: los pesos ocupan 36,1 GB en disco; en Apple Silicon se cargan en memoria unificada, por lo que se necesita un Mac con al menos 48 GB de memoria unificada para dejar margen al contexto y a la torre de vision en FP32.
- GPU recomendadas: Apple M1 Max, M1 Ultra, M2 Max y M2 Ultra. El autor ha probado explicitamente en un M1 Max.
- GPU no Apple: el formato MLX esta pensado para Apple Silicon; no hay datos de ejecucion en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada suficiente (M1/M2 Max y Ultra). No hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: oMLX (runtime MLX del autor del empaquetado), con las opciones Lightning MTP y SSD N-gram Offload. Otros runtimes MLX compatibles no se detallan en la informacion disponible; llama.cpp, vLLM, Ollama y TGI no estan soportados por el formato de este repo.
- Latencia y throughput: 643 tok/s de prefill y 12,7 s hasta el primer token con prompt de 8k en M1 Max; 56 tok/s en generacion de codigo con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este modelo (oQ4e FP16, MLX) | 56,8B (segun safetensors) | ~3B | no disponible | MLX, oQ4e mixto | Apache 2.0 | Optimizado para M1/M2; abliterated |
| Qwen4-35B-A3B-abliterated-oQ4e-MTP-Apple (BF16) | mismos pesos | ~3B | no disponible | MLX, oQ4e mixto | Apache 2.0 | Mismo plan de bits, dtype BF16; recomendado para M3+ |
| w3joe/Qwen4-35B-A3B-abliterated | ~35B | ~3B | no disponible | safetensors sin cuantizar | no disponible | Modelo base del que deriva esta cuantizacion |
| Qwen/Qwen4-35B-A3B | ~35B | ~3B | no disponible | safetensors | no disponible | Modelo original antes de la modificacion abliterated |

No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se han eliminado las capas de rechazo del modelo original, por lo que puede generar contenido que el Qwen4 base rechazaria. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de evaluacion de factualidad en la informacion disponible.
- Idiomas: solo se declaran ingles y frances; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card del Qwen4 original antes de disenar flujos con prompts largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base modificado (abliterated) puede arrastrar obligaciones o restricciones adicionales de la licencia del Qwen4 original, no detalladas aqui.
- Dependencia de runtime: el formato MLX y las optimizaciones (Lightning MTP, SSD N-gram Offload) estan atadas a oMLX; la portabilidad a otros stacks es limitada.
- Advertencia operativa del autor: en oMLX debe dejarse desactivada la opcion "FP16 activations", ya que este build ya almacena en FP16.
- Madurez: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion independiente de los numeros reportados.

## Enlaces

- Hugging Face (este build): https://huggingface.co/Studio-Research-M1/Qwen4-35B-A3B-Abliterated-oQ4e-FP16-MTP-MLX
- Build BF16 para M3+: https://huggingface.co/Studio-Research-M1/Qwen4-35B-A3B-Abliterated-oQ4e-MTP-Apple
- Coleccion con ambos builds: https://huggingface.co/collections/Studio-Research-M1/qwen4-35b-a3b-abliterated-oq-mlx-apple-silicon-6b142a411caa2fabe34b0b73
- Modelo base (abliterated): https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
