# SmallAICreator/L-AI-Android

## Resumen

L-AI-Android es el repositorio de Hugging Face asociado a L-AI, una aplicación Android gratuita desarrollada por UltraLabs que permite conversar con modelos de lenguaje ejecutados íntegramente en el dispositivo. El repositorio no contiene un modelo entrenado propio, sino el paquete de distribución (APK) y la configuración necesaria para que la app descargue y ejecute modelos GGUF locales mediante una versión reciente de llama.cpp.

La propuesta resuelve el problema de la privacidad y la dependencia de la nube: las conversaciones no salen del teléfono salvo que se active alguna función que requiera internet, como la búsqueda web. La app soporta modelos de familias como Qwen, Llama, Gemma, Phi, LFM, Mistral y modelos MoE, además de ficheros GGML `.bin` heredados que otras aplicaciones ya no cargan.

Es relevante porque demuestra una infraestructura de inferencia local completa para Android (gestión de cuantizaciones, plantillas de chat, visión con proyectores `mmproj`, decodificación especulativa y ejecución desde USB) sin cuentas ni servidores intermedios. El tamaño del repositorio es de 5,1 GB y el APK ocupa 81 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion cliente que ejecuta modelos GGUF/GGML mediante llama.cpp |
| Parametros totales | No disponible (depende del modelo GGUF cargado por el usuario) |
| Parametros activos | No disponible (la app soporta modelos MoE, p. ej. hasta ~1,5 veces la RAM del dispositivo) |
| Longitud de contexto | No disponible (determinada por el modelo cargado y la RAM del dispositivo; la app incluye medidor de contexto) |
| Tipos de cuantizacion | GGUF (incluye Q3_K_S y cuantizaciones generadas con imatrix) y GGML `.bin` heredados (GGJT/GGMF/ggml) |
| Idiomas soportados | No disponible |
| Licencia | `l-ai-freeware` (etiqueta `license: other`) |
| Formato de pesos | No aplica al repositorio; la app consume GGUF y GGML `.bin`, y proyectores `mmproj` (Q8 o F16) para visión |

## Arquitectura y entrenamiento

El repositorio no publica un modelo entrenado ni detalles de entrenamiento. Lo que describe es una aplicación Android (Android 11+, arm64-v8a) construida sobre una compilación de llama.cpp fechada el 23 de diciembre de 2026. Esa compilación incluye soporte para Quark, correcciones en la tokenización de varias familias (estilo GPT-4o, Tekken, DeepSeek LLM, Laguna), y arreglos de timeouts de GPU y errores de cálculo en teléfonos Qualcomm Adreno.

Entre las innovaciones de la app destacan: plantillas de chat personalizables con Jinja (ChatML, Llama 3, Llama 2, Gemma, Phi-3, Zephyr, Alpaca, Vicuna, Plain) con vista previa en vivo; detección automática del número de expertos en la cabecera del fichero para identificar modelos MoE; gestión de ficheros draft (dspark, DFlash, MTP, EAGLE, `*-draft`) para decodificación especulativa; y un modo de memoria virtual con caché RAM para modelos que exceden la memoria disponible. También se menciona soporte para modelos como Qwen4-35B-A3B, MiniCPM5 MoE, Apertus v1.5, Amazon Ergo, Clef-Omni, Inkling 2, RAON-1-mini, Hunyuan v4 Flash y DeepSeek 4.1.

## Capacidades

- Generación de texto y chat multi-turno con modelos GGUF de distintas familias (Qwen, Llama, Gemma, Phi, LFM, Mistral, MoE).
- Ejecución de modelos de completación de texto (base models) en modo completion cuando no hay plantilla de chat.
- Visión: adjuntar fotos desde galería o cámara y describirlas con modelos que incluyan fichero `mmproj` (Q8 o F16).
- Descarga e integración con Hugging Face, incluyendo inicio de sesión en la web de Hugging Face para modelos con acceso restringido (Gemma, Llama).
- Detección y carga de modelos GGML `.bin` heredados: LLaMA (GGJT/GGMF/ggml), GPT-2 y GPT-NeoX (StableCode, StableLM-alpha, Pythia, Dolly, RedPajama).
- Modo "thinking" (interruptor en la barra del compositor).
- Entrada por voz (botón de voz en el compositor).
- Búsqueda web opcional (única función que requiere internet).
- Ejecución de modelos desde una unidad USB conectada (sin copiar al almacenamiento interno).
- Actualizador integrado con verificación SHA-256.
- Selección de hilos de CPU y ajustes de rendimiento/memoria.
- Plantillas de chat personalizadas con previsualización del prompt final.

## Casos de uso

- **Chat privado en el móvil sin conexión**: el usuario conversa con un modelo GGUF local sin cuenta ni nube; adecuado para notas personales, borradores o consultas sensibles donde no se quiere enviar datos a un servidor.
- **Asistente con visión en campo**: técnicos o estudiantes fotografían equipos, carteles o documentos y piden descripciones o extracción de información usando un modelo con `mmproj`.
- **Evaluación de modelos en dispositivo**: desarrolladores prueban cuantizaciones Q3_K_S, Q4, etc. y modelos MoE directamente en un Pixel 6a u otro arm64, midiendo tokens por segundo (la model card cita ~9 tok/s para un 7B MoE Q3_K_S y ~6 tok/s para un 16B-A4B).
- **Uso de modelos heredados**: investigadores que conservan ficheros GGML `.bin` (LLaMA original, GPT-2, Pythia) pueden seguir ejecutándolos en Android cuando otras apps ya no los soportan.
- **Modelos en USB para portabilidad**: llevar varios GGUF en un pendrive USB-C y cargarlos sin ocupar almacenamiento interno, útil para demos o formación.
- **Plantillas de chat a medida**: integradores que necesitan forzar un formato concreto (ChatML, Llama 3, Zephyr) para comparar comportamientos sin reentrenar.
- **Descarga curada desde Hugging Face**: la app etiqueta los ficheros como "fits", "runs (low-memory mode)" o "too big" según la RAM del teléfono, lo que facilita elegir cuantizaciones adecuadas en dispositivos de 6 GB o menos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta cifras anecdóticas de velocidad en un Pixel 6a con 6 GB de RAM: aproximadamente 9 tok/s para un modelo MoE de 7B en Q3_K_S y aproximadamente 6 tok/s para un 16B-A4B.

## Requisitos de hardware

- **Dispositivo**: Android 11 o superior, arquitectura arm64-v8a (64 bits ARM). El APK ocupa 81 MB.
- **RAM**: la app clasifica los modelos según la RAM del teléfono ("fits", "runs (low-memory mode)", "too big"). Los modelos MoE admiten hasta ~1,5 veces la RAM del dispositivo gracias a la carga selectiva de expertos y la caché RAM.
- **Almacenamiento**: los GGUF pueden residir en el almacenamiento interno o en una unidad USB conectada; el repositorio ocupa 5,1 GB.
- **GPU**: la compilación de llama.cpp referenciada corrige timeouts de GPU y errores de cálculo en Qualcomm Adreno; no se especifican modelos concretos de GPU compatibles.
- **Aceleración**: no se detalla si se usa GPU, NPU o solo CPU; la app permite ajustar hilos de CPU.
- **Despliegue**: aplicación Android nativa; no se mencionan vLLM, TGI, Ollama ni llama.cpp de escritorio como opciones de despliegue de este repositorio.
- **Latencia y throughput**: ~9 tok/s (7B MoE Q3_K_S) y ~6 tok/s (16B-A4B) en Pixel 6a según la model card.

## Comparativa con modelos similares

| Producto | Tipo | Ejecución local | Cuantizaciones | Licencia | Motor |
|---|---|---|---|---|---|
| L-AI-Android (UltraLabs) | App Android + repositorio de distribución | Sí, en dispositivo | GGUF y GGML `.bin` | `l-ai-freeware` | llama.cpp (build 23-12-2026) |
| Llama.cpp (CLI) | Motor de inferencia | Sí, en escritorio/servidor | GGUF | MIT (motor) | llama.cpp |
| Ollama | Gestor de modelos locales | Sí, en escritorio | GGUF | MIT (software) | llama.cpp |
| Aplicaciones Android de chat LLM de terceros | Apps Android | Sí, en dispositivo | GGUF | Variable | llama.cpp u otros |

No se dispone de datos comparativos de benchmarks ni de características detalladas de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- **Licencia**: la licencia `l-ai-freeware` (tag `license: other`) no es una licencia open source estándar; los términos de uso comercial y redistribución deben revisarse antes de integrar la app en productos.
- **Dependencia del modelo elegido**: la calidad, el contexto, los idiomas y las capacidades reales dependen completamente del GGUF que cargue el usuario; el repositorio no incluye un modelo propio.
- **Modelos base**: los modelos sin plantilla de chat se ejecutan en modo completion y no conversan; la app los etiqueta como "Base · won't chat".
- **Rendimiento limitado por hardware**: en teléfonos de 6 GB de RAM un modelo de 7B ocupa gran parte de la memoria y el throughput ronda 6-9 tok/s, lo que restringe el tamaño del contexto efectivo.
- **Visión**: solo funciona con modelos que incluyan `mmproj`; sin fichero proyector la app no ofrece capacidades multimodales.
- **Funciones con red**: la búsqueda web y la descarga de modelos desde Hugging Face (incluido el login) requieren conexión; el resto del flujo es offline.
- **Riesgo de alucinación**: no se han publicado evaluaciones de calidad ni de seguridad; como cualquier modelo GGUF local, hereda los sesgos y errores del modelo subyacente.
- **Idiomas**: no se especifican idiomas soportados; vendrán determinados por el modelo cargado.
- **Estado del proyecto**: descargas del repositorio registradas en 0 en el momento de la consulta, con 8 "likes"; el proyecto debe considerarse de nicho y de adopción incipiente.
- **Datos de fecha**: la model card referencia una build de llama.cpp fechada el 23 de diciembre de 2026 y modelos como "Qwen4-35B-A3B" o "DeepSeek 4.1"; conviene verificar su disponibilidad real antes de planificar despliegues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SmallAICreator/L-AI-Android
- Descarga del APK (ruta relativa en el repositorio): `L-AI-1.94.apk`
- Motor de inferencia: https://github.com/ggml-org/llama.cpp
- Plataforma de modelos: https://huggingface.co
- Organización desarrolladora: UltraLabs (según la model card; no se ha proporcionado URL directa)
