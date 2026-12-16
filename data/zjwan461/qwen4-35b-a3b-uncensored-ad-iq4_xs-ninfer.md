# zjwan461/Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer

## Resumen

Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer es un artefacto de inferencia en formato `.ninfer` (contenedor propietario de la librería NInfer, versión 3) que empaqueta en un único fichero de 45,25 GB el modelo Qwen4-35B-A3B Uncensored de AtomicChat, una variante sin censura (mediante *abliteration*) del modelo base Qwen/Qwen4-35B-A3B de Alibaba, publicado bajo licencia Apache-2.0. El repositorio no entrena ni modifica pesos: reescribe el contenedor a partir de los GGUF originales (shard AD-IQ4_XS para texto y MTP, shard Q8_0 para la tabla PLE n-gram, y `mmproj` BF16 para la torre de visión).

El modelo es un transformer híbrido de tipo MoE con 40 capas, dimensión oculta 2048 y 256 expertos enrutados con top-8 (ancho 512, más un experto compartido de ancho 512). Incorpora atención híbrida con componentes GDN y QSA, *hyper-connections* (4 streams, low-rank 256), un indexador 4x128 con presupuesto 2048, cabezal de predicción multi-token (MTP) para decodificación especulativa y una torre de visión de 27 capas x 1152 con patch 16 y merge 2. El contexto máximo declarado en el ejemplo de ejecución es de 262.144 tokens.

Su relevancia es acotada pero técnica: demuestra el empaquetado de un modelo multimodal MoE de ~35B en un contenedor único con cuantización mixta IQ4_XS/Q4_K/Q8_0/Q5_K/BF16 y decodificación especulativa MTP, pero solo es ejecutable con el motor NInfer (Windows/CUDA), no con transformers, vLLM, sglang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (`Qwen4ExpForCausalLM`, familia Flash-Next): 40 capas, hidden 2048, atención híbrida (GDN + QSA), hyper-connections (4 streams, low-rank 256), indexer 4x128 con presupuesto 2048 |
| Parametros totales | 35B (según nomenclatura del modelo); tamaño del artefacto 45.246.764.800 B (45,25 GB) |
| Parametros activos | ~3B (según nomenclatura A3B); 256 expertos enrutados, top-8, ancho 512, más experto compartido de ancho 512 |
| Longitud de contexto | 262.144 tokens (valor usado en el comando de ejecución de la model card) |
| Tipos de cuantizacion | Mixta: IQ4_XS (expertos), Q4_K (down), Q8_0/Q5_K (proyecciones), BF16 (router y torre de visión), Q8_0 (tabla PLE n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3, un solo fichero); origen GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B pertenece a la familia Flash-Next de Qwen y es un transformer híbrido con mezcla de expertos: 40 capas, dimensión oculta 2048, 16 cabezas de atención y 2 KV, 256 expertos enrutados con selección top-8 y ancho 512, más un experto compartido de ancho 512. La atención combina mecanismos GDN (16x128 / 32x128) y QSA, con *hyper-connections* de 4 streams y rango bajo 256, y un indexador de 4x128 con presupuesto 2048. Incluye un bloque MTP (`blk.40.nextn.*`, 6 tensores) para decodificación especulativa y una tabla PLE n-gram de 160.003.584 filas x 128 en Q8_0, con constantes de hash (`ple.layer_multipliers`, `head_vocab_sizes`, `head_offsets`) alineadas con la configuración del modelo sin censura.

La variante Uncensored de AtomicChat aplica *abliteration* sobre el modelo base para reducir los rechazos del modelo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base o en la variante sin censura. El artefacto NInfer no entrena: convierte los GGUF originales (texto y MTP desde el shard AD-IQ4_XS, tabla PLE desde el shard Q8_0 porque el formato Q4_1 del release AD-IQ4_XS no está soportado por el conversor, y torre de visión desde `mmproj` BF16), validando 19 campos de cabecera antes de escribir el contenedor.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa MTP (`--spec mtp --draft-tokens 3`, 49,3 % de aceptación y 2,48 tokens por ronda en la validación del autor).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B (no se detallan métricas).
- Generación de código: no se documentan capacidades específicas en la información disponible.
- Visión multimodal: pipeline `image-text-to-text` con torre de visión de 27 capas x 1152, patch 16 y merge 2 (`qwen3vl_merger`); en la validación identificó correctamente una imagen de un círculo rojo ("Red circle.") con 53,3 ms de etapa de visión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponibles.
- Modo sin censura (*abliteration*): reduce los rechazos del modelo base, con las implicaciones de seguridad que ello conlleva.
- Contexto largo: hasta 262.144 tokens según el ejemplo de ejecución.
- Inferencia con concurrencia: `--max-concurrency 2` en el ejemplo del autor.

## Casos de uso

- Investigación sobre *abliteration* y seguridad de modelos: el artefacto permite reproducir el comportamiento de una variante sin censura de un MoE multimodal de 35B para estudiar qué rechazos se eliminan y con qué coste en calidad, usando el motor NInfer en una GPU con CUDA.
- Evaluación de decodificación especulativa MTP: el bloque MTP incluido (`blk.40.nextn.*`) permite medir tasas de aceptación y tokens por ronda en un modelo MoE grande; el autor reporta 49,3 % de aceptación con 3 tokens de borrador.
- Procesamiento de documentos largos con contexto de 262.144 tokens: análisis de contratos, informes o bases de código extensas en una sola pasada, siempre que el despliegue se haga sobre NInfer en Windows con CUDA.
- Descripción y análisis de imágenes en pipelines internos: la torre de visión BF16 integrada permite tareas image-text-to-text (etiquetado, descripción, preguntas sobre imágenes) con una latencia de etapa de visión de ~53 ms en el hardware de validación.
- Despliegue en estaciones de trabajo Windows con GPU consumer o profesional: el contenedor único de 45,25 GB con cuantización IQ4_XS reduce los requisitos de VRAM frente a BF16 y se ejecuta mediante `ninfer-serve.exe` con API de servidor.
- Prototipado de asistentes conversacionales sin restricciones de contenido en entornos controlados: útil para pruebas de robustez o generación creativa sin filtros, con la advertencia de que el modelo no incorpora salvaguardas.
- Benchmarking de cuantizaciones mixtas: comparar la calidad de IQ4_XS en expertos frente a Q8_0 en la tabla PLE y BF16 en visión dentro de un mismo contenedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de validación de inferencia en una MIG slice de H20 (78 SMs), build sm_90, decodificación greedy:

| Prueba | Resultado |
|---|---|
| Carga del modelo | `weights ready 20.2 GiB`, motor listo en 34,5 s |
| Texto, `--spec none` | "The capital of France is" → "Paris."; 189,0 tok/s |
| MTP, `--spec mtp --draft-tokens 3` | 69 borradores / 34 aceptados, 49,3 % de aceptación, 2,48 tok/ronda |
| Visión, `--vision` | imagen de círculo rojo → "Red circle."; etapa de visión 53,3 ms, 178,9 tok/s |

## Requisitos de hardware

- VRAM estimada: el autor reporta `weights ready 20.2 GiB` en carga, es decir, aproximadamente 20-21 GiB de pesos en memoria; hay que sumar la caché KV para el contexto configurado (hasta 262.144 tokens con `--kv-capacity auto`), por lo que el consumo real depende del contexto y de la concurrencia.
- GPU recomendadas: el autor validó en una MIG slice de H20 con 78 SMs (build sm_90); los builds publicados de `ninfer-windows` son sm86, sm89 y sm120a, lo que cubre arquitecturas Ampere (RTX 30xx, A100 sm80 no listado), Ada (RTX 40xx) y Blackwell (RTX 50xx).
- GPU consumer: con ~20 GiB de pesos, encaja en GPUs de 24 GB (RTX 3090, RTX 4090) solo con contexto moderado; para contexto largo o concurrencia se necesita una GPU de 48 GB o superior (A6000, H20, H100).
- Opciones de despliegue: exclusivamente NInfer (`ninfer.exe` / `ninfer-serve.exe`) en Windows con CUDA. No es compatible con transformers, vLLM, sglang ni llama.cpp.
- Latencia y throughput: 189,0 tok/s en texto sin especulación y 178,9 tok/s con visión en la MIG slice de H20; carga del motor en 34,5 s. No hay datos de latencia por token ni de throughput con concurrencia > 1.
- Decodificación especulativa: `--spec mtp --draft-tokens 3`; `--lm-head-draft` no está disponible porque el artefacto no incluye cabezal de propuesta indexado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer (este) | 35B totales, ~3B activos (MoE) | 262.144 tokens (según ejemplo) | `.ninfer` / solo NInfer | Apache-2.0 | Hugging Face, 0 descargas |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales, ~3B activos (MoE) | no disponible | GGUF / llama.cpp y compatibles | Apache-2.0 | Hugging Face (modelo base de este artefacto) |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | safetensors / transformers, vLLM | Apache-2.0 | Hugging Face (modelo base original) |

La diferencia principal frente a los otros dos es el contenedor: el artefacto NInfer integra texto, MTP, tabla PLE y visión en un solo fichero, pero pierde portabilidad al no poder cargarse en los motores estándar. No se dispone de datos de benchmarks para comparar calidad entre las tres variantes.

## Limitaciones y advertencias

- El formato `.ninfer` solo lo lee el motor NInfer (`ninfer.exe` / `ninfer-serve.exe`); no es utilizable con transformers, vLLM, sglang ni llama.cpp, lo que limita su integración en infraestructura estándar.
- La variante Uncensored aplica *abliteration*, por lo que elimina o reduce los rechazos de seguridad del modelo base; no es apta para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad para esta variante; el modelo base tampoco tiene métricas en la información disponible.
- La tabla PLE n-gram del artefacto no proviene del shard AD-IQ4_XS original (que usa Q4_1, no soportado), sino del shard Q8_0 del mismo modelo; esto cambia la precisión de esa tabla respecto al release de referencia.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificación.
- El contexto de 262.144 tokens es el valor del ejemplo de ejecución, no una especificación verificada; el consumo de VRAM de la caché KV a esa longitud no está cuantificado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (16 de diciembre de 2026): no hay evidencia de uso comunitario ni de mantenimiento.
- La licencia Apache-2.0 del artefacto no exime de las obligaciones de atribución ni de las restricciones derivadas del modelo base y de la variante sin censura.
- `--lm-head-draft` no está disponible; en algunas versiones del motor se rechaza o se ignora, lo que puede afectar a configuraciones de decodificación especulativa.
- Solo se ha validado en una MIG slice de H20 con build sm_90; el rendimiento en GPUs consumer (sm86/sm89/sm120a) no está medido.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/zjwan461/Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer
- Modelo base GGUF (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor NInfer para Windows: https://github.com/zjwan461/ninfer-windows
