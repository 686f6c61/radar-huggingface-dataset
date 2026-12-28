# Suarify/kucing-tts-danial-0.2

## Resumen

Kucing TTS: Danial es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify como parte de la serie Kucing TTS. Se trata de una voz masculina dentro del rango masculino natural, diseñada para ser extremadamente compacta: el archivo ONNX cuantizado ocupa 8,46 MB y contiene aproximadamente 7,9 millones de pesos en int8.

El modelo resuelve el problema de generar voz en malayo con requisitos de cómputo mínimos, ya que puede ejecutarse tanto en navegador (WebGPU o WASM) como en un único hilo de CPU en Node.js y Python. Su decodificador es de tipo source-filter compacto y el front end textual es un G2P basado en reglas desarrollado por el propio proyecto.

Su relevancia actual reside en la combinación de tamaño reducido, licencia Apache 2.0 y capacidad de despliegue en entornos sin GPU, lo que facilita la integración de TTS en malayo en aplicaciones web y dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto (texto a voz), exportado a ONNX |
| Parametros totales | Aproximadamente 7,9 millones (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes), bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.461.467 bytes) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador source-filter compacto para síntesis de voz en malayo, con un front end textual de G2P basado en reglas. La exportación utiliza F0 no escalado en el lado del texto, dentro del rango masculino natural. El grafo ONNX está diseñado para ser seguro en WebGPU: no contiene operaciones float64 y los límites de slice int64 están acotados.

Los pesos se mantienen sin cambios respecto a la versión 0.1; la versión 0.2 únicamente introduce el grafo compatible con WebGPU. No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de voz sintética en malayo a partir de texto.
- Voz masculina con F0 en el rango masculino natural.
- Ejecución en navegador mediante WebGPU o WASM.
- Ejecución en Node.js y Python en un único hilo de CPU.
- Front end G2P basado en reglas para la conversión de texto a fonemas en malayo.
- Salida de audio en float32 a 24 kHz.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Síntesis de voz en aplicaciones web: el modelo puede integrarse en el navegador mediante WebGPU o WASM para leer contenido en malayo sin depender de servidores externos, gracias a su tamaño de 8,46 MB.
- Asistentes de voz en dispositivos con recursos limitados: al ejecutarse en un único hilo de CPU con un rendimiento aproximado de 24 veces el tiempo real, es adecuado para dispositivos embebidos o entornos sin GPU.
- Lectura de notificaciones y avisos en malayo: la inferencia en Node.js o Python permite generar avisos hablados en servidores ligeros o funciones serverless.
- Prototipado rápido de interfaces de voz: la API sencilla en Python (`Kucing.from_pretrained`) y JavaScript (`speak`) facilita pruebas de concepto de TTS en malayo.
- Accesibilidad en sitios web malayos: puede añadirse lectura en voz alta de contenido para usuarios con discapacidad visual dentro del navegador.
- Generación de audio para contenido educativo: con un rendimiento de 24 veces el tiempo real en CPU, es viable pregenerar locuciones de textos largos en lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se ha medido el CER para Danial y que no se han realizado mediciones de UTMOS ni pruebas de escucha humana. Sí se publican datos de velocidad medidos sobre la voz Elena, no cronometrados por separado para cada voz: aproximadamente 24 veces el tiempo real en un hilo de CPU con ONNX Runtime y aproximadamente 4,4 veces el tiempo real en navegador con WASM.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU y navegador (WASM/WebGPU).
- GPU recomendadas: no se especifican; el despliegue en WebGPU es compatible con navegadores modernos con soporte de WebGPU.
- Cabe en cualquier GPU consumer y en CPU: el archivo ONNX cuantizado ocupa 8,46 MB.
- Opciones de despliegue: ONNX Runtime en Python y Node.js, navegador con WebGPU o WASM, paquete `@suarify/kucing-tts` para JavaScript y la librería `kucing` para Python.
- Latencia y throughput estimados: aproximadamente 24 veces el tiempo real en un hilo de CPU (ONNX Runtime) y aproximadamente 4,4 veces el tiempo real en navegador con WASM (medido sobre Elena).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los datos disponibles no permiten establecer una comparativa fiable con alternativas de la misma categoría (TTS en malayo o TTS compacto en ONNX).

## Limitaciones y advertencias

- Calidad no verificada: no se ha medido el CER ni se ha realizado prueba de escucha humana; la model card recomienda escuchar el resultado antes de desplegarlo.
- No es de calidad de estudio.
- Nombres propios, acrónimos y préstamos del inglés pueden pronunciarse incorrectamente debido al G2P basado en reglas.
- No se ha publicado puntuación de code-switching.
- El texto largo se divide en fragmentos, lo que puede alterar el ritmo de la locución.
- El modelo y sus salidas se proporcionan tal cual, sin garantía de ningún tipo; Suarify no ofrece cobertura de garantía ni responsabilidad por ningún uso.
- Es voz sintética: la model card solicita indicar que la voz es sintética cuando se utilice.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; el archivo `NOTICE` contiene la atribución del proyecto.
- Solo soporta malayo (ms); no hay soporte documentado de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-danial-0.2
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-web
