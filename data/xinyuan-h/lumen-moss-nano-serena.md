# xinyuan-h/lumen-moss-nano-serena

## Resumen

Lumen · MOSS-TTS-Nano (Serena Ep2 · Q4/Q8) es un paquete ONNX de síntesis de voz (text-to-speech) derivado de OpenMOSS-Team/MOSS-TTS-Nano-100M, un modelo de TTS de aproximadamente 100 millones de parámetros desarrollado por el equipo OpenMOSS. El autor xinyuan-h ha realizado un fine-tuning sobre la voz Serena (época 2) y ha cuantizado el modelo para inferencia en el borde (edge), tanto en móvil como en escritorio, con el objetivo de ofrecer TTS local sin dependencia de servidores.

El paquete separa el modelo en dos transformadores: un transformador global (prefill y decode_step) cuantizado a Q4-b32 y un transformador local (local_fixed_sampled_frame) cuantizado a Q8-b32, que se combinan en tiempo de ejecución con el decodificador de códec de audio oficial OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX. El resultado es un bundle de 0,3 GB orientado a inferencia puramente en CPU.

Su relevancia actual radica en que demuestra que un TTS neuronal de calidad puede ejecutarse en un iPhone 16 (Apple A18) con solo 2 hilos de CPU, alcanzando un RTF de 0,250 (unas 4 veces más rápido que tiempo real) y 116,7 ms de latencia hasta el primer audio, con un pico de memoria de 619 MB. Está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con transformador global (prefill + decode_step) y transformador local (local_fixed_sampled_frame), más decodificador de codec de audio externo |
| Parametros totales | ~100 M (modelo base MOSS-TTS-Nano-100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4-b32 (transformador global), Q8-b32 (transformador local) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros .data compartidos y tokenizer.model) |

## Arquitectura y entrenamiento

El modelo base MOSS-TTS-Nano-100M es un sistema de síntesis de voz de unos 100 millones de parámetros. El bundle Lumen lo descompone en dos etapas de transformador: un transformador global que gestiona el prefill y los pasos de decodificación (decode_step), cuantizado a Q4 con bloques de 32, y un transformador local que opera sobre frames fijos muestreados (local_fixed_sampled_frame), cuantizado a Q8 con bloques de 32. Los pesos compartidos se almacenan en ficheros .data separados (154 MB para el global y 162 MB para el local).

La decodificación de audio se delega a un códec externo, el OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX, fijado a un commit concreto (@ceff0d0), que debe emparejarse en tiempo de ejecución. El fine-tuning se realizó sobre la voz Serena en su época 2. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La salida de audio es de 24 kHz mono, con una tasa WSOLA por defecto de 0,90x en el entorno Lumen.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida de audio a 24 kHz mono.
- Inferencia en dispositivo (on-device) en CPU pura, sin GPU ni servidor.
- Ejecución en móvil y escritorio mediante runtime ONNX.
- Control de velocidad de reproducción mediante WSOLA (0,90x por defecto en Lumen).
- Voz concreta: Serena (época 2), fruto del fine-tuning.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo TTS).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Lectura por voz en aplicaciones móviles sin conexión: el bundle se ejecuta en CPU de un iPhone 16 con 619 MB de RSS máximo, lo que permite integrar lectura de textos en apps iOS sin enviar datos a la nube.
- Asistentes de voz locales en escritorio: con un RTF de 0,250 en CPU, un equipo de sobremesa puede generar voz en tiempo real para asistentes que requieren privacidad y baja latencia.
- Accesibilidad para personas con discapacidad visual: la latencia de 116,7 ms hasta el primer audio permite una respuesta casi inmediata al leer notificaciones o documentos.
- Audiolibros y podcasts generados en el dispositivo: el modelo puede sintetizar pasajes largos de forma local, evitando costes de API y dependencia de conectividad.
- Sistemas de navegación y avisos por voz embebidos: al caber en un bundle de 0,3 GB y ejecutarse en CPU, puede integrarse en dispositivos con recursos limitados para anuncios de ruta.
- Prototipado de interfaces conversacionales: los desarrolladores pueden probar la voz Serena localmente con ONNX Runtime antes de escalar a producción, sin cuotas de servicio.
- Preprocesado de datos de audio para pipelines de ML: la generación local de muestras de voz permite aumentar datasets de ASR o de entrenamiento de modelos de habla en entornos aislados.

## Benchmarks y rendimiento

| Metrica | Valor (Apple A18, iPhone 16, CPU pura, 2 hilos, WSOLA 0,90x) |
|---|---|
| RTF (real-time factor) | 0,250 (~4x tiempo real) |
| Latencia hasta primer audio (P50) | 116,7 ms |
| Memoria maxima (RSS) | 619 MB |

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU (inferencia puramente en CPU según la model card).
- GPU recomendadas: no disponibles; el bundle no requiere GPU.
- ¿Cabe en GPU de consumo? No aplica; se ejecuta en CPU. En móvil cabe en un Apple A18 con 619 MB de RSS.
- Opciones de despliegue: ONNX Runtime (móvil y escritorio), con el códec OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX emparejado en tiempo de ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: RTF 0,250 y 116,7 ms de P50 hasta el primer audio en Apple A18 con 2 hilos; no se dispone de datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumen · MOSS-TTS-Nano (Serena Ep2) | ~100 M | no disponible | RTF 0,250 en Apple A18 CPU | Apache 2.0 | Hugging Face (ONNX) |
| OpenMOSS-Team/MOSS-TTS-Nano-100M (base) | ~100 M | no disponible | no disponible | no disponible | Hugging Face |
| OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX (códec) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad de voz para comparar con alternativas de la misma categoría (por ejemplo, otros TTS ligeros), por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El bundle depende de un códec externo (MOSS-Audio-Tokenizer-Nano-ONNX) fijado a un commit concreto; cambios en ese repositorio pueden romper la compatibilidad.
- Solo se ha verificado rendimiento en Apple A18 (iPhone 16) con 2 hilos de CPU; no hay datos de latencia o throughput en otras plataformas.
- La voz está limitada a Serena (época 2); no se documentan otras voces ni capacidades multilingües.
- No se dispone de información sobre sesgos, calidad subjetiva (MOS) ni tasas de error en la síntesis.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la calidad de la pronunciación puede degradarse con textos fuera del dominio de entrenamiento, extremos o con caracteres especiales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el códec de audio deben verificarse por separado; la model card no detalla restricciones adicionales del modelo base.
- El uso en producción requiere validar el emparejamiento exacto de ficheros y sus hashes SHA-256 indicados en la model card.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/xinyuan-h/lumen-moss-nano-serena
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano
- Códec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Commit del códec: @ceff0d0749bfb3fa2d61149794ec6feef0d1e1ae
- Paper, blog, repositorio o demo: no disponible
