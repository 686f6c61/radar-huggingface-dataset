# Suarify/kucing-tts-arif-0.2

## Resumen

Kucing TTS: Arif es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, distribuido como un unico fichero ONNX de 8,46 MB. Forma parte de la serie Kucing TTS, en la que cada voz se empaqueta en su propio grafo ONNX, y Arif corresponde a una voz masculina grave obtenida escalando la frecuencia fundamental (F0) por un factor de 0,5 respecto a la voz base.

El modelo resuelve el problema de generar voz en malayo en entornos con recursos muy limitados: esta disenado para ejecutarse en el navegador (WebGPU o WASM) o en un unico hilo de CPU en Node.js y Python. Su arquitectura es un decodificador compacto de tipo source-filter con un front end G2P basado en reglas para texto malayo, con unos 7,9 millones de pesos en int8 (7.795.388 pesos contados en el fichero ONNX publicado).

Es relevante por su huella minima (repositorio completo de unos 8,7 MB incluyendo G2P, configuracion y codigo de inferencia) y su licencia Apache 2.0, que permite uso comercial sin restricciones de atribucion adicionales mas alla de las del propio NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto con front end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS, procesa texto por fragmentos) |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes), bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero `onnx/model_quantized.onnx`, 8,46 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de decodificador source-filter compacta, orientada a la sintesis de voz en malayo. El front end de texto es un sistema G2P (grafema-fonema) basado en reglas del propio proyecto, que convierte el texto malayo en la representacion fonetica de entrada. La voz Arif se obtiene escalando la F0 por 0,5 hacia el rango masculino natural.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La version 0.2 introduce un grafo seguro para WebGPU (sin operaciones float64 y con limites de slice int64 acotados), manteniendo los pesos sin cambios respecto a la version 0.1.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo a 24 kHz, salida en float32.
- Voz masculina grave (F0 escalada x0,5).
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en un unico hilo de CPU en Node.js y Python.
- Integracion mediante la libreria `kucing` (Python) y el paquete `@suarify/kucing-tts` (JavaScript).
- No dispone de soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura de texto en aplicaciones web: el modelo puede ejecutarse directamente en el navegador con WebGPU o WASM, sin servidor, para leer en voz alta contenido en malayo en aplicaciones de accesibilidad o lectores de articulos.
- Asistentes de voz embebidos en dispositivos con recursos limitados: al ocupar 8,46 MB y ejecutarse en un hilo de CPU a unas 24x tiempo real con ONNX Runtime, es adecuado para dispositivos IoT o sistemas embebidos que necesiten sintesis en malayo.
- Generacion de avisos y anuncios en malayo: integrado en pipelines de Node.js o Python, puede generar locuciones para sistemas de megafonia, transporte publico o notificaciones automatizadas.
- Prototipado rapido de interfaces conversacionales: la API de una linea (`m("Selamat pagi, apa khabar?")`) permite incorporar TTS en prototipos sin infraestructura de GPU.
- Contenido educativo y audiolibros de bajo coste: el modelo puede narrar textos largos (que se fragmentan automaticamente) en aplicaciones de aprendizaje de malayo.
- Pruebas de concepto de TTS en el navegador: el demo web publicado en Hugging Face Spaces permite evaluar la voz antes de integrarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha medido el CER para Arif, que no hay puntuacion UTMOS ni prueba de escucha humana, y que la calidad debe considerarse no verificada.

Los unicos datos de rendimiento publicados son de velocidad, medidos sobre la voz Elena y no cronometrados por separado para Arif:

| Metrica | Valor |
|---|---|
| Velocidad en CPU (1 hilo, ONNX Runtime) | Aproximadamente 24x tiempo real |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real |
| CER | No medido |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU y navegador. El fichero ONNX ocupa 8,46 MB.
- GPU recomendadas: no requiere GPU. En navegador puede acelerarse con WebGPU; en servidor funciona en CPU.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo con 10 MB de memoria libre.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador via WebGPU o WASM, libreria `kucing` (Python) y paquete `@suarify/kucing-tts` (JavaScript).
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime y 4,4x en navegador con WASM (medido sobre la voz Elena).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos TTS en malayo en la informacion proporcionada. Como referencia estructural, el modelo se posiciona frente a sistemas TTS de mayor tamano (que requieren GPU) por su huella de 8,46 MB y ejecucion en CPU/navegador, pero sin metricas de calidad publicadas no es posible establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Arif | ~7,9 M | No disponible | Sin CER/UTMOS publicado | Apache 2.0 | Hugging Face, ONNX |
| Alternativas TTS en malayo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Calidad no verificada: no se ha medido CER, UTMOS ni prueba de escucha humana; la model card recomienda escuchar antes de desplegar.
- No es calidad de estudio: la propia documentacion lo advierte.
- Pronunciacion: nombres propios, acronimos y prestamos del ingles pueden pronunciarse incorrectamente debido al G2P basado en reglas.
- Code-switching: no hay puntuacion publicada para mezcla de idiomas.
- Texto largo: se fragmenta automaticamente, lo que puede alterar el ritmo de la locucion.
- Idioma: solo malayo (ms); no soporta castellano ni otros idiomas.
- Uso comercial: permitido bajo Apache 2.0, pero debe consultarse el fichero NOTICE para atribucion.
- Voz sintetica: la model card solicita indicar explicitamente que la voz es sintetica cuando se utilice.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-arif-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
