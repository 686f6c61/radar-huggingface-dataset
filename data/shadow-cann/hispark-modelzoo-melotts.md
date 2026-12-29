# shadow-cann/hispark-modelzoo-melotts

## Resumen

MeloTTS es un sistema de síntesis de voz (texto a audio, TTS) de código abierto desarrollado originalmente por MIT y MyShell.ai, que en este repositorio aparece como un espejo del catálogo de modelos de HiSilicon (HiSpark Model Zoo) para su despliegue en aceleradores NPU. El repositorio `shadow-cann/hispark-modelzoo-melotts` contiene una versión compilada del modelo en formato `.om` para el chip Hi3516CV610, lo que permite ejecutar inferencia de TTS fuera de GPUs convencionales, en plataformas Linux con NPU.

El modelo original soporta síntesis multilingüe (inglés, español, francés, chino, japonés y coreano), aunque los metadatos de este repositorio declaran únicamente el idioma chino (`zh`) y un propósito declarado de uso educativo. El paquete incluye un modelo compilado con cuantización A8W8 (8 bits para activaciones y pesos), con 42,891 M de parámetros y 133,5 GFLOPs de carga computacional, lo que lo hace adecuado para dispositivos de borde con recursos limitados.

Es relevante porque muestra el ecosistema de portabilidad de modelos TTS hacia NPUs de bajo consumo (Hi3516CV610) bajo OpenHarmony, un caso poco cubierto en el ecosistema habitual de inferencia TTS en GPUs. Sin embargo, el repositorio tiene 0 descargas y 0 likes, y la licencia no está especificada en los metadatos del espejo, por lo que su uso en producción exige verificación adicional de la licencia original y del modelo compilado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (modelo TTS compilado para NPU; entrada con `ja_bert` de dimensión 768 sugiere codificador de texto tipo BERT) |
| Parámetros totales | 42,891 M |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | A8W8 (activaciones 8 bits, pesos 8 bits) en el archivo `.om` compilado |
| Idiomas soportados | `zh` según metadatos del repo; el modelo original MeloTTS declara inglés, español, francés, chino, japonés y coreano |
| Licencia | no disponible en el repo; referencia a la licencia original de MeloTTS en GitHub |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon) |
| Framework | PyTorch (según metadatos del repositorio) |
| Sistema operativo soportado | Linux |
| Hardware objetivo | Hi3516CV610 (NPU HiSilicon) |
| Carga computacional | 133,5 GFLOPs |
| Entradas del modelo | `x` (1×32), `x_lengths`, `sid`, `tone` (1×32), `language` (1×32), `ja_bert` (1×768×32), `length_scale` |
| Tamaño del repositorio | 0,1 GB |
| Archivo incluido | `melotts_610_SVPNNN_此文件仅供学习.om` (compilado, A8W8) |

## Arquitectura y entrenamiento

No se proporciona en la información disponible la arquitectura completa del modelo. Los metadatos indican que el modelo compilado recibe entradas `x`, `x_lengths`, `sid`, `tone`, `language`, `ja_bert` (tensor de dimensión 768×32) y `length_scale`, lo que es consistente con una arquitectura TTS que combina un codificador de texto tipo BERT con decodificación acoustica y control de duración (`length_scale`). El archivo compilado usa formato `.om`, propio de las herramientas de HiSilicon para ejecución en NPU (lenguaje objetivo del modelo: `SVPNN` en el nombre del archivo, que corresponde al entorno de compilación para la familia 610).

No se dispone de datos sobre tokens de entrenamiento, composición del dataset, ni si se usó RLHF, DPO u otro tipo de ajuste. El modelo original MeloTTS se describe como una librería TTS multilingüe de alta calidad, pero no se detallan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información proporcionada. La cuantización A8W8 indica que el modelo ha sido optimizado para inferencia de 8 bits en NPU.

## Capacidades

- Síntesis de voz a partir de texto (texto a audio, TTS).
- Control de duración de la síntesis mediante el parámetro `length_scale`.
- Control de prosodia mediante entradas `tone` y `language`, y selección de hablante mediante `sid`.
- Soporte multilingüe declarado por el modelo original (inglés, español, francés, chino, japonés y coreano); los metadatos del repo restringen el uso declarado a `zh`.
- Ejecución en NPU Hi3516CV610 en Linux, habilitando inferencia en dispositivos de borde.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Aplicaciones de asistente de voz en dispositivos OpenHarmony: el modelo compilado `.om` para NPU Hi3516CV610 permite ejecutar TTS localmente en hardware de borde sin GPU, reduciendo latencia y dependencia de la nube en asistentes domésticos o industriales.
- Lectura de notificaciones y mensajes en dispositivos embebidos: con 133,5 GFLOPs y cuantización A8W8, el modelo es apto para narrar alertas, avisos de estado y mensajes largos en altavoces inteligentes o paneles informativos.
- Narrativa en chino para aplicaciones educativas: el soporte `zh` y los parámetros `tone` y `language` permiten generar locuciones en mandarín con control de entonación y duración, útil en aplicaciones de aprendizaje de idiomas o lectura infantil.
- Prototipos de accesibilidad: conversión de texto de pantalla a audio para usuarios con discapacidad visual en dispositivos Linux embebidos con Hi3516CV610, usando el archivo `.om` como componente de despliegue.
- Integración en pipelines de prueba y CI: al estar el modelo compilado y ser de pequeño tamaño (0,1 GB), sirve para validar la ruta de ejecución de TTS sobre NPU en entornos de desarrollo y pruebas de integración continua de firmware.
- Investigación en portabilidad de TTS a NPUs: el repositorio sirve como referencia para estudiar la cuantización A8W8 y las adaptaciones necesarias para compilar un modelo de TTS PyTorch al formato `.om` de HiSilicon.
- Generación de audio sintético para datasets de entrenamiento de ASR: al generar locuciones controladas en duración e idioma, puede usarse para aumentar corpus de voz en chino para modelos de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible en la información proporcionada; el modelo está compilado para NPU Hi3516CV610 y la memoria necesaria depende del dispositivo, no se especifica.
- GPU recomendadas: no disponible (el modelo está orientado a NPU HiSilicon Hi3516CV610; no se indica soporte GPU).
- Cabe en consumer GPU: no disponible en la información proporcionada; no se documenta compatibilidad con GPU de consumo.
- Opciones de despliegue: ejecución del archivo `.om` en NPU HiSilicon Hi3516CV610 bajo Linux; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para este formato compilado.
- Latencia y throughput estimados: no disponibles.
- Framework y entorno: PyTorch como origen, con compilación a `.om` mediante el entorno `SVPNN` de HiSilicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeloTTS (este repo, compilado NPU) | 42,891 M | no disponible | no disponible | no disponible (referencia a licencia original de MeloTTS) | Espacio de Hugging Face `shadow-cann/hispark-modelzoo-melotts`, 0 descargas |
| MeloTTS original (MyShell.ai) | no disponible en la información proporcionada | no disponible | no disponible | licencia de MeloTTS en GitHub | Repositorio GitHub de MyShell.ai |
| Otros modelos TTS multilingües open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de parámetros detallados de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada en el repositorio; el aviso del modelo indica que es "solo para aprendizaje" (`此文件仅供学习`), lo que sugiere restricciones para uso comercial y hace necesario revisar la licencia original de MeloTTS antes de cualquier despliegue productivo.
- El modelo está compilado para un hardware concreto (NPU Hi3516CV610) y el formato `.om` no es portable a GPU o CPU sin las herramientas de compilación de HiSilicon.
- Los metadatos declaran únicamente el idioma chino (`zh`), pese a que el modelo original MeloTTS anuncia soporte multilingüe; no hay garantía de que el modelo compilado soporte otros idiomas.
- No se proporcionan datos de benchmarks, calidad de síntesis ni métricas subjetivas, por lo que no hay evidencia objetiva de rendimiento en el repositorio.
- Riesgo de alucinación y calidad de prosodia: no se documentan evaluaciones de naturales o inteligibilidad; en TTS, los resultados pueden degradarse con cuantización A8W8 sin datos de validación.
- Cero descargas y cero likes en el repositorio: no hay validación comunitaria ni casos de uso reportados.
- No se indican sesgos conocidos en la información disponible.
- El archivo incluido tiene nombre en chino (`此文件仅供学习.om`) y el autor del espejo es `shadow-cann`; conviene verificar la integridad y procedencia del binario antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-melotts
- Model card del portal HiSilicon (mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lnbck8jl2000
- Repositorio upstream en GitCode (HiSpark Model Zoo, MeloTTS): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/audio/MeloTTS
- Licencia de referencia de MeloTTS: https://github.com/myshell-ai/MeloTTS/blob/main/LICENSE
