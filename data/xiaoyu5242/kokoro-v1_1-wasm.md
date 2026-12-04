# xiaoyu5242/kokoro-v1_1-wasm

## Resumen

Kokoro v1.1 WASM es un paquete listo para ejecutarse en navegador del motor de síntesis de voz sherpa-onnx (versión 2.0.3, compilado con Emscripten 4.0.23 y SIMD) que incluye empaquetado el modelo text-to-speech `kokoro-multi-lang-v1_1`, una variante multilingüe (chino e inglés) del modelo Kokoro-82M de hexgrad. Lo publica el usuario xiaoyu5242 y su propósito es permitir que una página web sintetice voz localmente, en el propio navegador del usuario, sin realizar peticiones a un servidor.

El modelo subyacente, Kokoro-82M-v1.1-zh, es un modelo TTS de aproximadamente 82 millones de parámetros con licencia Apache-2.0, del que esta build incluye 103 voces y los recursos auxiliares necesarios (léxicos y FST de normalización de texto) para chino e inglés. La relevancia de este artefacto es de despliegue: convierte un modelo TTS en un paquete WASM de unos 400 MB que puede cargarse desde el Hub y ejecutarse en un Web Worker, eliminando la latencia de red y los costes de infraestructura de un servicio TTS centralizado.

No se trata de un modelo nuevo ni de un fine-tune con cambios en los pesos, sino de una distribución empaquetada del modelo base junto con el runtime. La información disponible no detalla la arquitectura interna del modelo Kokoro más allá de su tamaño y su naturaleza TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; runtime sherpa-onnx v2.0.3 compilado a WebAssembly con Emscripten 4.0.23 y SIMD) |
| Parametros totales | ~82 M (modelo base Kokoro-82M-v1.1-zh) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete distribuido es un binario WASM; no se documentan variantes cuantizadas) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete Emscripten: `.data` (~388 MB), `.wasm` (~14 MB), `.js` de glue (~0.1 MB) y API JS (~0.04 MB); `manifest.json` con nombres, tamanos y SHA-256 |
| Voces incluidas | 103 |
| Tamano del repo | 0.4 GB |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo Kokoro-82M-v1.1-zh (tipo de red, esquema de entrenamiento, número de tokens o composición del dataset). Lo que sí se documenta es la capa de despliegue: sherpa-onnx v2.0.3 compilado con Emscripten 4.0.23 con soporte SIMD, configurado con `modelType = 8` para el modelo Kokoro multilingüe. El paquete `.data` incluye el modelo, las voces, los léxicos y los FST de normalización de texto necesarios para chino e inglés.

El runtime se ha compilado sin modificaciones respecto al proyecto original, salvo la selección del tipo de modelo Kokoro y el empaquetado de los ficheros del modelo. Los ficheros están pensados para descargarse mediante peticiones HTTP con soporte de CORS y `Range` sobre las URLs `resolve/` del Hub, verificarse contra `manifest.json` (que incluye SHA-256) y cargarse en un Web Worker. No se documentan innovaciones de entrenamiento ni técnicas de decodificación específicas en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) local en el navegador, sin ida y vuelta al servidor.
- Soporte multilingüe limitado a chino e inglés.
- 103 voces empaquetadas en el bundle.
- Normalización de texto mediante FST incluida en el paquete de datos.
- Ejecución en Web Worker con runtime WebAssembly (SIMD).
- Verificación de integridad de descargas mediante `manifest.json` con SHA-256.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura por voz de contenido web en el navegador: una página puede cargar el bundle y sintetizar artículos o documentación en chino o inglés sin enviar el texto a un servidor, lo que reduce la latencia y preserva la privacidad del contenido.
- Accesibilidad para usuarios con discapacidad visual: integración de la síntesis local en lectores web o extensiones, con la ventaja de que el texto no abandona el dispositivo del usuario.
- Aplicaciones de aprendizaje de idiomas: reproducción de frases en chino e inglés con las 103 voces disponibles para practicar pronunciación, funcionando offline una vez cacheado el bundle.
- Asistentes conversacionales en el navegador: combinación con un modelo de lenguaje que genere respuestas y uso de este paquete para la salida de voz, todo dentro del cliente.
- Herramientas de productividad tipo "leer en voz alta" en editores o suites ofimáticas web, aprovechando la carga en Web Worker para no bloquear la interfaz.
- Demos y prototipos de TTS sin backend: validación de experiencias de voz en entornos estáticos (GitHub Pages, CDN) sin desplegar infraestructura de inferencia.
- Sistemas con requisitos de privacidad o cumplimiento: escenarios donde el audio no puede salir del navegador, ya que la síntesis se ejecuta íntegramente en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El paquete distribuido ocupa aproximadamente 0,4 GB (388 MB de `.data` más 14 MB de `.wasm`), por lo que el usuario debe descargarlo y cachearlo; se recomienda verificar contra `manifest.json`.
- La inferencia se ejecuta en el navegador sobre WebAssembly con SIMD; no se documentan requisitos mínimos de CPU, memoria ni GPU.
- No se especifican GPU recomendadas ni compatibilidad con aceleración por GPU en el navegador (WebGPU no se menciona).
- No se documentan latencia ni throughput estimados.
- El despliegue es específico de navegador mediante el runtime sherpa-onnx WASM; no se documentan opciones de servidor (vLLM, llama.cpp, Ollama, TGI) para este paquete concreto.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Idiomas | Formato de despliegue | Licencia |
|---|---|---|---|---|
| Kokoro v1.1 WASM (este repo) | ~82 M (base) | zh, en | WASM en navegador (sherpa-onnx) | Apache-2.0 |
| hexgrad/Kokoro-82M-v1.1-zh (modelo base) | ~82 M | zh, en | Pesos del modelo (formato no detallado) | Apache-2.0 |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre chino e inglés; no se documentan otros idiomas.
- Es un artefacto de despliegue, no un modelo nuevo: las capacidades y limitaciones son las del modelo base Kokoro-82M-v1.1-zh, cuyos detalles de entrenamiento y sesgos no se documentan en la información disponible.
- El bundle es grande (~0,4 GB); la primera carga puede ser costosa en conexiones lentas y requiere cacheo y verificación de integridad.
- Depende de soporte de WebAssembly con SIMD en el navegador; no se documentan requisitos mínimos ni fallbacks.
- No se documentan resultados de calidad, inteligibilidad ni métricas de evaluación.
- Aunque la licencia es Apache-2.0, conviene revisar las licencias del modelo base y del runtime sherpa-onnx antes de un uso comercial en producción.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de adopción o validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaoyu5242/kokoro-v1_1-wasm
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
