# Suarify/kucing-tts-seri-0.2

## Resumen

Kucing TTS: Seri es un modelo compacto de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify. Se trata de una voz femenina descrita como suave, clara y brillante dentro de la serie Kucing TTS, disenada para funcionar en entornos con recursos muy limitados: un unico archivo ONNX por voz que puede ejecutarse en un navegador (WebGPU o WASM) o en un solo hilo de CPU en Node.js y Python.

El modelo emplea un decodificador compacto de tipo source-filter para habla malaya, con un front end de texto basado en reglas (G2P) desarrollado por el propio proyecto. Su peso es de aproximadamente 7,9 millones de parametros en int8, lo que da un archivo de 8,46 MB, y genera audio a 24 kHz en formato float32. Es relevante por su extrema ligereza y su capacidad de ejecucion en navegador sin GPU dedicada, lo que facilita integrar sintesis de voz en aplicaciones web y entornos embebidos.

La version 0.2 introduce un grafo seguro para WebGPU (sin operaciones float64 y con limites de slice int64 acotados), manteniendo los pesos sin cambios respecto a la 0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto con front end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes) |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_quantized.onnx, 8,46 MB) |

## Arquitectura y entrenamiento

El modelo utiliza un decodificador source-filter compacto disenado especificamente para habla malaya. El front end de texto es un sistema G2P (grapheme-to-phoneme) basado en reglas desarrollado por el proyecto, que convierte el texto malayo en representaciones foneticas antes de la sintesis. El archivo ONNX incluye bases DFT generadas, pesos int8 y constantes en fp16, optimizado para ejecucion en ONNX Runtime.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. La model card indica que los pesos de la version 0.2 son identicos a los de la 0.1, y que el cambio principal es la compatibilidad con WebGPU (eliminacion de operaciones float64 y acotacion de limites de slice int64). La entonacion (pitch) esta fijada para esta voz concreta, y se indica que la palabra "setengah" se pronuncia sin /h/ final.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo con una voz femenina concreta (Seri).
- Generacion de audio a 24 kHz en formato float32.
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en un solo hilo de CPU en Node.js y Python via ONNX Runtime.
- Integracion mediante API Python (`Kucing.from_pretrained`) y paquete JavaScript (`@suarify/kucing-tts`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Aplicaciones web de lectura en voz alta: el modelo puede ejecutarse directamente en el navegador con WebGPU o WASM, permitiendo sintetizar texto malayo sin enviar datos a un servidor y con un archivo de solo 8,46 MB.
- Asistentes de voz embebidos en dispositivos con CPU limitada: al funcionar en un unico hilo de CPU con ONNX Runtime, es adecuado para dispositivos sin GPU dedicada que necesiten sintesis de voz local.
- Prototipado rapido de interfaces conversacionales en malayo: la API de Python y JavaScript permite integrar la sintesis en pocas lineas de codigo para validar experiencias de usuario.
- Generacion de avisos y notificaciones por voz en aplicaciones moviles o de escritorio: el tamano reducido del modelo facilita su empaquetado junto a la aplicacion sin incrementar significativamente el peso del binario.
- Contenido educativo y accesibilidad: lectura de textos en malayo para usuarios con discapacidad visual en entornos donde no hay conectividad o se prioriza la privacidad.
- Pruebas de concepto de TTS multilingue: como base ligera para evaluar la calidad de sintesis en malayo antes de adoptar modelos mayores, teniendo en cuenta que la calidad no esta verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos (CER, UTMOS ni pruebas de escucha humana) en la informacion disponible. La model card indica explicitamente que no se ha medido CER para Seri y que la calidad debe considerarse no verificada.

Los unicos datos de rendimiento publicados son de velocidad, medidos sobre la voz Elena (no cronometrados por voz):
- Aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime.
- Aproximadamente 4,4x tiempo real en navegador sobre WASM.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el modelo ocupa 8,46 MB (archivo ONNX cuantizado int8).
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna con un hilo.
- Compatibilidad con GPU de consumo: no es necesario; para aceleracion en navegador se usa WebGPU.
- Opciones de despliegue: ONNX Runtime (Python), Node.js con `@suarify/kucing-tts`, navegador con WebGPU o WASM.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU (ONNX Runtime) y 4,4x en navegador sobre WASM, segun mediciones sobre la voz Elena.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de TTS en malayo ni de tamano similar, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Calidad no verificada: no se ha medido CER ni UTMOS, ni se ha realizado prueba de escucha humana; la model card recomienda escuchar el resultado antes de desplegarlo.
- No es calidad de estudio.
- Nombres propios, siglas y prestamos del ingles pueden pronunciarse de forma incorrecta debido al G2P basado en reglas.
- No hay puntuacion publicada de code-switching (cambio de idioma).
- El texto largo se procesa por fragmentos (chunking), lo que puede alterar el ritmo de la locucion.
- La entonacion esta fijada para esta voz y "setengah" se pronuncia sin /h/ final.
- Los resultados son voz sintetica; la model card solicita indicar que se trata de habla sintetica cuando se utilice.
- Licencia Apache 2.0, pero el modelo y sus salidas se proporcionan "tal cual", sin garantia de ningun tipo ni cobertura de responsabilidad por parte de Suarify.
- Solo soporta malayo (ms); no se documentan otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-seri-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Repositorio y archivos del modelo: https://huggingface.co/Suarify/kucing-tts-seri-0.2/tree/main
- Archivo de pesos cuantizado: https://huggingface.co/Suarify/kucing-tts-seri-0.2/blob/main/onnx/model_quantized.onnx
- Licencia: https://huggingface.co/Suarify/kucing-tts-seri-0.2/blob/main/LICENSE
- NOTICE de atribucion: https://huggingface.co/Suarify/kucing-tts-seri-0.2/blob/main/NOTICE
