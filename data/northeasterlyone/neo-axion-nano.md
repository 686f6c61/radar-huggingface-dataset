# northeasterlyone/neo-axion-nano

## Resumen

Neo Axion Nano es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por Northeasterly One, con tan solo 5,1 millones de parámetros. Forma parte de la familia Neo y está diseñado específicamente para ejecutarse en dispositivos con recursos muy limitados: teléfonos móviles, ordenadores antiguos o incluso un único núcleo de CPU. Genera audio a 24 kHz con tres estilos de habla (normal, alegre y enérgico) y procesa números, horas, fechas, monedas y abreviaturas mediante reglas lingüísticas deterministas (NeoNorm + NeoG2P), sin redes neuronales adicionales.

El modelo se entrenó desde cero, sin reutilizar pesos de otros modelos, y su arquitectura combina un codificador de fonemas basado en ConvNeXt con capas de atención corta, un módulo de prosodia con flow matching a nivel de fonema (que muestrea duración, tono y energía), un decodificador mel ConvNeXt y un vocoder iSTFT de tipo Vocos. Su relevancia actual radica en que demuestra que es posible obtener calidad de voz competitiva con un presupuesto de parámetros extremadamente bajo, lo que habilita despliegues en entornos donde los modelos TTS convencionales resultan inviables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (codificador de fonemas y decodificador mel) + atención corta + flow matching de prosodia + vocoder iSTFT tipo Vocos |
| Parámetros totales | 5.116.388 (~5,1 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | fp32 e int8 |
| Idiomas soportados | turco (tr) |
| Licencia | Neo Axion OpenRAIL-M 1.0 (pesos); MIT (código) |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La arquitectura es de diseño propio y no sigue el esquema transformer estándar de los modelos TTS neuronales. El pipeline consta de cuatro etapas: un codificador de fonemas basado en ConvNeXt con capas de atención corta; un módulo de prosodia a nivel de fonema que emplea flow matching para muestrear duración, tono y energía; un decodificador mel también basado en ConvNeXt; y un vocoder iSTFT de tipo Vocos que convierte el espectrograma mel en audio a 24 kHz. La normalización de texto y la conversión grafema-fonema (NeoNorm y NeoG2P) son reglas deterministas, sin componente neuronal.

Todos los pesos se entrenaron desde cero, sin inicialización a partir de otros modelos. Los datos de entrenamiento provienen del ISSAI Turkish Speech Corpus (CC BY 4.0) y de versiones filtradas de Ulaş Polat y Kaan Aydınlı (MIT). No se especifica el número total de tokens ni de horas de audio empleadas en el entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no disponibles). El modelo soporta tres estilos de habla controlables mediante el parámetro `stil` y un parámetro `tohum` (semilla) para reproducibilidad.

## Capacidades

- Síntesis de voz en turco a 24 kHz con una única voz.
- Tres estilos de habla: normal, alegre y enérgico.
- Normalización de texto turco: números, horas, fechas, monedas y abreviaturas se leen correctamente mediante reglas (NeoNorm).
- Conversión grafema-fonema basada en reglas (NeoG2P), sin red neuronal.
- Control de reproducibilidad mediante semilla (`tohum`).
- Inserción de etiquetas de sonido no verbal (`[gülme]`, `[kahkaha]`, `[hmm]`, `[iç çekme]`, `[kıkırdama]`, `[soru-hı]`, `[şaşırma-a]`, `[şaşırma-o]`, `[şaşırma-vay]`), implementadas como clips de audio pregrabados de la voz original, no generados por el modelo.
- Pausas entre párrafos mediante líneas en blanco.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Asistentes de voz en dispositivos móviles: el modelo cabe en memoria de un teléfono y se ejecuta en CPU, por lo que puede integrarse en aplicaciones de accesibilidad o lectores de pantalla en turco sin depender de la nube.
- Sistemas de megafonía y anuncios en transporte público: la normalización de horas, fechas y números permite generar avisos dinámicos ("El tren de las 14:30 con destino...") de forma fiable y con latencia baja.
- Atención al cliente telefónica automatizada: al ejecutarse a ~44x tiempo real en CPU con 2 hilos, puede servir respuestas pregrabadas dinámicamente en centralitas IVR sin infraestructura GPU.
- Lectura de contenidos en aplicaciones educativas: la ventana de contexto no aplica, pero el modelo puede leer textos largos por párrafos con pausas naturales, útil para aprender turco o para lectura asistida.
- Generación de audiolibros y pódcast de bajo coste: los tres estilos permiten variar el tono entre secciones narrativas y diálogos, aunque la melodía es más plana que en modelos mayores.
- Prototipado rápido de interfaces de voz: el paquete `neo-axion` en PyPI permite instalar y generar audio con una línea de código, adecuado para validar ideas antes de invertir en modelos mayores.
- Sistemas embebidos y edge computing: con 5,1 M de parámetros en fp32 (unos 20 MB) o int8 (unos 10 MB), cabe en microcontroladores con Linux y en ordenadores de una sola placa.

## Benchmarks y rendimiento

Los datos provienen de 48 frases de confirmación no utilizadas en entrenamiento ni selección, evaluadas en el pipeline completo (front-end + modelo). Las métricas son automáticas y el propio autor advierte que no sustituyen a una prueba de escucha humana.

| Sistema | UTMOS ↑ | UTMOSv2 ↑ | CER % ↓ | WER % ↓ | Tono (yt) | Velocidad (síl/s) | Rugosidad |
|---|---|---|---|---|---|---|---|
| Grabación real (mismas frases) | 3,67 | 2,77 | 0,73 | 8,3 | 6,8 | 7,6 | 0,136 |
| Neo Axion 15 (~0,2 B) | 3,79 | 2,75 | 0,89 | 8,3 | 7,6 | 7,5 | 0,135 |
| Neo Axion Nano | 3,69 | 2,74 | 0,62 | 8,1 | 5,2 | 7,7 | 0,138 |

UTMOS y UTMOSv2 estiman naturalidad (más alto es mejor); CER y WER se midieron con Whisper large-v3 (más bajo es mejor); el tono es el rango de pitch en semitonos (cercano a la grabación real es mejor); la rugosidad es la planitud espectral entre 4 y 12 kHz (cercana a la grabación real es mejor). El modelo iguala o supera a la grabación real en CER y WER, pero su rango de tono (5,2 semitonos) es notablemente inferior al de la grabación real (6,8) y al de Neo Axion 15 (7,6), lo que confirma la limitación declarada de una melodía más plana.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en fp32 ocupa aproximadamente 20 MB de pesos y en int8 unos 10 MB.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Puede ejecutarse en cualquier GPU, pero no se proporcionan datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) y en CPU de gama baja; el autor indica que funciona en un único núcleo de CPU.
- Rendimiento en CPU: aproximadamente 44x tiempo real con 2 hilos en fp32.
- Opciones de despliegue: paquete Python `neo-axion` (PyPI), paquete `northeasterlyone` (familia completa), script `neo_axion_nano.py` con interfaz de línea de comandos, o carga directa con `snapshot_download` de Hugging Face y la clase `NeoAxionNano`. Dependencias: torch, numpy, safetensors, huggingface_hub y pyloudnorm. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponibles, y en general no aplicables a un modelo TTS).
- Latencia y throughput: 44x tiempo real en CPU con 2 hilos (fp32); no se proporcionan cifras de latencia por frase.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neo Axion Nano | ~5,1 M | Turco | no aplica (TTS) | OpenRAIL-M 1.0 | Hugging Face + PyPI |
| Neo Axion 15 | ~0,2 B | Turco | no aplica (TTS) | no disponible | Familia Neo (Northeasterly One) |
| Otros TTS turcos open source | no disponible | Turco | no aplica | no disponible | no disponible |

La única comparación directa disponible en la información proporcionada es con Neo Axion 15, el modelo hermano de ~0,2 B de parámetros. Neo Axion 15 obtiene mejor UTMOS (3,79 frente a 3,69) y un rango de tono mucho mayor (7,6 frente a 5,2 semitonos), mientras que Nano obtiene mejor CER (0,62 % frente a 0,89 %) y WER (8,1 % frente a 8,3 %). La diferencia clave es el coste computacional: Nano es aproximadamente 40 veces menor en parámetros. No se dispone de datos de otros modelos TTS turcos comparables en la información suministrada.

## Limitaciones y advertencias

- Una sola voz y únicamente turco; no soporta otros idiomas.
- La melodía (entonación) es más plana que en Neo Axion 15; en textos largos el habla puede resultar monótona. El autor reconoce que no superó el umbral interno de calidad de rango melódico (85 % de la grabación real).
- Los sonidos no verbales entre corchetes son clips pregrabados de la voz original, no generados por el modelo; no son síntesis real.
- Puede cometer errores de pronunciación en nombres propios y palabras extranjeras.
- La versión int8 reduce el uso de memoria pero degrada ligeramente la calidad de audio; se recomienda fp32.
- Es una versión temprana ("erken sürüm") y el autor anuncia mejoras en futuras versiones Nano.
- Licencia OpenRAIL-M 1.0: uso comercial permitido con atribución obligatoria ("Neo Axion Nano — Northeasterly One"), pero prohíbe suplantar a personas reales, fraude, engaño y publicar audio sin declarar que es generado por IA (Anexo A de la licencia).
- Los benchmarks son automáticos (UTMOS, Whisper large-v3) y no sustituyen una evaluación humana; el propio autor lo advierte.
- Riesgo de alucinación no aplicable en el sentido de modelos de lenguaje, pero sí existe riesgo de pronunciación incorrecta en entradas fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/northeasterlyone/neo-axion-nano
- Ejemplos de audio: https://huggingface.co/northeasterlyone/neo-axion-nano/resolve/main/ornekler/ornek_1_normal.wav (y ornek_2_normal.wav, ornek_3_neseli.wav, ornek_4_enerjik.wav)
- Paquete PyPI: `pip install neo-axion` / `pip install northeasterlyone`
- Corpus de entrenamiento: ISSAI Turkish Speech Corpus (CC BY 4.0)
- Citación BibTeX disponible en la model card del repositorio de Hugging Face
