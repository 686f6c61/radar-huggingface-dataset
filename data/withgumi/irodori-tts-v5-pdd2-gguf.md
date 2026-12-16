# withgumi/Irodori-TTS-v5-PDD2-GGUF

## Resumen

Irodori-TTS-v5-PDD2-GGUF es una conversion a formato GGUF de Irodori-TTS v5-Small en su variante destilada por DeNA, un modelo de sintesis de voz (text-to-speech) para japones. Lo publica el usuario withgumi en Hugging Face y esta pensado para inferencia en dispositivo, especialmente en Android y CPU, mediante el runtime irodori-cpu con un pequeno parche en el muestreador PDD.

El modelo combina un DiT (Diffusion Transformer) destilado a 2 pasos (PDD, probablemente progressive distillation) con un decodificador de codec tambien destilado de 768 dimensiones que genera audio a 24 kHz. El DiT se cuantiza en Q8_0 mientras que el codec se mantiene en F32, lo que da un archivo de unos 1,45 GB y un total de aproximadamente 1.216 millones de parametros segun los metadatos del Hub.

Su relevancia es practica: permite ejecutar sintesis de voz japonesa de calidad razonable en hardware modesto (movil o CPU) sin depender de GPU, reutilizando los ficheros de voz (codec latent) del modelo original. La licencia es MIT, lo que facilita su integracion en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con decodificador de codec Semantic-DACVAE destilado |
| Parametros totales | 1.215.835.972 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT en Q8_0; codec decoder en F32 |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (formato speech.cpp) |
| Frecuencia de salida | 24 kHz |
| Tamano del archivo | 1.454.402.852 bytes (~1,45 GB) |
| SHA256 | 8de190917efe9dfd765dcc41b6228e142aee56fa299f4143017adbe11cba7b92 |

## Arquitectura y entrenamiento

El modelo es una conversion GGUF de Irodori-TTS v5-Small, originalmente desarrollado por Aratako, en su variante destilada por DeNA. La arquitectura se compone de tres partes: un frontend de texto, un DiT que actua como generador de latentes acusticos y un decodificador de codec (Semantic-DACVAE) que convierte esos latentes en audio a 24 kHz.

La innovacion principal es la destilacion en dos pasos (PDD 2-step) del DiT junto con un decodificador destilado de dimension 768. Esto reduce drasticamente el numero de pasos de difusion necesarios para generar audio, lo que hace viable la inferencia en CPU y dispositivos Android. El DiT se cuantiza a Q8_0 para reducir el tamano y el coste computacional, mientras que el codec se mantiene en F32 para preservar la calidad de reconstruccion del audio. Los frontends y el encoder del codec provienen de la conversion GGUF de Irodori-TTS v5-Small-MF realizada por sakasegawa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en japones con salida a 24 kHz.
- Generacion de audio en dos pasos de difusion gracias a la destilacion PDD, lo que reduce la latencia frente al modelo base.
- Reutilizacion de ficheros de voz (codec latent) existentes del modelo original.
- Inferencia en dispositivo (Android ARM64 con NEON/SDOT y CPU) mediante el runtime irodori-cpu.
- No se mencionan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Sintesis de voz en aplicaciones Android: el modelo esta optimizado para ejecutarse en ARM64 con NEON/SDOT, por lo que puede integrarse en apps moviles para leer notificaciones, textos o contenido en japones sin conexion a servidores.
- Lectura de textos en dispositivos embebidos: al caber en CPU y ocupar ~1,45 GB, es adecuado para altavoces inteligentes, terminales de punto de venta o kioscos que necesiten locucion en japones con latencia baja gracias a los 2 pasos de difusion.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones japonesas, ejecutandose localmente para preservar la privacidad del contenido leido.
- Generacion de audiolibros o narraciones por lotes: el bajo coste computacional por inferencia permite procesar grandes volumenes de texto en CPU sin GPU dedicada.
- Prototipado de asistentes conversacionales en japones: sirve como componente TTS en pipelines de voz donde el ASR y el LLM se ejecutan en servidor y la sintesis final se delega al dispositivo.
- Integracion en pipelines de CI/CD para pruebas de regresion de audio: al ser determinista y ligero, puede usarse para generar clips de referencia y validar cambios en el frontend de texto o en el codec.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,5 GB para el archivo GGUF en Q8_0 (DiT) con codec en F32; se recomienda al menos 2 GB de RAM libre para margen de trabajo.
- GPU recomendadas: no requiere GPU; el modelo esta disenado para CPU y Android ARM64. En caso de usar GPU, cualquier GPU consumer con 2 GB o mas de VRAM seria suficiente, aunque no es el objetivo declarado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.), aunque el caso de uso principal es CPU.
- Opciones de despliegue: runtime irodori-cpu (con parche PDD sampler) para Android y CPU; al estar en formato GGUF compatible con speech.cpp, puede integrarse en herramientas basadas en ese formato. No se menciona soporte directo en vLLM, Ollama o llama.cpp (son runtimes de LLM, no de TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la destilacion a 2 pasos sugiere una latencia significativamente menor que el modelo base, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-PDD2-GGUF (este) | ~1.216 M | no disponible | 24 kHz, japones | MIT | Hugging Face (GGUF) |
| Irodori-TTS v5-Small (Aratako) | no disponible | no disponible | japones | MIT | Hugging Face |
| Irodori-TTS v5-Small-MF GGUF (sakasegawa) | no disponible | no disponible | japones | MIT | Hugging Face |
| Irodori-TTS destilados DeNA (PDD 2-step, decoder) | no disponible | no disponible | japones | MIT | Hugging Face (coleccion dena-ai) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de otros modelos TTS japoneses en la informacion proporcionada. Frente al v5-Small original, esta version destilada reduce los pasos de difusion a 2 y cuantiza el DiT a Q8_0, lo que la hace apta para CPU/Android a costa de una posible perdida de calidad frente al modelo completo.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- Riesgo de alucinacion o artefactos de audio: al ser un modelo de difusion destilado a 2 pasos y con el DiT cuantizado a Q8_0, la calidad puede degradarse respecto al modelo original en textos largos o con caracteres poco frecuentes.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse en japones puede reflejar sesgos del dataset original de Irodori-TTS.
- Restricciones de licencia: MIT permite uso comercial, pero deben respetarse los avisos de copyright de los autores originales (Aratako, DeNA, sakasegawa) y las restricciones eticas del model card original.
- Uso etico: el autor prohibe explicitamente clonar o suplantar la voz de personas reales sin su consentimiento; debe seguirse la politica etica del model card de Irodori-TTS.
- Caveat de produccion: el runtime irodori-cpu requiere un parche en el muestreador PDD; no se garantiza compatibilidad con otras herramientas GGUF genericas.
- No hay informacion sobre longitud maxima de texto de entrada ni sobre el comportamiento con entradas fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/withgumi/Irodori-TTS-v5-PDD2-GGUF
- Modelo original Irodori-TTS: https://huggingface.co/Aratako/Irodori-TTS
- Coleccion de modelos destilados de DeNA: https://huggingface.co/collections/dena-ai/irodori-tts-distill
- Runtime irodori-cpu: https://github.com/nyosegawa/irodori-cpu
