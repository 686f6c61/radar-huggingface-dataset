# Suarify/kucing-tts-omar-0.1

## Resumen

Kucing TTS — Omar es un modelo de síntesis de voz (text-to-speech) en malayo que reproduce una voz masculina clonada a partir de la voz Otis de Kitten TTS 2. Lo desarrolla Suarify como modelo independiente y no está afiliado ni respaldado por los autores de Kitten TTS. El único material tomado de Kitten TTS es un audio de referencia sintetizado a partir de su vector de voz pico-en Otis (licencia Apache-2.0); no se incluyen pesos, código ni vectores de voz de Kitten.

El modelo se distribuye en formato ONNX cuantizado y se consume mediante la librería `kucing`, con una API mínima de una sola llamada que devuelve audio a partir de texto. Está orientado a un único idioma (malayo, código `ms`) y a una única voz (Omar), por lo que su alcance es deliberadamente estrecho: no es un modelo multilingüe ni multi-hablante.

Su relevancia es acotada pero concreta: cubre la síntesis de voz en malayo, un idioma con poca cobertura en el ecosistema TTS abierto, con licencia Apache-2.0 y un formato de despliegue ligero. El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere un artefacto de tamaño reducido, aunque el dato exacto de parámetros no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `style_text_to_speech_2` en Hugging Face) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (variante cuantizada) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo más allá de la etiqueta `style_text_to_speech_2` que aparece en Hugging Face, que sugiere una arquitectura de TTS con control de estilo. Tampoco se documentan el número de parámetros, la composición del dataset de entrenamiento, el volumen de datos ni si hubo etapas de ajuste fino con preferencias humanas.

Lo que sí se explicita es el proceso de construcción de la voz: Omar es una clonación de voz masculina en malayo orientada hacia la voz Otis de Kitten TTS 2, usando como referencia un audio sintetizado a partir del vector de voz pico-en Otis. La model card insiste en que no se han incluido pesos, código ni vectores de voz de Kitten TTS, lo que acota las implicaciones de licencia derivadas de esa referencia.

## Capacidades

- Síntesis de voz a partir de texto en malayo, con una voz masculina concreta (Omar).
- Control de estilo implícito en la familia `style_text_to_speech_2` (no se detallan los parámetros de estilo disponibles).
- Ejecución en ONNX cuantizado, apta para inferencia en CPU y entornos sin GPU dedicada.
- Integración mediante la librería `kucing` con una API de una sola función.
- Demo en navegador disponible en un Space de Hugging Face.
- No se documentan capacidades de clonación de voz arbitraria, multihablante, multilingüe, tool calling ni razonamiento multi-paso.

## Casos de uso

- Lectura de contenido en malayo: convertir artículos, avisos o documentación a audio con una voz masculina consistente, aprovechando el formato ONNX cuantizado para desplegar en servidores modestos.
- Asistentes de voz para aplicaciones locales: integrar la síntesis en apps de escritorio o móviles que necesiten respuestas habladas en malayo sin depender de servicios en la nube.
- Accesibilidad: generar versiones en audio de interfaces y textos para usuarios con discapacidad visual en entornos de habla malaya.
- Pruebas de concepto de TTS en malayo: usar el modelo como base para evaluar la calidad de síntesis antes de invertir en un sistema propietario, con la ventaja de la licencia Apache-2.0.
- Generación de avisos pregrabados: producir mensajes de voz para sistemas de megafonía, atención telefónica básica o notificaciones internas donde la variedad de voces no es crítica.
- Investigación en clonación de voz: servir como ejemplo reproducible de clonación de una voz de referencia con licencia permisiva, útil para estudiar metodologías de TTS con control de estilo.

## Benchmarks y rendimiento

La model card reporta una evaluación con Whisper large-v3 sobre 40 frases reservadas:

| Metrica | Omar | Objetivo (teacher) |
|---|---|---|
| CER medio | 16.78% | 12.01% |
| CER mediana | 12.60% | 4.13% |

El autor advierte que ASR transcribe con menos fiabilidad tonos masculinos graves y recomienda la escucha humana como criterio principal de calidad. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de un artefacto ONNX cuantizado y un repositorio de 0.0 GB, se espera un consumo muy bajo, apto para CPU.
- GPU recomendadas: no se especifican; por el tamaño del artefacto, no requiere GPU dedicada.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo e incluso en inferencia solo CPU, aunque no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime a través de la librería `kucing`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Voces | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kucing TTS — Omar | Malayo (`ms`) | 1 (Omar) | ONNX cuantizado | Apache-2.0 | Voz clonada hacia Otis de Kitten TTS 2 |
| Kitten TTS 2 (pico-en Otis) | Inglés | 1 (Otis) | no disponible en esta ficha | Apache-2.0 | Fuente del vector de voz de referencia |
| Alternativas TTS multilingües abiertas | Múltiples | Múltiples | variable | variable | No se dispone de datos concretos en la información proporcionada |

La comparación con alternativas de la misma categoría (TTS abierto en malayo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Una sola voz y un solo idioma: no admite cambio de hablante ni síntesis en otras lenguas.
- Calidad medida por CER claramente por debajo del objetivo teacher (16.78% frente a 12.01% de media), lo que indica margen de mejora en inteligibilidad.
- La evaluación con ASR puede penalizar tonos masculinos graves; conviene validar con escucha humana antes de producción.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos en textos atípicos, nombres propios o préstamos léxicos.
- Posicionamiento independiente: no es un producto oficial de Kitten TTS y no cuenta con su respaldo; la referencia a Otis es solo un audio sintetizado.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar que la voz clonada no vulnere derechos de terceros en su jurisdicción.
- Sin datos publicados sobre sesgos demográficos, robustez ante ruido en la entrada o comportamiento con textos largos.
- No se documentan límites de longitud de texto de entrada ni estrategias de chunking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-omar-0.1
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
