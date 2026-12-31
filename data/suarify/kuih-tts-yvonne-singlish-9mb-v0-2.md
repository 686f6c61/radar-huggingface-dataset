# Suarify/kuih-tts-yvonne-singlish-9mb-v0.2

## Resumen
Kuih TTS Yvonne v0.2 es un modelo de sintesis de voz (text-to-speech) en formato ONNX de 9,3 MB en cuantizacion int8, desarrollado por Suarify. Genera voz femenina en singlish (ingles de Singapur) a 24 kHz en mono y esta disenado para ejecutarse en CPU sin necesidad de GPU. El modelo deriva de un proceso de clonacion de voz sobre 2.000 lineas en singapore-english, filtradas mediante reconocimiento automatico del habla, seguido del entrenamiento de un modelo estudiante pequeno en dos fases (etapa de texto y etapa de audio).

Su relevancia radica en que ocupa menos de 10 MB y funciona en CPU, lo que lo hace viable para despliegues en el borde, sistemas embebidos o servicios con presupuesto de recursos muy limitado, ofreciendo ademas control de velocidad y tono en tiempo de sintesis. El modelo se publica bajo licencia Apache-2.0, sin requerir token ni acceso privado en Hugging Face.

La version v0.2 anade una segunda ronda adversarial que continua desde v0.1, con mejoras medibles en naturalidad (UTMOS22 de 3,38 frente a 3,27) y en tasa de error de caracteres (0,08 frente a 0,09) sobre un conjunto de 120 lineas no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo estudiante pequeno de TTS; no se detalla el tipo de red) |
| Parametros totales | no disponible (peso en disco de 9,3 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | int8 (ONNX); el modelo se distribuye en int8 de 9,3 MB |
| Idiomas soportados | en (singapore-english / singlish), ms |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna de la red neuronal, mas alla de que se trata de un modelo estudiante pequeno entrenado en dos etapas: una fase de texto y una fase de entrenamiento de sonido. El modelo se distribuye como grafo ONNX en int8 con una interfaz de entrada compuesta por `input_ids` (int64, forma [1,T], con identificadores del vocabulario v1.1 generados por el frontend), y tres controles escalares float32: `speed` (1 = normal, valores mayores aceleran), `pitch` (en semitonos, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas vivo).

El proceso de construccion parte de la clonacion de una voz de referencia sobre 2.000 lineas en singapore-english. Un filtro automatico mediante reconocimiento del habla descarto muestras de baja calidad antes de entrenar al modelo estudiante. La version v0.2 incorpora una segunda ronda adversarial que continua el entrenamiento desde v0.1, lo que se traduce en mejoras de naturalidad y reconocimiento medibles en el conjunto de evaluacion de 120 lineas no usadas en entrenamiento (UTMOS22 3,38 y error de caracteres mediano de 0,08, frente a 3,27 y 0,09 en v0.1). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Sintesis de voz femenina en singlish (ingles de Singapur) a 24 kHz en mono.
- Control de velocidad de habla en tiempo de sintesis mediante el parametro `speed`.
- Control de tono en semitonos mediante `pitch`.
- Control de la variacion tonal mediante `range`.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Entrada de texto en ingles de Singapur; soporte de lineas cortas en malayo y mandarin segun comprobaciones puntuales del autor (no entrenado ni evaluado para estos idiomas).
- Utilidades adicionales de segmentacion y fonemas de mandarin en el entorno de ejecucion (misaki 0.9.4 y herramientas de fonemas de mandarin).
- No se reportan capacidades de clonacion de voz en tiempo de ejecucion, tool calling ni razonamiento.

## Casos de uso
- Atencion al cliente automatizada en Singapur: el modelo puede leer respuestas de un bot en singlish con entonacion natural (control de tono y velocidad), ejecutandose en CPU en servidores de bajo coste sin GPU.
- Anuncios y avisos institucionales: generacion de mensajes pregrabados con acento local (por ejemplo, recordatorios de pago o confirmaciones de cita como los ejemplos de la model card) para lineas telefonicas o altavoces.
- Sistemas de megafonia en transporte publico: locuciones de trayectos y paradas (caso de la muestra "The bus from Bedok to Tampines...") en dispositivos embebidos con CPU y memoria reducida.
- Integracion en aplicaciones moviles o de borde sin GPU: con un peso int8 de 9,3 MB y ONNX Runtime, el modelo cabe en dispositivos de baja memoria y puede embeberse en apps nativas.
- Prototipado rapido de voces por linea de comandos: el flujo `python synth.py "texto" out.wav` permite generar audio en scripts de pruebas y pipelines de desarrollo sin infraestructura adicional.
- Educacion y divulgacion en singlish: generacion de material de aprendizaje de la variante local del ingles con pronunciacion consistente para listas de vocabulario o dialogos.
- Asistentes locales sin conexion: alertas y notificaciones habladas en entornos desconectados donde no hay conectividad para servicios TTS en la nube.

## Benchmarks y rendimiento

| Metrica | Yvonne v0.2 | Yvonne v0.1 | Audio de entrenamiento clonado (56 lineas) |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,38 | 3,27 | 3,86 |
| Error de caracteres por reconocimiento, mediana | 0,08 | 0,09 | 0,05 |

Evaluado sobre 120 lineas no usadas en entrenamiento. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU (no se indica requisito de VRAM).
- GPU recomendadas: no requiere GPU; el autor indica explicitamente que funciona en CPU.
- Compatibilidad con GPU de consumo: no relevante para el uso previsto.
- Tamanos: el artefacto int8 ocupa 9,3 MB en disco.
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime`), con utilidades `soundfile` y `numpy` para el manejo de audio, y `misaki==0.9.4` con herramientas de segmentacion y fonemas de mandarin para el frontend.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se han proporcionado modelos comparables en la informacion disponible. Como referencia interna de la propia familia, se incluye Yvonne v0.1:

| Modelo | Tamano | Formato | Idioma | UTMOS22 | Licencia |
|---|---|---|---|---|---|
| Yvonne v0.2 | 9,3 MB int8 | ONNX | Singlish (en), ms | 3,38 | Apache-2.0 |
| Yvonne v0.1 | no disponible | ONNX | Singlish (en), ms | 3,27 | Apache-2.0 |

## Limitaciones y advertencias
- Entrenado exclusivamente en singlish: no esta disenado ni evaluado para otros idiomas o variantes del ingles.
- Las lineas cortas en malayo y mandarin resultaron comprensibles en algunas comprobaciones puntuales de STT, pero no se entrenaron ni evaluaron formalmente para ellas.
- No soporta tamil.
- Algunas expresiones coloquiales pueden sintetizarse incorrectamente (el autor cita "wah siao" como ejemplo).
- La naturalidad (UTMOS22 3,38) queda por debajo del audio de entrenamiento clonado (3,86), lo que refleja una brecha de calidad frente a la referencia.
- No se documentan sesgos especificos del modelo en la informacion disponible.
- Riesgo de alucinacion en TTS (Perturbaciones de pronunciacion o prosodia): no cuantificado en la informacion disponible.
- Licencia Apache-2.0: uso comercial y no comercial permitido, salvo donde un licencia upstream declarada en el frontmatter del modelo aplique; los terminos completos y creditos estan en el repositorio GitHub de suarify/kuih-tts (LICENSE y NOTICE).
- El modelo y sus salidas se proporcionan AS IS sin garantia de ningun tipo; Suarify no ofrece cobertura de responsabilidad por ningun uso.
- El frente de model card no declara una licencia upstream distinta, pero conviene revisar NOTICE por dependencias de terceros (por ejemplo, misaki).

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.2/resolve/main/samples/01.wav (y sucesivas 02.wav a 10.wav en la misma carpeta)
- Paper: no disponible
- Blog: no disponible
- Demo: no disponible
