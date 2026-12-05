# Xinfer/Huihui-Qwen3.5-4B-abliterated-Xinfer

## Resumen

Huihui-Qwen3.5-4B-abliterated-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo `huihui-ai/Huihui-Qwen3.5-4B-abliterated`, una variante "abliterated" (con los mecanismos de rechazo suprimidos) del modelo multimodal Qwen3.5 de 4B parametros. Lo publica el usuario Xinfer, que actua como empaquetador y distribuidor del runtime homonimo, no como autor del modelo original. El objetivo es ofrecer un paquete listo para ejecutar en GPUs de consumo con 8 GB de VRAM de la arquitectura Blackwell de NVIDIA, evitando al usuario el proceso de conversion y cuantizacion.

El paquete incluye los pesos de texto y de vision, en una receta mixta Q4/Q5/Q8 denominada `qwen3_5_4b_8gb`, y esta verificado en una RTX 5080 bajo un presupuesto de memoria de 7168 MiB. La relevancia actual radica en que permite desplegar un modelo multimodal de 4B en tarjetas graficas de gama media-baja de la generacion Blackwell con un rendimiento declarado de entre 221 y 222 tokens por segundo en decodificacion, algo poco habitual en este rango de VRAM.

Se trata, por tanto, de un artefacto de distribucion y no de un modelo entrenado desde cero: hereda la arquitectura, los datos de entrenamiento y las capacidades del modelo base de Qwen, y anade la capa de cuantizacion y empaquetado propia del ecosistema Xinfer. La licencia es Apache-2.0, en coherencia con el modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), derivada de Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (preset recomendado `--max-context 32768`) |
| Tipos de cuantizacion | Mixta Q4/Q5/Q8 (receta `qwen3_5_4b_8gb`); KV cache en NVFP4; estado lineal en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (single file, 3.539.685.376 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es `huihui-ai/Huihui-Qwen3.5-4B-abliterated`, una variante del Qwen3.5 de 4B en la que se ha aplicado la tecnica de "abliteration" para eliminar o atenuar los comportamientos de rechazo aprendidos durante el alineamiento. La arquitectura concreta (atencion, capas, cabezas, si emplea atencion lineal o estado recurrente) no se detalla en la informacion disponible; el metadato `--linear-state-dtype bf16` sugiere la presencia de componentes de estado lineal en el modelo, pero no se especifica su naturaleza.

El artefacto distribuido no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. Lo que si se documenta es el proceso de empaquetado: los pesos de texto y vision se convierten con `xinfer-pack.exe` a un unico fichero de menos de 4 GB, con la receta mixta Q4/Q5/Q8 y soporte de CUDA Graphs. Se indica que el release upstream omite los pesos MTP (multi-token prediction) y que este paquete tambien los omite.

La innovacion tecnica destacable no esta en el modelo sino en el formato de distribucion: un unico fichero autocontenido con metadatos embebidos (formato, preset recomendado, componentes, receta de conversion y argumentos extra recomendados), pensado para ejecutarse con el runtime Xinfer en Windows 11 x64.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.5 de 4B.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`), con pesos de vision incluidos en el paquete.
- Modo "uncensored": la abl iteration reduce los rechazos del modelo alineado, lo que amplia el rango de peticiones que el modelo atendera sin negarse.
- Servidor compatible con la API de OpenAI mediante `xinfer-serve.exe`, lo que facilita la integracion con clientes existentes.
- Soporte de reutilizacion de prefijo (`--prefix-reuse`) para acelerar conversaciones multi-turno con contexto compartido.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (se presumen heredadas del modelo base, pero no se documentan).

## Casos de uso

- Despliegue local en GPU de consumo: el paquete cabe en 8 GB de VRAM y se ejecuta en RTX 5060, 5060 Ti, 5070 Laptop o 5080, lo que permite tener un modelo multimodal funcionando en un equipo de escritorio sin GPU de datacenter.
- Analisis de imagenes en local: con `--vision` activado, el modelo puede recibir imagenes y texto y devolver descripciones o respuestas, util para catalogacion de imagenes, extraccion de informacion de capturas o asistencia sobre documentos escaneados.
- Prototipado rapido de asistentes conversacionales: el servidor compatible con OpenAI permite apuntar cualquier cliente existente al endpoint local y probar flujos multi-turno con contexto de hasta 32768 tokens.
- Investigacion sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento del modelo sin los filtros de rechazo, comparar respuestas frente al modelo original y analizar sesgos residuales.
- Generacion de texto sin conexion: al ejecutarse en local y sin dependencia de servicios externos, es adecuado para entornos con requisitos de privacidad o sin acceso a internet.
- Evaluacion comparativa de cuantizaciones: la receta mixta Q4/Q5/Q8 con KV cache NVFP4 permite medir el impacto de la cuantizacion en calidad y velocidad frente a los pesos originales en bf16.
- Automatizacion de tareas de vision por lotes: con 221-222 tok/s de decodificacion declarados, un pipeline que procese muchas imagenes cortas puede ejecutarse en una sola tarjeta de 8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento son los de inferencia declarados por el autor:

| Metrica | Valor |
|---|---|
| Presupuesto de VRAM verificado | 7168 MiB (7.00 GiB) en RTX 5080 |
| Pesos en GPU (solo texto) | 3.08 GiB |
| Pesos en GPU (texto + vision) | 3.28 GiB |
| Tokens de KV cache (NVFP4) | ~231K - 347K |
| Velocidad de decodificacion | 221 - 222 tok/s |
| Tamano de descarga | 3.30 GiB (single file) |

## Requisitos de hardware

- GPU: NVIDIA Blackwell (`sm_120`) con 8 GB o mas de VRAM. Modelos indicados: RTX 5060, RTX 5060 Ti, RTX 5070 Laptop, RTX 5080.
- Memoria del sistema: 8 GB o mas.
- Almacenamiento: aproximadamente 3.6 GB libres.
- Sistema operativo y runtime: Windows 11 x64 con Xinfer (`xinfer.exe`, `xinfer-serve.exe` o `xinfer-swap.exe`).
- VRAM estimada en inferencia: 3.08 GiB con solo texto y 3.28 GiB con vision, dentro del presupuesto de 7168 MiB verificado.
- Cabe en GPU de consumo: si, en las tarjetas Blackwell de 8 GB enumeradas por el autor. No se documenta compatibilidad con GPUs anteriores (Ampere, Ada) ni con otras plataformas.
- Opciones de despliegue: ejecutable de linea de comandos (`xinfer.exe`), servidor compatible con OpenAI (`xinfer-serve.exe`) y modo swap (`xinfer-swap.exe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 221-222 tok/s de decodificacion en RTX 5080 segun el autor; no se proporciona latencia de prefill ni throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-abliterated-Xinfer | 4B | 32768 | `.xinfer` (Q4/Q5/Q8 mixto) | Apache-2.0 | Solo runtime Xinfer, solo Windows 11 y GPU Blackwell |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated (upstream) | 4B | no disponible | safetensors (presumible) | Apache-2.0 | Pesos originales; requiere conversion y cuantizacion propias; omite pesos MTP |
| Qwen3.5-4B (modelo base de Qwen) | 4B | no disponible | safetensors | no disponible | Modelo alineado con rechazos; sin abliteration |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": la supresion de los mecanismos de rechazo implica que el modelo puede generar contenido que el modelo original bloquearia. Requiere filtros y supervision propios en cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se documentan evaluaciones de fidelidad.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue concreto sin evaluacion propia.
- Compatibilidad de hardware muy restringida: solo GPUs NVIDIA Blackwell (`sm_120`) y Windows 11 x64. No hay soporte documentado para Linux, macOS, GPUs AMD o GPUs NVIDIA de generaciones anteriores.
- Formato propietario: los pesos solo son utilizables con el runtime Xinfer, lo que limita la portabilidad frente a safetensors o GGUF.
- El modelo upstream omite los pesos MTP, por lo que no se dispone de decodificacion multi-token prediction.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5 y del propio runtime Xinfer por separado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de los datos de rendimiento declarados.
- El preset recomendado limita el contexto a 32768 tokens; no se documenta el contexto maximo nativo del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xinfer/Huihui-Qwen3.5-4B-abliterated-Xinfer
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Proyecto ninfer (base del runtime): https://github.com/Neroued/ninfer
