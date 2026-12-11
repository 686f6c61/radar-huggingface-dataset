# SmallAICreator/L-AI-Android

## Resumen

L-AI es una aplicación Android de código cerrado desarrollada por UltraLabs que permite ejecutar modelos de lenguaje de forma totalmente local en el teléfono, sin cuenta ni conexión a la nube. No se trata de un modelo de IA en sí, sino de un motor de inferencia y una interfaz de chat construidos sobre una compilación reciente de llama.cpp, capaz de cargar cualquier modelo en formato GGUF (Qwen, Llama, Gemma, Phi, Mistral, LFM, modelos MoE, etc.) e incluso modelos heredados en formato GGML `.bin`.

El repositorio de Hugging Face aloja el paquete de instalación (`L-AI-1.86.apk`, 87 MB) junto con los materiales de distribución de la aplicación. La relevancia de este proyecto radica en su enfoque de privacidad radical: las conversaciones no salen del dispositivo salvo que el usuario active funciones que requieran red, como la búsqueda web. La aplicación está pensada para Android 11 o superior sobre arquitectura arm64-v8a.

La ficha describe, por tanto, una aplicación cliente de inferencia local y no un modelo con pesos propios. Los parámetros, contexto y rendimiento dependen del modelo GGUF que el usuario cargue en cada momento, por lo que los datos de arquitectura y entrenamiento del modelo subyacente no son aplicables a esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Aplicación Android cliente sobre llama.cpp (motor de inferencia); el modelo subyacente depende del GGUF cargado |
| Parámetros totales | No disponible (depende del modelo GGUF que se cargue) |
| Parámetros activos | No disponible (los modelos MoE cargados leen solo unos pocos expertos por token) |
| Longitud de contexto | No disponible (depende del modelo cargado) |
| Tipos de cuantización | GGUF (incluye variantes con imatrix como Q3_K_S.imatrix.gguf); modelos GGML `.bin` heredados (GGJT/GGMF/ggml) |
| Idiomas soportados | No disponible (depende del modelo cargado) |
| Licencia | l-ai-freeware (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF y GGML `.bin` heredado; archivos de proyector de visión `mmproj` (Q8 o F16) |

## Arquitectura y entrenamiento

L-AI no es un modelo entrenado, sino un frontend de inferencia. Su núcleo es una compilación de llama.cpp fechada el 5 de diciembre de 2026, que incorpora soporte para Qwen4-35B-A3B, MiniCPM5 MoE, Apertus v1.5, Amazon Ergo y Clef-Omni, además de Inkling 2, RAON-1-mini, Hunyuan v4 Flash y DeepSeek 4.1. La aplicación aplica a cada modelo su propia plantilla de chat (ChatML, Llama 3, Llama 2, Gemma, Phi-3, Zephyr, Alpaca, Vicuna o Plain), y permite sustituirla por una plantilla Jinja personalizada con vista previa en vivo.

Entre las innovaciones técnicas destacan la detección automática de modelos MoE a partir del nombre ("-A3B", "MoE") o del recuento de expertos en la cabecera del archivo, y un modo de baja memoria que mapea en RAM los archivos demasiado grandes y transmite desde el almacenamiento los expertos no leídos en cada token. También incorpora descarga automática del proyector de visión asociado a cada modelo, gestión de archivos draft (dspark, DFlash, MTP, EAGLE, *-draft) en una sección separada y verificación SHA-256 de las actualizaciones. No hay datos públicos sobre datasets de entrenamiento ni sobre procesos de RLHF/DPO, ya que la aplicación no entrena modelos.

## Capacidades

- Chat multi-turno con modelos GGUF y GGML `.bin` cargados localmente, con plantilla de chat específica por modelo.
- Ejecución totalmente offline y sin cuenta; la red solo se usa para funciones opcionales como búsqueda web o descarga de modelos.
- Modo de continuación de texto para modelos base sin plantilla de chat.
- Visión: descripción de imágenes adjuntas desde galería o cámara mediante modelos con archivo `mmproj`.
- Descarga integrada desde Hugging Face con etiquetado de compatibilidad según la RAM del teléfono ("fits", "runs (low-memory mode)", "too big") y recomendación de archivos adecuados.
- Inicio de sesión en Hugging Face para descargar modelos con acceso restringido (Gemma, Llama) tras aceptar sus términos.
- Carga de modelos desde una unidad USB sin copiarlos al almacenamiento interno.
- Actualizador integrado con descarga reanudable y verificación SHA-256.
- Registro de depuración opcional para resolución de problemas.

## Casos de uso

- Chat privado en el móvil: conversaciones con un modelo local sin que los mensajes salgan del dispositivo, adecuado para usuarios preocupados por la privacidad o que trabajan sin conectividad.
- Asistente offline en entornos sin red: uso en aviones, zonas rurales o instalaciones aisladas donde no hay cobertura, cargando previamente un GGUF en el teléfono.
- Análisis de imágenes en local: descripción de fotos tomadas con la cámara mediante un modelo de visión con proyector `mmproj`, sin subir la imagen a ningún servidor.
- Pruebas de modelos en dispositivo: evaluación rápida de distintos GGUF (Qwen, Llama, Gemma, Phi, Mistral, MoE) con sus plantillas nativas y ajustes de muestreo por modelo.
- Modelos grandes en hardware modesto: ejecución de modelos MoE de 7B a Q3_K_S a unos 9 tok/s y de 16B-A4B a unos 6 tok/s en un Pixel 6a de 6 GB, gracias al modo de baja memoria con caché RAM.
- Almacenamiento externo de modelos: uso de una memoria USB-C para mantener una biblioteca de GGUF sin ocupar el almacenamiento interno, con lectura directa desde la unidad.
- Desarrollo y depuración de plantillas de chat: prueba de plantillas Jinja personalizadas con vista previa para adaptar modelos base o ajustados a un formato conversacional concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta cifras de velocidad en un dispositivo concreto (Pixel 6a, 6 GB de RAM): aproximadamente 9 tok/s para un MoE de 7B en Q3_K_S y aproximadamente 6 tok/s para un 16B-A4B.

## Requisitos de hardware

- Dispositivo Android 11 o superior con arquitectura arm64-v8a.
- RAM: el tamaño máximo de modelo depende de la memoria del teléfono; la aplicación clasifica cada archivo como "fits", "runs (low-memory mode)" o "too big" según la RAM total, no según la memoria libre en ese momento.
- Modelos MoE: admiten archivos de hasta aproximadamente 1,5 veces la RAM del dispositivo, ya que solo leen unos pocos expertos por token y el resto se transmite desde el almacenamiento.
- Almacenamiento: el APK ocupa 87 MB; los modelos GGUF pueden residir en el almacenamiento interno o en una unidad USB conectada.
- Despliegue: aplicación Android nativa; no se contemplan vLLM, TGI, Ollama ni llama.cpp de escritorio, aunque el motor subyacente sea llama.cpp.
- Latencia y throughput: dependen del modelo y del dispositivo; las únicas cifras publicadas son las del Pixel 6a mencionadas arriba.

## Comparativa con modelos similares

| Producto | Tipo | Modelos soportados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L-AI | App Android de inferencia local | Cualquier GGUF y GGML `.bin` heredado | Depende del modelo | l-ai-freeware (código cerrado) | APK en Hugging Face |
| llama.cpp | Motor de inferencia multiplataforma | GGUF | Depende del modelo | MIT | Código abierto en GitHub |
| Ollama | Runtime local de escritorio y servidor | GGUF y modelos propios | Depende del modelo | MIT | Código abierto |
| LM Studio | App de escritorio con GUI | GGUF y MLX | Depende del modelo | Propietaria (gratuita) | Descarga directa |

No se dispone de datos de rendimiento comparativos entre estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no tiene pesos, entrenamiento ni benchmarks propios; cualquier evaluación de calidad depende del GGUF cargado.
- Licencia "l-ai-freeware" con etiqueta "other": no se detallan en la información disponible las condiciones exactas de uso comercial, redistribución o modificación del APK.
- Código cerrado: no hay repositorio público de código fuente ni posibilidad de auditar el motor ni la interfaz.
- Repositorio con 0 descargas: proyecto de nicho y reciente, sin comunidad amplia ni validación externa documentada.
- Riesgo de alucinación y sesgos: heredados del modelo GGUF que el usuario cargue; la aplicación no aplica filtros ni salvaguardas adicionales documentadas.
- Idiomas: no se especifican; dependen del modelo cargado.
- Rendimiento limitado por el hardware móvil: los modelos grandes requieren modo de baja memoria y velocidades de decodificación bajas (unos pocos tok/s en dispositivos de gama media).
- La descarga de modelos restringidos requiere aceptar los términos de Hugging Face y disponer de cuenta.
- Funciones como la búsqueda web rompen el aislamiento offline y envían datos a Internet si el usuario las activa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SmallAICreator/L-AI-Android
- APK de descarga: `L-AI-1.86.apk` (enlazado desde la model card del repositorio)
- llama.cpp (motor de inferencia subyacente): https://github.com/ggml-org/llama.cpp
- Hugging Face (descarga de modelos GGUF): https://huggingface.co
