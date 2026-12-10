# p1atdev/Irodori-TTS-v4.1-Small-Sref-GGUF

## Resumen

Irodori-TTS-v4.1-Small-Sref-GGUF es una versión cuantizada en formato GGUF del modelo de síntesis de voz Irodori-TTS-v4.1-Small, desarrollado originalmente por Aratako y empaquetado por p1atdev para su uso con la rama `sref` de su motor de inferencia `speech.cpp`. El modelo incorpora un adaptador de condicionamiento de hablante denominado sref, basado en un cuello de botella canónico (`CanonicalSpeakerBottleneck`) y un prior GMM diagonal equilibrado en F0 de cuatro bandas, que permite generar voces deterministas y reproducibles a partir de semillas enteras, así como mezclas ponderadas de varias semillas con temperatura ajustable.

Con 884,5 millones de parámetros, el modelo está orientado exclusivamente al idioma japonés y se distribuye bajo licencia MIT, lo que facilita su integración en productos comerciales. La relevancia actual radica en que ofrece una alternativa ligera, determinista y multiplataforma (CPU, Metal, Vulkan y Wasm) para TTS con control fino de la identidad vocal, algo poco habitual en modelos de este tamaño.

El repositorio incluye cuatro variantes de cuantización (Q8_0, Q4_K, F16 y F32) y está pensado para ejecutarse mediante la herramienta de línea de comandos `speech tts` o el servidor compatible con la API de OpenAI `speech serve`, ambos del proyecto speech.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con adaptador sref: `CanonicalSpeakerBottleneck` + prior GMM diagonal de 4 bandas equilibrado en F0) |
| Parámetros totales | 884.495.286 (884M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q4_K, F16, F32 |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer subyacente ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí se documenta es la capa de condicionamiento de hablante sref: un `CanonicalSpeakerBottleneck` combinado con un prior GMM diagonal de cuatro bandas equilibrado en F0. Este prior se muestrea mediante un generador `std::mt19937_64` con transformación Box-Muller de 53 bits, y el `SrefDecoder` opera en CPU con precisión float32/double, lo que garantiza que la misma semilla entera produzca el mismo condicionamiento de hablante en CPU, Metal, Vulkan y Wasm.

Una innovación destacable es la determinismo entre dispositivos: el mismo archivo GGUF genera voces idénticas independientemente del backend. Además, el PRNG de C++ difiere del `PCG64` de NumPy usado en los scripts de entrenamiento en Python, por lo que una misma semilla entera produce voces distintas (aunque consistentes) entre Python y C++. El modelo base es Aratako/Irodori-TTS-v4.1-Small.

## Capacidades

- Síntesis de voz (TTS) en japonés a partir de texto.
- Control de identidad vocal mediante semillas enteras deterministas (`sref:<seed>`).
- Mezcla ponderada de varias semillas de voz (`sref:256:0.5,4096:0.5`).
- Ajuste de temperatura del prior mediante el parámetro `?t=...`.
- Instrucciones de estilo en lenguaje natural (por ejemplo, `--instructions "明るく楽しそうに話す"`), presumiblemente para controlar el tono emocional.
- Salida en formato WAV.
- Servidor compatible con la API de OpenAI (`/v1/audio/speech`) para integración en aplicaciones existentes.
- Ejecución determinista multiplataforma (CPU, Metal, Vulkan, Wasm).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Atención al cliente automatizada en japonés: el modelo puede generar respuestas habladas con una voz consistente asignada por semilla a cada agente virtual, integrándose mediante el endpoint `/v1/audio/speech` compatible con OpenAI.
- Audiolibros y narración: la mezcla de semillas y el control de temperatura permiten crear distintos personajes narradores y ajustar la expresividad del tono sin reentrenar el modelo.
- Generación de voces para videojuegos: la determinismo entre dispositivos garantiza que la misma semilla produzca la misma voz en el servidor (Vulkan/Metal) y en el cliente (Wasm), simplificando la coherencia de personajes.
- Pruebas A/B de locuciones publicitarias: las instrucciones de estilo permiten generar variantes emocionales (alegre, seria) de un mismo texto con la misma voz base.
- Accesibilidad y lectores de pantalla: al ser un modelo de 884M con cuantización Q4_K, puede ejecutarse en hardware modesto para convertir texto en voz en japonés en tiempo real.
- Prototipado rápido de asistentes de voz: el servidor compatible con OpenAI permite sustituir un TTS en la nube por este modelo local sin cambiar el código de la aplicación.
- Doblaje y localización de contenido breve: la combinación de semillas permite mantener una voz coherente entre fragmentos de un mismo proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 884M parámetros, las variantes Q4_K y Q8_0 son ligeras (el repositorio completo ocupa 7,6 GB con las cuatro cuantizaciones, por lo que cada archivo individual es sustancialmente menor).
- GPU recomendadas: no se especifican; el modelo soporta backends CPU, Metal (Apple Silicon), Vulkan y Wasm, lo que sugiere compatibilidad amplia.
- Cabe en GPU de consumo: probablemente sí para las variantes Q4_K y Q8_0, aunque no se confirma en la información disponible.
- Opciones de despliegue: `speech.cpp` (rama `sref`), con CLI `speech tts` y servidor `speech serve` compatible con la API de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS japonés de ~884M parámetros con condicionamiento por semilla).

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- Requiere la rama `sref` de `speech.cpp` con configuración específica (`speech.layout = 4`, `irodori-tts.sref = true`); no es compatible con otros runners GGUF genéricos.
- Las semillas enteras no son portables entre Python y C++: la misma semilla produce voces distintas (aunque consistentes) en cada entorno.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto; al ser un modelo TTS, el riesgo principal es la pronunciación incorrecta o la entonación antinatural en textos complejos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Aratako/Irodori-TTS-v4.1-Small.
- Existe una versión más reciente (v5) según el campo `new_version` de la model card, por lo que v4.1 puede quedar obsoleta.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar producción.

## Enlaces

- Hugging Face: https://huggingface.co/p1atdev/Irodori-TTS-v4.1-Small-Sref-GGUF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Repositorio speech.cpp: https://github.com/p1atdev/speech.cpp
- Versión más reciente: https://huggingface.co/p1atdev/Irodori-TTS-v5-Small-Sref-GGUF
