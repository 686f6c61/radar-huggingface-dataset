# yossy79/Koyori-TTS-Large-v1

## Resumen

Koyori-TTS Large es un sistema de síntesis de voz (text-to-speech) en japonés desarrollado por yossy que reproduce texto con la voz del personaje Tsukuyomi-chan (CV. Rei Yumesaki). Combina un estimador de lectura y acento basado en Mecari con un modelo acústico de unos 6,71 millones de parámetros y un vocoder LF-DDSP en C++, ejecutado sobre ONNX Runtime para generar audio mono a 24 kHz.

El modelo está diseñado para inferencia completamente offline en CPU, sin GPU, con requisitos modestos (AVX2 y FMA3 en x86-64). Su relevancia práctica está en la latencia: en un Ryzen 7 8840U con Windows alcanza una mediana de 22,48 ms por frase, lo que equivale a 111,9 veces el tiempo real, por encima de alternativas ONNX japonesas como tiny-voca-ja v4 (65,0x) y Tiny Voca Tsukuyomi-chan (61,9x).

Es un proyecto no oficial construido sobre el corpus de voz libre de Tsukuyomi-chan, con licencia propia (Koyori Model License 1.0) que permite uso comercial bajo condiciones de atribución y con prohibiciones concretas sobre el contenido generado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico + vocoder LF-DDSP sobre ONNX Runtime; estimación de lectura y acento con Mecari |
| Parámetros totales | Aproximadamente 6,71 millones (modelo acústico) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (síntesis por frase; los textos largos se dividen) |
| Tipos de cuantización | No disponible (distribución en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Koyori Model License 1.0 (código propio y LF-DDSP bajo Apache 2.0; documentación técnica bajo CC BY 4.0) |
| Formato de pesos | ONNX, más wheel de Python `koyori_tts-0.1.0rc5-py3-none-any.whl` y binario nativo C++ |
| Frecuencia de muestreo | 24 kHz, mono |
| Versión | 0.1.0rc5 |
| Plataformas | Windows x64 y Linux x86-64 (WSL), Python 3.12 64 bits, Node.js 24, AVX2 y FMA3 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El pipeline tiene tres etapas: Mecari estima la lectura (yomi) y el acento del texto japonés; el modelo acústico predice la duración de los fonemas y, cada 128 muestras, un valor de tono, 12 bandas de periodicidad y 257 valores de envolvente espectral; finalmente el vocoder LF-DDSP, implementado en C++, combina señal periódica y ruido para reconstruir la onda. El modelo acústico ronda los 6,71 millones de parámetros, un tamaño muy reducido que explica la velocidad en CPU.

El entrenamiento se realizó en dos fases: preentrenamiento con 7.647 frases de voz sintética en japonés y ajuste posterior con 100 grabaciones del corpus Tsukuyomi-chan Vol.1. La señal de supervisión combina tono, periodicidad y alineamiento extraídos de las grabaciones reales con el error espectral de la onda sintetizada. No se documenta el uso de RLHF ni DPO. La gestión de pausas está fijada por reglas: unos 120 ms en coma y unos 235 ms entre frases separadas por punto; los separadores de millares se tratan como parte de la lectura.

## Capacidades

- Síntesis de voz en japonés a 24 kHz mono a partir de texto plano.
- Análisis de lectura y acento: la API `analyze()` devuelve la lectura estimada de cada fragmento.
- Inferencia offline en CPU tras la primera descarga, con verificación de hash de los activos antes de cargarlos.
- API de Python (`Koyori.from_pretrained`, `save`, `synthesize`) y CLI (`koyori-tts`) para Windows y Linux.
- Reutilización de instancia para síntesis consecutivas y modo `--offline` / `local_files_only=True` sobre caché local.
- Control de pausas por puntuación (coma y punto) integrado en el pipeline.
- No dispone de clonación de voz, control emocional, salida multi-hablante ni soporte multilingüe: la voz es fija (Tsukuyomi-chan) y el idioma único es el japonés.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por ser un modelo puramente TTS.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones de escritorio: el modelo se integra como wheel de Python y sintetiza frases cortas en decenas de milisegundos en CPU, sin depender de servicios en la nube.
- Asistentes locales y automatización del hogar: al funcionar offline y con AVX2 en x86-64, puede ejecutarse en mini-PC o portátiles modestos para leer estados, recordatorios o alertas.
- Sistemas de megafonía y anuncios en instalaciones: la latencia de 22,48 ms de mediana permite encadenar avisos sin colas perceptibles, con pausas controladas por puntuación.
- Accesibilidad y lectura de contenidos en japonés: convierte artículos o mensajes en audio para usuarios con discapacidad visual, siempre que se respeten las condiciones de crédito al publicar el resultado.
- Integración en proyectos de electrónica y robótica: el binario nativo y la CLI facilitan incrustar la síntesis en dispositivos o prototipos, caso expresamente contemplado en las condiciones de uso sin obligación de crédito.
- Generación de audio para vídeos y publicaciones: útil para narraciones en japonés en contenido propio, con la obligación de indicar software, desarrollador y hablante en la descripción del vídeo o del post.
- Evaluación comparativa de motores TTS en CPU: el repositorio incluye scripts de benchmark (`tests/bench.py`, `tests/comparison.csv`) que permiten reproducir las mediciones frente a otros motores ONNX.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Ryzen 7 8840U con Windows, 16 frases, 96 ejecuciones tras calentamiento, inferencia a 3 hilos (el vocoder C++ es monohilo). El tiempo mide el procesado japonés, la comunicación con el worker de Mecari y la onda en memoria; excluye la carga del modelo y el guardado del WAV.

| TTS | Inferencia | Mediana | P95 | Ratio tiempo real |
|---|---|---:|---:|---:|
| Koyori-TTS Large | ONNX + C++ | 22,48 ms | 29,27 ms | 111,9x |
| tiny-voca-ja v4 | ONNX | 53,18 ms | 81,01 ms | 65,0x |
| Tiny Voca Tsukuyomi-chan | ONNX | 45,29 ms | 61,55 ms | 61,9x |

Medición aislada del wheel en el mismo equipo: mediana 26,62 ms, P95 35,11 ms, 95,3 veces el tiempo real. No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni de precisión de acento en la información disponible.

## Requisitos de hardware

- Inferencia en CPU x86-64 con AVX2 y FMA3; no requiere GPU.
- Repositorio de 0,1 GB, por lo que el espacio en disco y la memoria necesarios son muy reducidos (cifra exacta de RAM no disponible).
- Entorno verificado: Windows x64 y Ubuntu x86-64 en WSL, Python 3.12 de 64 bits y Node.js 24 en el PATH.
- Despliegue mediante el wheel de Python `koyori_tts` (API y CLI `koyori-tts`) y ONNX Runtime; el vocoder LF-DDSP se compila como binario nativo C++.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Rendimiento de referencia: mediana de 22,48 ms y P95 de 29,27 ms por frase en Ryzen 7 8840U, equivalente a 111,9 veces el tiempo real.
- No se documenta soporte para ARM, macOS ni aceleración por GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (mediana, mismo PC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koyori-TTS Large | ~6,71 M (acústico) | No aplica | 22,48 ms / 111,9x | Koyori Model License 1.0 | Hugging Face, wheel y binario |
| tiny-voca-ja v4 | No disponible | No aplica | 53,18 ms / 65,0x | No disponible | Hugging Face (ONNX) |
| Tiny Voca Tsukuyomi-chan | No disponible | No aplica | 45,29 ms / 61,9x | No disponible | Hugging Face (ONNX) |

Los tres son motores TTS japoneses ejecutables en CPU mediante ONNX; la diferencia medida está en la latencia, con Koyori-TTS Large aproximadamente dos veces más rápido que las alternativas en el mismo equipo.

## Limitaciones y advertencias

- La estimación de lectura y acento de Mecari presenta errores en nombres propios, cifras, préstamos lingüísticos y ensordecimiento de vocales.
- Los textos largos se dividen en fragmentos, lo que puede introducir pausas no naturales en la frontera de corte.
- Solo japonés y una única voz fija; no hay control de emoción, velocidad ni estilo.
- Riesgo de artefactos o ruido en la síntesis, según reconoce el propio autor al pedir informes de fragmentos poco inteligibles.
- Licencia condicionada: el modelo acústico se rige por Koyori Model License 1.0 y el uso del audio generado por las condiciones de Tsukuyomi-chan.
- Prohibiciones sobre el audio generado: criticar o atacar a personas, llamar a apoyar o rechazar posturas políticas, religiosas o ideológicas, publicar contenido sensible sin clasificación y redistribuir el audio de forma que permita a terceros reutilizar la voz.
- Obligación de crédito al publicar vídeos o piezas de audio (nombre del software, desarrollador y hablante visibles para el espectador) y en productos vendidos, en manual o documentación accesible al comprador.
- El uso comercial está permitido para personas y empresas, pero sujeto a las mismas prohibiciones.
- Proyecto no oficial: no cuenta con el respaldo de la titular del personaje, y el uso de su diseño o marca requiere la licencia de personaje correspondiente.
- Versión 0.1.0rc5, en fase candidata; la API y los activos pueden cambiar, y no hay garantías de soporte a largo plazo.
- Repositorio sin descargas ni valoraciones registradas en el momento de la consulta, lo que limita la evidencia externa de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yossy79/Koyori-TTS-Large
- Repositorio del proyecto (referenciado en la model card): https://huggingface.co/Yossy79/Koyori-TTS-Large
- Licencia del modelo: https://huggingface.co/Yossy79/Koyori-TTS-Large/blob/main/LICENSE-model.md
- Condiciones de uso del audio (NOTICE.md): https://huggingface.co/Yossy79/Koyori-TTS-Large/blob/main/NOTICE.md
- Corpus Tsukuyomi-chan: https://tyc.rei-yumesaki.net/material/corpus/
- Licencia de personaje Tsukuyomi-chan: https://tyc.rei-yumesaki.net/about/terms/
- Condiciones de la licencia de personaje (sección 3): https://tyc.rei-yumesaki.net/about/terms/#condition3
- Plantilla de crédito oficial: https://tyc.rei-yumesaki.net/wp-content/uploads/tsukuyomi-chan_credit_template1.html
- Foro de discusión del modelo: https://huggingface.co/Yossy79/Koyori-TTS-Large/discussions
- tiny-voca-ja v4: https://huggingface.co/gachimoto/tiny-voca-ja
- Tiny Voca Tsukuyomi-chan: https://huggingface.co/ayousanz/tiny-voca-ja-tsukuyomi-chan
- Node.js: https://nodejs.org/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
