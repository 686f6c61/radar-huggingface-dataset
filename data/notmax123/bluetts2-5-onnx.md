# notmax123/BlueTTS2.5-onnx

## Resumen

BlueTTS v2.5 es un sistema de síntesis de voz (text-to-speech) multilingüe exportado a formato ONNX, publicado por el usuario notmax123 en Hugging Face. El modelo procede del checkpoint `text2latent_v2_ru/ckpt_step_748000.pt` y se distribuye como un paquete de grafos ONNX independientes (encoder de referencia, encoder de texto, estimador vectorial, vocoder y predictores de duración) que permiten la inferencia sin depender de PyTorch. Genera audio a 44,1 kHz a partir de entrada en alfabeto fonético internacional (IPA), no de texto plano.

La relevancia del paquete radica en su portabilidad: al estar exportado a ONNX con ejes temporales dinámicos y lote fijo a 1, puede ejecutarse en entornos de producción ligeros (ONNX Runtime, TensorRT) con un tamaño de repositorio de 0,3 GB. El modelo cubre siete idiomas en su mezcla de entrenamiento (hebreo, inglés, alemán, italiano, español, ruso y yidis) y emplea una arquitectura de flow matching con normalización de latentes y vocoder dedicado. La verificación frente a la ruta PyTorch reporta una similitud coseno de forma de onda ≥ 0,9995 en los siete idiomas.

Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a desarrolladores que necesiten TTS multilingüe con control fino sobre estilos de voz precalculados y front-ends fonéticos específicos por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (estimador vectorial de velocidad) con encoder de texto, encoder de referencia, vocoder y predictores de duración; exportado como grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por secuencia fonética IPA de longitud variable) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | he, en, de, it, es, ru, yi (multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos `.onnx`) más `stats.npz`, `uncond.npz`, `vocab.json`, `tts.json`, `manifest.json` y estilos de voz en `voices/*.json` |
| Frecuencia de muestreo de salida | 44,1 kHz |
| Frecuencia de latentes | 14,35 Hz (VF y DP); vocoder sobre `[1, 24, 6T]` |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de flow matching para TTS. El pipeline se compone de cinco grafos ONNX: `reference_encoder.onnx` convierte latentes de referencia en 50 tokens de estilo (`ref_values[1,50,256]`); `text_encoder.onnx` combina identificadores de fonemas y estilo para producir un embedding de texto (`text_emb[1,256,T_txt]`); `vector_estimator.onnx` implementa la red de velocidad del sampler de flow matching sobre latentes de forma `[1,144,T_lat]`; `vocoder.onnx` transforma latentes `[1,24,T_dec]` en forma de onda; y dos predictores de duración (`duration_predictor.onnx` y `duration_predictor_style.onnx`) estiman la duración total en segundos a partir de latentes de referencia o de tokens de estilo precalculados.

Dos detalles técnicos son críticos para una implementación correcta. Primero, `vector_estimator` incorpora el paso de Euler: devuelve `x + (1/total_step) * v` en lugar de la velocidad, por lo que para aplicar classifier-free guidance hay que recuperar `v = (out - noisy_latent) * total_step` antes de mezclar las ramas condicional e incondicional. Segundo, los ejes latentes están comprimidos: el estimador y el predictor de duración operan a 14,35 Hz sobre `[1,144,T]`, mientras que el vocoder espera `[1,24,6T]`, lo que exige plegar con `z.reshape(1,24,6,T).transpose(0,1,3,2).reshape(1,24,6T)` y desnormalizar previamente con `z = (x / normalizer_scale) * std + mean`.

El entrenamiento se realizó sobre el checkpoint `text2latent_v2_ru/ckpt_step_748000.pt`, con una mezcla de siete idiomas. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El paquete incluye `stats.npz` con `mean`, `std` y `normalizer_scale`, que es parte inseparable de la exportación porque un checkpoint text2latent solo es válido frente al fichero de estadísticas con el que se normalizó. La entrada es IPA y la fonemización queda fuera del export, con front-ends específicos por idioma: Phonikud para hebreo, nikud más `yiddish_g2p` para yidis, RUAccent más RUPhon para ruso y espeak para el resto. Para el ruso se incluye `g2p/russian_g2p.py`, que resuelve el acento léxico con RUAccent, aplica reducción vocálica condicionada por el acento con RUPhon y remapea las ligaduras y la marca de acento ASCII a los símbolos de `vocab.json` (256 tokens universales, PAD=0/BOS=1/EOS=2).

## Capacidades

- Síntesis de voz multilingüe a 44,1 kHz en siete idiomas: hebreo, inglés, alemán, italiano, español, ruso y yidis.
- Entrada basada en fonemas IPA mediante un vocabulario universal de 256 símbolos, lo que permite control preciso de la pronunciación.
- Estilos de voz precalculados (`voices/*.json`) con `style_ttl[1,50,256]` para el modelo acústico y `style_dp[1,8,16]` para el predictor de duración, de modo que la síntesis no requiere un wav de referencia ni el encoder del autoencoder.
- Voces incluidas: `libri_male_6209` (128 Hz), `libri_male_8088` (112 Hz), `libri_female_6147` (211 Hz), `libri_female_1088` (204 Hz) y `female` (180 Hz).
- Control de la síntesis mediante pasos del sampler (`--steps`, por ejemplo 16) y escala de classifier-free guidance (`--cfg`, por ejemplo 3,0).
- Predicción de duración total en segundos, tanto desde latentes de referencia como desde tokens de estilo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración multilingüe: el modelo permite generar capítulos completos en cualquiera de los siete idiomas con voces precalculadas y control de duración, lo que facilita sincronizar el audio con el texto y mantener un timbre consistente a lo largo de la obra.
- Atención al cliente con voz sintética: al soportar hebreo, ruso, español, alemán, italiano, inglés y yidis, un mismo despliegue ONNX puede atender a usuarios de comunidades lingüísticas distintas sin mantener varios modelos.
- Accesibilidad y lectura de pantalla: la exportación ONNX con lote fijo a 1 y ejes temporales dinámicos encaja en aplicaciones de escritorio o móviles que necesitan TTS local sin GPU dedicada, usando ONNX Runtime.
- Generación de contenido para vídeo y pódcast: las voces LibriTTS-R incluidas (dos masculinas y dos femeninas) cubren narración en inglés con frecuencias fundamentales entre 112 y 211 Hz, adecuadas para doblaje y locución automatizada.
- Integración en pipelines de datos sintéticos: el control por IPA y la duración determinista (acuerdo de ~1e-6 s frente a la ruta PyTorch) permiten generar corpus de audio alineados con transcripciones para entrenar modelos de reconocimiento de voz.
- Despliegue en entornos con TensorRT: el paquete incluye firmas de grafo pensadas para `benchmark_trt.load_style_json`, lo que facilita acelerar la inferencia en GPUs NVIDIA dentro de servicios de producción.
- Investigación en fonética y prosodia: al separar la fonemización del modelo y exponer la duración y el estilo como entradas explícitas, resulta útil para experimentos controlados sobre acento, reducción vocálica y variación de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la verificación de equivalencia frente a la ruta PyTorch: similitud coseno de forma de onda ≥ 0,9995 en los siete idiomas y acuerdo de duración de aproximadamente 1e-6 s, partiendo del mismo ruido inicial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que el modelo cabe holgadamente en GPUs de consumo, aunque no se documenta el pico de memoria durante la síntesis.
- GPU recomendadas: no disponible. El paquete menciona soporte para TensorRT (`benchmark_trt.load_style_json`), lo que sugiere GPUs NVIDIA como objetivo principal.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (0,3 GB); no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (ejecución mediante `scripts/run_onnx_inference.py`), TensorRT y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, BlueTTS v2.5 se distingue por su exportación ONNX con lote fijo a 1, su entrada en IPA y su cobertura de siete idiomas incluyendo hebreo y yidis, aspectos poco habituales en modelos TTS multilingües convencionales.

## Limitaciones y advertencias

- La entrada debe ser IPA; el modelo no acepta texto plano. La fonemización corre a cargo del usuario y cada idioma requiere su propio front-end (Phonikud, nikud más `yiddish_g2p`, RUAccent más RUPhon, espeak).
- El paquete ONNX solo exporta el decoder del autoencoder: no incluye el encoder, por lo que `--ref_wav` no puede codificarse a latentes sin la ruta PyTorch.
- `stats.npz` es inseparable del checkpoint; usar estadísticas distintas invalida la normalización y degrada la salida.
- El `vector_estimator` incluye el paso de Euler; aplicar classifier-free guidance sin recuperar la velocidad produce resultados incorrectos.
- Los ejes latentes están comprimidos: el vocoder espera `[1,24,6T]` y requiere plegado y desnormalización previos.
- El lote está fijo a 1, lo que impide procesar varias frases en paralelo dentro de un mismo grafo.
- Las voces LibriTTS-R proceden de audio de 24 kHz reescalado a 44,1 kHz, por lo que no contienen contenido por encima de 12 kHz.
- Las referencias LibriTTS-R están bajo CC BY 4.0 (Google LLC), con obligación de atribución, aunque la licencia del paquete sea MIT.
- Riesgo de alucinación y sesgos: no disponible; no se documentan evaluaciones de sesgo ni de fidelidad prosódica.
- El modelo tiene cero descargas y cero likes, sin evidencia de uso en producción ni validación por terceros.
- La fecha de creación registrada (2026-08-04) y la de actualización (2026-11-23) son posteriores a la fecha habitual de consulta; conviene verificar la procedencia del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/notmax123/BlueTTS2.5-onnx
- Demo en navegador: https://bluetts.com
