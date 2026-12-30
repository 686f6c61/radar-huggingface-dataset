# NikitHamal/sakhiya-2-femto

## Resumen

Sakhiya 2 Femto es el modelo de sintesis de voz (text-to-speech) en nepalí mas pequeno de la familia Sakhiya, desarrollado por Nikit Hamal. Emplea una arquitectura de encoder-decoder neuronal minima combinada con el sintetizador acustico source-filter LayaSF, y genera audio mono a 24 kHz con solo 36K parametros (57 KB en ONNX INT8 y 55 KB en GGUF Q8_0). Su propuesta es llevar TTS en nepalí a entornos con recursos extremadamente limitados: navegador web, movil o CPU convencional.

El modelo se distribuye en formato ONNX (dos grafos: encoder de fonemas y prosodia, y decoder de parametros acusticos) y en un paquete GGUF cuantizado en Q8_0, acompanados de un `config.json` con la tabla de simbolos foneticos y los parametros DSP del sintetizador. En la evaluacion publicada por el autor sobre 32 prompts en nepalí obtiene un WER de 21,33 % y un CER de 5,24 %, con un factor de tiempo real de 0,098x ejecutando en CPU con ONNX Runtime.

Es relevante por su tamano (decenas de kilobytes), su factor de tiempo real muy por debajo de 1x en CPU y su integracion directa en el SDK web del proyecto, lo que permite sintesis en el navegador sin backend. La contrapartida es una licencia restrictiva (solo uso no comercial) y un alcance limitado a un unico idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador acustico source-filter (LayaSF) |
| Parametros totales | 36K (37.478 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; longitud de entrada limitada por prompt de texto) |
| Tipos de cuantizacion | INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v2.0 (solo uso no comercial) |
| Formato de pesos | ONNX (encoder y decoder separados) y GGUF (Q8_0) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Tamano de pesos | 57 KB (ONNX INT8) / 55 KB (GGUF Q8_0) |
| Libreria | ONNX |

## Arquitectura y entrenamiento

La arquitectura es un encoder-decoder neuronal minimo emparejado con LayaSF, un sintetizador acustico de tipo source-filter. El encoder (`laya_enc.int8.onnx`, 21 KB) convierte la secuencia de fonemas y la informacion de prosodia en una representacion intermedia; el decoder (`laya_dec.int8.onnx`, 35 KB) produce los parametros acusticos que alimenta el sintetizador source-filter para generar la forma de onda final a 24 kHz en mono. La tabla de simbolos foneticos y los parametros DSP del sintetizador se definen en `config.json`, y la implementacion de referencia del sintetizador (`docs/laya_sf.js`) esta en el repositorio del proyecto.

No se ha publicado informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF/DPO ni detalles especificos del proceso de cuantizacion en la model card. Tampoco se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en nepalí a partir de texto devanagari.
- Generacion de audio mono a 24 kHz.
- Ejecucion en CPU con ONNX Runtime (factor de tiempo real de 0,098x) y en el navegador mediante el SDK web del proyecto.
- Integracion server-side mediante los dos grafos ONNX y el `config.json`.
- Control de prosodia y fonemas a traves de la tabla de simbolos y los parametros source-filter del `config.json`.
- Capacidad multilingue: no; el modelo solo soporta nepalí.
- Tool calling, agentes, razonamiento, vision o audio de entrada: no aplica a este modelo.

## Casos de uso

- Lectura de avisos y alertas en nepalí en aplicaciones de bajo ancho de banda: el modelo pesa decenas de KB, por lo que el audio puede generarse en cliente sin descargar paquetes de voz de varios MB.
- Integracion en interfaz de navegador para accesibilidad: el SDK `sakhiya.js` permite llamar a `Sakhiya.load({ model: "sakhiya-2-femto" })` y reproducir texto con `voice.play(...)` directamente en el navegador.
- Servicios offline en CPU en zonas con infraestructura limitada: con un factor de tiempo real de 0,098x en CPU, un nucleo convencional puede sintetizar audio varias veces mas rapido que la duracion del audio generado.
- Prototipos de asistentes de voz en nepalí en entornos IoT o embebidos: el tamano de 55-57 KB permite incluirlo en imagenes de firmware o firmware de lectura de pantalla.
- Educacion y lectura asistida de contenidos en nepalí: el CER del 5,24 % en la evaluacion de 32 prompts indica inteligibilidad aceptable para contenidos educativos, con revision humana previa por el WER del 21,33 %.
- Investigacion comparativa en TTS de bajos recursos: sirve como linea base extremadamente pequena frente a modelos TTS neuronales de varios millones de parametros.
- Pruebas de concepto de sintesis en navegador para desarrolladores evaluando el SDK Sakhiya antes de escalar a otros modelos de la misma familia.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Closed-loop WER | 21,33 % | Benchmark de 32 prompts en nepalí |
| Closed-loop CER | 5,24 % | Benchmark de 32 prompts en nepalí |
| CPU Real-Time Factor (ONNX) | 0,098x | Inferencia en CPU con ONNX Runtime |
| Muestreo | 24.000 Hz mono | — |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo pesa 57 KB en ONNX INT8 y 55 KB en GGUF Q8_0, por lo que cabe en memoria RAM ordinary o incluso en cache de CPU.
- GPU recomendadas: no es necesario GPU; el autor reporta factor de tiempo real de 0,098x en CPU con ONNX Runtime.
- GPU de consumo: cabe en cualquier GPU o incluso ejecuta en CPU; no hay requisitos especificos documentados.
- Despliegue: ONNX Runtime (grafos `laya_enc.int8.onnx` y `laya_dec.int8.onnx` + `config.json`), GGUF Q8_0 (`model.q8_0.gguf`), SDK web del proyecto (https://nikithamal.github.io/Sakhiya/sakhiya.js). No se documenta soporte especifico de vLLM, TGI ni llama.cpp en la model card.
- Latencia y throughput: un factor de tiempo real de 0,098x en CPU significa que la sintesis es aproximadamente 10 veces mas rapida que la duracion del audio generado en el entorno de prueba del autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Los datos de referencia de Sakhiya 2 Femto son: 36K parametros, 57 KB ONNX / 55 KB GGUF, 24 kHz mono, unico idioma (nepalí) y licencia no comercial.

## Limitaciones y advertencias

- La licencia Sakhiya Preview Model License v2.0 restringe el uso a fines no comerciales (personal, educativo e investigacion) y exige atribucion ("Voice by Sakhiya" + enlace al repositorio).
- Prohibido redistribuir pesos modificados, entrenar otros modelos de voz con las salidas o los pesos, y suplantar identidades.
- Riesgo de alucinacion y errores de pronunciacion: el WER del 21,33 % en el benchmark de 32 prompts indica que una parte significativa de las palabras puede presentar errores, por lo que conviene validar el audio antes de uso en produccion.
- Soporte limitado a un unico idioma: no admite otros idiomas distintos del nepalí ni mezcla de idiomas.
- El benchmark publicado es pequeno (32 prompts), por lo que las metricas pueden no ser representativas en dominios fuera del conjunto de evaluacion.
- Sesgos: no se documentan sesgos especificos, pero el sesgo de voz y prosodia puede derivar de un corpus de entrenamiento no descrito.
- No se documentan limitaciones de longitud de entrada mas alla de las derivadas del disenador del encoder; los prompts muy largos pueden requerir segmentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-femto
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guia de integracion: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
