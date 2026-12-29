# ttsfree/mirror-suarify-kuih-tts-yeeling-cantonese-9mb-v0.1

## Resumen

`ttsfree/mirror-suarify-kuih-tts-yeeling-cantonese-9mb-v0.1` es un espejo no modificado de los ficheros de ejecución del modelo de síntesis de voz Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1, creado por el autor `ttsfree` para garantizar que las voces sigan funcionando si el repositorio original cambia de ubicación. El modelo original es Kuih TTS Yeeling HK v1, una voz femenina en cantonés puro (yue) con control de tono, entonación y velocidad, distribuida como un único fichero ONNX int8 de 9,27 MB.

Técnicamente es un sistema text-to-speech (TTS) de dos etapas (texto y sonido) destilado a partir de un modelo maestro basado en k2-fsa/OmniVoice, con un front-end que convierte hanzi a jyutping, después a IPA y finalmente a los IDs de vocabulario del modelo. Su relevancia radica en que ofrece una voz cantonesa de formato muy reducido, desplegable en CPU con ONNX Runtime, y con un espejo verificado por SHA-256 que añade trazabilidad frente a la desaparición del repositorio origen.

La licencia declarada en la model card es CC BY 4.0, pero la propia documentación del espejo advierte de que el audio maestro del que se destiló tiene pesos CC BY-NC, por lo que la voz se clasifica internamente como no comercial y se elimina antes de cualquier uso comercial del sitio TTSFree4U.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal de dos etapas (texto + sonido), formato ONNX int8; arquitectura concreta no disponible |
| Parametros totales | No disponible (fichero ONNX de 9.270.946 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es TTS, no LLM) |
| Tipos de cuantizacion | int8 ONNX (único formato publicado) |
| Idiomas soportados | Cantonés (yue) exclusivamente; entrada en hanzi tradicional o simplificado |
| Licencia | cc-by-4.0 declarada en la card; uso restringido a no comercial por pesos maestros CC BY-NC |
| Formato de pesos | ONNX (`yeeling-hk_v1_int8.onnx`) |

Entradas del modelo: `input_ids` (int64 `[1, T]`, IDs de vocabulario v1.1 generados por `frontend/cantonese_layer.py`), `speed` (float32, factor de velocidad), `pitch` (float32, semitonos, por defecto 0) y `range` (float32, variación de tono; 1 normal, 0.5 más plano, 1.5 más animado). Salida: audio mono a 24 kHz.

## Arquitectura y entrenamiento

El proceso de construcción parte de un modelo maestro (referido como k2-fsa/OmniVoice, idioma `yue`) que clona la voz de referencia Yeeling sobre 2.000 frases cotidianas en cantonés del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC BY 4.0). Cada clip se filtra con SenseVoiceSmall (iic/SenseVoiceSmall, idioma `yue`) y se conservan 1.741 con tasa de error de carácter ≤ 0,35 (mediana 0,15).

La estudiante resultante tiene la etapa de texto de Yeeling y la etapa de sonido ajustada sobre esos clips (60 minutos, con `held_spec_loss` que pasa de 4,08 a 2,49). El front-end `frontend/cantonese_layer.py` realiza hanzi → jyutping (Cantonese phoneme tools tras conversión OpenCC s2hk) → IPA en el vocabulario del modelo. Los tonos cantoneses 1/2/4 reutilizan marcas de tono mandarinas con forma de pitch similar (55, 25, 21); los tonos 3, 5 y 6 emplean tres marcas nuevas (`₃ ₅ ₆`, IDs 26-28). No se documentan fases de RLHF ni DPO.

## Capacidades

- Síntesis de voz femenina en cantonés puro (yue) a partir de texto en hanzi (tradicional o simplificado).
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango dinámico de tono (`range`).
- Front-end integrado de conversión hanzi → jyutping → IPA con tratamiento específico de tonos cantoneses.
- Ejecución en CPU mediante ONNX Runtime, sin GPU ni token de Hugging Face.
- Generación de audio mono a 24 kHz.
- No habla inglés, malayo, mandarín ni hokkien; para esos idiomas la card indica usar Yeeling (rojak) o Yeelian (Hokkien).
- No dispone de tool calling, capacidades de agente, visión ni audio de entrada; no es un modelo de lenguaje.

## Casos de uso

- Locución de avisos en cantonés para transporte urbano: el modelo convierte textos breves de hanzi en audio de 24 kHz con control de velocidad, adecuado para megafonía en estaciones de Hong Kong o Guandong.
- Audiolibros y narración de microcontenidos en cantonés: el control de `pitch` y `range` permite marcar entonación en guiones dialogados de pocas frases.
- Prototipado de asistentes de voz cantonoparlantes en CPU: al ocupar 9,27 MB en int8, puede incrustarse en aplicaciones de escritorio o servidores sin GPU para generar respuestas habladas.
- Accesibilidad para personas con discapacidad visual: la generación rápida en CPU permite leer en voz alta texto en cantonés en entornos de baja potencia.
- Generación de voces para vídeos educativos de aprendizaje de cantonés: la transcripción exacta hanzi-IPA y las muestras de voz publicadas permiten verificar la pronunciación.
- Doblaje de contenidos turísticos o gastronómicos en Cantonés: el modelo está entrenado sobre frases cotidianas de escenarios de vida reales, lo que encaja con diálogos de tienda, restaurante y transporte.
- Integración en un pipeline de pruebas de TTS: las 125 líneas de held-out evaluadas en `samples/bench_qc.json` sirven como benchmark reproducible de calidad (mediana de error de carácter de 0,15).

## Benchmarks y rendimiento

Evaluación de calidad publicada por el autor original: 125 líneas held-out en cantonés evaluadas con SenseVoice (idioma `yue`), midiendo error de carácter normalizado a chino simplificado.

| Métrica | Valor |
|---|---|
| Mediana de error de carácter (125 líneas held-out) | 0,15 (mismo valor que los clips del maestro) |
| Líneas con error ≤ 0,35 | 106 de 125 |
| Mediana de error en líneas de ≤ 5 caracteres | 0,38 (6 líneas) |
| `held_spec_loss` (etapa de sonido) | 4,08 → 2,49 tras ajuste de 60 min |
| Filtrado del corpus de entrenamiento | 1.741 de 2.000 clips con error ≤ 0,35 (mediana 0,15) |

No hay benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se requiere GPU; el modelo es ONNX int8 de 9,27 MB y está pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: ninguna específica; cualquier CPU sirve. No hay datos de aceleración en GPU.
- Cabe en consumer GPU: sí, con enorme holgura (tamaño inferior a 10 MB), aunque la card no reporta uso de CUDA.
- Opciones de despliegue: ONNX Runtime (dependencia declarada en la card: `pip install onnxruntime soundfile numpy`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yeeling-cantonese-9mb-v0.1 (este) | TTS ONNX int8 | 9,27 MB | Cantonés (yue) | CC BY 4.0 declarada / no comercial de facto | Hugging Face + espejo `ttsfree` |
| k2-fsa/OmniVoice (maestro) | TTS maestro | no disponible | no disponible (yue entre ellos) | pesos CC BY-NC según la card del espejo | Hugging Face |
| Yeelian (Hokkien) / Yeeling (rojak) | TTS Kuih TTS | no disponible | Hokkien / malayo-cantonés | no disponible | repo del mismo autor Suarify |
| TTS genéricos en línea (TTSFree.com, ttsfree.net) | Servicios SaaS | no aplica | 140+ / 13+ idiomas | servicios propietarios | web |

No hay datos de benchmarks comparativos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Restricción de licencia relevante: aunque la card declara CC BY 4.0, la documentación del espejo advierte de que los pesos del profesor OmniVoice son CC BY-NC, por lo que el uso comercial queda restringido y el sitio TTSFree4U elimina esta voz antes de monetizar.
- El diccionario jyutping deriva de ToJyutping con OpenCC s2hk y la licencia upstream no está declarada, lo que añade incertidumbre legal.
- El autor indica que la salida no ha sido verificada de oído por el propietario («Not yet ear-checked by the owner»), por lo que la calidad perceptual no está confirmada.
- El error aumenta en frases muy cortas: mediana 0,38 en líneas de 5 caracteres o menos.
- Parte del error reportado proviene de variantes de carácter del ASR (por ejemplo 返/翻, 嘅/噶), no de mala pronunciación.
- Solo habla cantonés; cualquier texto en mandarín, inglés, malayo o hokkien producirá resultados no válidos.
- Riesgo de alucinación fonética en textos fuera del dominio cotidiano o con caracteres raros no cubiertos por el vocabulario.
- El modelo no tiene capacidad de razonamiento, tool calling ni generación de texto; es estrictamente TTS.
- Repositorio espejo con 0 descargas y 0 likes; el autor no garantiza sincronización continua con el origen.
- Aviso: el resumen del espejo indica «no new licence» más allá de la del modelo origen, lo que refuerza la interpretación no comercial.

## Enlaces

- [Hugging Face - espejo ttsfree/mirror-suarify-kuih-tts-yeeling-cantonese-9mb-v0.1](https://huggingface.co/ttsfree/mirror-suarify-kuih-tts-yeeling-cantonese-9mb-v0.1)
- [Repositorio original Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1](https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1)
- [TTSFree4U (sitio que consume el espejo)](https://ttsfree4u.vercel.app)
- [Muestras de audio 01-10 en el repo original](https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1/resolve/main/samples/01_HK.wav)
- [k2-fsa/OmniVoice (modelo maestro)](https://huggingface.co/k2-fsa/OmniVoice)
- [iic/SenseVoiceSmall (modelo de comprobación ASR)](https://huggingface.co/iic/SenseVoiceSmall)
- [leeduckgo/cantonese-life-scenarios-corpus (corpus de entrenamiento, CC BY 4.0)](https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus)
- [TTSFree.com (servicio relacionado por nombre)](https://ttsfree.com/)
- [TTSFree.net (servicio relacionado por nombre)](https://ttsfree.net/en)
