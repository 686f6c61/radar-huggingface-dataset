# threeloaves/voice-notes-hk17-ane

## Resumen

Voice Notes: Cantonese es un modelo de reconocimiento automático del habla (ASR) empaquetado en formato Core ML y optimizado para ejecutarse en la Apple Neural Engine (ANE) de dispositivos iPhone. No es un modelo entrenado desde cero: es una conversión del fine-tune koelony/Qwen3-ASR-1.7B-Cantonese-HK (v2.1), que a su vez deriva del modelo base Qwen/Qwen3-ASR-1.7B del equipo Qwen de Alibaba Cloud. El autor del empaquetado es threeloaves, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve la transcripción de voz a texto en cantonés (yue-HK) con soporte adicional de chino mandarín (zh) e inglés (en), ejecutándose de forma totalmente local en el dispositivo sin enviar audio a servidores externos. Es relevante porque demuestra la viabilidad de llevar un modelo ASR de 1.700 millones de parámetros a hardware móvil de consumo mediante cuantización selectiva y reestructuración de la arquitectura para la Neural Engine.

La conversión divide el modelo en tres componentes Core ML: un encoder de audio reestructurado en ventanas fijas de 8 segundos en FP16, un decoder de texto convertido con la herramienta ANEMLL (con pesos de convolución paletizados a 8 bits mediante LUT uniforme) y una tabla de embeddings en float16 sin cuantizar. El repositorio ocupa 3,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Qwen3-ASR), convertido a Core ML |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio fijas de 8 segundos en el encoder) |
| Tipos de cuantizacion | FP16 (encoder y embeddings); paletizacion 8 bits LUT uniforme (pesos de convolucion del decoder) |
| Idiomas soportados | yue (cantonés, yue-HK), zh (chino), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc), tabla de embeddings float16 (.f16), manifiesto JSON |
| Tamano del repositorio | 3,0 GB |
| Hardware objetivo | Apple Neural Engine (iPhone) |
| Modelo base | koelony/Qwen3-ASR-1.7B-Cantonese-HK (v2.1) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-ASR-1.7B, un sistema ASR basado en transformer encoder-decoder. El encoder procesa el audio y el decoder genera la transcripción textual. El fine-tune de Koelony adapta el modelo base al cantonés de Hong Kong (yue-HK). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en ninguna de las etapas.

La innovación técnica de este repositorio no está en el entrenamiento sino en la conversión para inferencia en dispositivo. El encoder de audio se reestructura en ventanas fijas de 8 segundos en FP16 para encajar en el grafo estático que exige la Neural Engine. El decoder de texto se convierte con ANEMLL, una herramienta para portar modelos de lenguaje a Core ML, y sus pesos de convolución se paletizan a 8 bits con una LUT uniforme para reducir el uso de memoria. La tabla de embeddings de tokens (151936x2048) se mantiene en float16 sin cuantizar. El repositorio incluye un manifest.json con el tamaño y el SHA-256 de cada archivo, que la aplicación verifica contra su propia copia para garantizar la integridad de la descarga.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Soporte principal de cantonés de Hong Kong (yue-HK), con soporte adicional de chino mandarín e inglés.
- Ejecución totalmente local en la Neural Engine del iPhone, sin conexión a red para la inferencia.
- Procesamiento de audio en ventanas fijas de 8 segundos.
- Verificación de integridad de archivos mediante SHA-256 en el manifiesto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Notas de voz en cantonés: la aplicación Voice Notes: Cantonese graba y transcribe dictados en cantonés directamente en el iPhone, sin enviar el audio a ningún servidor, lo que preserva la privacidad del usuario.
- Transcripción offline en entornos sin conectividad: al ejecutarse íntegramente en la Neural Engine, funciona en aviones, zonas rurales o entornos con red restringida.
- Aplicaciones de accesibilidad para hablantes de cantonés: subtitulado en tiempo real de conversaciones presenciales en dispositivos iOS.
- Dictado multilingüe yue/zh/en: útil para usuarios de Hong Kong que alternan cantonés, mandarín e inglés en una misma sesión de voz.
- Integración en apps iOS de terceros: al estar en formato Core ML y con licencia Apache 2.0, otros desarrolladores pueden incorporar el modelo a sus propias aplicaciones de iOS.
- Procesamiento de audio confidencial: sectores como salud o legal que no pueden enviar grabaciones a la nube pueden transcribir localmente en el dispositivo.
- Prototipado de ASR en dispositivo: sirve como referencia para portar otros modelos Qwen3-ASR a Core ML y ANE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine de iPhone (el modelo card no especifica modelos concretos de iPhone ni versiones mínimas de iOS).
- Almacenamiento: el repositorio ocupa 3,0 GB; la app debe reservar espacio para los archivos descargados.
- VRAM: no aplica (no es GPU); el modelo se ejecuta en la Neural Engine y la memoria unificada del dispositivo.
- GPU de escritorio: no disponible; el formato Core ML está orientado a Apple Silicon, no a A100, H100 ni RTX 4090.
- Cabe en hardware de consumo Apple (iPhone); no está pensado para GPU de consumo de otros fabricantes.
- Opciones de despliegue: Core ML / Apple Neural Engine; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Ejecucion en dispositivo |
|---|---|---|---|---|---|
| Voice Notes: Cantonese (este) | 1.700 M | yue, zh, en | Core ML | Apache 2.0 | Si (ANE iPhone) |
| koelony/Qwen3-ASR-1.7B-Cantonese-HK | 1.700 M | yue, zh, en | safetensors (presumible) | no disponible | No documentada |
| Qwen/Qwen3-ASR-1.7B | 1.700 M | no disponible | safetensors (presumible) | no disponible | No documentada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en cantonés de Hong Kong; el rendimiento en otras variedades de chino o en inglés puede ser inferior al de modelos ASR generalistas.
- El encoder procesa ventanas fijas de 8 segundos, lo que puede afectar a la transcripción de audios muy largos o con pausas irregulares.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos no especificados puede heredar sesgos de acento, género o registro.
- Riesgo de alucinación en la transcripción: como todo modelo generativo, puede producir texto que no corresponde al audio, especialmente con ruido de fondo o habla solapada.
- La licencia Apache 2.0 permite uso comercial, pero los derechos de autor originales corresponden a Alibaba Cloud (equipo Qwen) y a Koelony; deben conservarse los avisos correspondientes.
- El modelo está empaquetado exclusivamente para Core ML y Apple Neural Engine; no es utilizable directamente en otras plataformas sin reconversión.
- La aplicación verifica la integridad de cada archivo contra el manifiesto SHA-256; modificaciones en los pesos romperían esa verificación.
- No se dispone de información sobre el dataset de entrenamiento ni sobre evaluación formal, lo que limita la confianza en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/threeloaves/voice-notes-hk17-ane
- Modelo base del fine-tune: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Herramienta de conversión ANEMLL: https://github.com/Anemll/Anemll
- Política de privacidad: PRIVACY.md (en el repositorio)
