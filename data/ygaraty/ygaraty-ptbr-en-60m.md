# Ygaraty/ygaraty-ptbr-en-60m

## Resumen

`ygaraty-ptbr-en-60m` es un modelo de traduccion automatica neuronal encoder-decoder de 60,45 millones de parametros especializado en portugues brasileno a ingles (`pt-BR -> en`), desarrollado por Ygaraty. Se entrena desde cero con el motor nativo ROCm/HIP del propio proyecto, sin dependencias de PyTorch, JAX ni TensorFlow durante el entrenamiento, usando optimizacion hibrida Muon + AdamW sobre GPU AMD Instinct MI325X.

El modelo resuelve la traduccion directa PT-BR a EN con un Transformer Pre-LN de 6 capas de encoder y 6 de decoder, vocabulario SentencePiece Unigram de 32.000 tokens con `byte_fallback` y una ventana de entrenamiento de hasta 126 tokens de origen. Su relevancia actual radica en que es un modelo pequeno (241,84 MB en FP32), entrenado en unas 4 horas y 30 minutos, con licencia CC-BY-SA-4.0 y ejecutable tanto en PyTorch como en NumPy puro, lo que facilita su despliegue en entornos con recursos limitados.

Se publica como modelo companero del inverso `Ygaraty/ygaraty-en-ptbr-60m` y declara resultados en FLORES-200 `devtest` (`por_Latn -> eng_Latn`) de 43,30 BLEU-4 y 68,42 chrF, ademas de 57,78 BLEU-4 en un conjunto conversacional propio de 256 frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Pre-LN (6 capas encoder + 6 capas decoder, `d_model=512`, `d_ff=2048`, 8 cabezas, FFN ReLU, codificacion posicional sinusoidal, `tok_emb`/`lm_head` atados) |
| Parametros totales | 60.456.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con buckets de longitud 32 / 64 / 128, hasta 126 tokens de origen por segmento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (brasileno, `pt-BR`) e ingles (`en`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (FP32, `model.safetensors`, 241,84 MB) |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder estandar con normalizacion Pre-LN, `d_model=512`, `d_ff=2048`, 8 cabezas de atencion, FFN con activacion ReLU y codificacion posicional sinusoidal. Los embeddings de tokens y la cabeza de lenguaje comparten pesos. El tokenizador es un SentencePiece Unigram de 32.000 entradas con `byte_fallback=True` (`spm32k_bf.model`, con `PAD=0`, `BOS=1`, `EOS=2`, `UNK=3`), disenado para conservar signos de puntuacion, simbolos y caracteres UTF-8 raros sin generar tokens `UNK`.

El entrenamiento se realizo en un backend nativo ROCm/HIP BF16 con Matrix Cores y optimizacion hibrida de Muon en GPU: ortogonalizacion quintica de Newton-Schulz en FP32 con 5 pasos y momentum de Nesterov sobre las matrices ocultas 2D, y AdamW para embeddings y LayerNorms. Se empleo un scheduling de learning rate coseno con online SWA, durante 64.000 pasos (34.000 en la fase S1, 25.000 en la fase S2 y 5.000 de cooldown con un 80 % de pools de ingles humano). El corpus consta de 8.257.221 pares PT-BR <-> EN de 13 pools abiertos, decontaminados contra FLORES-200 `dev`/`devtest` mediante coincidencia exacta y de 13 palabras. Parte del corpus son pools sinteticos de back-translation (3,20 M) generados en direccion PT -> EN para el modelo inverso.

## Capacidades

- Traduccion de textos de portugues brasileno a ingles en inferencia con busqueda por haz (`beam_size=4`, `length_penalty=0.6`).
- Procesamiento de frases y segmentos cortos de hasta 126 tokens de origen; no esta disenado para parrafos largos sin segmentar.
- Preserva signos de puntuacion, simbolos y caracteres UTF-8 poco frecuentes gracias a `byte_fallback`, sin tokens `UNK`.
- Inferencia en PyTorch (CPU, CUDA o Apple MPS) y en modo "zero-PyTorch" usando solo NumPy.
- Modelo unidireccional: para el sentido inverso (EN -> PT-BR) existe el modelo companero `Ygaraty/ygaraty-en-ptbr-60m`.
- No soporta tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica PT-BR a EN: el modelo puede procesar parrafos cortos o frases individuales en un pipeline offline, con 241,84 MB de pesos en FP32 que caben en practicamente cualquier maquina.
- Localizacion de descripciones de producto de comercio electronico: permite traducir fichas breves y mensajes de interfaz desde portugues brasileno a ingles en un servicio de batch, con baja huella de memoria.
- Procesamiento de correos y mensajes de soporte: adecuado para enunciados cortos por su ventana de hasta 126 tokens de origen, integr inland como paso previo a un clasificador o ruteador.
- Analisis de cadenas en streaming social: traduccion de publicaciones breves PT-BR a EN para ingesta en sistemas de monitorizacion, dado su coste computacional reducido.
- Subtitulado o edicion de transcripciones: traduccion frase a frase de transcripciones ya segmentadas, donde el limite de 126 tokens por segmento es suficiente.
- Despliegue en entornos sin GPU y sin PyTorch: la variante NumPy pura permite ejecutar traduccion en servidores CPU o incluso entornos scientificos con dependencias minimas.
- Generacion de pares paralelos en investigacion: util como linea base rapida para evaluar otras tecnicas de traduccion o para preanotar corpus PT-BR -> EN.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index para FLORES-200 `devtest` (`por_Latn -> eng_Latn`, 1.012 frases), evaluados con sacreBLEU 2.6.0, tokenizacion 13a, `beam_size=4`, `max_len=128`:

| Metrica | Valor |
|---|---|
| sacreBLEU (13a, beam=4, lp=0.6) | 43,30 |
| chrF (beam=4, lp=0.6) | 68,42 |
| chrF2++ (beam=4, lp=0.6) | 66,82 |

La model card incluye ademas esta comparativa declarada por el autor:

| Modelo | Parametros | FLORES BLEU-4 | FLORES chrF | FLORES chrF2++ | Valid-256 BLEU-4 | Valid-256 chrF2++ |
|---|---:|---:|---:|---:|---:|---:|
| Argos Translate `pb->en` / `pt->en` 1.9 | ~60M | 46,09 | 69,55 | 67,96 | 54,63 | 69,90 |
| OPUS-MT `Helsinki-NLP/opus-mt-roa-en` | 77,9M | 45,16 | 69,46 | 67,94 | 56,41 | 71,34 |
| ygaraty-ptbr-en-60m (`lp=0.6`) | 60,45M | 43,30 | 68,42 | 66,82 | 57,78 | 73,03 |

Nota: estas cifras provienen de la model card del autor; el model-index del Hub marca las metricas como no verificadas (`verified: false`).

## Requisitos de hardware

- VRAM estimada: al no haber pesos cuantizados disponibles, la inferencia con `model.safetensors` en FP32 requiere aproximadamente 242 MB de pesos mas activaciones y buffers; cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, CUDA (con PyTorch), Apple MPS y en GPU AMD si la pila de PyTorch/ROCm esta instalada. Para entrenamiento el autor empleo AMD Instinct MI325X, pero para inferencia no es necesaria una GPU de datacenter.
- Cabe en GPU consumer: si, en modelos como RTX 3060, RTX 4090 o Apple Silicon, con un consumo de memoria minimo.
- Opciones de despliegue: ejecucion directa con `model_pytorch.py` (PyTorch) o `translate.py` (NumPy + safetensors + sentencepiece). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (no se publican datos).

## Comparativa con modelos similares

| Modelo | Parametros | FLORES BLEU-4 | FLORES chrF2++ | Valid-256 BLEU-4 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| ygaraty-ptbr-en-60m | 60,45M | 43,30 | 66,82 | 57,78 | CC-BY-SA-4.0 | Hugging Face (repo propio) |
| Argos Translate `pb->en` / `pt->en` 1.9 | ~60M | 46,09 | 67,96 | 54,63 | no disponible | Paquetes oficiales de Argos |
| OPUS-MT `Helsinki-NLP/opus-mt-roa-en` | 77,9M | 45,16 | 67,94 | 56,41 | no disponible | Hugging Face (Helsinki-NLP) |

Segun los datos declarados por el autor, el modelo obtiene peores resultados que Argos Translate y OPUS-MT en FLORES-200, pero mejores en el conjunto conversacional propio Valid-256. Las licencias de Argos Translate y OPUS-MT no figuran en la informacion disponible, por lo que conviene consultarlas antes de uso comercial.

## Limitaciones y advertencias

- Direccionalidad del back-translation: los 3,20 M de pares sinteticos del corpus se generaron en direccion PT -> EN para el modelo `en-ptbr`, por lo que para `ptbr-en` funcionan como destilacion a nivel de secuencia y no como back-translation con lado ingles real. El autor senala que anadir back-translation dedicada `(PT_synthetic, EN_real)` es la via clara para alcanzar 46+ BLEU en FLORES en una futura v2.
- Longitud maxima: entrenado con buckets de 32 / 64 / 128 y hasta 126 tokens de origen por segmento; es necesario dividir parrafos largos en frases antes de traducir.
- Rendimiento en FLORES por debajo de Argos Translate y OPUS-MT segun los propios datos del autor (43,30 frente a 46,09 y 45,16 BLEU-4).
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de traduccion pequeno entrenado con corpus parcialmente sintetico y no verificado, conviene revisar salidas en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus esta compuesto por 13 pools abiertos sin analisis de sesgo publicado.
- Uso comercial: la licencia CC-BY-SA-4.0 obliga a atribucion y a compartir obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Metricas no verificadas: el model-index del Hub marca `verified: false` para todas las metricas; son resultados declarados por el autor.
- Traduccion unicamente unidireccional PT-BR -> EN; para EN -> PT-BR debe usarse el modelo companero.

## Enlaces

- Hugging Face: https://huggingface.co/Ygaraty/ygaraty-ptbr-en-60m
- Modelo companero EN -> PT-BR: https://huggingface.co/Ygaraty/ygaraty-en-ptbr-60m
- Repositorio del motor Ygaraty: https://github.com/ygaraty/ygaraty
