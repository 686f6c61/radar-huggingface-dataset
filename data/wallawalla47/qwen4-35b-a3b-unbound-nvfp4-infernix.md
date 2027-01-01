# wallawalla47/Qwen4-35B-A3B-Unbound-NVFP4-Infernix

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4-Infernix es un artefacto cuantizado en NVFP4 del modelo multimodal Qwen4-35B-A3B-Unbound (v2.0, checkpoint BF16) de nokeep, empaquetado para el motor de inferencia Infernix. Se trata de un modelo de mezcla de expertos (MoE) de 40 capas con 256 expertos enrutados por capa y ocho seleccionados por token, con torre de visión, capacidad de conversación, razonamiento y decodificación especulativa (MTP y DFlash2). Lo publica wallawalla47 dentro de un proyecto de carácter personal (hobby), no de un laboratorio corporativo.

El modelo resuelve el problema de ejecutar un MoE multimodal de ~35B parámetros totales con solo ~3B activos en hardware de consumo, concretamente una GPU Blackwell de 32 GB (RTX 5090). La cuantización NVFP4 se aplica únicamente a los expertos enrutados (códigos E2M1 con una escala E4M3 por cada 16 pesos y un multiplicador FP32 por matriz), mientras que las capas densas de texto, los embeddings y la torre de visión conservan la precisión original.

Su relevancia radica en que combina cuantización NVFP4 nativa de Blackwell, decodificación especulativa (drafter MTP + DFlash2) y tablas n-gram PLE externas para mantener fidelidad con el checkpoint original, algo poco habitual en cuantizaciones de modelos MoE de este tamaño. El artefacto principal ocupa 25,98 GB y requiere descargar además una tabla n-gram PLE independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 40 capas, 256 expertos enrutados por capa, 8 seleccionados por token |
| Parametros totales | 35B (según nomenclatura del modelo base; ningún desglose detallado en la información disponible) |
| Parametros activos | 3B (según nomenclatura A3B; dato declarado por la nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `--max-context 8192` |
| Tipos de cuantizacion | NVFP4 para expertos enrutados (E2M1 + escala E4M3 por bloque de 16 pesos + multiplicador FP32); BF16 preservado en capas densas, embeddings y torre de visión; modo alternativo `--weights dense8` (pesos densos a 8 bits); drafter MTP con proyecciones Q8 y expertos Q4; DFlash2 con MLP NVFP4 y atención Q8; head screens a 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto propietario `.infernix` (25,975,725,056 bytes) + tabla n-gram PLE externa (`.ngram`) |

## Arquitectura y entrenamiento

La arquitectura es un MoE multimodal de 40 capas con 256 expertos enrutados por capa y 8 seleccionados por token. La model card declara conversión directa desde el checkpoint BF16 v2.0 de nokeep (revisión `0da84d87f50cf834a8bcec7496d6b5f0ebed5306`) mediante la receta `qwen4_35b_a3b_bf16_to_nvfp4`, orientada al motor Infernix. Los expertos enrutados se almacenan como códigos E2M1 con una escala E4M3 por cada 16 pesos y un multiplicador FP32 por matriz; el convertidor fija cada multiplicador en el máximo valor absoluto de la matriz dividido entre 1792 y minimiza el error cuadrático de reconstrucción sobre las escalas de bloque representables. Solo las 30.720 escalas de activación provienen de la exportación NVFP4 original de nokeep, y habilitan el modo opcional `--expert-a4-activations` para prompts.

El artefacto incluye además los componentes de decodificación especulativa: el drafter MTP (proyecciones Q8 y expertos enrutados Q4), DFlash2 de RadixArk (MLP NVFP4 y proyecciones de atención Q8), un proposal head de 131.072 filas y head screens de 2 bits. Las capas densas de texto, los embeddings y la torre de visión conservan la precisión del checkpoint fuente. El modo por defecto (`--weights dense8`) convierte las proyecciones densas grandes y la cabeza de salida a 8 bits al cargar para ahorrar VRAM, lo que puede alterar la salida; el modo `--weights exact` mantiene los pesos densos BF16 almacenados y no modifica ni los expertos cuantizados ni la tabla PLE. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (tags `conversational` y `reasoning`).
- Razonamiento y capacidad declarada de modo de pensamiento (el tag `reasoning` aparece en la ficha; la model card no detalla etiquetas think concretas).
- Procesamiento multimodal de imagen y vídeo mediante entrada `image-text-to-text` y el flag `--vision`; la model card cita una prueba en la que el modelo leyó el título de un gráfico, contó tres círculos rojos y localizó un cuadrado azul a la izquierda de un triángulo verde.
- Decodificación especulativa con drafter MTP, DFlash2 y proposal head de 131.072 filas.
- Modo opcional de activaciones A4 para expertos (`--expert-a4-activations`) usando las escalas de nokeep.
- Soporte de KV cache en int8 mediante `--kv-dtype int8`.
- Soporte multilingüe: no disponible (los idiomas no están declarados en la ficha de Hugging Face).
- Tool calling / function calling y uso en agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en RTX 5090: ejecutar un MoE multimodal de 35B totales y 3B activos con expertos en memoria de vídeo gracias a la cuantización NVFP4 y al modo `dense8`, pensado explícitamente para los 32 GB de la RTX 5090.
- Aplicaciones de visión de documentos y gráficos: analizar tablas, diagramas o capturas y responder preguntas sobre elementos visuales concretos (posición relativa, conteos, títulos), aprovechando la torre de visión que conserva la precisión BF16.
- Asistentes conversacionales de contexto largo: atender diálogos multi-turno manteniendo KV cache en int8 y usando el contexto ampliado (`--max-context`) para reducir el consumo de VRAM durante sesiones prolongadas.
- Despliegue de baja latencia con decodificación especulativa: combinar el drafter MTP y DFlash2 para acelerar la generación en prompts de código y preguntas cortas, verificando la coherencia con los 64 IDs greedy documentados.
- Prototipado de razonamiento con modo de pensamiento: explorar tareas de razonamiento estructurado con prompts de código o matemáticas, y validar la salida frente al modo `exact`.
- Evaluación y benchmarking interno de cuantizaciones: reutilizar la tabla n-gram PLE (BF16 P12 o las variantes FP8) para medir el impacto de la cuantización NVFP4 en fidelidad de salida, ya que el convertidor documenta verificaciones byte a byte de 10.240 expertos.
- Investigación sobre cuantización NVFP4 en MoE: estudiar el esquema E2M1 con escala por 16 pesos y multiplicador FP32 por matriz en modelos de este tamaño, con reportes de conversión incluidos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta verificaciones internas: replay de los 10.240 expertos enrutados comparados byte a byte, comprobación de 1.468 tensores fuente, políticas de entrada y 1.024 filas muestreadas de la tabla BF16 P12 (todas superadas); tres ejecuciones en RTX 5090 con 96 GB de RAM y CUDA 13.4 que produjeron los mismos 64 IDs greedy en un prompt corto de Python con DFlash2 y BF16 P12; y una prueba multimodal con MTP, visión y tabla NVFP4 que resolvió correctamente un gráfico descrito en la sección de capacidades.

## Requisitos de hardware

- VRAM estimada: 25,98 GB para el artefacto `.infernix` más el tamaño de la tabla n-gram elegida (34,49 GB la BF16 P12; 20,48 GB las variantes FP8) si se mantiene residente en memoria. Con `--ngram-residency volume` se libera host RAM a cambio de lecturas de disco; con `--ngram-residency ram` se necesitan aproximadamente 32,1 GiB para BF16 P12 o 19,1 GiB para FP8.
- GPU recomendada: RTX 5090 de 32 GB, la plataforma objetivo declarada por el autor (Blackwell, necesaria para NVFP4); la model card no cita A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; el autor indica que todos los expertos enrutados pueden permanecer en VRAM «cuando el espacio lo permite».
- Opciones de despliegue: exclusivamente `infernix-serve` desde el motor Infernix (repositorio en GitHub de Wallawalla47). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI; de hecho la etiqueta de la model card es `inference: false` para el Hub.
- Latencia y throughput estimados: no disponibles. El arranque documentado usa `--spec auto --draft-tokens auto --lm-head-draft` para activar la decodificación especulativa, sin cifras publicadas.
- Almacenamiento: el autor recomienda una unidad NVMe local y descargar el repositorio completo en su propio directorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor / formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4-Infernix (este) | 35B totales / 3B activos | No disponible (ejemplo con 8192) | NVFP4 expertos + BF16 densos (opción dense8) | Apache 2.0 | Infernix (`.infernix`) |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | No disponible | BF16 | Apache 2.0 (hereda) | Safetensors (checkpoint v2.0) |
| nokeepai/Qwen4-35B-A3B-Unbound-NVFP4 | 35B totales / 3B activos | No disponible | NVFP4 | Apache 2.0 | Exportación NVFP4 de nokeep |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | NVFP4 / Q8 | No disponible | Componente drafter DFlash2 |

Los modelos comparables disponibles en la información son variantes del mismo modelo base y el drafter DFlash2. No se dispone de benchmarks comparativos ni de otros modelos de la misma categoría (MoE multimodal de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Es un proyecto hobby con asistencia de IA declarada por el autor; la propia model card recomienda comprobar las salidas antes de confiar en ellas.
- El modo por defecto `--weights dense8` convierte las proyecciones densas grandes y la cabeza de salida a 8 bits y puede alterar la salida respecto a `exact`; el autor solo documenta coincidencia de 64 IDs greedy en un prompt concreto.
- La tabla n-gram PLE es un requisito externo obligatorio: el artefacto por sí solo no carga; las variantes FP8 usan un redondeo distinto al de la tabla BF16 P12 vinculada en la conversión y pueden cambiar las salidas.
- La verificación byte a byte cubre los 10.240 expertos enrutados, pero no valida de forma independiente los pesos con pérdida del drafter MTP, DFlash2, el proposal head ni los head screens.
- Dependencia de hardware Blackwell (RTX 5090/CUDA 13.4) y del motor Infernix: no hay soporte declarado en los frameworks de inferencia estándar, lo que restringe el portabilidad en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplica la advertencia general de cualquier modelo generativo multimodal.
- Los idiomas soportados no están declarados, por lo que no se garantiza cobertura multilingüe más allá del inglés habitual.
- La ventana de contexto máxima no está publicada; el ejemplo de arranque limita a 8192 tokens y no hay datos sobre un valor nativo del modelo base.
- Licencia Apache 2.0 sin restricciones de uso comercial declaradas, pero el NOTICE y el LICENSE deben conservarse por los cambios de conversión.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/wallawalla47/Qwen4-35B-A3B-Unbound-NVFP4-Infernix)
- [Modelo base: nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- [Checkpoint BF16 v2.0](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/0da84d87f50cf834a8bcec7496d6b5f0ebed5306)
- [Exportación NVFP4 de nokeep](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4/tree/c80ef73e93444ba26afbda5a25b99cff0420bc59)
- [Drafter DFlash2 de RadixArk](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8)
- [Tabla n-gram BF16 P12](https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram)
- [Tabla n-gram FP8 de Qwen](https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram)
- [Tabla n-gram FP8 de RadixArk/NVIDIA](https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix/blob/main/Qwen4-35B-A3B-NVFP4-Infernix.ngram)
- [Motor Infernix en GitHub](https://github.com/Wallawalla47/Infernix)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
