# yuh2/qwen3-0.6b-truyen-zh-vi-ONNX

## Resumen

yuh2/qwen3-0.6b-truyen-zh-vi-ONNX es un modelo derivado de Qwen3-0.6B, afinado para traduccion de chino a vietnamita en el dominio de novelas web (webnovel), y exportado a formato ONNX optimizado para WebGPU. Lo publica el usuario yuh2 y esta pensado para ejecutarse en el navegador mediante `@huggingface/transformers` (transformers.js), sin necesidad de backend ni GPU dedicada. El artefacto principal es un grafo fusionado de 522 nodos con operadores `GroupQueryAttention`, `SkipSimplifiedLayerNormalization` y `MatMulNBits`, cuantizado en `q4f16` y con un peso de 346,1 MB.

El modelo hereda la arquitectura Qwen3 de 0,6 mil millones de parametros, un transformer denso de la familia Qwen3, y se distribuye como un paquete ONNX dentro de un repositorio de 1,3 GB que presumiblemente incluye varias variantes de cuantizacion. Su relevancia actual radica en que demuestra el patron de especializacion de modelos pequenos para tareas acotadas (traduccion zh-vi de ficcion serializada) y su despliegue en cliente via WebGPU, un escenario cada vez mas comun para aplicaciones de lectura y traduccion en tiempo real.

La informacion publicada es escasa: no hay model card detallada, no se declaran datos de entrenamiento ni resultados de evaluacion, y la licencia aparece como no disponible. La unica prueba documentada es un smoke test que traduce una frase al vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3), exportado a ONNX con GroupQueryAttention |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (artefacto principal); otras variantes no detalladas |
| Idiomas soportados | zh, vi |
| Licencia | no disponible |
| Formato de pesos | ONNX (grafo fusionado, 522 nodos, 346,1 MB en q4f16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso con atencion por consultas agrupadas (GQA). La exportacion se realizo con `onnxruntime_genai.models.builder`, que fusiona operadores para WebGPU: `GroupQueryAttention` para la atencion, `SkipSimplifiedLayerNormalization` para las conexiones residuales con normalizacion y `MatMulNBits` para las multiplicaciones cuantizadas a 4 bits. El resultado es un grafo de 522 nodos que reduce el peso a 346,1 MB en `q4f16`, adecuado para ejecucion en navegador.

No se dispone de informacion sobre el dataset de afinado, el numero de tokens de entrenamiento, la composicion del corpus (mas alla del dominio declarado de novelas web), ni sobre si se aplicaron tecnicas de RLHF, DPO o destilacion. Tampoco se documentan innovaciones de decodificacion especulativa ni metodos de atencion lineal. El unico dato de validacion es un smoke test con una frase en vietnamita.

## Capacidades

- Traduccion chino a vietnamita en el dominio de novelas web y ficcion serializada.
- Generacion de texto autoregresiva basica heredada de Qwen3-0.6B.
- Ejecucion en navegador mediante transformers.js con backend WebGPU.
- Inferencia en cliente sin servidor, gracias al formato ONNX cuantizado.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta capacidad multilingue fuera de zh y vi.
- No se documentan modos de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Traduccion en linea de novelas web chinas a vietnamita: el modelo se integra en un lector web que traduce parrafos al vuelo en el navegador, sin enviar el texto a un servidor, lo que protege el contenido y reduce costes de infraestructura.
- Extension de navegador para lectura de ficcion serializada: al ejecutarse con WebGPU y transformers.js, puede traducir capitulos completos localmente mientras el usuario navega por sitios de webnovel.
- Aplicacion de escritorio o PWA de lectura: el peso de 346,1 MB en q4f16 permite descargar el modelo una vez y traducir sin conexion, util para usuarios con conectividad limitada.
- Prototipado rapido de pipelines de traduccion zh-vi: sirve como linea base ligera para comparar con modelos mayores antes de escalar a produccion.
- Filtrado y previsualizacion de contenido: un editor puede traducir fragmentos de novelas para evaluar calidad o decidir que obras licenciar, con coste computacional minimo.
- Demo educativa de despliegue ONNX + WebGPU: util para mostrar como un modelo de 0,6B cuantizado se ejecuta en el cliente con `@huggingface/transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de validacion es el smoke test documentado en la model card: `Khương Nghị đeo bám theo người của mình, không thể rời khỏi Đại Điện.`

## Requisitos de hardware

- VRAM estimada: el artefacto q4f16 ocupa 346,1 MB, por lo que la inferencia cabe en menos de 1 GB de memoria grafica o de sistema.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU (por ejemplo, Apple Silicon, Intel Arc, AMD RDNA2+ o NVIDIA RTX serie 20 en adelante).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con WebGPU; tambien puede ejecutarse en CPU mediante el backend WASM de transformers.js.
- Opciones de despliegue: transformers.js con WebGPU o WASM, ONNX Runtime GenAI, y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles; dependen del dispositivo y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| yuh2/qwen3-0.6b-truyen-zh-vi-ONNX | 0,6B | no disponible | ONNX q4f16 | no disponible | Traduccion zh-vi en navegador |
| Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 (segun modelo base) | Proposito general |
| Modelos de traduccion zh-vi dedicados | no disponible | no disponible | variable | variable | Traduccion especializada |

La comparativa se limita a la relacion con el modelo base, ya que no se dispone de datos de rendimiento del modelo afinado ni de alternativas equivalentes documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin garantias juridicas hasta que el autor la especifique.
- El modelo esta especializado en novelas web; su rendimiento fuera de ese dominio (texto tecnico, legal, conversacional) es incierto.
- Solo cubre zh y vi; no se documentan otros pares de idiomas.
- No hay datos de evaluacion objetiva (BLEU, COMET, etc.) que respalden la calidad de traduccion.
- Riesgo de alucinacion y de errores de terminologia en nombres propios y conceptos culturales propios de la ficcion china.
- La cuantizacion q4f16 puede degradar la fidelidad respecto al modelo en precision completa.
- El contexto maximo no esta documentado, lo que dificulta planificar la traduccion de parrafos largos.
- El repo de 1,3 GB incluye artefactos adicionales no descritos; conviene revisar el contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/yuh2/qwen3-0.6b-truyen-zh-vi-ONNX
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
- ONNX Runtime GenAI model builder: https://github.com/microsoft/onnxruntime-genai
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
