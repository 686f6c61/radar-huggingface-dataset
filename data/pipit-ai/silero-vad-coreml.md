# pipit-ai/silero-vad-coreml

## Resumen

Silero VAD CoreML es una conversión a formato CoreML del detector de actividad de voz (VAD) Silero, empaquetada por pipit-ai a partir del modelo base `onnx-community/silero-vad`. No es un modelo de lenguaje generativo, sino un clasificador binario de audio que determina, en tramas cortas de audio (típicamente 32 ms), si hay voz humana presente o no. Su propósito es actuar como etapa de preprocesamiento en pipelines de reconocimiento automático de habla (ASR), segmentación de audio y aplicaciones de voz en tiempo real.

El interés principal de esta ficha radica en su formato: al estar compilado para CoreML, puede ejecutarse de forma nativa en iOS, macOS y otras plataformas Apple, aprovechando aceleradores como Neural Engine y GPU sin necesidad de runtimes externos de Python. Esto lo hace adecuado para aplicaciones Swift que necesitan detección de voz de baja latencia en el dispositivo.

El modelo es extremadamente pequeño (los pesos ocupan esencialmente 0 GB en el repositorio) y está pensado para inferencia en el borde. La licencia es MIT, lo que facilita su integración comercial. La información pública disponible es limitada: no se detallan parámetros totales, composición exacta del dataset de entrenamiento ni resultados numéricos de benchmarks más allá de gráficas comparativas sin cifras textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera para deteccion de actividad de voz (VAD), conversion a CoreML del modelo Silero VAD; arquitectura interna exacta no disponible |
| Parametros totales | no disponible (modelo descrito como "tiny" en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa tramas de audio de 32 ms (y variante de 256 ms) |
| Tipos de cuantizacion | versiones cuantizadas incluidas; segun la model card no aportan mejora de rendimiento por el tamano ya reducido del modelo |
| Idiomas soportados | en (segun metadatos); el VAD es en gran medida independiente del idioma, pero solo se declara ingles |
| Licencia | MIT |
| Formato de pesos | CoreML (.mlmodel / .mlpackage); modelo base en ONNX |
| Tamano del repositorio | 0.0 GB (pesos minimos) |

## Arquitectura y entrenamiento

El modelo es una implementación CoreML del Silero VAD original (desarrollado por el equipo Silero), convertido por FluidAudio. La arquitectura subyacente es una red neuronal recurrente/ligera diseñada especificamente para clasificar tramas de audio como voz o no voz, no un transformer de lenguaje. La model card no detalla el número de capas, dimensiones ocultas ni el número exacto de parámetros, limitándose a describirlo como un modelo "tiny".

En cuanto al entrenamiento, la información proporcionada no describe el dataset original de Silero ni el número de horas de audio empleadas. La model card menciona dos datasets de evaluación (`alexwengg/musan_mini50` y `alexwengg/musan_mini100`, variantes de MUSAN) y métricas declaradas de accuracy y F1, pero no se aportan cifras textuales. Se ofrecen dos variantes de inferencia: una que procesa tramas de 32 ms y otra de 256 ms que agrupa 8 fragmentos de 32 ms y los procesa en lote, resultando considerablemente más rápida según las gráficas de rendimiento incluidas.

## Capacidades

- Detección de actividad de voz (VAD) binaria sobre flujo de audio.
- Procesamiento en tiempo real de tramas de 32 ms.
- Variante optimizada de 256 ms que agrupa 8 tramas de 32 ms en lote para mayor velocidad.
- Ejecución nativa en iOS y macOS mediante CoreML (Neural Engine, GPU, CPU).
- Integración en aplicaciones Swift a través del repositorio FluidAudio.
- Preprocesamiento para sistemas ASR (recorte de silencios, segmentación).
- No realiza transcripción, generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni razonamiento multi-paso (no es un LLM).
- Capacidad multilingüe no declarada explícitamente (solo se indica inglés en metadatos).

## Casos de uso

- Detección de voz en tiempo real en apps iOS/macOS: el modelo clasifica tramas de 32 ms en el dispositivo, permitiendo activar la grabación o el asistente de voz solo cuando el usuario habla, sin enviar audio a servidores.
- Preprocesamiento para ASR: se usa para recortar silencios y segmentar el audio antes de pasarlo a un modelo de reconocimiento de habla, reduciendo coste computacional y latencia del pipeline.
- Push-to-talk inteligente y cancelación de ruido: al identificar tramas con voz, se puede filtrar el audio de fondo no verbal antes de su transmisión en llamadas o videoconferencias.
- Segmentación de reuniones y transcripción: detecta intervalos de habla para dividir grabaciones largas en fragmentos útiles para transcripción o indexación.
- Ahorro energético en dispositivos: al ejecutarse en CoreML sobre Neural Engine, permite mantener el micrófono activo con bajo consumo hasta detectar voz, útil en asistentes siempre-encendidos.
- Filtrado de audio en pipelines de datos: descarta clips sin voz en conjuntos de audio antes de entrenar o evaluar modelos de habla, ahorrando cómputo.
- Control por voz en el borde: activación de comandos locales en apps Swift sin depender de la nube, gracias a la baja latencia del procesamiento por tramas.

## Benchmarks y rendimiento

La model card incluye gráficas comparativas frente a Silero VAD v6.0.0 (versión PyTorch JIT) para configuraciones estándar y de 256 ms, así como una gráfica de rendimiento (velocidad). Sin embargo, no se proporcionan cifras numéricas textuales de accuracy, F1 ni latencia en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- Al ser un modelo "tiny" en formato CoreML, la huella de memoria es mínima (los pesos ocupan esencialmente 0 GB en el repositorio).
- Diseñado para ejecutarse en dispositivos Apple: iPhone, iPad y Mac con Neural Engine o GPU integrada.
- Cabe holgadamente en cualquier GPU de consumo; no requiere A100, H100 ni RTX 4090.
- Despliegue mediante CoreML en apps Swift; el modelo base puede usarse vía ONNX Runtime o PyTorch JIT en otras plataformas.
- La variante de 256 ms es más rápida que la de 32 ms al procesar 8 fragmentos en lote, según las gráficas del autor.
- Latencia y throughput numéricos: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pipit-ai/silero-vad-coreml | VAD | tiny (no disponible) | CoreML | MIT | Conversion para Apple; variantes 32 ms y 256 ms |
| onnx-community/silero-vad (base) | VAD | tiny | ONNX | MIT | Modelo base del que deriva esta conversion |
| Silero VAD v6.0.0 (PyTorch JIT) | VAD | tiny | PyTorch JIT | MIT | Referencia de comparacion en las graficas del autor |
| WebRTC VAD | VAD | muy pequeno | C/C++ | BSD | Alternativa clasica basada en reglas, no neuronal |

No se dispone de datos numéricos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés en los metadatos; el comportamiento en otros idiomas no está documentado, aunque un VAD suele ser relativamente agnóstico al idioma.
- No es un modelo de lenguaje: no genera texto, no razona ni responde preguntas.
- Riesgo de falsos positivos y negativos en entornos con ruido, música o habla lejana; las métricas exactas no se publican en texto.
- Las versiones cuantizadas no aportan mejora de rendimiento según el autor, por lo que no hay ventaja práctica en usarlas.
- La información sobre arquitectura interna, parámetros y dataset de entrenamiento es escasa; conviene validar en el dominio de producción propio.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Silero y de la conversión antes de uso comercial.
- El repositorio figura con 0 descargas y 0 likes, por lo que su adopción y mantenimiento comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/pipit-ai/silero-vad-coreml
- Modelo base en Hugging Face: https://huggingface.co/onnx-community/silero-vad
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Repositorio FluidAudioSwift: https://github.com/FluidAudio/FluidAudioSwift
- Codigo de conversion (mobius): https://github.com/FluidInference/mobius
- Silero VAD original: https://github.com/snakers4/silero-vad
- Discord del proyecto: https://discord.gg/WNsvaCtmDe
