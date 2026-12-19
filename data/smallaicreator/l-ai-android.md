# SmallAICreator/L-AI-Android

## Resumen

L-AI Android es una aplicación Android de código cerrado (freeware) desarrollada por UltraLabs que permite ejecutar modelos de lenguaje en local sobre el propio dispositivo, sin cuentas ni servicios en la nube. El repositorio de Hugging Face distribuye el APK (L-AI-1.91.apk, 77 MB) y actúa como punto de descarga, no como un modelo con pesos propios: la aplicación es un front-end de inferencia construido sobre llama.cpp que carga modelos GGUF (y también ficheros GGML `.bin` heredados) descargados por el usuario desde Hugging Face.

El valor diferencial es la ejecución completamente offline en Android 11+ con arquitectura arm64-v8a, con gestión automática de plantillas de chat, soporte de modelos MoE con memoria mapeada, visión mediante ficheros `mmproj` y descarga integrada desde Hugging Face con etiquetado de compatibilidad según la RAM del teléfono. El repositorio ocupa 4,9 GB, lo que sugiere que además del APK incluye artefactos auxiliares, aunque la model card solo documenta explícitamente el APK.

La relevancia actual radica en que demuestra que la inferencia local en móviles de gama media es viable: la propia documentación reporta unos 9 tok/s para un MoE de 7B en Q3_K_S y unos 6 tok/s para un MoE 16B-A4B en un Pixel 6a con 6 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: aplicación Android de inferencia sobre llama.cpp (build del 16 de diciembre de 2026) |
| Parametros totales | No disponible (depende del modelo GGUF cargado por el usuario) |
| Parametros activos | No disponible (soporta modelos MoE del usuario) |
| Longitud de contexto | No disponible (depende del modelo cargado y de la RAM del dispositivo) |
| Tipos de cuantizacion | Cualquier GGUF compatible con llama.cpp; se mencionan Q3_K_S, Q8 y F16 para proyectores de visión; soporte de ficheros imatrix |
| Idiomas soportados | No disponible (heredados del modelo GGUF cargado) |
| Licencia | `l-ai-freeware` (etiqueta `license: other`) |
| Formato de pesos | GGUF y GGML `.bin` heredados (LLaMA GGJT/GGMF/ggml, GPT-2, GPT-NeoX) |

## Arquitectura y entrenamiento

L-AI Android no es un modelo entrenado, sino una aplicación de inferencia. Su núcleo es una compilación de llama.cpp fechada el 16 de diciembre de 2026 que, según la model card, añade soporte para Qwen4-35B-A3B, MiniCPM5 MoE, Apertus v1.5, Amazon Ergo y Clef-Omni, además de Inkling 2, RAON-1-mini, Hunyuan v4 Flash y DeepSeek 4.1. La aplicación detecta el tipo de modelo (incluidos MoE por nombre o por el recuento de expertos en la cabecera del fichero), aplica la plantilla de chat propia de cada modelo y permite sustituirla por plantillas Jinja personalizadas o presets (ChatML, Llama 3, Llama 2, Gemma, Phi-3, Zephyr, Alpaca, Vicuna, Plain) con previsualización en vivo.

Entre las innovaciones técnicas destacan la carga de modelos MoE mediante memoria mapeada con caché RAM para modelos grandes (límite de hasta aproximadamente 1,5 veces la RAM del dispositivo), la lectura de modelos desde unidades USB sin copiarlos al almacenamiento interno, la detección automática de ficheros draft (dspark, DFlash, MTP, EAGLE, `*-draft`) para decodificación especulativa, y la descarga automática del proyector de visión (`mmproj`) en Q8 o F16. No se documentan datos de entrenamiento porque no aplica: no hay pesos entrenados por el autor.

## Capacidades

- Ejecución local de modelos GGUF de familias diversas: Qwen, Llama, Gemma, Phi, LFM, Mistral y modelos MoE.
- Compatibilidad con modelos GGML `.bin` heredados: LLaMA (GGJT/GGMF/ggml), GPT-2 y GPT-NeoX (StableCode, StableLM-alpha, Pythia, Dolly, RedPajama).
- Plantillas de chat por modelo y plantillas Jinja personalizadas con previsualización, con parada en los marcadores de fin de turno de la plantilla.
- Modo completado para modelos base sin plantilla de chat.
- Visión: descripción de imágenes adjuntas desde galería o cámara con modelos que incluyan fichero `mmproj`; gestión de varios proyectores vinculados a su modelo correspondiente.
- Descarga integrada desde Hugging Face con etiquetado de compatibilidad (fits, runs en modo baja memoria, too big), detección de modelos base que no conversan y sección separada para ficheros draft e imatrix.
- Inicio de sesión en huggingface.co para descargar modelos con acceso restringido (Gemma, Llama) tras aceptar sus términos.
- Actualizador integrado con verificación SHA-256 y comprobación diaria opcional.
- Ejecución de modelos desde unidad USB (USB-C o USB-A con adaptador).
- Registro de depuración opcional para solución de problemas.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Chat privado offline en el móvil: conversaciones con modelos GGUF sin cuenta ni nube, útil para usuarios que no quieren enviar datos a servidores externos; la aplicación aplica la plantilla de chat nativa de cada modelo para un comportamiento fiel al entrenamiento.
- Asistencia con visión en movilidad: adjuntar una foto de la cámara o galería y pedir una descripción o extracción de información con un modelo multimodal y su `mmproj` en Q8 o F16, sin conexión.
- Evaluación de modelos en dispositivo: descargar desde Hugging Face distintos GGUF y comparar su comportamiento en el propio teléfono, con etiquetas de compatibilidad según la RAM disponible que evitan descargas inútiles.
- Uso de modelos MoE en hardware limitado: en un Pixel 6a de 6 GB, un MoE de 7B en Q3_K_S rinde unos 9 tok/s y un 16B-A4B unos 6 tok/s, lo que permite probar arquitecturas MoE que en denso no cabrían.
- Recuperación de modelos heredados: cargar ficheros GGML `.bin` antiguos (LLaMA, GPT-2, GPT-NeoX) que otras aplicaciones ya no soportan, con plantilla personalizada para conversar y memoria de chats al reabrir.
- Almacenamiento externo de modelos: mantener una biblioteca de GGUF en un USB-C y ejecutarlos directamente desde la unidad, útil para dispositivos con poco almacenamiento interno.
- Ajuste fino de comportamiento conversacional: definir una plantilla Jinja propia por modelo para forzar formatos de prompt específicos en flujos de trabajo de investigación o pruebas de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta cifras de rendimiento de inferencia en un Pixel 6a con 6 GB de RAM:

| Escenario | Rendimiento reportado |
|---|---|
| MoE 7B en Q3_K_S | ~9 tok/s |
| MoE 16B-A4B | ~6 tok/s |

## Requisitos de hardware

- Dispositivo Android 11 o superior, arquitectura arm64-v8a (64 bits ARM).
- VRAM/RAM: depende del modelo GGUF; la aplicación clasifica los ficheros como fits, runs en modo baja memoria (memoria mapeada con caché RAM) o too big según la RAM del teléfono.
- Para modelos MoE el límite se amplía hasta aproximadamente 1,5 veces la RAM del dispositivo, ya que solo se leen unos pocos expertos por token.
- Cifras de referencia en un Pixel 6a con 6 GB de RAM: MoE 7B Q3_K_S a ~9 tok/s y 16B-A4B a ~6 tok/s.
- No aplica GPU de escritorio (A100, H100, RTX 4090): el despliegue es exclusivamente móvil Android.
- Opciones de despliegue: APK L-AI-1.91.apk (77 MB) sobre llama.cpp; modelos GGUF o GGML `.bin` en almacenamiento interno o en unidad USB.
- Latencia y throughput: solo se conocen las cifras de tok/s citadas; no hay datos de latencia por token.

## Comparativa con modelos similares

No es un modelo de lenguaje, sino una aplicación de inferencia; la comparación se hace con otras aplicaciones Android de LLM local. No se dispone de datos detallados de las alternativas en la información proporcionada.

| Aplicación | Modelos soportados | Licencia | Notas |
|---|---|---|---|
| L-AI Android | GGUF y GGML `.bin` heredados | `l-ai-freeware` (freeware) | Visión con `mmproj`, MoE con caché RAM, modelos en USB, descarga integrada desde Hugging Face |
| Alternativas Android de LLM local | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Licencia `l-ai-freeware` con etiqueta `license: other`: es freeware, no software libre; las condiciones exactas de uso comercial, redistribución y modificación no están detalladas en la información disponible y deben consultarse antes de un uso en producción.
- La aplicación es de código cerrado: no se puede auditar el binario ni el tratamiento de datos, aunque la model card afirma que los chats no salen del dispositivo salvo en funciones que requieren internet (por ejemplo, búsqueda web).
- El rendimiento y la calidad dependen por completo del modelo GGUF que cargue el usuario; la aplicación no aporta pesos propios.
- En dispositivos con poca RAM, los modelos grandes funcionan en modo baja memoria con memoria mapeada, lo que puede reducir el throughput y limitar el contexto efectivo.
- El inicio de sesión en Hugging Face es necesario para modelos con acceso restringido; la model card indica que las credenciales solo se envían a huggingface.co.
- Los modelos base sin plantilla de chat funcionan en modo completado y no conversan correctamente hasta que se les asigna una plantilla.
- No hay información sobre sesgos, tasas de alucinación ni idiomas soportados, ya que dependen del modelo cargado.
- Requiere Android 11+ y arm64-v8a; no funciona en dispositivos de 32 bits ni en versiones anteriores de Android.
- El registro de depuración está desactivado por defecto; para diagnosticar fallos hay que activarlo manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/SmallAICreator/L-AI-Android
- APK: L-AI-1.91.apk (77 MB), incluido en el repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
