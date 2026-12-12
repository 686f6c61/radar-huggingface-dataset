# Suarify/kucing-tts-eda-0.2

## Resumen

Kucing TTS Eda es un modelo de síntesis de voz (text-to-speech) compacto y especializado en malayo, desarrollado por Suarify como parte de la serie Kucing TTS. Se distribuye como un único archivo ONNX cuantizado de 8,46 MB que integra un decodificador source-filter entrenado sobre habla en malayo, junto con un front-end de conversión grafema-fonema (G2P) basado en reglas. Su propuesta principal es la eficiencia extrema: funciona en un navegador mediante WebGPU o WASM, o en un único hilo de CPU en Node.js y Python, sin necesidad de GPU dedicada.

El modelo representa la voz "Eda", descrita por el autor como una voz femenina suave y cálida. No es un modelo de lenguaje generativo sino un sistema TTS acústico de pequeño tamaño (unos 7,9 millones de pesos int8), lo que lo sitúa en una categoría muy distinta a los grandes modelos multimodales: aquí la relevancia está en el despliegue ligero, la latencia baja y la portabilidad, no en el razonamiento o el contexto.

Es relevante para desarrolladores que necesiten TTS en malayo en entornos con recursos limitados (dispositivos de borde, navegador, servidores sin GPU) y que acepten una calidad por debajo de la de estudio. La licencia Apache 2.0 facilita su integración comercial, aunque el autor advierte que la calidad no está verificada mediante métricas objetivas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto con front-end G2P basado en reglas; exportado a ONNX |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS por fragmentos; el texto largo se divide en chunks) |
| Tipos de cuantizacion | Int8 para pesos, fp16 para constantes; bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.461.467 bytes / 8,46 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de decodificador source-filter, un enfoque clásico de síntesis de voz que modela por separado la fuente glotal y el filtro del tracto vocal, en lugar de un transformer autorregresivo o un modelo de difusión. El front-end de texto es un G2P basado en reglas específico para malayo, desarrollado por el propio proyecto, que convierte grafemas en fonemas sin depender de un lexicón aprendido. Los pesos están cuantizados a int8 y las constantes a fp16, y el grafo incluye bases DFT generadas, lo que explica el reducido tamaño del artefacto.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino preferencial (no aplicable en un TTS). Tampoco se especifica la voz profesor o el objetivo de entrenamiento para este hablante. La versión 0.2 introduce un grafo compatible con WebGPU (sin operaciones float64 y con límites de slice int64 acotados), manteniendo los pesos sin cambios respecto a 0.1.

## Capacidades

- Síntesis de voz a partir de texto en malayo, con salida en float32 a 24 kHz.
- Ejecución en navegador mediante WebGPU o WASM, y en Node.js o Python sobre un único hilo de CPU.
- Integración mediante API Python (`Kucing.from_pretrained`) y paquete JavaScript (`@suarify/kucing-tts`, función `speak`).
- Gestión de texto largo mediante fragmentación automática en chunks.
- Voz femenina con timbre suave y cálido (voz "Eda" de la serie Kucing TTS).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de contenido en malayo en el navegador: el modelo se ejecuta vía WebGPU o WASM sin backend, lo que permite añadir narración a aplicaciones web educativas o de accesibilidad sin infraestructura de servidor.
- Asistentes de voz en dispositivos de borde: al correr en un solo hilo de CPU en Node.js o Python, encaja en Raspberry Pi, routers o entornos embebidos donde no hay GPU.
- Generación de audiolibros o podcasts en malayo por lotes: el rendimiento de aproximadamente 24x tiempo real en una CPU permite procesar horas de texto en minutos.
- Pruebas de accesibilidad y prototipado rápido: el tamaño de 8,46 MB y la licencia Apache 2.0 facilitan incluirlo en demos y validar flujos de voz antes de invertir en un TTS de mayor calidad.
- Localización de interfaces y notificaciones: frases cortas en malayo (saludos, avisos, confirmaciones) con latencia baja en cliente.
- Sistemas de megafonía o kioscos con recursos limitados: la inferencia en CPU y el bajo consumo de memoria permiten desplegarlo en hardware modesto sin aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks objetivos (CER, UTMOS ni pruebas de escucha humana) en la información disponible. El autor indica explícitamente que la calidad debe considerarse no verificada. Solo se documentan métricas de velocidad:

| Metrica | Valor |
|---|---|
| Velocidad en CPU (1 hilo, ONNX Runtime) | Aproximadamente 24x tiempo real |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real |
| CER | No medido / no publicado |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |

Las cifras de velocidad se midieron sobre la voz Elena, no de forma específica para Eda.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU. El archivo ONNX ocupa 8,46 MB, por lo que la memoria necesaria es mínima (del orden de decenas de MB incluyendo runtime).
- GPU recomendadas: no aplica; opcionalmente WebGPU en navegador para acelerar.
- Compatibilidad con GPU de consumo: irrelevante, ya que el diseño es para CPU y navegador.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador con WebGPU o WASM, paquete `@suarify/kucing-tts` y API `kucing` en Python.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en WASM en navegador (medido sobre otra voz de la serie).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, se trata de un TTS de muy bajo tamaño (8,46 MB, 7,9 M de parámetros) orientado a malayo y a despliegue en CPU/navegador, una categoría distinta a la de los TTS neuronales de gran tamaño basados en transformers o difusión, que requieren GPU y ofrecen mayor calidad. No se han encontrado alternativas comparables documentadas en la información disponible.

## Limitaciones y advertencias

- Calidad no verificada: no hay CER, UTMOS ni prueba de escucha humana publicados; el autor recomienda escuchar antes de desplegar.
- No es calidad de estudio: el propio autor lo califica como no studio quality.
- Pronunciación de nombres, acrónimos y préstamos del inglés potencialmente incorrecta debido al G2P basado en reglas.
- Sin puntuación publicada de code-switching (mezcla de idiomas).
- El texto largo se fragmenta en chunks, lo que puede alterar el ritmo y la prosodia.
- Solo soporta malayo; no hay capacidades multilingües.
- Riesgo de sesgos: no documentados en la model card; al ser un TTS, el riesgo principal es de representación de voces y pronunciación, no de alucinación de contenido.
- Licencia Apache 2.0 permite uso comercial, pero se debe indicar que la voz es sintética al usarla.
- Modelo independiente de Suarify, no afiliado ni respaldado por los autores de Kitten TTS; consultar el archivo `NOTICE` para créditos de modelo base y datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-eda-0.2
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-web
