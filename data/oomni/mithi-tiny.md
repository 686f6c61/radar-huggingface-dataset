# Oomni/mithi-tiny

## Resumen

Mithi Tiny es un modelo de síntesis de voz (text-to-speech) de tamano muy reducido desarrollado por Oomni, disenado especificamente para ejecutarse en dispositivos con recursos limitados: telefonos moviles, portatiles, placas tipo Raspberry Pi y directamente en el navegador. Cubre 11 idiomas (hindi, ingles, bengali, gujarati, kannada, malayalam, marathi, odia, punjabi, tamil y telugu) con dos voces, Satvik (masculina) y Charvi (femenina), ambas capaces de hablar los 11 idiomas.

El modelo cuenta con 13,2 millones de parametros y unos pesos de solo 9,9 MB en formato safetensors comprimido (int8 e int4), lo que lo situa en la categoria de TTS on-device extremo. Genera audio mono a 24 kHz y esta publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en la combinacion de cobertura multilingue indic con un tamano que permite inferencia en CPU y en navegador sin enviar texto a servidores externos, un requisito habitual en aplicaciones de accesibilidad, asistentes locales y despliegues con privacidad estricta. El propio autor reconoce que prioriza el tamano sobre la naturalidad, y remite a sus hermanos mayores (Mithi v1 Edge y Mithi v2 Flash) para casos donde la calidad expresiva sea critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de Maya2-native y Kokoro-82M) |
| Parametros totales | 13,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa texto frase a frase) |
| Tipos de cuantizacion | int8 e int4 (pesos comprimidos en safetensors) |
| Idiomas soportados | hi, en, bn, gu, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors comprimido; exportacion ONNX para navegador |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que el modelo se construyo integrando componentes de codigo abierto: Maya2-native (Apache-2.0) de Maya Research como base, Kokoro-82M (Apache-2.0) como referencia de sintesis, indic-bert (MIT) de AI4Bharat para el procesamiento linguistico de las lenguas indic, el normalizador de texto de Maya y la libreria misaki junto con espeak-ng para la fonemizacion.

No se especifica el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato operativo relevante es que el texto largo se procesa automaticamente frase a frase, de forma que cada frase se sintetiza sin contexto de las anteriores.

## Capacidades

- Sintesis de voz en 11 idiomas: hindi, ingles, bengali, gujarati, kannada, malayalam, marathi, odia, punjabi, tamil y telugu.
- Dos voces integradas (Satvik masculina y Charvi femenina), ambas multilingues y disponibles para los 11 idiomas.
- Salida de audio mono a 24 kHz en formato WAV.
- Procesamiento automatico de texto largo mediante segmentacion por frases.
- Normalizacion de texto para numeros, fechas, moneda y URLs (limitada a la cobertura del normalizador).
- Inferencia en CPU con control explicito del numero de hilos (`--threads`).
- Ejecucion en navegador mediante los ficheros ONNX incluidos, sin envio de texto a servidores.
- Interfaz de linea de comandos y API de Python (`Mithi().synthesize(...)`).
- No soporta tool calling, function calling, agentes, vision ni audio de entrada; es exclusivamente text-to-speech.

## Casos de uso

- Lectura por voz en aplicaciones moviles sin conexion: el modelo cabe en menos de 10 MB y se ejecuta en CPU, por lo que puede integrarse en apps Android o iOS para leer notificaciones, articulos o mensajes en cualquiera de los 11 idiomas sin depender de la nube.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla local que sintetice contenido en hindi, tamil o telugu con latencia baja y sin coste por peticion, manteniendo la privacidad del texto leido.
- Asistentes de voz embebidos en dispositivos IoT: placas tipo Raspberry Pi pueden generar respuestas habladas en tiempo real para altavoces inteligentes, electrodomesticos o terminales de punto de venta en zonas con conectividad limitada.
- Demos y prototipos en navegador: los ficheros ONNX permiten crear interfaces web que sinteticen voz en el cliente, utiles para pruebas de producto, tutoriales interactivos o herramientas educativas sin backend.
- Generacion de avisos y locuciones automatizadas: sistemas de megafonia, transporte publico o alertas sanitarias que necesiten anuncios en varios idiomas indic con una voz consistente y un coste de computo minimo.
- Investigacion en TTS de bajos recursos: como modelo de referencia de 13,2 M de parametros para experimentos de destilacion, cuantizacion o comparativas de eficiencia frente a modelos mayores.
- Preprocesado de datos y aumento de corpus: generacion masiva de audio sintetico en lenguas indic para entrenar otros sistemas (ASR, traduccion) donde la naturalidad no sea el factor limitante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe evaluacion automatica ni estudio de escucha humana (MOS) publicado.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cualquier cuantizacion; los pesos ocupan 9,9 MB en int8/int4.
- GPU recomendadas: no requiere GPU; funciona en cualquier GPU moderna si esta disponible (se usa automaticamente cuando existe).
- CPU: ejecucion comoda en CPU de portatil, Raspberry Pi y telefonos; se recomienda fijar `--threads` para evitar contencion en maquinas con muchos nucleos.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en hardware integrado.
- Opciones de despliegue: script `run.py` incluido (CLI y API Python), exportacion ONNX para navegador, dependencias via pip (`torch>=2.4`, `transformers>=5.0`, `safetensors`, `misaki`, `espeakng-loader`, `phonemizer-fork`, `spacy`, `num2words`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Licencia | Despliegue |
|---|---|---|---|---|---|
| Mithi Tiny (Oomni) | 13,2 M | 11 (indic + en) | 2 | Apache-2.0 | CPU, navegador (ONNX) |
| Mithi v1 Edge (Oomni) | no disponible | no disponible | mas de 2 | no disponible | no disponible |
| Mithi v2 Flash (Oomni) | no disponible | no disponible | mas de 2 | no disponible | no disponible |
| Kokoro-82M (hexgrad) | 82 M | principalmente en | multiples | Apache-2.0 | CPU/GPU |

La comparativa con Kokoro-82M es pertinente porque Mithi Tiny se construyo sobre componentes de ese proyecto; Mithi Tiny sacrifica parametros (13,2 M frente a 82 M) y naturalidad a cambio de cobertura de 11 lenguas indic y un tamano apto para navegador. Los datos de Mithi v1 Edge y v2 Flash no estan disponibles en la informacion proporcionada mas alla de que ofrecen mas voces y mayor naturalidad.

## Limitaciones y advertencias

- Modelo muy pequeno: sacrifica naturalidad frente a los modelos mayores de la familia Mithi; la entonacion y la emocion son mas planas que en habla humana.
- Solo dos voces (Satvik y Charvi); no hay control de estilo, velocidad ni emocion documentado.
- Pronunciacion imperfecta en nombres poco frecuentes y prestamos linguisticos.
- La lectura de numeros, fechas, moneda y URLs depende de la cobertura del normalizador de texto; puede fallar en formatos no contemplados.
- El texto largo se sintetiza frase a frase sin contexto entre frases, lo que puede producir inconsistencias de prosodia en parrafos extensos.
- Sin evaluacion publicada: no hay MOS ni metricas automaticas que respalden la calidad; cualquier decision de produccion deberia acompanarse de una evaluacion propia.
- Riesgo de alucinacion acustica y artefactos en entradas anomalas o muy cortas, inherente a los modelos TTS pequenos.
- Sesgos: no documentados; al entrenarse sobre corpus de codigo abierto puede heredar sesgos de pronunciacion y de representacion de voces.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar la licencia y los creditos de los componentes upstream (Maya2-native, Kokoro-82M, indic-bert, misaki, espeak-ng) en cualquier redistribucion.
- No apta para clonacion de voz ni para personalizacion de timbre con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oomni/mithi-tiny
- Demo en navegador: https://huggingface.co/spaces/Oomni/mithi-tiny-demo
- Mithi v1 Edge: https://huggingface.co/Oomni/mithi-v1-edge
- Mithi v2 Flash: https://huggingface.co/Oomni/mithi-v2-flash
- Maya2-native: https://huggingface.co/maya-research/maya2-native
- Kokoro (repositorio): https://github.com/hexgrad/kokoro
- indic-bert: https://huggingface.co/ai4bharat/indic-bert
- misaki: https://github.com/hexgrad/misaki
