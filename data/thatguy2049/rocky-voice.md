# thatguy2049/rocky-voice

## Resumen

Rocky-voice es una conversión a ONNX del modelo de síntesis de voz Pocket TTS de Kyutai, publicada por el usuario thatguy2049. No se trata de un modelo nuevo ni reentrenado: es un export del checkpoint `english_7m_2026-10` de Pocket TTS (modelo de lenguaje de unos 7 millones de parámetros que genera latentes de audio) junto con el decodificador Mimi del mismo modelo, ambos en formato ONNX float32. El objetivo es ejecutar síntesis de voz directamente en el navegador mediante `onnxruntime-web` sobre CPU, sin servidor ni backend.

El repositorio incluye además un tokenizador SentencePiece en JSON, un fichero de configuración (`bundle.json`) con parámetros de muestreo y reglas de texto, y un único vector de voz (`voices/rocky.bin`) de 90 frames de latentes. Ese vector se obtuvo una sola vez a partir de dos grabaciones cortas de la voz de Rahman Nurudin, que también firma el propósito del proyecto: la guía parlante de su portfolio de arte pixelado.

Su relevancia es acotada pero ilustrativa: demuestra un pipeline completo de TTS neuronal cuantizado en float32 ejecutándose íntegramente en cliente, con una fidelidad numérica declarada de 0,0002 frente al código PyTorch original de Kyutai. Es un artefacto de despliegue, no una contribución de investigación, y su utilidad práctica queda limitada al idioma inglés y a una única voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo sobre latentes de audio (Pocket TTS) + decodificador Mimi; exportado a ONNX |
| Parámetros totales | Aproximadamente 7 millones (checkpoint `english_7m_2026-10`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Float32 (único formato publicado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`lm.onnx`, `decoder.onnx`), tokenizador JSON, latentes de voz en binario float32 |

## Arquitectura y entrenamiento

El modelo subyacente, Pocket TTS de Kyutai, es un sistema de texto a voz en dos etapas. La primera es un modelo de lenguaje de aproximadamente 7 millones de parámetros que escribe el habla como frames latentes de 80 ms; la segunda es el decodificador Mimi, que convierte esos frames en audio a 24 kHz. Rocky-voice no modifica los pesos: los exporta de PyTorch a ONNX en float32 sin reentrenamiento ni ajuste fino, manteniendo la fidelidad numérica respecto al original (diferencia máxima declarada de 0,0002 en audio con el mismo ruido de muestreo).

No se dispone de información sobre el dataset de entrenamiento original de Pocket TTS, el número de tokens utilizados ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card de Kyutai, no incluida en la información proporcionada. La innovación del repositorio es de ingeniería de despliegue: exportación de los grafos ONNX, tokenizador SentencePiece reimplementado en TypeScript y un vector de voz precalculado (90 frames) para evitar incluir el codificador de voz en el bundle. Los latentes de voz publicados coinciden con los del codificador oficial de Kyutai dentro de 0,012 sobre una escala de 7,4.

## Capacidades

- Síntesis de voz a partir de texto en inglés, con salida de audio a 24 kHz.
- Generación de habla en streaming por frames latentes de 80 ms, adecuada para reproducción incremental en navegador.
- Ejecución en cliente sobre CPU mediante `onnxruntime-web`, sin dependencia de servidor.
- Control de muestreo mediante temperatura y umbral de fin de habla configurables en `bundle.json`.
- Aplicación de reglas de texto definidas en el bundle antes de la tokenización.
- Una única identidad de voz predefinida (Rocky); no incluye codificador de voz para clonación en tiempo de ejecución.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Guía parlante en portfolios y sitios web interactivos: el modelo se carga con `onnxruntime-web` y sintetiza frases cortas en la CPU del visitante, sin coste de servidor ni latencia de red, tal como se emplea en el portfolio de Rahman Nurudin.
- Prototipado de interfaces de voz en el navegador: permite validar flujos de TTS (botones de reproducción, avisos accesibles, narración de contenido) antes de invertir en infraestructura de inferencia.
- Accesibilidad web para contenido en inglés: narración de textos de interfaz y avisos para usuarios con discapacidad visual, ejecutada localmente y sin enviar texto a terceros.
- Demos educativas de TTS neuronal: el repositorio incluye scripts de exportación y motor de ejecución, lo que lo hace útil para explicar el pipeline texto-latente-audio en cursos y talleres.
- Aplicaciones offline o de baja conectividad: al no requerir backend, puede empaquetarse en aplicaciones web progresivas que funcionen sin conexión una vez cacheado el bundle.
- Pruebas de integración de ONNX Runtime Web: sirve como caso de referencia para medir rendimiento de inferencia en CPU de navegador con modelos pequeños antes de adoptar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la exportación: diferencia máxima de 0,0002 en audio frente al código PyTorch de Kyutai con el mismo ruido, y coincidencia de los latentes de voz dentro de 0,012 sobre una escala de 7,4 respecto al codificador oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario principal, ya que la ejecución es en CPU del navegador; el tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere un bundle muy reducido (coherente con un modelo de 7 millones de parámetros en float32).
- GPU recomendadas: no disponibles; el diseño apunta a CPU. Para ejecución fuera del navegador podría usarse cualquier GPU compatible con ONNX Runtime, pero no se han publicado requisitos.
- Compatibilidad con GPU de consumo: no se especifica; el modelo está pensado para CPU.
- Opciones de despliegue: `onnxruntime-web` en navegador; alternativamente ONNX Runtime nativo (Python, C++, etc.) cargando `lm.onnx` y `decoder.onnx`.
- Latencia y throughput: no disponibles. La generación por frames de 80 ms permite streaming, pero no se han publicado medidas de latencia ni de tiempo real factor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Ejecución en navegador |
|---|---|---|---|---|---|---|
| Rocky-voice (este) | ~7 M | No disponible | Inglés | CC-BY-4.0 | ONNX float32 | Sí, vía onnxruntime-web |
| kyutai/pocket-tts | ~7 M | No disponible | Inglés | CC-BY-4.0 | PyTorch (no confirmado en la información disponible) | No |
| Alternativas TTS de mayor tamaño (p. ej. VITS, Piper) | No disponible | No disponible | Múltiples | Varía | ONNX, GGUF, etc. | Parcial, según exportación |

La comparación con modelos de la misma categoría (TTS ligero ejecutable en cliente) no puede completarse con datos verificados en la información proporcionada; los datos de las alternativas figuran como no disponibles.

## Limitaciones y advertencias

- Modelo de un solo idioma (inglés) y una sola voz; no admite clonación ni cambio de hablante sin el codificador de voz, que no está incluido.
- El vector de voz corresponde a Rahman Nurudin y la model card prohíbe explícitamente su uso para imitarle; cualquier uso de la voz fuera del propósito declarado es un riesgo ético y potencialmente legal.
- Solo se publican pesos en float32; no hay versiones cuantizadas a int8 o int4, lo que limita optimizaciones de tamaño y velocidad.
- Riesgo de alucinación y artefactos propio de los modelos generativos de audio: pronunciación incorrecta de nombres propios, omisiones o ruidos en frases largas; no se han publicado evaluaciones de calidad (MOS u otras).
- Sin datos sobre el dataset de entrenamiento original de Pocket TTS, por lo que no puede evaluarse el sesgo acentual o dialectal del modelo base.
- La licencia CC-BY-4.0 permite uso comercial con atribución a Kyutai y al repositorio, pero la restricción sobre la identidad de la voz debe respetarse en cualquier despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- Dependencia de la API de `onnxruntime-web` y del soporte del navegador para las operaciones ONNX empleadas; no se documentan navegadores probados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thatguy2049/rocky-voice
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Kyutai (organización): https://huggingface.co/kyutai
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Repositorio del portfolio con scripts de exportación y motor (referenciado en la model card como `ai/rocky/clone/export.py`, `lib/voice.ts`, `lib/pocket.ts`, `ROCKY_VOICE_REPORT.md`): no disponible como URL en la información proporcionada.
