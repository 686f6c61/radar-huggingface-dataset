# turaco-research/turaco-fako-tts-wes

## Resumen

Turaco Fako es un modelo de texto a voz (TTS) ligero desarrollado por Turaco Research, una iniciativa centrada en herramientas de voz y lenguaje para lenguas africanas con poca representación tecnológica. Concretamente, Fako convierte texto escrito en camerunés pidgin (WES, Cameroon Pidgin English) en audio de 24 kHz. Es la evolución del modelo Turaco Nano V1 y se ha afinado a partir de Kyutai Pocket TTS, ampliando el conjunto de entrenamiento a 16 hablantes distintos.

El modelo cuenta con 109,5 millones de parámetros, incluido el códec de voz, y mantiene una arquitectura compacta de seis capas. Está diseñado para ejecutarse en un portátil o en un navegador sin GPU dedicada, con pesos en FP32 (438 MB) y una edición cuantizada Q8 para navegador (177 MB). Su relevancia radica en ofrecer una herramienta de síntesis de voz funcional para una lengua africana poco cubierta, con licencia CC-BY-4.0 y despliegue local accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red de síntesis de voz compacta de seis capas con códec de voz integrado) |
| Parametros totales | 109.501.826 (incluye el códec de voz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 y Q8 (edición para navegador) |
| Idiomas soportados | Camerunés pidgin (WES) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors y GGUF (Q8 para navegador) |

## Arquitectura y entrenamiento

Fako es un modelo de texto a voz de arquitectura compacta de seis capas que integra un códec de voz y un codificador de hablante. Se obtuvo mediante ajuste fino directo de Turaco Nano V1, que a su vez deriva de Kyutai Pocket TTS. El modelo genera audio a 24 kHz y, en la edición para navegador, el archivo Q8 conserva el decodificador y omite el codificador de hablante no utilizado.

El entrenamiento se realizó con 9.417 grabaciones decodificadas de Common Voice Scripted Speech 27.0 (Camerunés pidgin). De 9.018 clips validados, 9.010 superaron las comprobaciones iniciales; el conjunto resultante de 10,26 horas cubrió 16 identificadores de hablante anónimos y se dividió en 8.096 clips de entrenamiento, 467 de validación y 447 de test. La ejecución seleccionada usó AdamW con tasa de aprendizaje máxima de 3,0e-05, decaimiento coseno, 150 pasos de calentamiento, tamaño de lote 4 con 4 pasos de acumulación y decaimiento EMA de 0,99. Se completaron 1.500 pasos de optimizador, con un objetivo de validación final de 0,321464.

## Capacidades

- Síntesis de voz a partir de texto en camerunés pidgin (WES) con salida a 24 kHz.
- Voz incluida lista para usar, sin necesidad de las grabaciones originales de entrenamiento.
- Ejecución en navegador mediante el motor Phonon 0.7.1 con WebAssembly SIMD y pesos Q8.
- Ejecución local en Python 3.12 con inferencia por línea de comandos.
- Factor de tiempo real inferior a 1 (0,775 mediano), es decir, genera voz más rápido de lo que se reproduce.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Accesibilidad y lectura en voz alta: convertir texto en camerunés pidgin en audio para usuarios con discapacidad visual o dificultades de lectura, aprovechando el bajo consumo de recursos y la ejecución en navegador.
- Aplicaciones web sin GPU: integrar la edición Q8 con Phonon en una página web para ofrecer síntesis de voz en el cliente, con un paquete de 179,86 MB antes del motor WASM.
- Contenido educativo en lengua local: generar locuciones para materiales didácticos en camerunés pidgin sin depender de servicios en la nube ni de grabaciones profesionales.
- Prototipado de asistentes de voz: usar la inferencia local en Python para experimentar con interfaces conversacionales en esta lengua antes de invertir en infraestructura.
- Señalización y anuncios automatizados: producir avisos de audio en camerunés pidgin para contextos comunitarios o de transporte, donde la latencia de primer audio es de unos 168 ms de mediana.
- Investigación en lenguas africanas: servir como base reproducible para estudiar síntesis de voz en lenguas de bajos recursos, con recetas de entrenamiento y validación publicadas.
- Generación de datos sintéticos: crear muestras de audio en camerunés pidgin para ampliar corpus de entrenamiento o evaluación de otros sistemas.

## Benchmarks y rendimiento

| Medición | Turaco Nano V1 | Fako |
|---|---:|---:|
| Carga en frío (ms) | 535,126 | 593,797 |
| Primer audio, mediana (ms) | 164,502 | 168,038 |
| Primer audio, p95 (ms) | 231,353 | 238,766 |
| Factor de tiempo real, mediana | 0,762 | 0,775 |
| Factor de tiempo real, p95 | 0,824 | 0,839 |
| Memoria máxima del proceso (MiB) | 539,449 | 537,188 |
| Duración generada, mediana (s) | 1,920 | 2,040 |
| Tasa de error de caracteres ASR en inglés | 0,494 | 0,482 |

Las mediciones se hicieron en un worker de CPU de Modal (4 núcleos solicitados, modelo de procesador no disponible) con Node v22.24.0, Phonon 0.7.1 y WebAssembly SIMD, generando las mismas 50 frases no vistas con semillas coincidentes y temperatura 0,7. La tasa de error de caracteres mediante ASR en inglés es solo un diagnóstico, ya que el reconocimiento en inglés puede leer mal el pidgin correcto. Las valoraciones de pronunciación, naturalidad y expresividad por hablantes nativos están pendientes.

## Requisitos de hardware

- Pesos FP32: 438.033.312 bytes (unos 418 MiB).
- Edición para navegador Q8: 177.252.320 bytes (unos 169 MiB); paquete total de 179,86 MB antes del motor WASM.
- Memoria máxima del proceso medida: 537,188 MiB en CPU, incluyendo el runtime.
- Cabe en CPU sin GPU dedicada; el entrenamiento se realizó en una NVIDIA L4, pero la inferencia documentada es en CPU.
- No se especifican GPU concretas recomendadas para inferencia.
- Opciones de despliegue: inferencia local en Python 3.12 con `infer.py` y despliegue en navegador mediante Phonon 0.7.1 con WebAssembly SIMD.
- Latencia y rendimiento: primer audio de 168 ms de mediana y 238,766 ms en p95; factor de tiempo real de 0,775 de mediana y 0,839 en p95.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turaco Fako | 109,5 M (con códec) | No disponible | RTF mediano 0,775; primer audio 168 ms | CC-BY-4.0 | Hugging Face |
| Turaco Nano V1 | No disponible | No disponible | RTF mediano 0,762; primer audio 164,5 ms | No disponible | Hugging Face |
| Kyutai Pocket TTS | No disponible | No disponible | No disponible | No disponible | Hugging Face |

Fako se compara directamente con Turaco Nano V1, del que deriva, y con Kyutai Pocket TTS, del que procede la base. No se dispone de datos suficientes para comparar con otros sistemas TTS de camerunés pidgin.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental y las valoraciones de pronunciación, naturalidad y expresividad por hablantes nativos están pendientes.
- Los identificadores de hablante se solapan entre entrenamiento y test, por lo que la evaluación mide frases nuevas dentro de la misma población, no voces nuevas.
- La tasa de error de caracteres mediante ASR en inglés (0,482) es solo un diagnóstico y no demuestra mejora en pronunciación ni en entrega conversacional.
- La alineación CTC en inglés puede introducir errores de frontera en el entrenamiento.
- Los resultados en navegador se obtuvieron en Node; dispositivos móviles físicos, voces no vistas, pasajes largos y diálogo espontáneo requieren evaluación separada.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria.
- Uso de voces: debe contarse con permiso y debe identificarse el habla sintética.
- Cobertura limitada a un único idioma (camerunés pidgin) y a un conjunto de 16 hablantes anónimos.

## Enlaces

- Hugging Face: https://huggingface.co/turaco-research/turaco-fako-tts-wes
- Turaco Nano V1: https://huggingface.co/turaco-research/turaco-nano-tts-wes
- Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Repositorio de Turaco Research: https://github.com/turaco-research
- Dataset Common Voice Scripted Speech 27.0 (Camerún pidgin): https://mozilladatacollective.com/datasets/cmu61lm5800kco107ohj0e507
