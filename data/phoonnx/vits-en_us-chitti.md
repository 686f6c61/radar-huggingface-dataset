# Phoonnx/vits-en_us-chitti

## Resumen

vits-en_us-chitti es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original fue entrenado por swqg-messiah y proviene del repositorio kusaal_chitti_piper; Phoonnx lo ha adaptado al formato y a las convenciones de su ecosistema, de modo que puede ejecutarse tanto en Python como en el asistente OVOS. Su propósito es convertir texto en inglés estadounidense a audio inteligible con una voz concreta (chitti).

El modelo trabaja sobre fonemas espeak en alfabeto IPA como entrada, no sobre texto plano directo: la normalización y conversión a fonemas la realiza la librería scriptconv, que actúa como front-end. Esta separación implica que el modelo es ligero (el repositorio ocupa aproximadamente 0,1 GB) y está pensado para despliegues de bajo coste, como asistentes de voz locales o integraciones embebidas, más que para síntesis de alta fidelidad.

Su relevancia actual radica en que ofrece una voz TTS en inglés con licencia MIT y formato ONNX, lo que facilita su integración en pipelines sin dependencias de servicios en la nube. La información pública disponible es muy limitada: no se han publicado detalles sobre el dataset de entrenamiento, el número de parámetros ni resultados de benchmarks, por lo que esta ficha se limita a lo que la model card y los metadatos del repositorio declaran.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamaño del repositorio | 0,1 GB |
| Autor original | swqg-messiah |
| Empaquetado por | Phoonnx |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con múltiples pérdidas (reconstrucción, adversarial y de alineamiento monotónico). Este diseño permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado. El modelo concreto aquí empaquetado es una adaptación de la voz de swqg-messiah, originalmente publicada para el ecosistema Piper bajo el nombre kusaal_chitti_piper.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el idioma exacto de los datos originales (el nombre del repositorio upstream sugiere kusaal, aunque el modelo empaquetado declara en-US) ni sobre si se aplicaron técnicas de RLHF o ajuste fino adicional. La model card no documenta innovaciones técnicas específicas más allá de la propia arquitectura VITS y del uso de fonemas espeak como entrada.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en phoonnx).
- Integración con la librería phoonnx para Python y con el asistente OVOS a través del plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador mediante phoonnx.js, con demo en vivo disponible.
- Voz única (chitti); no se documentan capacidades de cambio de hablante, emoción o estilo.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al inglés estadounidense declarado.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra mediante el plugin ovos-tts-plugin-phoonnx y se selecciona en mycroft.conf, lo que permite dotar a un asistente doméstico de síntesis de voz sin depender de la nube.
- Síntesis en aplicaciones Python: con TTSModelManager se carga la voz y se genera un WAV directamente, adecuado para prototipos de lectura de texto o interfaces conversacionales.
- Síntesis en el navegador: phoonnx.js ejecuta voces VITS con entrada espeak o unicode, de modo que el modelo puede emplearse en demos web o aplicaciones cliente sin backend de TTS.
- Lectura de contenido en inglés: al aceptar texto normalizado por scriptconv, sirve para convertir artículos o notificaciones en audio en aplicaciones de accesibilidad.
- Integración en pipelines de agentes de voz: al ser un componente TTS ligero (0,1 GB), encaja como etapa final de un pipeline STT-LLM-TTS en entornos con recursos limitados.
- Pruebas y desarrollo de voces: al estar empaquetado en la colección VITS de Phoonnx, resulta útil para comparar voces y validar integraciones antes de desplegar una voz definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere un modelo muy ligero que probablemente cabe en CPU y en GPU de gama baja, pero no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño del artefacto es plausible, pero no se documenta.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS y phoonnx.js para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.
- Dependencia externa: espeak-ng (o el extra phoonnx[espeak] con el port espyak), cuyo rendimiento y calidad fonética condicionan la salida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parámetros que permitan una comparación cuantitativa fiable con otras voces VITS empaquetadas para phoonnx o con modelos TTS alternativos. La colección VITS de Phoonnx agrupa otras voces de la misma arquitectura, pero no se han proporcionado sus fichas ni métricas. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan parámetros, dataset, tokens de entrenamiento ni métricas de calidad, lo que dificulta evaluar su idoneidad en producción.
- Entrada restringida a fonemas espeak IPA: el texto debe pasar por scriptconv; un uso directo sin ese front-end producirá resultados incorrectos.
- Diferencias entre espeak-ng y espyak: la propia model card advierte de que algunos fonemas de espyak difieren de espeak-ng y la voz puede pronunciar mal ciertas palabras si se usa el port en lugar del binario original.
- Cobertura lingüística limitada al inglés estadounidense; no se declaran otros idiomas.
- Voz única sin control de prosodia, emoción o hablante.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí existe riesgo de pronunciación defectuosa o audio ininteligible ante entradas fuera de distribución.
- Licencia MIT declarada por el upstream, lo que en principio permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento originales, no documentada.
- El nombre del repositorio upstream (kusaal_chitti_piper) sugiere un posible origen multilingüe o de otro idioma que no queda aclarado en la documentación del paquete.
- Fecha de creación del repositorio (2026-11-14) posterior al momento habitual de consulta; conviene confirmar que los artefactos están disponibles y estables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-chitti
- Repositorio upstream: https://huggingface.co/swqg-messiah/kusaal_chitti_piper
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
