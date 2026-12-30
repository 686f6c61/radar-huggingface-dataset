# nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16

## Resumen

LFM3-1.7B-DoomQuant-W4A16 es una version cuantizada en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) del modelo de lenguaje LiquidAI/LFM3-1.7B, publicada por el usuario nexus-syntegra bajo la tecnica propia DoomQuant. El modelo base es un transformer de 1.728.801.536 parametros con 262.144 tokens de contexto, orientado a generacion de texto y conversacion, y el paquete cuantizado preserve esa ventana de contexto completa.

La cuantizacion reduce el tamano de descarga de 3,46 GB a 1,28 GB (un 63% menos) y, segun la model card, aumenta la velocidad de generacion de 349 a 610 tokens por segundo (1,8x) para una sola conversacion en una NVIDIA GeForce RTX 5090, manteniendo el mismo siguiente token en el 90,3% de los casos frente al original. El modelo se distribuye en formato `compressed-tensors` compatible directamente con vLLM, sin pasos adicionales de conversion.

Es relevante porque permite ejecutar un modelo de contexto extremadamente largo (262.144 tokens) en GPU de consumo de la serie RTX 30 o posteriores con apenas 1,3 GB de descarga, opcion poco comun en modelos de esta ventana de contexto. El autor publica ademas variantes alternativas del mismo modelo (W4A16-L y NVFP4) y otros formatos (GGUF, MLX) para distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la arquitectura del modelo base LiquidAI/LFM3-1.7B; detalles concretos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.728.801.536 (el mismo recuento que el modelo original, segun la model card) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16: pesos en 4 bits, activaciones en 16 bits; 5,93 bits por parametro de media (formato `compressed-tensors`) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | `lfm1.0` (categoria `other` en Hugging Face; enlace a LICENSE en el repo) |
| Formato de pesos | safetensors con `compressed-tensors` para vLLM |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de su identificacion como LiquidAI/LFM3-1.7B con 1.728.801.536 parametros, cabeza de generacion de texto y ventana de 262.144 tokens. No se detalla si emplea atencion completa, atencion lineal, mecanismos recurrentes o hibridos, ni el regimen de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF, DPO u otra fase de alineamiento). Tampoco se especifican innovaciones tecnicas del modelo base en la informacion disponible.

Lo que si detalla la model card es el proceso de cuantizacion DoomQuant: cada version se ajusta individualmente al modelo concreto y al runtime que lo ejecuta (vLLM en este caso), y se evalua sobre texto no visto frente a versiones estandar. La validacion del W4A16 se realizo con 279.459 tokens de texto que no participaron en la construccion de la cuantizacion. La cuantizacion mantiene los parametros del modelo original (no hay poda) y reduce la precision efectiva de los pesos a 4 bits con activaciones en 16 bits, con una media de 5,93 bits por parametro.

## Capacidades

- Generacion de texto autoregresiva en 16 idiomas, incluidos ingles, espanol, frances, aleman, italiano, portugues, arabe, chino, japones, coreano, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Conversacion multi-turno, dado que el modelo tiene pipeline `conversational` y ventana de 262.144 tokens.
- Procesamiento de documentos muy largos: la ventana de contexto de 262.144 tokens permite ingerir libros completos o codigos extensos en una sola pasada.
- Compatible con el servidor de vLLM con batching continuo de hasta 128 conversaciones simultaneas en la medicion publicada.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modos especiales (thinking mode, etc.): no disponible en la informacion proporcionada; el pipeline es unicamente `text-generation`.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener conversaciones multi-turno y recordar historial extenso de cada cliente sin truncar, y el W4A16 permite servir hasta 128 conversaciones simultaneas en una sola RTX 5090 a un total de 26.483 tokens por segundo.
- Analisis de documentos largos en local: informes anuales, contratos o manuales de cientos de miles de tokens caben en la ventana del modelo; la variante NVFP4 del mismo autor prioriza velocidad de lectura (139.045 tokens/s) para este caso.
- Generacion de contenido multilingue: el soporte de 16 idiomas permite redactar o traducir textos para mercados espanol, aleman, frances, chino, arabe, etc. desde un unico despliegue.
- Prototipado y demo en estaciones de trabajo: el tamano de 1,28 GB y la compatibilidad con vLLM y GPU RTX 30 o superiores permiten levantar un endpoint de chat en una maquina de desarrollo con una unica tarjeta de consumo.
- Sumarizacion y extraccion de informacion sobre corpus extensos: la ventana de 262.144 tokens evita estrategias de troceado y reensamblado; el modelo recibe el contexto completo y devuelve un resumen o campos estructurados.
- Clasificacion y etiquetado de textos largos a escala: el throughput de lectura de 66.755 tokens por segundo en una RTX 5090 permite procesar grandes lotes de documentos con un coste por token reducido respecto al modelo completo de 3,46 GB.
- Embeddings conversacionales o agentes con memoria de largo plazo: el modelo puede integrarse como generador principal en un backend con vLLM, gestionando historiales largos de interaccion sin recortes de contexto.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Presenta, en cambio, metricas propias de fidelidad y velocidad frente al modelo original en una NVIDIA GeForce RTX 5090:

| Metrica | W4A16 (esta variante) | W4A16-L | NVFP4 | Original |
|---|---:|---:|---:|---:|
| Descarga | 1,28 GB | 1,35 GB | 1,35 GB | 3,46 GB |
| Mismo siguiente token, de 100 | 90,3 | 92,5 | 89,7 | 100 |
| Drift (menor es mejor) | 65,7 | 38,1 | 71,3 | 0 |
| Escritura, 1 chat (tokens/s) | 610 | 598 | 442 | 349 |
| Escritura, 128 chats simultaneos (tokens/s total) | 26.483 | no disponible | no disponible | 25.039 |
| Lectura (tokens/s) | 66.755 | 67.020 | 139.045 | 65.259 |
| Bits por parametro (media) | 5,93 | no disponible | no disponible | 16 |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para los pesos del W4A16; con cache KV y batching conviene reservar margen adicional, aunque la cantidad exacta no esta desglosada en la informacion disponible.
- GPU recomendadas: NVIDIA RTX 30 series y posteriores segun la model card. Las mediciones se tomaron en una NVIDIA GeForce RTX 5090.
- Cabe en GPU de consumo: si, en RTX 30 series o superiores; el modelo original (3,46 GB) tambien es manejable en la mayoria de GPU de consumo, pero con mayor ocupacion de memoria y menor velocidad de generacion.
- Opciones de despliegue: vLLM (runtime oficial del repo, probado con vLLM 0.36.0rc1.dev475+g83481a0be y el argumento `--kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`). Para otros entornos el autor publica variantes GGUF (llama.cpp, Ollama, LM Studio), MLX (mlx-lm, LM Studio) y NVFP4.
- Latencia y throughput: 610 tokens/s escribiendo para un chat y 26.483 tokens/s con 128 chats simultaneos; 66.755 tokens/s de lectura, todo medido en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| LFM3-1.7B-DoomQuant-W4A16 (este) | 1.728.801.536 | 262.144 tokens | compressed-tensors W4A16 (1,28 GB) | lfm1.0 | Hugging Face |
| LFM3-1.7B-DoomQuant-W4A16-L | 1.728.801.536 | 262.144 tokens | compressed-tensors (1,35 GB) | lfm1.0 | Hugging Face |
| LFM3-1.7B-DoomQuant-NVFP4 | 1.728.801.536 | 262.144 tokens | NVFP4 (1,35 GB) | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (original) | 1.728.801.536 | 262.144 tokens | safetensors BF16/FP16 (3,46 GB) | lfm1.0 | Hugging Face |

No hay datos de modelos de terceros (Llama, Qwen u otros) en la informacion proporcionada para establecer una comparativa de rendimiento frente a ellos.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce desviacion frente al original: 9,7 de cada 100 palabras cambian respecto al modelo completo (drift de 65,7). Para tareas sensibles a fidelidad, la variante W4A16-L reduce el drift a 38,1 o el modelo original es preferible.
- Riesgo de alucinacion: no hay evaluacion publicada sobre tasas de alucinacion en el material facilitado.
- La model card no documenta sesgos conocidos, composicion del dataset ni procesos de alineamiento; no pueden evaluarse riesgos de sesgo con la informacion disponible.
- La licencia `lfm1.0` corresponde al modelo base (LiquidAI) y se traslada a esta derivada. Es una licencia propia con condiciones especificas (terminos, umbrales de uso comercial) que deben revisarse en el fichero LICENSE antes de un despliegue comercial; no es una licencia OSI estandar.
- El repo declara `custom_code` y `library_name: vllm`; se ha probado en vLLM 0.36.0rc1.dev475+g83481a0be y requiere el `--kernel-config` indicado. Versiones anteriores de vLLM pueden no reconocer el modelo.
- El modelo solo ofrece generacion de texto; no hay soporte de vision, audio ni modos de razonamiento especiales documentados.
- Aunque la ventana de contexto es de 262.144 tokens, la model card no aporta mediciones de degradacion de calidad en contextos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16
- Variante W4A16-L: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16-L
- Variante NVFP4: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-NVFP4
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante MLX: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
