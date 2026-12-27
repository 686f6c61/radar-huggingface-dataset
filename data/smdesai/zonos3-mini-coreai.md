# smdesai/Zonos3-mini-CoreAI

## Resumen

Zonos3-mini-CoreAI es una conversion del modelo de sintesis de voz Zyphra/ZONOS3-Mini al formato nativo de Apple Core AI (`.aimodel`), realizada por el usuario smdesai. El paquete permite ejecutar sintesis de texto a voz (TTS) con diseno expresivo de voz, clonacion de voz en el dispositivo y reproduccion en streaming sin conexion, tanto en iPhone con iOS 27+ como en Mac con Apple Silicon y macOS 27+.

El modelo subyacente es un decodificador MoE hibrido GDN/GQA de 11 capas que trabaja junto a un codec neural iSTFT (`keep2_plain`) y un codificador de hablante `MECT-B2`, todos exportados como bundles `.aimodel` autocontenidos, sin dependencias de `ggml` ni `.gguf`. La conversion incluye proyecciones de salida en FP32 y FP16, tablas binarias con embeddings y coeficientes, y un tokenizador SuperBPE de 8.192 tokens base.

Su relevancia radica en que traslada un modelo TTS con clonacion de voz y control expresivo al runtime oficial de Apple, con una huella de memoria medida de aproximadamente 543-707 MB en iOS y una latencia de primer audio en caliente de 0,67-0,77 s. El paquete esta publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador MoE hibrido GDN/GQA de 11 capas, codec neural iSTFT `keep2_plain` y codificador de hablante `MECT-B2` (MECT + ASTP) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (arquitectura MoE, pero sin cifra publicada) |
| Longitud de contexto | 1.024 tokens (contexto del decodificador `step16.aimodel`) |
| Tipos de cuantizacion | No disponible (pesos en FP16 para expertos y salida ANE; FP32 para recurrencia, codec y proyeccion por defecto) |
| Idiomas soportados | 44 codigos de idioma en `catalog.json` |
| Licencia | MIT |
| Formato de pesos | Core AI `.aimodel` (bundles autocontenidos), `tables.bin` y JSON de configuracion; sin `.gguf` ni `ggml` |

Detalle de artefactos incluidos:

| Archivo | Tamano | Funcion |
|---|---:|---|
| `step16.aimodel/` | 1,67 GB | Decodificador MoE de 11 capas con estados persistentes (`state`, `history`, `past0`, `past1`) y entrypoints `main` (decodificacion de 1 fila) y `prefill` (16 filas) |
| `zac_decode.aimodel/` | 320 MB | Codec `keep2_plain` de iSTFT multi-resolucion con entrypoints `chunk8` y `chunk1` |
| `head32.aimodel/` | 168 MB | Proyeccion de salida FP32 de 10 codebooks (`[1, 1024] -> [1, 10, 4098]`), identica a la seleccion de tokens FP32 upstream |
| `head.aimodel/` | 84 MB | Proyeccion de salida FP16 opcional para el Apple Neural Engine |
| `spk_encoder.aimodel/` | 46 MB | Codificador de hablante `ownmect_s2`, admite clips de hasta 60 s |
| `tables.bin` | 122 MB | Tablas en memoria mapeada: embeddings de audio y condicionamiento, proyecciones, fases RoPE, 65 vectores de direccion de steering, tablas fbank/resampler y filtros iSTFT/FIR |
| `manifest.json` | 554 KB | Especificacion de tokenizer, bordes de buckets de condicion, configuracion de la cabeza LACI, 30 embeddings de hablante y offsets de tablas |
| `tokenizer.json` | 559 KB | Tokenizador SuperBPE (8.192 tokens base mas tokens extra de pausa y fonema) |
| `catalog.json` | 20 KB | Catalogo de voces, 44 idiomas, controles de Studio, presets, estados de animo y acentos |

## Arquitectura y entrenamiento

El sistema se compone de tres redes neuronales exportadas de forma independiente. El decodificador (`step16.aimodel`) es un transformer MoE hibrido de 11 capas que combina atencion GDN (Gated Delta Network) con GQA, almacena los expertos en FP16 y mantiene la recurrencia en FP32. Emplea estados persistentes de Core AI (`state`, `history`, `past0`, `past1`) para evitar recomputar el contexto en cada paso, y comparte pesos entre un entrypoint `main` de decodificacion fila a fila y un entrypoint `prefill` que procesa bloques de 16 filas sobre una ventana de 1.024 tokens.

La salida del decodificador son 10 codebooks que alimentan el codec neural `keep2_plain` (`zac_decode.aimodel`), un trunk iSTFT multi-resolucion con pesos FP16 y calculo y estados en FP32 (`sem_hist`, `kv0..kv4`, `head_hist`), configurado para decodificacion por bloques de 8 frames o de 1 frame. La identidad de voz se extrae con `MECT-B2` + ASTP (`spk_encoder.aimodel`), que mapea `[1, 80, T]` a un embedding `[1, 192]`. El control expresivo y de prosodia se aplica mediante 65 vectores de direccion de steering incluidos en `tables.bin` y metadatos en `manifest.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; corresponde al modelo base Zyphra/ZONOS3-Mini, no documentado en este repositorio. La exportacion no reentrena el modelo: reproduce la seleccion de tokens FP32 upstream en el 100 % de los casos probados (3.030 de 3.030 codigos en los casos de acento, diseno de voz, emocion y whisper) y obtiene una similitud coseno de 0,99999994-1,00000000 en el codificador de hablante frente a PyTorch FP32.

## Capacidades

- Sintesis de texto a voz en ingles y otros 43 idiomas (44 codigos en `catalog.json`).
- Diseno de voz expresivo mediante los controles de Studio, presets, estados de animo y acentos declarados en el catalogo.
- Clonacion de voz en el dispositivo a partir de clips de hasta 60 segundos procesados por el codificador de hablante.
- Reproduccion en streaming con decodificacion por bloques de 8 frames, con cero delta de muestras frente a la decodificacion por lotes.
- Control de prosodia y emocion por vectors de steering (65 direcciones) integrados en las tablas.
- Modo whisper (sintesis susurrada) segun los casos de prueba y el fichero `whisper.json`.
- Narracion larga multipasada con estados persistentes del decodificador.
- Ejecucion completamente local y sin conexion en el runtime Core AI.
- Soporte de etiquetado de pausas y fonemas adicionales en el tokenizador SuperBPE.
- Capacidades de tool calling y agentes: no disponibles; el modelo es exclusivamente de sintesis de voz.

## Casos de uso

- Lectura por voz de articulos y documentos en una app de iOS: el decodificador mantiene una ventana de 1.024 tokens y la narracion multipasada mantiene intacto el estado de la voz, lo que permite leer textos largos por tramos con un footprint de unos 591 MB.
- Audiolibros y narracion generativa en macOS: el modo streaming condensa hasta 8 frames por paso y permite empezar a reproducir con 0,67-0,77 s de latencia en caliente, adecuado para una interfaz de lectura que no bloquea el hilo de UI.
- Accesibilidad y lectores de pantalla en iPhone: la ejecucion local sin red evita enviar texto a servidores y mantiene la privacidad, con un pico de memoria de 543-707 MB compatible con dispositivos actuales.
- Clonacion de voz para contenido personal: el codificador `spk_encoder.aimodel` admite clips de 0,5-60 s y genera un embedding de 192 dimensiones que se reutiliza en todas las sintesis posteriores.
- Asistentes conversacionales de voz en apps nativas: los 44 idiomas y los controles de acento y emocion permiten adaptar la voz al usuario sin reentrenar, y los estados persistentes del decodificador reducen el coste por turno.
- Generacion de voz expresiva para podcasts y prototipado: el steering de 65 direcciones y los presets de estado de animo permiten variar la prosodia de forma reproducible, con los mismos tokens generados que el modelo PyTorch de referencia.
- Integracion en pipelines de test de voz: el codec ofrece 67,2-83,1 dB de PSNR PCM16 sin alinear frente a PyTorch, suficiente para comparar regresiones de audio en integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de verificacion aportados son de fidelidad frente al modelo PyTorch original:

| Prueba | Resultado |
|---|---|
| Fidelidad de tokens del LM (`step16` + `head32`) | 3.030 / 3.030 codigos identicos (100 %), PSNR de logits > 129 dB |
| Fidelidad del codec (`zac_decode`) | 67,2-83,1 dB PSNR PCM16 sin alinear; 0 muestras de diferencia entre lote y streaming de 8 frames |
| Fidelidad del codificador de hablante (`spk_encoder`) | Similitud coseno 0,99999994-1,00000000 (max_abs <= 2,12e-6) en clips de 0,5-60 s |
| Huella en iOS 27.4 | 543-707 MB de memoria fisica pico; 591 MB en narracion multipasada |
| Tiempo hasta el primer audio (en caliente) | 0,67-0,77 s |

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta sobre memoria unificada de Apple Silicon.
- Memoria fisica pico: aproximadamente 543-707 MB durante sintesis y 591 MB en narracion multipasada en iOS 27.4.
- Plataformas: iPhone con iOS 27+ y Mac con Apple Silicon y macOS 27+ con el runtime Core AI.
- GPU/NPU: usa el Apple Neural Engine para la proyeccion `head.aimodel` (FP16) y el resto de redes mediante los compute units de Core AI.
- GPUs CUDA: no soportadas; el paquete no incluye pesos GGUF ni `ggml` y depende de Core AI.
- Despliegue: runtime Core AI de Apple; no hay soporte de vLLM, llama.cpp, Ollama ni TGI. Requiere un host DSP acompanante para I/O de audio: tokenizacion SuperBPE, filtro Kaldi de 80 mels, iSTFT multi-resolucion con overlap-add, mezclador FIR y remuestreo sinc de 44.160 a 44.100 Hz usando `tables.bin`.
- Latencia: 0,67-0,77 s de tiempo hasta el primer audio en caliente; cantidad de streaming de 8 frames.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Plataformas |
|---|---|---|---|---|---|
| Zonos3-mini-CoreAI (este) | No disponible | 1.024 tokens | Core AI `.aimodel`, `tables.bin` | MIT | Apple Silicon, iOS 27+, macOS 27+ |
| Zyphra/ZONOS3-Mini (upstream) | No disponible | No disponible en esta ficha | PyTorch | MIT | Multiplataforma |
| Otros TTS (no identificados) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros modelos TTS comparables en la informacion proporcionada. La comparativa directa solo es posible contra el modelo upstream, del que este paquete es una conversion de pesos sin reentrenamiento: misma seleccion de tokens y codec equivalente en cuanto a precision, con la diferencia del empaquetado Core AI y de la ejecucion exclusiva en hardware de Apple.

## Limitaciones y advertencias

- Dependencia estricta del hardware y del sistema: solo funciona con iOS 27+ o macOS 27+ en Apple Silicon, y requiere el runtime Core AI; no es desplegable en Linux, Windows o GPUs CUDA.
- Requiere un host DSP propio que implemente iSTFT, filtro fbank, remuestreo y tokenizacion con las tablas de `tables.bin`; el paquete no es autonomo fuera del runtime de Apple.
- La longitud de contexto del decodificador es de 1.024 tokens, lo que obliga a trocear textos largos o a usar el esquema de narracion multipasada.
- La clonacion de voz plantea riesgos de suplantacion y de uso indebido; es responsabilidad del integrador aplicar consentimiento y mitigaciones, aunque la licencia MIT no imponga condiciones tecnicas de uso.
- La licencia MIT del paquete cubre la conversion; los terminos de uso del modelo base Zyphra/ZONOS3-Mini deben revisarse en su repositorio upstream.
- El repo tiene 0 descargas y 0 likes y fue creado en la misma fecha de la consulta; no hay evidencia de validacion externa ni de mantenimiento continuado.
- La lista de idiomas del catalogo (44 codigos) no viene acompanada de evaluaciones de calidad por idioma ni de datos de WER o MOS; el comportamiento fuera del ingles no esta verificado en esta ficha.
- El numero de parametros y de parametros activos del MoE no esta publicado; no es posible estimar coste por token mas alla de la memoria medida.
- Existe riesgo de alucinacion en el texto transcrito a voz (errores de pronunciacion o de contenido) porque no hay verificacion posterior; conviene validar salidas en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smdesai/Zonos3-mini-CoreAI
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
