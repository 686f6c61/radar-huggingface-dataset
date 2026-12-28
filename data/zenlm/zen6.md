# zenlm/zen6

## Resumen

Zen 6 27B es una distribucion cuantizada y empaquetada del modelo Qwen/Qwen3.8-27B, publicada por zenlm junto con Hanzo AI, Inc. y Zoo Labs Foundation. Incluye tres shards de pesos en formato NVFP4 y FP8 (ModelOpt), un encoder de vision y un modelo borrador separado DFlash2 para decodificacion especulativa. La arquitectura del texto esta etiquetada como `qwen3_5_text` y la configuracion declara 64 capas de texto y una longitud de contexto de 262.144 posiciones.

El modelo resuelve el despliegue de un VLM de unos 27.000 millones de parametros (el repo ocupa 25,8 GB, con 21,9 GB de pesos principales y 3,85 GB de borrador) en aceleradores Blackwell con cuantizacion de 8 bits o inferior, pensado para servir con SGLang. La relevancia actual reside en que combina cuantizacion NVFP4/FP8 con decodificacion especulativa integrada y una evaluacion de runtime reproducible: 1.283 de 1.319 respuestas correctas (97,27 %) en GSM8K sobre cuatro aceleradores NVIDIA GB300.

La ficha se basa unicamente en la informacion publicada en Hugging Face; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + encoder de vision), tag `qwen3_5_text`, 64 capas de texto |
| Parametros totales | no disponible (el nombre comercial indica 27B; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 posiciones |
| Tipos de cuantizacion | NVFP4 y FP8 (193 modulos en NVFP4 y 208 en FP8 via ModelOpt) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 2.194 tensores; borrador DFlash2 en safetensors aparte) |

## Arquitectura y entrenamiento

Zen 6 es un VLM de arquitectura transformer con 64 capas de texto y un encoder de vision, derivado del checkpoint Qwen/Qwen3.8-27B (revision `e13a4f0e35203116364e3b3f3f0c82f6ef1afd3c`). La cuantizacion se realizo con ModelOpt: 193 modulos en NVFP4 y 208 en FP8. El paquete incluye tres shards de pesos (21.921.697.280 bytes) y un modelo borrador DFlash2 independiente (3.848.817.896 bytes) para decodificacion especulativa, disenado para aceleradores Blackwell y para servir con SGLang.

No se han publicado en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de atencion mas alla de la decodificacion especulativa. La conversión NVFP4 procede de RadixArk y el borrador DFlash2 de incoai, segun los creditos del autor.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas matematicos (GSM8K evaluado con 97,27 % de acierto).
- Procesamiento de imagenes y texto combinados (pipeline `image-text-to-text`).
- Ventana de contexto de 262.144 posiciones, apta para documentos largos y conversaciones extensas.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa mediante el borrador DFlash2 incluido.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion publicada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion publicada.

## Casos de uso

- Documentos largos con imagenes: el modelo puede recibir informes, manuales o peticiones de varias decenas de miles de tokens junto con figuras y responder sobre ambos, gracias a los 262.144 tokens de contexto y al encoder de vision.
- Atencion al cliente en ingles y chino: gestion de conversaciones multi-turno con historial extenso, desplegado sobre SGLang en hardware Blackwell.
- Servicio de inferencia de alto rendimiento: el borrador DFlash2 permite decodificacion especulativa, reduciendo la latencia por token en despliegues con GPU GB300.
- Analisis de imagenes tecnicas: extraccion de informacion de capturas, diagramas o fotografias acompanadas de instrucciones textuales.
- Evaluacion de matematicas y razonamiento en pipelines internos: el modelo sirve como referencia con un resultado medido en GSM8K (97,27 %) sobre cuatro GB300.
- Despliegue en memoria reducida: la cuantizacion NVFP4/FP8 reduce el espacio de pesos a unos 22 GB, permitiendo servir el modelo en configuraciones que no admitirian pesos en BF16.
- Investigacion sobre cuantizacion: el paquete sirve como referencia reproducible de un flujo ModelOpt NVFP4/FP8 con checksums SHA256 verificables.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K | 1.283/1.319 correctas (97,27 %) | Cuatro aceleradores NVIDIA GB300, informe de runtime del autor |

La evaluacion SEI incluida en el paquete duplica la del modelo Zen 6 MLX; no hay un resultado SEI independiente para la version NVFP4. No se publican resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos principales ocupan 21,9 GB y el borrador DFlash2 3,85 GB; el total del repo es de 25,8 GB. La VRAM efectiva depende del contexto y del runtime, no disponible.
- GPU recomendadas: NVIDIA GB300 (hardware usado en la evaluacion de runtime); la cuantizacion NVFP4 y el borrador estan orientados a Blackwell.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: SGLang (mencionado explicitamente); otros runtimes como vLLM, llama.cpp u Ollama no estan confirmados para estos pesos NVFP4/FP8.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.
- Verificacion de integridad: el repo incluye SHA256SUMS para comprobar los 25.770.515.176 bytes de los cuatro archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 27B (zenlm) | 27B nominales (no verificado) | 262.144 | GSM8K 97,27 % (GB300) | Apache-2.0 | Hugging Face, 221 descargas |
| Qwen/Qwen3.8-27B | 27B nominales | no disponible | no disponible | no disponible en la informacion | Hugging Face (checkpoint base) |
| RadixArk/Qwen3.8-27B-NVFP4 | 27B nominales | no disponible | no disponible | no disponible en la informacion | Hugging Face (conversion NVFP4) |
| zenlm/zen6-mlx | 27B nominales | no disponible | Evaluacion SEI compartida | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado.
- Alucinacion: no hay evaluaciones de fidelidad ni de tasas de alucinacion publicadas.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones incluidas en NOTICE y las condiciones de los creditos a Qwen, RadixArk e incoai.
- Reproducibilidad: el informe de runtime identifica el checkpoint fuente por commit, pero no identifica los shards de salida por digest; la certificacion en formato emparejado (paired-format) queda sin verificar segun el propio autor.
- Hardware: los pesos NVFP4/FP8 y el borrador estan orientados a Blackwell y SGLang; su uso en otras plataformas o runtimes no esta confirmado.
- Adopcion limitada: 221 descargas y 1 like en el momento de la consulta; el modelo es una conversion reciente (creado el 21 de septiembre de 2026).
- Tamano de parametros: el recuento no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversion NVFP4: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Version MLX: https://huggingface.co/zenlm/zen6-mlx
- Checksums: https://huggingface.co/zenlm/zen6/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6/raw/main/NOTICE
- Sitio del autor: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
