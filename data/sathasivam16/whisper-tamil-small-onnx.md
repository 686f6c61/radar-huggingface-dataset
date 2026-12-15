# Sathasivam16/whisper-tamil-small-ONNX

## Resumen

`Sathasivam16/whisper-tamil-small-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático del habla `vasista22/whisper-tamil-small`, desarrollado originalmente por Speech Lab del IIT Madras con financiación de la misión Bhashini (MeitY, India). El modelo realiza transcripción de voz en tamil y está empaquetado para ejecutarse íntegramente en el navegador mediante Transformers.js, sin conexión a red.

La conversión la firma el usuario Sathasivam16 y su objetivo declarado es alimentar la aplicación ASHA Kural en navegadores de móvil. Se ofrecen dos variantes cuantizadas: una de 8 bits (QInt8) y otra de 4 bits (MatMulNBits) para dispositivos con menos memoria RAM. El modelo base es Whisper small de OpenAI, ajustado para tamil, y hereda la licencia Apache-2.0.

Su relevancia radica en que demuestra un flujo completo de despliegue de ASR en el cliente: exportación con `optimum-cli`, cuantización dinámica con ONNX Runtime y consumo directo desde JavaScript, lo que permite transcripción offline en entornos con conectividad limitada o requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Whisper small tiene aproximadamente 244 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small admite ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | 8 bits dinamica (QInt8, MatMul + Gather, simetrica) y 4 bits (MatMulNBits, bloque 32, con puntos cero); tabla de palabras a 8 bits |
| Idiomas soportados | Tamil (`ta`) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`, `encoder_model_q4.onnx`, `decoder_model_merged_q4.onnx`) |
| Tamano del repositorio | 0.5 GB |
| Libreria | transformers.js |
| Pipeline | automatic-speech-recognition |
| Modelo base | vasista22/whisper-tamil-small |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small, un transformer encoder-decoder diseñado para reconocimiento de voz, ajustado al tamil por Speech Lab (IIT Madras) en el marco de la misión Bhashini. La conversión de este repositorio no modifica los pesos ni el entrenamiento: solo cambia el formato de serialización.

La exportación se realizó con `optimum-cli export onnx --task automatic-speech-recognition-with-past`, generando un encoder y un decoder fusionado con caché de pasado. Sobre esos grafos se aplicó cuantización dinámica de 8 bits con `quantize_dynamic` de ONNX Runtime (QInt8, operadores MatMul y Gather, esquema simétrico, subgrafos activados). Para la variante de 4 bits se convirtieron los pesos de MatMul a MatMulNBits (4 bits, bloque 32, con puntos cero) y la tabla de palabras a 8 bits. El archivo `generation_config.json` se tomó de `onnx-community/whisper-small` por compartir vocabulario, lo que habilita el parámetro `language: "tamil"`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Transcripción de voz en tamil a texto (ASR) mediante pipeline `automatic-speech-recognition`.
- Ejecución offline en el navegador con Transformers.js, sin dependencia de servidor.
- Soporte de dos niveles de cuantización seleccionables mediante `dtype` (`q8` o `q4`) para adaptar el consumo de memoria.
- Decodificación con caché de pasado (`with-past`) para reducir el coste computacional en secuencias largas.
- Configuración de idioma explícita (`language: "tamil"`) y tarea de transcripción (`task: "transcribe"`).
- No soporta traducción: el autor advierte que el modelo escribe palabras inglesas con letras tamil y no traduce.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- **Aplicaciones de salud comunitaria en zonas rurales**: la app ASHA Kural puede transcribir dictados en tamil de trabajadoras sanitarias en dispositivos móviles sin conexión, aprovechando que el modelo se ejecuta en el navegador con 0.9-1.0 GB de memoria.
- **Formularios por voz en movilidad**: registro de informes de campo en tamil directamente desde el navegador, con privacidad de datos porque el audio no sale del dispositivo.
- **Subtitulado offline de grabaciones en tamil**: transcripción de notas de voz o entrevistas almacenadas localmente, sin requerir infraestructura de servidor.
- **Integración en PWA (aplicaciones web progresivas)**: uso del pipeline de Transformers.js dentro de una PWA que funcione tras la primera carga, con los archivos ONNX almacenados en caché.
- **Prototipado rápido de ASR en tamil**: validación de ideas de producto en navegador sin montar backend, usando `dtype: "q8"` para calidad o `dtype: "q4"` para dispositivos con poca RAM.
- **Accesibilidad web para hablantes de tamil**: dictado por voz en campos de formulario o búsqueda dentro de una página, ejecutado en el cliente.
- **Procesamiento por lotes en el edge**: transcripción de clips cortos en dispositivos con recursos limitados, donde la variante de 4 bits reduce el consumo de memoria de 1.0 GB a aproximadamente 0.9 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que, en sus clips sintéticos de voz tamil, la variante de 4 bits obtiene la misma puntuación que los archivos de 8 bits, sin aportar métricas numéricas.

## Requisitos de hardware

- **VRAM/RAM estimada**: aproximadamente 1.0 GB en el navegador con cuantización de 8 bits; aproximadamente 0.9 GB con la variante de 4 bits, según el autor.
- **Tamano de los archivos**: encoder 8 bits 98 MB, decoder 8 bits 195 MB; encoder 4 bits 67 MB, decoder 4 bits 140 MB. Repositorio completo 0.5 GB.
- **GPU recomendadas**: no aplica en el escenario principal (ejecución en navegador). Para ejecución en servidor con ONNX Runtime, no se especifican GPUs recomendadas.
- **Consumer GPU**: el modelo está pensado para ejecutarse en CPU del dispositivo cliente (móvil o escritorio) a través del navegador; no se documentan requisitos de GPU dedicada.
- **Opciones de despliegue**: Transformers.js en navegador (principal), ONNX Runtime en Node.js o Python, y cualquier runtime compatible con ONNX.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Sathasivam16/whisper-tamil-small-ONNX | No disponible (base Whisper small, ~244 M) | No disponible (ventanas de 30 s en Whisper small) | Tamil | Apache-2.0 | ONNX cuantizado (8 y 4 bits) | Hugging Face, transformers.js |
| vasista22/whisper-tamil-small | No disponible (base Whisper small, ~244 M) | No disponible | Tamil | No disponible en la informacion proporcionada | Pesos originales | Hugging Face |
| onnx-community/whisper-small | No disponible (base Whisper small, ~244 M) | No disponible | Multilingue | No disponible en la informacion proporcionada | ONNX | Hugging Face, transformers.js |

La comparativa se limita a los modelos mencionados en la información disponible. No se han encontrado datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- **Solo tamil**: el modelo no traduce y, según el autor, escribe palabras inglesas con letras tamil, lo que produce transcripciones incorrectas en audio con préstamos del inglés.
- **Riesgo de alucinación**: como cualquier modelo Whisper, puede generar texto plausible en segmentos con ruido o silencio; no se documentan mecanismos de mitigación en esta conversión.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al estar entrenado para tamil, el rendimiento fuera de ese idioma será deficiente.
- **Ventana de audio**: Whisper small procesa ventanas de 30 segundos; para audio más largo será necesario segmentar, aunque este detalle no se explicita en la model card.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; el autor indica que todos los créditos del modelo corresponden a los autores originales.
- **Caveats de producción**: la variante de 4 bits solo se validó con clips sintéticos de voz tamil; el rendimiento en audio real no está verificado. El repositorio tiene 45 descargas y 0 likes, lo que indica poca validación comunitaria.
- **Dependencia de la configuración de generación**: el `generation_config.json` se tomó de otro repositorio (`onnx-community/whisper-small`); cambios en ese archivo podrían afectar al comportamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Sathasivam16/whisper-tamil-small-ONNX
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-small
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Configuración de generación de referencia: https://huggingface.co/onnx-community/whisper-small
