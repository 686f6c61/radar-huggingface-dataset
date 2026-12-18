# Suarify/kecil-tts-1m-nicole

## Resumen

kecil-tts-1m-nicole es un modelo de texto a voz (TTS) en bahasa melayu (malasio) con voz femenina, desarrollado por Suarify, que ocupa menos de 1 MB en su variante cuantizada. Se trata de un modelo estudiante destilado de la voz Nicole, compuesto por un modelo acustico transformer diminuto de tipo Chotu y un vocoder armonico source-filter, todo empaquetado en un unico grafo ONNX int8. Su diseno prioriza el tamano minimo y la ejecucion local: funciona en un solo hilo de CPU con onnxruntime en Python, sin enviar datos fuera del dispositivo.

El modelo tiene 690.342 parametros (495.684 acusticos y 194.658 del vocoder), genera audio mono a 24 kHz y acepta como entradas `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`). Es relevante ahora porque demuestra que es posible ofrecer sintesis de voz en malayo en entornos con recursos extremadamente limitados (navegador via transformers.js, movil, dispositivos embebidos), aunque con una calidad de reconocimiento claramente inferior a la del profesor de tamano completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acustico diminuto (tipo Chotu) + vocoder armonico source-filter, en un unico grafo ONNX |
| Parametros totales | 690.342 (495.684 acusticos + 194.658 vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados, receta conv-DFT int8) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes en el habla malasia |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 983.073 bytes) |

## Arquitectura y entrenamiento

El modelo combina dos componentes en un unico grafo ONNX: un modelo acustico transformer diminuto de arquitectura tipo Chotu (con condicionamiento de prosodia predicha) y un vocoder armonico source-filter. Fue ajustado fino a partir de los pesos de la linea d1teacher2000 (kecil-tts-1m-yati) sobre 1201 filas alineadas de la profesora Nicole, generadas sobre un corpus de 1.261 textos y forzadas a alinearse con ms_rows, con 60 filas estratificadas reservadas para evaluacion. El ajuste acustico fue completo con condicionamiento de prosodia predicha (4.000 pasos, instantanea 4000 desplegada) y el vocoder recibio un ajuste fino espectral desde el vocoder de Yati sobre caracteristicas de Nicole (6.000 pasos).

La exportacion emplea la misma receta conv-DFT int8 que los estudiantes Yati y Michael. El resultado es un unico archivo de 983.073 bytes con pesos int8 (SHA256 `4F414C0635548B59A12459A249380B342E611B2AFC9E40798C889184DAE46A46`). El front end de conversion texto a fonemas es Kecil Malay G2P (Apache-2.0). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz (texto a audio) en bahasa melayu con voz femenina.
- Generacion de audio mono a 24 kHz.
- Control de velocidad mediante la entrada `speed` (float32).
- Ejecucion local en CPU con un solo hilo via onnxruntime, sin salida de datos del dispositivo.
- Compatibilidad directa con los cargadores Python y JS de Kecil-TTS (`onnx/model_quantized.onnx`).
- Soporte en navegador mediante transformers.js (etiqueta `transformers.js` y formato ONNX).
- Manejo de palabras inglesas comunes presentes en el habla malasia.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Sintesis de voz en navegador: al estar disponible en ONNX y ser compatible con transformers.js, puede integrarse en aplicaciones web para leer texto en malayo sin servidor backend, ejecutando la inferencia en el cliente.
- Asistentes de voz en dispositivos embebidos: con menos de 1 MB y ejecucion en un hilo de CPU, es adecuado para Raspberry Pi, moviles de gama baja o dispositivos IoT que necesiten respuestas habladas en malayo.
- Aplicaciones de accesibilidad: lectura en voz alta de notificaciones, mensajes o contenido de pantalla para usuarios con discapacidad visual en entornos malayoparlantes, con privacidad total al no salir los datos del dispositivo.
- Avisos y locuciones automatizadas: generacion de anuncios breves en comercios, transporte publico o sistemas de megafonia local donde el espacio de almacenamiento es critico.
- Prototipado de interfaces conversacionales: pruebas rapidas de flujos de voz en malayo en fase de desarrollo, sustituyendo grabaciones humanas por audio sintetico generado al vuelo.
- Educacion y aprendizaje de idiomas: generacion de ejemplos de pronunciacion en bahasa melayu con velocidad ajustable para ejercicios de escucha, siempre que se divulgue que la voz es sintetica.
- Sistemas offline de primera respuesta: menus o mensajes de bienvenida en quioscos y terminales sin conexion a internet, donde el modelo cabe en memoria y no requiere GPU.

## Benchmarks y rendimiento

| Conjunto | Metrica | Profesora Nicole (v0.2) | kecil-tts-1m-nicole (ONNX) |
|---|---|---|---|
| Conversacional no visto, 50 muestras (nunca entrenadas) | CER mediana (Tiny Malaysian STT) | 0.032 | 0.1404 |

La frecuencia mediana de las filas de la profesora es de aproximadamente 174,9 Hz (rango femenino). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo ONNX int8 ocupa 983.073 bytes y se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU (un solo hilo con onnxruntime).
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo con CPU moderna, incluidos moviles y embebidos.
- Opciones de despliegue: onnxruntime en Python, transformers.js en navegador/Node, y los cargadores Kecil-TTS Python/JS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kecil-tts-1m-nicole | 690.342 | No disponible | CER mediana 0.1404 en conversacional no visto | CC BY 4.0 | Hugging Face (ONNX, transformers.js) |
| Profesora Nicole (v0.2) | No disponible | No disponible | CER mediana 0.032 en el mismo conjunto | No disponible | Referenciada en la model card |
| kecil-tts-1m-yati | No disponible (linea base del ajuste) | No disponible | No disponible | No disponible | Hugging Face (Suarify) |

No se dispone de datos suficientes para comparar con otros modelos TTS de malayo de terceros.

## Limitaciones y advertencias

- Calidad de reconocimiento notablemente inferior a la profesora Nicole de tamano completo (CER mediana 0.1404 frente a 0.032 en el conjunto de evaluacion).
- Sonido algo roboticos en frases largas, segun reconoce el propio autor; es una voz experimental priorizando el tamano, no un sustituto de naturalidad.
- Riesgo de alucinacion o artefactos en la sintesis no cuantificado en la informacion disponible; el autor no documenta sesgos especificos.
- Cobertura linguistica limitada a bahasa melayu (Malasia) con palabras inglesas comunes; no soporta otros idiomas.
- Voz sintetica: el autor solicita divulgar explicitamente el uso de habla sintetica cuando se emplee el modelo.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el front end Kecil Malay G2P es Apache-2.0 y debe respetarse su NOTICE.
- Al ser un modelo de 690.342 parametros, no es adecuado para produccion que exija alta naturalidad; conviene validar calidad en el dominio concreto antes de desplegar.
- No se documenta longitud de contexto ni comportamiento con textos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-nicole
- Repositorio de la linea base y rueda de instalacion: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Modelo relacionado (linea Yati): https://huggingface.co/Suarify/kecil-tts-1m-yati
