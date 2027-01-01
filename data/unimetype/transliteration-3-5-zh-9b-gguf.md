# UnimeType/Transliteration-3.5-zh-9B-GGUF

## Resumen

UnimeType Transliteration 3.5 `zh-en` 9B (GGUF) es un modelo especializado en transliteracion de pinyin a chino simplificado con terminos en ingles incrustados, disenado como motor de metodo de entrada (IME) que se ejecuta en local. Lo desarrolla UnimeType y parte del modelo base `Qwen/Qwen3.5-9B` en BF16, sobre el que aplica SFT de parametros completos y entrenamiento consciente de cuantizacion (QAT) de 6 bits. El repositorio distribuye los pesos ya convertidos a GGUF en dos variantes, Q4_K_M y Q8_0.

El modelo resuelve un problema concreto de producto: permitir que un usuario escriba en ASCII limpio (atajos de Figma, LaTeX, WASD, terminal, identificadores de codigo) y convierta borradores de pinyin a caracteres chinos sin cambiar de teclado ni de aplicacion, preservando terminos en ingles, numeros, URLs y rutas. Frente a la alternativa habitual de depender de un servicio en la nube, la propuesta es inferencia determinista en dispositivo con una ventana de 9B de parametros dedicada por completo a esta tarea.

Es relevante ahora porque el autor reporta que esta variante supera a un modelo en la nube (DeepSeek V4.1 Flash, 84,5%) en su suite `product-v2/chinese` con un 87,2% (231/265, 0 variantes danadas), y porque el protocolo `unimetype-convert-short-v3` elimina por completo los tokens de system prompt, algo critico en un IME donde la latencia por pulsacion es la metrica dominante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B); arquitectura interna detallada no disponible |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4-bit k-quant) y Q8_0 (8-bit); el autor menciona ademas QAT de 6 bits en la variante MLX |
| Idiomas soportados | zh (chino simplificado), en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; existen variantes BF16 Safetensors y MLX 6-bit en otros repositorios de la familia |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` en BF16 sin cuantizar y se somete a SFT de parametros completos orientado a una unica tarea: transliteracion pinyin-chino con ingles embebido. Segun la model card, el 100% de la capacidad del modelo se dedica a esta especializacion, incluyendo pinyin difuso (confusiones nasal `n/ng`, retrofleja `z/zh`, transposiciones por escritura rapida) y evitando deriva hacia caracteres tradicionales u otras escrituras.

La innovacion tecnica principal es el entrenamiento consciente de cuantizacion (QAT) de 6 bits con grupo `g=64`, aplicado sobre las 248 capas lineales y con destilacion KL, de modo que las variantes cuantizadas de 6 bits (MLX) y de 4/8 bits (GGUF) conserven la fidelidad del BF16 con una delta de NLL de `<= 0.0007`. Ademas, el modelo se entrena con un dropout de ausencia de lattice de en torno al 31-34%, lo que permite que funcione tanto con clientes de escritorio que aportan sugerencias de segmentacion y word-lattice (`seg` + `v4`) como con clientes moviles o personalizados sin esas pistas. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Transliteracion determinista de pinyin (silabas sueltas o segmentadas) a chino simplificado, con soporte de word-lattice de bigramas chinos en la variante `v4`.
- Manejo de ingles en linea dentro del borrador: preserva terminos tecnicos, identificadores de codigo, numeros, URLs, `@handles` y rutas sin alterarlos.
- Proteccion de estructuras: espaciado CJK-ASCII/numero limpio y proteccion de listas ordenadas Markdown, de modo que `1. 确认接口字段` no se corrompe.
- Reconvert de frases completas con multiples palabras, con soporte de rechazo de salidas previas mediante `rejected_outputs` y devolucion de `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas.
- Personalizacion mediante `lexicon` por usuario, con un 92,3% reportado en la suite correspondiente.
- Protocolo `unimetype-convert-short-v3` sin tokens de system prompt, optimizado para latencia de pulsacion en un IME.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`), aunque el modelo esta especializado en la tarea de transliteracion.
- Tool calling, function calling, razonamiento multi-paso y capacidades de vision o audio: no disponibles o no documentadas en la informacion proporcionada.
- Capacidad multilingue limitada a zh y en; el autor remite a la familia `Transliteration-3.0` para cobertura de 12 idiomas.

## Casos de uso

- Escritura de productos y diseno en herramientas con atajos de teclado: en entornos como Figma, Blender o Photoshop el usuario mantiene ASCII limpio para los atajos y convierte al vuelo los borradores de pinyin en el mismo campo de texto, sin cambiar de teclado ni de aplicacion, gracias a que el protocolo no consume tokens de system prompt.
- Redaccion tecnica en LaTeX con terminos en chino: el modelo preserva comandos LaTeX y expresiones matematicas mientras convierte el texto pinyin circundante, lo que evita el clasico riesgo de que un IME convencional rompa la sintaxis.
- Atencion al cliente y mensajeria bilingue: conversaciones en WeChat, Slack o correo donde se mezclan frase en chino y terminos tecnicos en ingles; el modelo mantiene intactos handles, URLs y numeros de ticket.
- Integracion en pipelines de desarrollo local: los GGUF Q4_K_M y Q8_0 cargan en `llama.cpp`, Ollama o LM Studio, de modo que el equipo puede montar un entorno de pruebas del IME sin depender de un proveedor en la nube ni exponer pulsaciones a terceros.
- Recuperacion y correccion de borradores erroneos: mediante `reconvert` y `rejected_outputs` el cliente puede ofrecer alternativas a una conversion previa y, cuando se agotan, devolver una senal explicita (`UNIMETYPE_NO_ALTERNATIVE`) que la interfaz puede tratar.
- Personalizacion por usuario con `lexicon`: nombres propios, jerga interna, acronimos de empresa o identificadores de proyecto se incorporan como pistas por usuario, con un 92,3% reportado en la suite de lexicon.
- Escritura rapida y coloquial: cubre pinyin difuso y transposiciones tipicas de tecleo rapido (intercambio de letras, confusion `n/ng`), util en moviles o en teclados de baja friccion.
- Despliegue en portatiles y equipos de escritorio: con 5,29 GB (Q4_K_M) o 8,87 GB (Q8_0) de huella en disco y una latencia P50 reportada de 401 ms en un M5 Pro, cabe en un portatil moderno sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados por el autor del modelo (evaluacion determinista, `temperature = 0`):

| Suite | Resultado 3.5-zh-9B | Referencia |
|---|---|---|
| `product-v2/chinese` | 87,2% (231/265, 0 danadas) | DeepSeek V4.1 Flash (nube): 84,5% |
| Holdout ciego de 268 frases | 89,2% / 89,9% | no disponible |
| `reconvert` de frase completa | 93,2% | no disponible |
| `lexicon` personal | 92,3% | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no constan resultados de la ablacion `--no-hints` en Android en los datos proporcionados.

## Requisitos de hardware

- Huella de los pesos: Q4_K_M ocupa 5,29 GB y Q8_0 ocupa 8,87 GB; el repositorio completo suma 15,2 GB.
- VRAM o memoria unificada estimada para inferencia: aproximadamente 6-7 GB para Q4_K_M y 9,5-10,5 GB para Q8_0, sumando margen para la cache KV (el contexto no esta documentado, por lo que el margen depende de la configuracion elegida).
- GPU recomendadas: no constan listas de GPU validadas; por tamano, encaja en cualquier GPU con 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) para ambas cuantizaciones, y en GPUs de 8 GB solo con Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas de 8-12 GB con Q4_K_M y en tarjetas de 12 GB o mas con Q8_0.
- Opciones de despliegue: `llama.cpp`, LM Studio y Ollama para GGUF; el autor publica Modelfiles de Ollama y un toolkit de inferencia local en GitHub. El repositorio esta marcado como `endpoints_compatible`. Para BF16 estan las variantes Safetensors (PyTorch / vLLM) y MLX 6-bit para Apple Silicon.
- Latencia y throughput estimados: el autor reporta P50 de 401 ms en un Apple M5 Pro para la variante 9B (la variante 4B, a modo de referencia, 197 ms). No se ofrece throughput en tokens por segundo ni mediciones en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.5-zh-9B (este) | ~8,95B | no disponible | 87,2% en `product-v2/chinese`; P50 401 ms en M5 Pro | Apache-2.0 | GGUF, BF16 Safetensors, MLX 6-bit |
| UnimeType Transliteration 3.5-zh-4B | no disponible | no disponible | 2x mas rapido, P50 197 ms en M5 Pro | Apache-2.0 | GGUF, BF16 Safetensors, MLX 6-bit |
| UnimeType Transliteration 3.4-4B | no disponible | no disponible | 74,0% en cobertura de 12 idiomas | Apache-2.0 | GGUF, BF16 Safetensors, MLX 6-bit |
| UnimeType Transliteration 3.0-2B / 0.8B | 2B / 0.8B | no disponible | no disponible | Apache-2.0 | GGUF, Safetensors, MLX (0.8B en WASM) |
| DeepSeek V4.1 Flash | no disponible | no disponible | 84,5% en `product-v2/chinese` | no disponible | solo en la nube |

La comparativa se limita a la familia del propio autor y a la referencia en la nube citada en la model card; no se dispone de datos de otros motores de transliteracion pinyin-chino de codigo abierto, por lo que ese campo se considera no disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el entrenamiento se centra en chino simplificado con ingles en linea; no hay evidencia de calidad en chino tradicional ni en otras escrituras. El autor recomienda la familia `Transliteration-3.0` para cobertura de 12 idiomas.
- Idiomas soportados declarados: solo `zh` y `en`. Cualquier otro idioma queda fuera del alcance documentado.
- Contexto no documentado: no se especifica la longitud maxima de ventana, lo que complica dimensionar la cache KV y verificar el comportamiento en borradores largos.
- Riesgo de alucinacion: no se publican tasas de error de generacion abierta; el uso previsto es determinista (`temperature = 0`) sobre el protocolo `unimetype-convert-short-v3`, y fuera de el el comportamiento no esta garantizado.
- Dependencia del protocolo: caracteristicas como `reconvert`, `rejected_outputs` o `lexicon` requieren que el cliente implemente el protocolo v3; usos genericos de chat no documentados pueden degradar la calidad.
- Sin datos de sesgo: no se publica ninguna evaluacion de sesgos ni de contenido sensible en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el modelo hereda las condiciones declaradas por el modelo base `Qwen/Qwen3.5-9B`, cuyos terminos adicionales no se detallan en la informacion disponible.
- Cifras de rendimiento autoinformadas: los porcentajes de benchmark provienen del propio autor y no se han reproducido de forma independiente segun los datos disponibles.
- Caveat de produccion: las cuantizaciones GGUF de 4 bits mantienen la fidelidad solo si se replican las condiciones de QAT y el protocolo esperado; el margen de error reportado (`<= 0.0007` de delta de NLL) procede de evaluaciones del autor.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Variante 4B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Toolkit de inferencia local, Modelfiles de Ollama y especificacion short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descargas de la aplicacion: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com
