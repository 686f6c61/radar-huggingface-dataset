# rariruluis/llm-jp-4.1-8b-translate-FP8

## Resumen

llm-jp-4.1-8b-translate-FP8 es una version cuantizada en FP8 de un modelo de traduccion automatica especializado, derivado por ajuste fino del modelo japones llm-jp/llm-jp-4.1-8b-thinking (8.590 millones de parametros). Lo publica el usuario rariruluis y traduce exclusivamente entre japones y tres idiomas: ingles, chino simplificado y coreano, en las seis direcciones posibles (ja→en, ja→zh, ja→ko y las inversas). No realiza ninguna otra tarea: no es un modelo de proposito general.

El modelo base es un transformer denso de la familia llm-jp, orientado a razonamiento, y esta reentrenado en dos etapas: un ajuste fino completo sobre pares de Wikipedia y Tatoeba, seguido de un ajuste LoRA sobre pares generados a partir de Wikipedia en ingles con dos modelos profesor. La version FP8 conserva los pesos en coma flotante de 8 bits por canal, con activaciones cuantizadas en tiempo de ejecucion y sin datos de calibracion; la capa de salida (lm_head) queda sin cuantizar.

Es relevante porque ofrece traduccion japonesa de alta calidad en un tamano (8B) que cabe en una sola GPU profesional, con un rendimiento medido de 280 frases por segundo a paralelismo 128 y un chrF++ de 33,69 en FLORES-200, superior al de su modelo profesor Hy-MT3-30B-A3B (32,77). La contrapartida es su alcance muy restringido: solo traduccion, solo cuatro idiomas, solo seis direcciones y solo texto de estilo enciclopedico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama), derivado de llm-jp-4.1-8b-thinking |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en el servidor de referencia; entrenamiento limitado a 1.024 tokens (original + traduccion) |
| Tipos de cuantizacion | FP8 (pesos por canal en 8 bits, activaciones en 8 bits en tiempo de ejecucion, sin calibracion); existe variante NVFP4 en otro repositorio |
| Idiomas soportados | japones (ja), ingles (en), chino simplificado (zh-hans), coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors con compressed-tensors; compatible con vLLM |
| Tamano del repositorio | 10,2 GB |
| Capa lm_head | sin cuantizar |
| Tokenizer | clase propia; requiere trust_remote_code |

## Arquitectura y entrenamiento

El modelo parte de llm-jp-4.1-8b-thinking, un transformer denso de 8.590 millones de parametros, y lo ajusta en dos etapas. La primera etapa es un ajuste fino de todos los parametros sobre 467.470 pares de origen (Wikipedia y Tatoeba) con traducciones generadas por un modelo profesor, seleccionando entre una salida normal y ocho muestras a temperatura 1.0 la de mayor chrF++ medio frente a las demas candidatas (la salida normal se eligio en el 63,0 % de los casos). Se entreno en FP32 con Adafactor, tasa de aprendizaje 1e-5, calentamiento del 3 % y decaimiento coseno, agrupando secuencias por longitud hasta 6.000 tokens con relleno, durante una epoca (55,4 millones de tokens, 9.425 pasos, perdida final 0,3292, pico de 70,1 GiB).

La segunda etapa aplica LoRA (r=64, alpha=128, sin dropout) sobre todas las proyecciones de atencion y MLP, con AdamW, tasa 1e-4, calentamiento del 3 %, decaimiento coseno y recorte de gradiente 1.0. Los datos son 150.000 fragmentos de una a tres frases (40-500 caracteres) extraidos de Wikipedia en ingles (volcado 20231101), traducidos al japones, chino simplificado y coreano por dos modelos profesor, uno de ellos Hy-MT3-30B-A3B; los pares se construyen cruzando traducciones del mismo texto ingles. La version FP8 se obtiene con llm-compressor y no incluye datos de calibracion.

## Capacidades

- Traduccion de texto entre japones e ingles, chino simplificado y coreano, en seis direcciones.
- Deteccion implicita del idioma de origen: no se especifica, solo el destino mediante el parametro target_lang.
- Generacion de traducciones en estilo "desu-masu" (cortesia) cuando el destino es japones, sin posibilidad de elegir otro registro.
- Servicio compatible con la API OpenAI de chat completions a traves de vLLM.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de pensamiento, pese a provenir de un modelo thinking.
- No admite mensajes de sistema, historial de conversacion, glosarios ni instrucciones de estilo.
- No traduce a chino tradicional ni a ningun idioma fuera de los cuatro indicados.

## Casos de uso

- Traduccion de documentacion tecnica japonesa a ingles: el modelo procesa fragmentos de hasta 1.024 tokens con calidad medida en FLORES-200 (chrF++ 57,56 en ja→en) y puede desplegarse con vLLM para lotes de articulos.
- Localizacion de articulos enciclopedicos o wikis: el entrenamiento se hizo con texto de Wikipedia en ingles, por lo que la traduccion de prosa expositiva hacia japones, chino o coreano es el escenario mas alineado con los datos de entrenamiento.
- Traduccion de noticias y notas de prensa entre japones y coreano para medios regionales: el par ja→ko alcanza chrF++ 29,64 en FP8, suficiente para una primera pasada con revision humana.
- Generacion de subtitulos o resumenes traducidos de contenido japones: con 280 frases por segundo a paralelismo 128 en una RTX PRO 6000 Blackwell, permite procesar catalogos grandes por lotes.
- Pipeline de comercio electronico: traduccion de fichas de producto y descripciones del japones al chino simplificado para mercados de Asia oriental, usando temperature 0 para salidas deterministas.
- Preprocesamiento para busqueda multilingue: traduccion de consultas o documentos al ingles antes de indexarlos en un motor de busqueda, aprovechando el throughput del modelo.
- Traduccion de correspondencia formal: al producir japones en estilo cortes, encaja en correos y comunicaciones empresariales donde se requiere trato de cortesia.

## Benchmarks y rendimiento

Resultados medidos en FLORES-200 devtest (1.012 frases por direccion, 6.072 en total), con temperatura 0, salida maxima de 512 tokens, vLLM 0.33.0 y una NVIDIA RTX PRO 6000 Blackwell de 96 GB:

| Modelo | Frases/s (paralelo 128) | ms/frase (paralelo 1) | chrF++ |
|---|---|---|---|
| Profesor Hy-MT3-30B-A3B (BF16) | 58,53 | 325 | 32,77 |
| Modelo anterior BF16 (no publicado) | 172,29 | 394 | 32,24 |
| Modelo anterior FP8 | 256,94 | 244 | 32,12 |
| Modelo anterior NVFP4 | 231,42 | 182 | 31,81 |
| Este modelo BF16 (no publicado) | 179,54 | 395 | 33,77 |
| Este modelo FP8 | 280,10 | 246 | 33,69 |
| Este modelo NVFP4 | 244,79 | 184 | 33,72 |

Desglose por direccion (chrF++):

| Modelo | ja→en | ja→zh | ja→ko | en→ja | zh→ja | ko→ja | Media |
|---|---|---|---|---|---|---|---|
| Profesor Hy-MT3-30B-A3B | 55,43 | 21,82 | 30,07 | 33,33 | 27,82 | 28,16 | 32,77 |
| Este modelo FP8 | 57,56 | 23,29 | 29,64 | 34,03 | 29,18 | 28,45 | 33,69 |
| Este modelo NVFP4 | 56,95 | 23,33 | 29,35 | 34,44 | 29,22 | 29,01 | 33,72 |

Advertencias del autor: cada condicion se midio una sola vez (variacion de aproximadamente 0,1 al repetir); chrF++ se calculo con sacrebleu CHRF(word_order=2) sin segmentacion, por lo que solo es comparable dentro de esta tabla; la mejora frente al modelo anterior se atribuye en gran parte a haber alineado los datos de entrenamiento con el formato de FLORES-200, no necesariamente a una mayor exactitud.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 10,2 GB en FP8; con cache KV y overhead de vLLM conviene reservar al menos 16-20 GB. La variante NVFP4 reduce el peso a la mitad aproximadamente.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (unica configuracion validada por el autor, con vLLM 0.33.0), H100, A100 40/80 GB, L40S. Cualquier GPU con soporte de FP8 nativo (Hopper o Blackwell) es la opcion natural.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 5090 si el backend soporta FP8; en GPUs Ampere o anteriores el FP8 puede no estar soportado y habria que recurrir a la variante NVFP4 o a una conversion a otros formatos.
- Despliegue: vLLM con la imagen vllm/vllm-openai:v0.33.0 y las opciones --trust-remote-code (tokenizer propio), --chat-template-content-format string y --max-model-len 4096. No se documentan otros backends (llama.cpp, Ollama, TGI) para esta cuantizacion.
- Throughput medido: 280,10 frases/s con paralelismo 128 y 246 ms/frase con paralelismo 1 en la RTX PRO 6000 Blackwell, con --gpu-memory-utilization 0.9 y --max-num-seqs 128.
- El autor no ha publicado pesos BF16 de esta revision, solo las versiones FP8 y NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FP8) | 8,59B | 4.096 tokens en servidor | 33,69 | no disponible | Hugging Face, FP8 y NVFP4 |
| Hy-MT3-30B-A3B (profesor) | 30B totales (MoE, activos no disponibles) | no disponible | 32,77 | no disponible | usado como profesor; disponibilidad publica no confirmada |
| Modelo anterior de la misma familia | 8,59B | 4.096 tokens en servidor | 32,12 (FP8) | no disponible | repositorios anteriores del mismo autor |

No se dispone de datos de otros modelos de traduccion ja-en-zh-ko comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de traduccion: cualquier otra tarea (razonamiento, codigo, conversacion) queda fuera de su alcance y producira salidas sin sentido.
- Solo cuatro idiomas y seis direcciones; no traduce a chino tradicional ni entre pares que no incluyan el japones.
- El estilo de salida en japones es siempre "desu-masu"; no se puede seleccionar el registro "da-dearu".
- No admite mensajes de sistema, historial, glosarios ni instrucciones de estilo; solo un mensaje de usuario.
- La longitud de entrenamiento es de 1.024 tokens sumando original y traduccion; textos mas largos no estan validados y el servidor limita a 4.096 tokens de contexto.
- La calidad solo esta validada con prosa enciclopedica (Wikipedia en ingles); el autor advierte que no se ha comprobado en conversacion u otros generos.
- El texto de entrada no puede contener la secuencia "<|" (rompe el tokenizer).
- La traduccion al japones anade un espacio inicial que hay que eliminar.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; hay que contactar con el autor o consultar el modelo base llm-jp antes de desplegarlo en produccion.
- Riesgo de alucinacion y de omision en fragmentos largos o con terminologia especializada, dado el limitado volumen de entrenamiento (55,4 millones de tokens en la primera etapa).
- La mejora de chrF++ frente al modelo anterior se debe en parte a la alineacion con el formato de FLORES-200, por lo que puede no reflejar una mejora real en dominios distintos.
- Solo se ha validado con vLLM 0.33.0 en una RTX PRO 6000 Blackwell; otros entornos pueden requerir ajustes.
- El modelo base es de origen japones (llm-jp), por lo que puede heredar sesgos de sus datos de entrenamiento en temas culturales y politicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rariruluis/llm-jp-4.1-8b-translate-FP8
- Variante NVFP4: https://huggingface.co/rariruluis/llm-jp-4.1-8b-translate-NVFP4
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
- Benchmark FLORES-200: https://github.com/facebookresearch/flores/tree/main/flores200
