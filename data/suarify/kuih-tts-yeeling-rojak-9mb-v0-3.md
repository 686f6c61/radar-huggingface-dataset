# Suarify/kuih-tts-yeeling-rojak-9mb-v0.3

## Resumen

kuih-tts-yeeling-rojak-9mb-v0.3 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify que genera audio a 24 kHz en un único hilo de CPU, con un tamaño de apenas 9,27 MB en formato ONNX cuantizado a int8. Deriva de la voz "Crystal" de la versión v0.2 y está entrenado sobre grabaciones reales de esa voz, incorporando controles de tono (pitch y range) directamente dentro del grafo ONNX.

El modelo está orientado a la síntesis de habla en contextos multilingües de código mezclado (rojak) que combinan inglés, malayo (BM) y chino (ZH), lo que lo hace relevante para aplicaciones de atención al cliente y asistentes conversacionales en Malasia y el sudeste asiático. Su reducido tamaño y su rendimiento de aproximadamente 18-27x tiempo real en una sola CPU lo convierten en una opción viable para despliegue en edge y entornos con recursos limitados.

La versión v0.3 mantiene la misma voz que v0.2 (el pitch 0 y range 1 producen una salida idéntica) pero añade controles de entonación: un pitch por defecto de +1 semitono, un rango de movimiento de pitch y un control de velocidad, todos ellos expuestos como entradas del grafo ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal sobre vocabulario Kokoro v1.1, exportado a ONNX con controles de tono en el grafo |
| Parametros totales | No disponible (tamaño del artefacto ONNX int8: 9,27 MB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Inglés, malayo (BM), chino (ZH); código mezclado (rojak) EN/BM/ZH |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo es un sistema de síntesis de voz neuronal que consume identificadores derivados del vocabulario de Kokoro v1.1 tras pasar por una "capa local", y produce audio mono a 24 kHz. La salida pasa por una "sound stage" entrenada con grabaciones reales de la voz Crystal. Las entradas del grafo ONNX son `input_ids` (int64, forma [1,T]), `speed` (float32, [1]), `pitch` (float32, [1]) y `range` (float32, [1]).

Una innovación destacable es que el pitch se aplica antes de la sound stage, de modo que la voz se renderiza directamente al nuevo pitch en lugar de aplicar un efecto de desplazamiento tonal posterior; los sonidos no sonoros no se ven afectados. La v0.3 añade además el control `range` (1 = normal, 0,5 = más plano y calmado, 1,5 = más vivo) y mantiene el pitch por defecto en +1 semitono. No se han publicado detallados sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en audio mono a 24 kHz.
- Manejo de código mezclado (rojak) inglés, malayo y chino, con frases que alternan idiomas dentro de una misma oración.
- Control de velocidad (speed) y de entonación (pitch y range) mediante entradas del grafo ONNX.
- Aplicación del pitch antes de la sound stage, sin efecto de pitch-shift sobre sonidos no sonoros.
- Reproducción de 10 frases de ejemplo incluidas en la carpeta `samples/`.
- Inferencia eficiente en CPU (aproximadamente 18-27x tiempo real en un único hilo).
- No se ha documentado soporte de tool calling, capacidades de agentes, visión ni audio de entrada.

## Casos de uso

- Atención al cliente en Malasia: el modelo puede generar respuestas habladas en conversaciones que mezclan inglés, malayo y chino, algo habitual en el servicio al cliente del sudeste asiático, usando el control de speed para ajustar la cadencia.
- Asistentes de voz embebidos en dispositivos: con 9,27 MB en ONNX int8 y 18-27x tiempo real en una sola CPU, puede desplegarse en routers, altavoces inteligentes o terminales de punto de venta sin GPU.
- Sistemas de megafonía y anuncios en comercios: síntesis de mensajes multilingües con pitch y range ajustables para adaptar la entonación al contexto (calma frente a energía).
- Audiolibros y locución automatizada: generación de narraciones con control fino de pitch y velocidad a partir de texto plano, usando el pipeline de `synth.py`.
- Prototipado de agentes conversacionales: integración como módulo TTS en pipelines de voz (ASR + LLM + TTS) donde el tamaño reducido permite iterar rápidamente en local.
- Generación de muestras de audio para pruebas de calidad: la carpeta `samples/` permite validar la voz Crystal en 10 frases de referencia antes de integrar el modelo en producción.
- Localización de contenido educativo: lectura en voz alta de material didáctico en entornos donde los estudiantes alternan inglés, malayo y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es el throughput aproximado de 18-27x tiempo real en un único hilo de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (el modelo se ejecuta en CPU con ONNX Runtime; el artefacto ocupa 9,27 MB).
- GPU recomendadas: no disponible; el modelo está diseñado para ejecución en CPU.
- Cabe en cualquier consumer GPU y en CPU convencional: 9,27 MB int8 cabe en prácticamente cualquier dispositivo con memoria suficiente para ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (`pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin`) y el script `synth.py` incluido en el repositorio GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: aproximadamente 18-27x tiempo real en un único hilo de CPU. La latencia exacta por frase no se ha documentado.

## Comparativa con modelos similares

No se proporciona información sobre modelos comparables en la documentación disponible. Este modelo se distingue por su tamaño extremadamente reducido (9,27 MB int8) y su especialización en código mezclado EN/BM/ZH con la voz Crystal, pero no hay datos de benchmarks ni de otros TTS de dimensiones o idiomas similares en la información suministrada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kuih-tts-yeeling-rojak-9mb-v0.3 | No disponible (9,27 MB int8) | No disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado; al estar entrenado con grabaciones de una única voz (Crystal), el modelo no cubre diversidad de voces ni de acentos fuera de los idiomas soportados.
- Riesgo de alucinación: no se ha documentado, pero como cualquier TTS puede producir artefactos o pronunciaciones incorrectas en texto fuera de distribución.
- Limitación de idioma: solo se documenta soporte para inglés, malayo y chino en contexto rojak; no se garantiza calidad en otros idiomas.
- El pitch debe mantenerse dentro de aproximadamente ±4 semitonos para conservar la voz Crystal-like; fuera de ese rango la calidad se degrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial y no comercial, pero existen licencias upstream declaradas (CC BY-SA 4.0 para léxicos de Wiktionary y Hokkien, CC BY 4.0 para fuentes de cantonés) cuyos términos completos están en `LICENSE` y `NOTICE` del repositorio GitHub de suarify/kuih-tts. Es necesario revisar esas restricciones antes de uso comercial.
- Dependencias específicas: requiere `misaki==0.9.4`, `jieba` y `pypinyin` para el procesamiento de texto; versiones distintas pueden romper el pipeline.
- Repo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.3
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.3/resolve/main/samples/L1.wav (y el resto de archivos L1, M2, N1-N5, X2, X6, Z1 en la carpeta `samples/`)
