# Snesik/ENB-4-PREVIEW

## Resumen

ENB-4-PREVIEW (V2) es un checkpoint de preentrenamiento de un modelo de lenguaje conversacional en ruso desarrollado por el autor independiente Snesik. Se trata de un transformer decoder-only de estilo GPT-2 construido desde cero (sin partir de pesos de terceros) y entrenado integramente en CPU, lo que constituye su rasgo mas distintivo frente a la practica habitual de ajuste fino sobre modelos preentrenados. El modelo tiene 197,8 millones de parametros, 13 capas, 16 cabezas de atencion y una dimension de modelo de 1024.

El modelo se presenta explicitamente como una "raw preview": ha completado unicamente la fase de preentrenamiento sobre un flujo continuo de dialogos y, por tanto, es capaz de generar turnos en el formato `<|usr|>/<|bot|>` pero no sigue instrucciones ni dispone de conocimiento factual utilizable. Su relevancia es principalmente metodologica y de investigacion: documenta de forma transparente el proceso de entrenamiento desde cero en hardware modesto, con curvas de validacion, protocolo de evaluacion y comparacion entre versiones (V1 frente a V2).

La version V2 se ha entrenado sobre 191.037 dialogos (28,08 millones de tokens) procedentes de una mezcla de foros, instrucciones, literatura, Wikipedia, libros y chistes. El autor planea versiones posteriores (V3/V4) con volumenes de datos mucho mayores. La licencia es MIT, lo que permite reutilizacion y experimentacion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (pre-LN, marco nanoGPT) |
| Parametros totales | 197,8 millones |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | Ruso |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, `enb4_v2_best.pt`, 791 MB en fp32); requiere `tokenizer.json` y codigo `enb4/` |

Detalles adicionales de arquitectura: 13 capas, 16 cabezas de atencion, `d_model` = 1024, MLP con factor 4x y activacion GELU, embeddings posicionales aprendidos, `lm_head` atado a la matriz de embeddings (`tied lm_head/wte`), atencion causal implementada con `F.scaled_dot_product_attention`. Vocabulario de 32.768 tokens BPE entrenado sobre corpus ruso, con densidad de 3,79 caracteres por token y fertilidad de 1,58 tokens por palabra. Tokens especiales: `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|usr|>`, `<|bot|>`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico de la familia GPT-2, con normalizacion previa a cada subcapa (pre-LN), embeddings posicionales aprendidos y proyeccion de salida compartida con la matriz de embeddings de entrada. El modelo se ha implementado sobre el esqueleto de nanoGPT. El tokenizador es un BPE de 32.768 tokens entrenado especificamente sobre el corpus ruso, con round-trip sin perdidas.

El preentrenamiento se realizo desde cero con el optimizador Adafactor en modalidad factored, sin momentum y con weight decay cero, una eleccion orientada a reducir el consumo de RAM en CPU. Se uso autocast en bf16, tamano de lote de 5 secuencias de 256 tokens, y se aplico un esquema de learning rate en fases guiado por la perdida de validacion: 2,5e-4 con 120 pasos de warmup, seguido de 1,2e-4 y 6e-5. En el momento de publicar la preview, el modelo habia completado 3.267 pasos y visto aproximadamente 4,18 millones de tokens (0,15 epocas del corpus). La curva de validacion descendio de forma monotona desde 7,997 hasta 5,156 (mejor checkpoint), todavia lejos del objetivo declarado de perplexidad igual o inferior a 1,10.

El corpus "v2 dialog-only" se compone de un unico flujo continuo de dialogos en formato `<|bos|><|usr|>...<|bot|>...<|eos|>` con una unica funcion de perdida de entropia cruzada sobre todos los tokens. La distribucion por fuentes es: 90.000 dialogos de foros (RD2, `rdev12/test_corpus`, 47%), 37.500 de `IlyaGusev/ru_turbo_saiga` (20%), 30.000 replicas de literatura (Librusec, 16%), 12.000 de Wikipedia rusa (6%), 8.000 de libros (Flibusta, 4%), 8.000 chistes (4%) y 6.000 de foros 2ch (3%). La validacion emplea 2.500 dialogos (0,37 millones de tokens) de la misma mezcla.

## Capacidades

- Generacion de texto conversacional en ruso: produce turnos de dialogo coherentes a nivel estructural en el formato `<|usr|>/<|bot|>`.
- Continuacion de dialogos multi-turno dentro de la ventana de 512 tokens (aproximadamente 3 a 5 intercambios).
- Modelado de estilo y registro: reproduce caracteristicas de las fuentes de entrenamiento, incluyendo filtraciones del estilo enciclopedico de Wikipedia.
- Tokenizacion BPE especifica para ruso con densidad de 3,79 caracteres por token.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No sigue instrucciones (es un checkpoint exclusivamente de preentrenamiento).
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ruso; no se documenta competencia en otros idiomas.

## Casos de uso

- Investigacion sobre entrenamiento desde cero en CPU: el modelo sirve como referencia reproducible para estudiar el comportamiento de un transformer pequeno durante las primeras fases del preentrenamiento, con curvas de validacion y protocolo documentados.
- Estudio de tokenizadores para ruso: el tokenizador BPE incluido (32.768 tokens, 3,79 caracteres por token, fertilidad 1,58) puede evaluarse de forma aislada para analizar eficiencia de compresion en corpus rusos.
- Base para experimentos de ajuste fino supervisado (SFT): al ser un checkpoint de preentrenamiento con licencia MIT, puede emplearse como punto de partida para experimentos academicos de SFT sobre dialogos en ruso, siempre que se anada el codigo y el tokenizador necesarios.
- Generacion de datos sinteticos de dialogo a pequena escala: util para aumentar corpus de investigacion con texto de estilo conversacional, asumiendo que el contenido carece de valor factual.
- Docencia y divulgacion: ejemplo didactico de pipeline completo (tokenizacion, preentrenamiento, evaluacion con MMLU-RU y SberQuad-MC, calculo de perplexidad) en un entorno de recursos limitados.
- Reproduccion de metodologia de evaluacion: el autor documenta un protocolo de comparacion entre versiones (V1 frente a V2) con semilla fija, bf16 y CPU, reutilizable para comparar checkpoints propios.
- Analisis de sesgos de estilo: permite estudiar como se filtran registros de las fuentes (por ejemplo, el estilo de Wikipedia) en las generaciones de un modelo pequeno.

## Benchmarks y rendimiento

Los unicos datos disponibles comparan la version V1 (`enb4_chat_sense`) con la V2 (checkpoint de esta ficha), bajo un protocolo identico en CPU, bf16 y semilla fija.

| Benchmark | V1 (chat_sense) | V2 BEST | Azar |
|---|---|---|---|
| MMLU-RU, 0-shot, 200 preguntas | 27,0% | 24,0% | 25% |
| SberQuad-MC, 150 preguntas | 24,7% | 24,7% | 25% |
| Perplexidad en validacion de dialogo (menor es mejor) | 6.380,7 | 193,5 | no disponible |
| Velocidad de generacion en CPU (tokens/s) | 7,3 | 7,5 | no disponible |

El autor senala que las puntuaciones en MMLU-RU y SberQuad-MC estan al nivel de azar y que las predicciones estan sesgadas hacia una unica clase (letra "A"), por lo que el 27,0% de V1 refleja principalmente un efecto de clase mayoritaria. La diferencia sustantiva entre versiones es la perplexidad en validacion de dialogo, aproximadamente 33 veces menor en V2, atribuida a que V1 se entreno sobre una mezcla de QA y ejercicios con perdidas de unlikelihood que degradaron su capacidad de predecir dialogo ordinario. La velocidad de generacion es practicamente identica (7,5 frente a 7,3 tokens/s) por compartir arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en fp32 ocupa 791 MB, por lo que la inferencia requiere aproximadamente 1 GB de memoria en fp32; en bf16 o fp16 se reduce a unos 400 MB. No se documentan variantes cuantizadas.
- GPU recomendadas: el modelo se entreno y evaluo en CPU; cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060 o superiores) es mas que suficiente por capacidad de memoria. Tambien cabe en GPU integradas y en entornos sin GPU.
- Cabe en GPU consumer: si, con amplio margen, en cualquier GPU con al menos 1-2 GB de memoria libre.
- Opciones de despliegue: el autor proporciona unicamente un script de carga directa con PyTorch (`torch.load`), `tokenizers` y el codigo `enb4/` (`config.py`, `model.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no existir pesos en formato GGUF ni safetensors, seria necesario convertir el checkpoint para usarlos.
- Latencia y throughput estimados: 7,5 tokens/s en CPU segun la medicion del autor (bf16, protocolo fijo). No se publican cifras para GPU.

## Comparativa con modelos similares

No se dispone de comparaciones con modelos de terceros en la informacion proporcionada. La unica comparacion documentada es interna, entre la version V1 del propio proyecto y la V2 de esta ficha.

| Modelo | Parametros | Contexto | MMLU-RU (0-shot) | Perplexidad dialogo val | Licencia |
|---|---|---|---|---|---|
| ENB-4-PREVIEW V2 (este) | 197,8 M | 512 | 24,0% | 193,5 | MIT |
| ENB-4 V1 (chat_sense) | no disponible | no disponible | 27,0% | 6.380,7 | MIT |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo preentrenamiento: no sigue instrucciones, no responde a preguntas de forma sustantiva y genera un flujo "dialogo-like" sin contenido factual fiable.
- Conocimiento factual al nivel de azar: MMLU-RU 24,0% y SberQuad-MC 24,7% frente a un 25% esperado por azar, con sesgo hacia una unica clase de respuesta.
- Ventana de contexto muy corta: 512 tokens, equivalentes a unos 3-5 intercambios conversacionales.
- Solo ruso: no se documenta competencia en otros idiomas.
- Riesgo elevado de alucinacion y de generacion factologicamente sin sentido; los ejemplos de la model card muestran derivas hacia el estilo enciclopedico de Wikipedia.
- Posibles repeticiones y degradacion de la generacion, segun advierte el propio autor.
- Sesgos conocidos: no se documenta una evaluacion de sesgos; la mezcla de datos incluye foros (2ch, RD2) y chistes, lo que puede introducir registros y sesgos no filtrados.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion; no obstante, la calidad del modelo hace inviable su uso en produccion en su estado actual.
- Caveat operativo: el repositorio no incluye `tokenizer.json` ni el codigo `enb4/` en el momento de la consulta; sin ambos el checkpoint no se puede cargar. El autor indica que deben anadirse.
- Checkpoint en formato `.pt` (no safetensors), lo que requiere `weights_only=False` en la carga y desaconseja su uso en entornos no confiables.

## Enlaces

- Hugging Face: https://huggingface.co/Snesik/ENB-4-PREVIEW
- Dataset `IlyaGusev/ru_turbo_saiga`: https://huggingface.co/datasets/IlyaGusev/ru_turbo_saiga
- Dataset `rdev12/test_corpus`: https://huggingface.co/datasets/rdev12/test_corpus
- nanoGPT (marco de referencia): https://github.com/karpathy/nanoGPT
- Paper no disponible; blog, repositorio de codigo y demo no disponibles en la informacion proporcionada.
