# sebastienlarivee/drumform-v1

## Resumen

Drumform v1 es un sintetizador neuronal de batería de código abierto desarrollado por sebastienlarivee que genera golpes individuales de percusión (bombo, caja, palmas, hi-hat, platillos y percusión) a 44,1 kHz y 24 bits. A diferencia de los modelos de síntesis de audio basados en autocodificadores convolucionales, Drumform emplea *flow matching* directamente sobre la señal, sin vocoder ni autoencoder aprendido, lo que reduce el tamaño del modelo y evita las pérdidas de reconstrucción habituales en la compresión dinámica de audio.

El sistema completo ronda los 132 M de parámetros, de los cuales aproximadamente 110 M corresponden al generador principal (`weights/body.safetensors`), que procesa en paralelo flujos temporales y frecuenciales con tres intercambios de cross-attention bidireccional. La generación se condiciona con la clase de instrumento, una frase de texto corto y once controles (decay, pitch, brillo, etc.), y la semilla fija el ruido inicial, permitiendo editar manteniendo la identidad sonora.

Su relevancia actual reside en que ofrece una alternativa ligera, completamente local y con licencia MIT a los servicios de sample banks y librerías de batería comerciales, con un flujo de trabajo reproducible (WAV etiquetados, manifiestos con SHA-256) y la posibilidad de reentrenar con samples propios. El repositorio de pesos ocupa unos 535 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching con flujos temporales y frecuenciales acoplados mediante cross-attention bidireccional; etapas especialistas posteriores (ataque, cola, estéreo) |
| Parámetros totales | ~132 M en el sistema completo; ~110 M en el generador principal (`body.safetensors`, 110.038.067 parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (generación de audio de 32.768 muestras mono = ~0,74 s amps; la cola se extiende con modelo aparte) |
| Tipos de cuantización | No disponible (pesos en safetensors sin cuantización documentada) |
| Idiomas soportados | Inglés (el *text reader* está optimizado para frases cortas en inglés) |
| Licencia | MIT (los pesos originales de Drumform; el codificador de texto Potion tiene avisos de terceros propios) |
| Formato de pesos | safetensors; manifiesto con SHA-256 en `manifest.json`; texto con `vocabulary.json` y `potion/` |

## Arquitectura y entrenamiento

Drumform combina *flow matching* sin autocodificador de audio aprendido con una arquitectura de dos ramas: el generador de 110 M de parámetros mantiene un flujo temporal y otro frecuencial que se comunican mediante tres capas de cross-attention bidireccional. Una transformada coseno solapada (*lapped cosine transform*) convierte las características generadas y el detalle derivado de la semilla en un ataque y cuerpo mono, y posteriormente etapas especialistas añaden detalle de ataque/agudos (`needle`, `filament`, `bridge`, `lens`), extendiendo la cola (`tail.safetensors`) y generando la imagen estéreo (`stereo.safetensors`). El ancho estéreo se aplica al construir el estéreo y la semilla fija el ruido inicial, lo que permite editar prompts manteniendo la identidad del golpe.

El generador principal se entrenó durante 64.000 actualizaciones sobre 35.488 one-shots de batería repartidos en seis clases de instrumento, empleando un muestreador de rotación de 32 pasos. La primera etapa sintetiza 32.768 muestras mono a 44,1 kHz y 24 bits; la cola se delega a un modelo independiente. Los datos de entrenamiento no se publican. No se documentan fases de RLHF/DPO ni ajuste por preferencias.

## Capacidades

- Generación de golpes individuales de batería en seis clases: bombo (*kick*), caja (*snare*), palmas (*clap*), *hat*, platillos (*cymbal*) y percusión.
- Condicionamiento por prompt de texto corto en inglés (por ejemplo, "short papery snare in a small room") y por combinación de hasta once controles (decay, pitch, brillo, etc.).
- Reproducibilidad determinista: la semilla fija el ruido inicial y permite editar el prompt o los controles manteniendo la identidad sonora.
- Modo de evaluación y edición con semilla fija, además de un modo *Live* y recuperación de presets en la interfaz Studio.
- Incrustación de prompt y ajustes dentro del archivo WAV generado, lo que permite reimportar un WAV etiquetado en Studio para recuperar sus ajustes.
- Extensión de la cola de decaimiento y síntesis estéreo con modelos especialistas separados.
- Operación 100 % local y offline, tanto en CPU como en GPU NVIDIA, con verificación automática de integridad de los pesos vía SHA-256.
- Adaptación a muestras propias mediante un flujo de *fine-tuning* y adaptadores documentados en el repositorio.

## Casos de uso

- **Diseño de samples para librerías**: generar cientos de one-shots por clase con semillas distintas y curar los mejores manualmente; la fidelidad 44,1 kHz/24 bits y la posibilidad de fijar semilla para variantes coherentes cumplen el estándar de publicación de sample banks.
- **Prototipado musical en DAW**: insertar Drumform como generador de one-shots y volcar los WAV resultantes al proyecto, reduciendo la dependencia de librerías comerciales y permitiendo ajustar decay o brillo sin salir del flujo.
- **Desarrollo de plugins de instrumentos**: integrar el paquete Python en un plugin (JUCE, CLAP, VST3) para ofrecer síntesis condicionada por texto en un instrumento de proyecto, aprovechando que el pipeline corre en CPU y evita licencias de terceros.
- **Generación de datasets sintéticos**: usar el modelo con semillas controladas para crear pares (prompt, audio) que entrenen otros modelos musicales o sistemas MIR (clasificación de instrumentos, detección de *onsets*), con prompt incrustado en el WAV como etiqueta.
- **Personalización con samples de usuario**: aplicar el flujo de *fine-tuning* del repositorio para adaptar el modelo al sonido de una batería concreta (grabaciones propias o de dominio público) y generar variantes coherentes con el timbre original.
- **Prototipado de sonido interactivo en tiempo real**: aprovechar el modo *Live* de Studio para ajustar el prompt y los controles con el *seed* fijo mientras se escucha el resultado, útil en sesiones de *sound design* iterativas.
- **Educación y divulgación**: mostrar de forma reproducible cómo un modelo generativo condicionado por texto sintetiza audio sin vocoder, usando la verificación SHA-256 y el WAV etiquetado como ejemplo de flujo verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el generador principal tiene ~110 M de parámetros en float32, es decir, ~440 MB solo para pesos; el sistema completo (~132 M) ocuparía del orden de 500-550 MB de VRAM en precisión nativa. No se documentan variantes cuantizadas (FP16, INT8, GGUF), por lo que no se puede afirmar una cifra concreta para esos formatos.
- **CPU**: el modelo proporciona una versión CPU documentada que no requiere iniciar sesión en Hugging Face y descarga los pesos verificados en el primer render.
- **GPU recomendadas**: no se publican requisitos específicos. Dado el tamaño del modelo (~0,5 GB de pesos), cualquier GPU consumer con ≥2 GB de VRAM debería poder ejecutarlo, y se documentan instrucciones para GPU NVIDIA en el repositorio.
- **Opciones de despliegue**: paquete Python `drumform` (repositorio GitHub) con comandos `studio`, `render`, `fetch`; ejecución local offline; no se documenta integración directa con vLLM, TGI, llama.cpp ni Ollama (no aplica a un modelo de audio).
- **Latencia y throughput**: no disponibles. El muestreo se realiza con un muestreador de rotación de 32 pasos y la generación se hace por golpe individual; no se publican tiempos por sample.
- **Almacenamiento**: ~535 MB para los pesos y el manifiesto; se recomienda prefetch con `drumform fetch` para uso offline.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| Drumform v1 | ~132 M (110 M generador) | One-shots a 44,1 kHz / 24 bits; cola extendida por modelo aparte | MIT | Pesos en Hugging Face, código en GitHub, demo en HF Spaces |
| No disponible | — | — | — | — |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- El *text reader* funciona mejor con frases cortas en inglés; nombres y términos de género describen asociaciones, no atributos causales.
- La respuesta varía según el instrumento y la semilla; no hay garantía de que un prompt produzca el sonido esperado.
- Los controles de *pitch* pueden tener efectos ambiguos en sonidos ruidosos.
- Las colas metálicas largas pueden desarrollar artefactos; conviene revisar el resultado antes de usarlo en producción.
- El modelo no garantiza salidas únicas ni libres de derechos: la licencia MIT no concede derechos sobre las grabaciones de entrenamiento (que además no se publican).
- Se recomienda guardar el WAV para reproducción exacta entre máquinas, ya que la generación local puede no ser bit-exacta entre versiones.
- No hay información sobre sesgos ni sobre evaluación de calidad objetiva (MOS, FAD) en la documentación disponible.
- El componente de codificador de texto incluido (Potion) tiene avisos de terceros propios que deben revisarse en `THIRD_PARTY.md` antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha; no existe evidencia comunitaria de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sebastienlarivee/drumform-v1
- Manifiesto con hashes: https://huggingface.co/sebastienlarivee/drumform-v1/blob/main/manifest.json
- Licencia: https://huggingface.co/sebastienlarivee/drumform-v1/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/sebastienlarivee/drumform-v1/blob/main/THIRD_PARTY.md
- Repositorio GitHub: https://github.com/sebastienlarivee/drumform
- Arquitectura: https://github.com/sebastienlarivee/drumform#architecture
- Fine-tuning: https://github.com/sebastienlarivee/drumform/tree/main/training
- Demo Studio: https://huggingface.co/spaces/sebastienlarivee/drumform
- Controles de Studio: https://github.com/sebastienlarivee/drumform/blob/main/docs/studio.md
