# Suolaraketti/rosewater

## Resumen

Rosewater es una conversión a Core ML de LFM3-Audio-2B, el modelo de audio de Liquid AI, adaptada específicamente para ejecutarse en el Apple Neural Engine de dispositivos con chips de la serie A y M. Desarrollada por el usuario independiente Suolaraketti, no entrena ningún modelo nuevo: reestructura el decodificador de profundidad y el modelo de lenguaje del original para procesar cuatro frases por paso, reduce los pesos a 4 bits (lenguaje) y 8 bits (decodificador de profundidad), y conserva sin cambios el decodificador de códec de FluidInference.

El objetivo es un motor de texto a voz que funcione en segundo plano con el móvil bloqueado, pensado para la aplicación ArcVoice de lectura de libros en voz alta. Según las mediciones del autor, alcanza entre 7 y 8 veces el tiempo real en un iPhone 16 Plus y 8,5 veces en un Mac con chip M3 y 8 GB de memoria, con un consumo de memoria de la aplicación de unos 280 MB en móvil y unos 330 MB en Mac. El repositorio ocupa 1,7 GB y la licencia es la LFM Open License v1.0.

La relevancia actual reside en que demuestra que un modelo de audio de 2.000 millones de parámetros puede comprimirse y trocearse lo suficiente para caber y ejecutarse de forma estable en el Neural Engine de un teléfono, un entorno con restricciones severas de memoria y de compilación de grafos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LFM3-Audio-2B (Liquid AI): modelo de lenguaje + decodificador de profundidad + decodificador de códec; reestructurada para procesar cuatro frases por paso y convertida a Core ML para Apple Neural Engine |
| Parametros totales | No disponible (modelo base de 2B; el repo pesa 1,7 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (limitación práctica: el habla empieza a degradarse tras unos 18 segundos, por lo que hay que partir frases largas) |
| Tipos de cuantizacion | Pesos del modelo de lenguaje a 4 bits; pesos del decodificador de profundidad a 8 bits; decodificador de códec en fp16; capas grandes del decodificador de profundidad troceadas en piezas de 4 MB como máximo |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (licencia "other" en Hugging Face); uso comercial no licenciado para empresas con 10 millones de dólares o más de ingresos anuales |
| Formato de pesos | Core ML (paquetes para Apple Neural Engine) |

## Arquitectura y entrenamiento

Rosewater no ha sido entrenado por su autor: es una modificación de inferencia y empaquetado sobre LFM3-Audio-2B de Liquid AI. El modelo original combina un modelo de lenguaje, un decodificador de profundidad y un decodificador de códec; en esta versión, las dos primeras piezas se reconstruyeron para generar cuatro frases simultáneamente en cada paso ("lanes/first" y "lanes/second" para el lenguaje, "lanes/depth-in-2" y "lanes/depth-pass-2" para el decodificador de profundidad). El decodificador de códec, en fp16, se copia sin cambios de FluidInference/lfm3-audio-2b-coreml.

El ajuste clave está en los formatos de pesos y en el troceado de capas: el modelo de lenguaje se reduce a 4 bits y el decodificador de profundidad a 8 bits, con las capas grandes partidas en fragmentos de hasta 4 MB. Esta partición es una corrección de estabilidad: en la versión 1 las capas enteras provocaban fallos del compilador de Apple (ANECompilerService, ZinMirKernelSizeSplitterEngine) y el fallo de arranque de la voz en 3 de 3 conversiones nuevas en un iPhone 16 Plus; con la versión 2, 0 de 30. Los pesos son los mismos que en la versión 1 y las respuestas en procesador son idénticas, aunque el Neural Engine redondea de forma ligeramente distinta. Los scripts de conversión están en el repositorio de ArcVoice, carpeta tools/lfm3-ane.

## Capacidades

- Síntesis de voz (texto a voz) en inglés, con la voz derivada de LFM3-Audio-2B.
- Procesamiento de cuatro frases por paso, lo que aumenta el rendimiento al leer texto continuo.
- Ejecución en el Apple Neural Engine con el teléfono bloqueado y la aplicación en segundo plano.
- Funcionamiento offline una vez instalado y cargado el modelo; la primera carga tras instalar la aplicación tarda aproximadamente un minuto.
- Medición de calidad subjetiva no incluida: la evaluación publicada es de reconocimiento automático del habla, no de naturalidad de la voz.
- No se documenta soporte de tool calling, agentes, visión ni otras modalidades adicionales.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Lectura de libros en voz alta en iOS: la aplicación ArcVoice usa Rosewater para narrar texto continuo con el móvil bloqueado, aprovechando el procesado de cuatro frases por paso y el bajo consumo de memoria (unos 280 MB).
- Audiolibros generados en el dispositivo: conversión de capítulos completos a audio sin subir el texto a la nube, dividiendo las frases largas para evitar la degradación a partir de los 18 segundos.
- Asistentes de accesibilidad para personas con discapacidad visual: lectura de notificaciones, artículos y correos con latencia baja y sin conexión, al ejecutarse en el Neural Engine a 7-8 veces el tiempo real.
- Integración en aplicaciones de estudio de idiomas para angloparlantes: generación de locuciones en inglés bajo demanda sin coste de API, con el modelo embebido en la app de 1,7 GB.
- Prototipado de interfaces de voz en macOS: ejecución en Mac con chips M3 con 8,5 veces el tiempo real y unos 330 MB de memoria, útil para pruebas locales de texto a voz.
- Generación por lotes de narraciones en un servidor Mac: procesar guiones o artículos a velocidad 8,5x sobre el tiempo real con despliegue Core ML, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor sí publica mediciones propias de rendimiento y de calidad mediante reconocimiento automático del habla:

| Métrica | Resultado |
|---|---|
| Velocidad en iPhone 16 Plus (iOS 26.7) | 7 a 8x tiempo real, con el móvil bloqueado y a ritmo de lectura |
| Velocidad en Mac M3 con 8 GB | 8,5x tiempo real |
| Memoria de la aplicación (iPhone 16 Plus) | Aproximadamente 280 MB |
| Memoria de la aplicación (Mac M3) | Aproximadamente 330 MB |
| Tasa de error de palabras (40 frases, ASR) | 14 de 723 palabras incorrectas; frente a 12 en la versión 1 y 14 en una versión de 8 bits |
| Tiempo de primera carga tras instalar | Aproximadamente 1 minuto |

## Requisitos de hardware

- Diseñado para Apple Neural Engine: iPhone 16 Plus (chip A18) y Mac con chip M3 y 8 GB de memoria son los entornos medidos.
- Memoria de la aplicación: unos 280 MB en iPhone 16 Plus y unos 330 MB en Mac M3.
- No se ha probado en iOS 27, ni en teléfonos con 6 GB de memoria, ni el consumo de batería.
- No se reporta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090); el formato de pesos es Core ML y no hay versiones GGUF ni safetensors publicadas en este repositorio.
- Despliegue: Core ML sobre Apple Neural Engine mediante la aplicación ArcVoice; no hay instrucciones de vLLM, llama.cpp, Ollama ni TGI, y el formato de códec en fp16 permitiría inferencia en CPU, aunque no se documentan cifras.
- Rendimiento: 7-8x tiempo real en iPhone 16 Plus y 8,5x en Mac M3; primera carga de aproximadamente un minuto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rosewater (esta versión) | Base de 2B, no disponible el recuento tras la cuantización | Degradación del habla tras unos 18 s | Apple Neural Engine (Core ML) | LFM Open License v1.0, uso comercial restringido a empresas de menos de 10 M USD de ingresos anuales | Hugging Face (Suolaraketti/rosewater), 0 descargas, 2 likes |
| LFM3-Audio-2B (Liquid AI) | 2B (dato del nombre del modelo) | No disponible | No especificada | LFM Open License v1.0 | Hugging Face (LiquidAI/LFM3-Audio-2B) |
| lfm3-audio-2b-coreml (FluidInference) | No disponible (mismo modelo base) | No disponible | Core ML, sin la optimización para Neural Engine de Rosewater | No disponible | Hugging Face (FluidInference/lfm3-audio-2b-coreml) |

## Limitaciones y advertencias

- Es una conversión y reempaquetado de un modelo de terceros; no está creada ni avalada por Liquid AI.
- Licencia: LFM Open License v1.0. El uso comercial no está licenciado para empresas con 10 millones de dólares o más de ingresos anuales.
- Solo inglés; no se documenta soporte de otros idiomas.
- Degradación conocida: la voz empieza a distorsionarse a partir de unos 18 segundos de audio continuo, por lo que es necesario dividir frases largas.
- La evaluación publicada mide palabras incorrectas con un reconocedor automático, no la naturalidad de la voz; la calidad subjetiva no está evaluada.
- No hay datos de sesgos conocidos, ni de riesgo de alucinación en el sentido de generación de texto libre; el modelo está empaquetado como pipeline de texto a voz.
- Riesgo de estabilidad en versiones anteriores: la versión 1 fallaba en el compilador de Apple al arrancar la voz; se requiere la versión 2.
- No se ha validado en iOS 27, ni en dispositivos con 6 GB de memoria, ni el consumo de batería.
- La primera carga tras instalar tarda aproximadamente un minuto, lo que puede afectar a la experiencia inicial.
- El repositorio pesa 1,7 GB y no se ofrecen otros formatos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suolaraketti/rosewater
- Aplicación ArcVoice: https://github.com/Suolaraketti/arcvoice
- Scripts de conversión (tools/lfm3-ane): https://github.com/Suolaraketti/arcvoice/tree/lfm3-neural-engine/tools/lfm3-ane
- Modelo base LFM3-Audio-2B: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Conversión Core ML de referencia: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Licencia LFM Open License v1.0: https://huggingface.co/Suolaraketti/rosewater/blob/main/LICENSE
