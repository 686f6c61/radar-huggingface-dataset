# zjwan461/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B-NInfer es un artefacto de pesos cuantizados del modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) convertido al contenedor nativo `.ninfer` del motor de inferencia NInfer. Lo publica el usuario zjwan461 como fork para Windows del motor original de Neroued. No es un modelo nuevo ni un reentrenamiento: los pesos son el checkpoint oficial de Qwen4-35B-A3B recuantizado por el conversor de NInfer, sin destilacion ni ajuste posterior.

El modelo base es un transformer hibrido con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos por token (top-8 sobre 256 expertos enrutados). Combina 30 capas de atencion lineal gated-delta-net con 10 capas de atencion completa (una cada cuatro), e incorpora innovaciones como query-selection attention (QSA), hyper-connections de 4 flujos, una capa de embeddings de n-gramas hasheados (PLE) de 21,76 GB y un cabezal MTP para decodificacion especulativa. Declara una capacidad de posiciones de 1.048.576 tokens.

La relevancia de este artefacto es practica: empaqueta el backbone de texto, la torre de vision de 27 capas y el cabezal MTP en un unico fichero de 44,56 GB que cabe en una GPU de 24 GB (RTX 4090) gracias a una mezcla de cuantizaciones q4/q5/q6/q8. La contrapartida es que solo lo puede leer el motor NInfer de este fork; ningun runtime convencional (transformers, vLLM, llama.cpp, sglang) es compatible con el contenedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 gated-delta-net de atencion lineal + 10 de atencion completa con QSA), hyper-connections de 4 flujos, capa PLE de n-gramas hasheados, torre de vision de 27 capas, cabezal MTP |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, top-8 sobre 256 expertos enrutados) |
| Longitud de contexto | 1.048.576 posiciones declaradas por el checkpoint; el contexto de ejecucion se fija con `--max-context` |
| Tipos de cuantizacion | Mezcla: q4_g64 (expertos gate/up), q5_g64 (expertos down), q6_g64 (down en capas 34/38/39 y LM head), q8_g32 (embeddings, atencion, QSA, experto compartido, PLE, MTP), bf16 (normas, router, GDN a/b, dt_bias) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.ninfer` v3 (no compatible con safetensors, GGUF ni otros formatos) |

## Arquitectura y entrenamiento

El backbone consta de 40 capas con atencion hibrida: 30 capas de gated-delta-net (atencion lineal con estado recurrente) y 10 capas de atencion completa intercaladas una cada cuatro. Las capas de atencion completa usan QSA (query-selection attention): un indexador de 640 filas puntua K agrupada cada 4 tokens y selecciona los 512 mejores grupos cuando la secuencia supera 2048 tokens; por debajo de ese umbral la atencion es causal densa exacta. El residual no es un unico flujo, sino hyper-connections de 4 flujos con compuerta de bajo rango (256) y RMSNorm agrupada por flujo.

La capa MoE tiene 256 expertos enrutados con top-8, intermedio de 512 por experto, un experto compartido de 512 y router con activacion sigmoid. En la capa 1 se inserta una capa PLE (hashed n-gram embedding): 8 cabezales sobre 2/3-gramas, 16 tablas de ~10M filas x 128 dimensiones (21,76 GB en q8), consultadas en host por ronda y concatenadas con una convolucion causal dilatada. El cabezal MTP es una capa decodificadora completa de Qwen4 que comparte el LM head del modelo objetivo, y existe ademas un cabezal de propuesta indexado de 131.072 entradas en q4 para `--lm-head-draft`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con contexto de hasta 1.048.576 posiciones declaradas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision de 27 capas, ancho 1152, patch 16 y merge espacial 2.
- Codigo y matematicas: capacidades heredadas del modelo base Qwen4-35B-A3B (sin datos de benchmark en la informacion disponible).
- Decodificacion especulativa mediante cabezal MTP y cabezal de propuesta de 131.072 entradas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto ocupa unos 20 GiB en dispositivo (expertos q4/q5/q6, denso q8 y normas bf16), por lo que cabe en una RTX 4090 de 24 GB junto con la cache KV. Adecuado para desarrolladores que quieren ejecutar un MoE de 35B en una sola tarjeta sin infraestructura de servidor.
- Procesamiento de documentos largos: con capacidad de posiciones de 1.048.576 tokens y QSA que reduce el coste de atencion por encima de 2048 tokens, el modelo sirve para resumir o extraer informacion de expedientes, contratos o bases de codigo extensas en una sola pasada.
- Analisis de imagenes con texto: la torre de vision integrada permite tareas de image-text-to-text como descripcion de capturas, extraccion de datos de documentos escaneados o respuesta a preguntas sobre figuras, todo dentro del mismo contenedor.
- Prototipado de asistentes con contexto largo: el motor NInfer usa cache KV paginada y un lote fijo de 1 a 8 peticiones, apropiado para un servicio de un solo usuario o un pequeno equipo con conversaciones multi-turno largas.
- Decodificacion de baja latencia en Windows: el fork `ninfer-windows` compila para `sm_89` (RTX 4080/4090) con CUDA Graphs y sin Python en la ruta critica, lo que reduce la sobrecarga por token en entornos de escritorio.
- Evaluacion de arquitecturas hibridas: investigadores que quieran medir el comportamiento de gated-delta-net, QSA, hyper-connections y PLE en un modelo real pueden usar este artefacto como banco de pruebas reproducible en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 20 GiB de pesos residentes en dispositivo; la tabla PLE de 21,76 GB permanece en RAM de host y se decodifica fila a fila.
- GPU objetivo del fork: `sm_89`, es decir, RTX 4080 y RTX 4090 (24 GB). El NInfer original de Neroued apunta a `sm_120a` y RTX 5090.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 4080 (16 GB queda justa; la model card cita 24 GB como objetivo). Requiere ademas RAM de host suficiente para la tabla PLE de 21,76 GB.
- Opciones de despliegue: exclusivamente `ninfer.exe` y `ninfer-serve.exe` del fork `zjwan461/ninfer-windows`, compilado con MSVC 2022 y CUDA 13.x. No compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni sglang.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer (este) | 35B totales / 3B activos | 1.048.576 posiciones declaradas | Apache 2.0 | Solo NInfer (fork Windows) | Hugging Face, 43 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 posiciones declaradas | Apache 2.0 | Ecosistema estandar (transformers, vLLM, etc.) | Hugging Face, oficial |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el formato: el artefacto NInfer solo se ejecuta en el motor del fork, mientras que el checkpoint oficial es portable.

## Limitaciones y advertencias

- Compatibilidad restringida: el contenedor `.ninfer` no lo puede leer ningun runtime convencional; sin el fork `ninfer-windows` compilado con la ruta Qwen4, el artefacto es inutilizable.
- Plataforma: el fork esta orientado a Windows con MSVC 2022 y CUDA 13.x; no se documenta soporte para Linux en esta variante.
- Requisito de RAM de host: la tabla PLE de 21,76 GB debe residir en memoria del sistema, lo que exige equipos con al menos 32 GB de RAM ademas de la VRAM.
- Lote fijo de 1 a 8 peticiones: el motor no esta disenado para servir cargas concurrentes altas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de los modelos generativos.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Uso comercial: la licencia Apache 2.0 del artefacto lo permite, pero conviene verificar la licencia del checkpoint base Qwen4-35B-A3B antes de desplegar en produccion.
- Cuantizacion agresiva en expertos (q4/q5): puede degradar la calidad frente al checkpoint en bf16; no se han publicado evaluaciones comparativas.
- Modelo con pocas descargas (43) y cero likes: sin validacion comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer original (Neroued): https://github.com/Neroued/ninfer
- Fork para Windows: https://github.com/zjwan461/ninfer-windows
