# staccs/HoloIO-1-ONNX

## Resumen

HoloIO-1-ONNX es la exportación a formato ONNX (opset 18) de HoloIO-1, un modelo de tipo byte transformer denominado NumpyByteLlama, desarrollado por el usuario staccs. Se trata de un modelo muy pequeno, con 5.254.400 parámetros aprendidos, que opera directamente sobre bytes (vocabulario de 272 tokens) en lugar de sobre subpalabras, con una longitud de contexto limitada a 128 posiciones. El modelo se distribuye bajo licencia MIT y está pensado para ejecutarse en entornos de inferencia ligeros, incluyendo un servicio RPC público con recibos Ed25519.

Su relevancia es limitada pero especifica: es un ejemplo de modelo byte-level de tamano minimo exportado a ONNX con verificacion de paridad numerica frente a la implementacion original en NumPy, lo que lo hace util como referencia para estudiar transformers sobre bytes, validar pipelines de exportacion ONNX o desplegar inferencia ultraligera en entornos sin GPU.

La informacion disponible es escasa: el repositorio ocupa 0.0 GB, no consta pipeline declarado, no se indican idiomas soportados y no se han publicado benchmarks ni detalles de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte transformer (NumpyByteLlama), exportado a ONNX opset 18 |
| Parametros totales | 5.254.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (entrada `ids` de longitud T entre 1 y 128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18) |
| Vocabulario | 272 (nivel de byte) |
| Entrada / salida | `ids` int64 [T] / `logits` float32 [T, 272] |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer a nivel de byte (byte transformer), implementada originalmente en NumPy bajo el nombre NumpyByteLlama y exportada a ONNX con opset 18. El vocabulario de 272 entradas y la entrada de tipo entero de longitud variable (T entre 1 y 128) confirman que el modelo procesa secuencias de bytes directamente, sin tokenizador de subpalabras. El autor declara 5.254.400 parámetros aprendidos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card solo documenta la verificacion de paridad entre la exportacion ONNX y la implementacion original en NumPy: se comprobo en longitudes 5, 16, 32, 64 y 128, con una diferencia absoluta maxima de 6,5e-05, coincidencia total de argmax y coincidencia en decodificacion greedy.

## Capacidades

- Generacion de texto a nivel de byte mediante decodificacion autoregresiva (greedy verificada).
- Procesamiento de secuencias de hasta 128 bytes.
- Inferencia en formato ONNX (opset 18), ejecutable en runtimes compatibles con ONNX.
- Servicio RPC publico en https://rpc.holosol.xyz/holoio/v1/onnx/run con recibos Ed25519.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; al operar sobre bytes, no hay tokenizacion especifica por idioma declarada.

## Casos de uso

- Validacion de pipelines de exportacion ONNX: el modelo sirve como caso de prueba reproducible para verificar que una exportacion ONNX (opset 18) mantiene paridad numerica con la implementacion de referencia en NumPy, gracias a los datos de paridad documentados (diferencia maxima de 6,5e-05).
- Inferencia ultraligera en entornos sin GPU: con 5,25 millones de parametros y formato ONNX, puede ejecutarse en CPU en contenedores pequenos o dispositivos embebidos para tareas de generacion de secuencias cortas de bytes.
- Investigacion sobre modelos byte-level: permite estudiar el comportamiento de transformers que operan directamente sobre bytes con vocabulario de 272 simbolos y contexto de 128 posiciones, sin la complejidad de un tokenizador BPE.
- Pruebas de integracion de servicios RPC con verificacion criptografica: el endpoint publico con recibos Ed25519 permite validar flujos de auditoria de inferencia en arquitecturas cliente-servidor.
- Benchmarking de runtimes ONNX: al ser un modelo de tamano minimo con paridad verificada, es adecuado para comparar latencias y precision entre distintos runtimes (ONNX Runtime, etc.) en opset 18.
- Docencia y prototipado: util como ejemplo didactico de arquitectura transformer completa exportada a ONNX, con manifiesto de hashes (holoio1_onnx_manifest.json) que documenta versiones de runtime y paridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la paridad numerica frente a NumpyByteLlama: diferencia absoluta maxima de 6,5e-05 en longitudes 5, 16, 32, 64 y 128, con coincidencia total de argmax y de decodificacion greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 para los pesos (5,25 M de parametros equivalen a unos 21 MB en float32), mas el estado de activaciones para secuencias de hasta 128 posiciones; no se dispone de cifras oficiales.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer es sobrada, e incluso CPU es suficiente.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El servicio RPC publico del autor es la unica referencia de despliegue documentada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, se trata de un transformer byte-level de 5,25 M de parametros con contexto de 128 tokens y licencia MIT, pero no hay datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| HoloIO-1-ONNX | 5.254.400 | 128 | MIT | ONNX | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto muy limitado: solo 128 posiciones, insuficiente para la mayoria de tareas de generacion de texto reales.
- Tamano minimo (5,25 M de parametros): la calidad de generacion sera muy baja en comparacion con modelos de miles de millones de parametros; no hay evidencia de capacidades de razonamiento, codigo o matematicas.
- Operacion a nivel de byte: sin tokenizador de subpalabras, la generacion puede ser lenta por token y propensa a errores de coherencia.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; riesgo de alucinacion no cuantificado.
- Sin benchmarks publicados: no es posible evaluar su rendimiento frente a alternativas.
- Repositorio sin descargas ni likes y con tamano de 0.0 GB en el momento de la consulta: la disponibilidad de artefactos puede ser limitada; conviene verificar el manifiesto holoio1_onnx_manifest.json.
- Licencia MIT: permite uso comercial, pero sin garantias; el autor no ofrece soporte ni mantenimiento documentado.
- El servicio RPC publico depende de un dominio externo (rpc.holosol.xyz) sin garantias de disponibilidad ni de nivel de servicio.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/HoloIO-1-ONNX
- Endpoint RPC ONNX: https://rpc.holosol.xyz/holoio/v1/onnx/run
- Manifiesto de exportacion: holoio1_onnx_manifest.json (referenciado en la model card, dentro del repositorio)
