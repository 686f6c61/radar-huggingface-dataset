# Seedyai/Vac

## Resumen

VAC es un modelo de síntesis de voz (text-to-speech) en inglés de tan solo 9,91 millones de parámetros y cuatro voces integradas, desarrollado por Seedyai y entrenado desde inicialización aleatoria. Su propósito es ofrecer TTS de calidad competitiva con una huella mínima (44,2 MB en ONNX fp32 y 10,8 MB en int8), pensado para despliegue en CPU y entornos con recursos limitados, donde modelos más grandes como Kokoro-82M resultan innecesariamente pesados.

La relevancia de VAC reside en su relación calidad/tamaño: con un único grafo ONNX de tres entradas (`input_ids`, `speed`, `voice_id`) y salida de forma de onda a 24 kHz, consigue un UTMOS medio de 3,971 y un WER de 4,17 % en evaluación held-out, manteniendo una similitud de hablante de 0,981 frente a Kokoro-82M. El repositorio incluye además una demo web local con FastAPI y reproducción en streaming por fragmentos.

El modelo está limitado al inglés, con cuatro voces fijas (`af_heart`, `af_bella`, `am_echo`, `bm_george`) y sin soporte de voz personalizada ni idiomas adicionales; el autor indica que habrá futuras releases con más voces e idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta tipo Kokoro con tabla de estilos por voz (detalles internos no disponibles) |
| Parametros totales | 9,91 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS sin contexto de texto documentado) |
| Tipos de cuantizacion | fp32 (44,22 MB) e int8 weight-only (10,81 MB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos grafos) y PyTorch (pesos recortados, 17,0 MB + 22,9 MB) |

## Arquitectura y entrenamiento

VAC es una red de 9,91 M de parámetros compartida entre cuatro voces: la identidad del hablante se selecciona mediante `voice_id`, que indexa una pequeña tabla de estilos por voz. El modelo se entrenó íntegramente desde inicialización aleatoria (no está confirmado si se trata de destilación o entrenamiento desde cero con datos propios; la model card indica explícitamente "trained entirely from random initialization"). La salida es una forma de onda a 24 kHz, con un filtro de fase "locked33" incluido dentro del grafo ONNX. No se han publicado detalles sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO.

El pipeline de inferencia se compone de dos grafos ONNX (texto y decodificador) y expone tres entradas (`input_ids`, `speed`, `voice_id`) con una única salida de audio. El repositorio distribuye además módulos PyTorch solo de inferencia y una demo FastAPI con generación completa y reproducción en streaming por fragmentos.

## Capacidades

- Síntesis de voz en inglés con cuatro voces fijas: `af_heart` y `af_bella` (femeninas estadounidenses), `am_echo` (masculina estadounidense) y `bm_george` (masculina británica).
- Control de velocidad de habla mediante el parámetro `speed`.
- Generación de audio a 24 kHz con salida de forma de onda directa.
- Inferencia en CPU y GPU mediante ONNX Runtime y PyTorch.
- Demo web autocontenida con streaming por fragmentos.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio de entrada. No soporta clonación de voz ni voces personalizadas.

## Casos de uso

- **Lectura de artículos y textos largos en aplicaciones de accesibilidad**: el modelo convierte texto a voz en CPU a 4-5× tiempo real con 2 hilos, lo que permite integrar TTS en lectores de pantalla o extensiones de navegador sin GPU.
- **Audiolibros y contenido narrado de bajo coste**: la calidad media de UTMOS 3,971 y un WER de 4,17 % son suficientes para narración de contenido no crítico, y el tamaño de 10,8 MB en int8 facilita empaquetar el modelo dentro de aplicaciones de escritorio.
- **Asistentes de voz en dispositivos edge**: al caber en 10,8 MB en int8 y ejecutarse en CPU, VAC es adecuado para Raspberry Pi, dispositivos IoT o terminales sin GPU que necesiten respuestas habladas en inglés.
- **Generación de avisos y notificaciones en sistemas embebidos**: el grafo ONNX único con tres entradas simplifica la integración en pipelines C++/Python con ONNX Runtime, sin dependencias de frameworks pesados.
- **Prototipado de interfaces conversacionales**: la demo FastAPI con streaming por fragmentos permite probar experiencias de chat hablado en tiempo real y validar latencia antes de adoptar un modelo mayor.
- **Locución de demos y vídeos internos**: las cuatro voces cubren acentos estadounidenses (femenino y masculino) y británico (masculino), suficiente para generar pistas de voz en prototipos y materiales de formación sin coste de API.
- **Evaluación comparativa de TTS ligero**: el modelo sirve como referencia reproducible (ONNX, licencia Apache 2.0) para investigadores que comparan calidad ISO/UTMOS en entornos de cómputo reducido.

## Benchmarks y rendimiento

Evaluación del pipeline completo (lado texto + decodificador VAC, torch fp32, 100 frases held-out por voz):

| Voz | UTMOS VAC | UTMOS Kokoro-82M | WER | Similitud de hablante |
|---|---:|---:|---:|---:|
| `af_heart` | 4,350 | 4,507 | 4,01 % | 0,9848 |
| `af_bella` | 3,928 | 4,372 | 4,13 % | 0,9799 |
| `am_echo` | 3,965 | 4,396 | 4,07 % | 0,9820 |
| `bm_george` | 3,641 | 4,205 | 4,47 % | 0,9787 |
| Media | 3,971 | 4,370 | 4,17 % | 0,981 |

Resultados de ONNX Runtime en CPU (2 hilos, n=50 held-out por voz):

| Voz | UTMOS fp32 | UTMOS int8 | WER fp32 | WER int8 | Velocidad fp32 | Velocidad int8 |
|---|---:|---:|---:|---:|---:|---:|
| `af_heart` | 4,329 | 4,330 | 3,6 % | 3,7 % | 4,0× | 4,9× |
| `af_bella` | 3,954 | 3,954 | 3,1 % | 3,2 % | 5,0× | 4,9× |
| `am_echo` | 3,804 | 3,808 | 3,6 % | 4,2 % | 5,1× | 4,8× |
| `bm_george` | 3,519 | 3,527 | 4,2 % | 4,4 % | 4,9× | 4,8× |

WER medido con Whisper-base; similitud de hablante mediante coseno de x-vector WavLM-base-plus-sv frente a Kokoro-82M. En GPU T4 con torch fp32 (batch 1) el modelo alcanza 39-48× tiempo real.

## Requisitos de hardware

- Inferencia en CPU viable: 4-5× tiempo real con ONNX Runtime en 2 hilos, sin GPU.
- Tamaño en disco/memoria: 44,22 MB (fp32 ONNX), 10,81 MB (int8 weight-only), 17,0 MB + 22,9 MB (pesos PyTorch recortados).
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU; no se documentan requisitos mínimos de VRAM al ser un modelo de menos de 10 M de parámetros.
- Opciones de despliegue: ONNX Runtime (recomendado), PyTorch, y la demo FastAPI incluida en el repositorio.
- Rendimiento: 4-5× tiempo real en CPU (2 hilos), 39-48× en T4 (batch 1, fp32). No hay datos de VRAM ni de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | UTMOS medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VAC (Seedyai) | 9,91 M | No disponible | 3,971 | Apache 2.0 | ONNX y PyTorch, repo HF |
| Kokoro-82M | 82 M | No disponible | 4,370 | Apache 2.0 | ONNX y PyTorch |
| Otros TTS compactos en inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

VAC ocupa aproximadamente una octava parte del tamaño de Kokoro-82M con una pérdida de calidad media de 0,4 puntos de UTMOS y WER en el mismo rango (4,01-4,47 % frente a las referencias de Kokoro en la tabla). No se han identificado en la información disponible otras alternativas comparables de tamaño similar; la comparativa se limita a Kokoro-82M por ser el único modelo con métricas cruzadas publicadas en la model card.

## Limitaciones y advertencias

- Solo soporta inglés; no hay idiomas adicionales ni voces en castellano.
- Voces fijas (cuatro identificadores), sin clonación ni personalización de timbre.
- En int8 la longitud del audio puede desviarse hasta ~100 ms en un subconjunto de entradas; las métricas perceptivas se mantienen.
- `bm_george` es la voz con peor rendimiento (UTMOS 3,641 frente a 4,350 de `af_heart`); la brecha con Kokoro-82M es mayor en ese caso.
- No hay datos publicados sobre sesgos demográficos, composición del dataset ni volumen de entrenamiento, lo que dificulta evaluar riesgos de alucinación fonética o artefactos en dominios no vistos.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de licencia, sin restricciones adicionales documentadas.
- El repositorio tiene pocas descargas (59) y likes (3), sin historial de mantenimiento más allá de dos días entre creación y última actualización; evaluar la estabilidad del proyecto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Seedyai/Vac
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Seedyai/Vac-TTS-Demo
- Muestras de voz:
  - https://huggingface.co/Seedyai/Vac/resolve/main/demo/static/previews/student_af_heart.wav
  - https://huggingface.co/Seedyai/Vac/resolve/main/demo/static/previews/student_af_bella.wav
  - https://huggingface.co/Seedyai/Vac/resolve/main/demo/static/previews/student_am_echo.wav
