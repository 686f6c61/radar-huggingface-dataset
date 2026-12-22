# wallawalla47/Qwen3.8-27B-Uncensored-NVFP4-NInferV3

## Resumen

Qwen3.8-27B-Uncensored-NVFP4-NInferV3 es un artefacto de un solo fichero en formato `.ninfer` (NInfer V3) construido por el usuario wallawalla47 a partir del checkpoint orcarouter/Qwen3.8-27B-Uncensored-NVFP4, un build multimodal de Qwen3.8-27B en precision mixta NVFP4/FP8 con la alineacion de seguridad eliminada mediante abliteration. El artefacto empaqueta el backbone de texto, la torre de vision, el companero MTP y dos componentes adicionales de decodificacion especulativa (un modelo borrador DFlash2 de 5 capas y una cabeza de propuesta indexada de 131.072 filas) para ejecutarse sin paso de conversion en los motores Infernix y NInfer sobre NVIDIA RTX 5090 (sm_120a).

El modelo resuelve un problema de despliegue: ofrece un checkpoint de 27.000 millones de parametros con cuantizacion de 4 bits (NVFP4 W4A4 en las proyecciones MLP de las capas 0-55) y contexto nativo de 262.144 tokens en un unico fichero de 23,7 GB, listo para servir con rutas de decodificacion aceleradas. La arquitectura es un backbone hibrido de la familia Qwen3.5 con 64 capas que alterna atencion lineal Gated Delta-Net con atencion completa cada cuarta capa, hidden 5120 y vocabulario de 248.320 tokens.

Su relevancia actual radica en dos factores: la cuantizacion NVFP4 nativa para GPUs Blackwell (serie RTX 50 y datacenter) y la inclusion de decodificacion especulativa (MTP, DFlash2 y cabeza de propuesta) que reduce la latencia de decodificacion en cargas agénticas de codigo. La licencia Apache 2.0 y el soporte multimodal (imagen, video y texto) lo hacen atractivo para investigacion, aunque la abliteration impone advertencias serias de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3.5: 64 capas, Gated Delta-Net (atencion lineal) + atencion completa cada 4 capas; torre de vision qwen3_5_vision (profundidad 27) |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (W4A4, 112 objetos), FP8 E4M3 con escalas por fila (146 objetos), BF16 (579), FP32 (96), Q4 (55), Q5 (54), Q8 (28), Q6 (1), INT32 (1 tabla de indices) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer V3, fichero unico); checkpoint fuente en `compressed-tensors` (llmcompressor) |
| Tamano del repositorio | 23,7 GB |
| Hidden size | 5120 |
| Vocabulario | 248.320 tokens |
| Libreria | ninfer |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El backbone de texto pertenece a la familia Qwen3.5 y combina 64 capas con atencion lineal Gated Delta-Net (GDN) intercalada con atencion completa cada cuarta capa, un patron hibrido que reduce el coste cuadratico en contextos largos manteniendo la capacidad de recuperacion de la atencion completa. El hidden size es 5120 y el vocabulario alcanza 248.320 tokens. La torre de vision qwen3_5_vision, de profundidad 27, procesa entradas de imagen y video, lo que habilita el pipeline image-text-to-text.

La cuantizacion se realizo en dos etapas. Primero, orcarouter produjo un checkpoint `compressed-tensors` de precision mixta con `llmcompressor`: 112 objetos NVFP4 (proyecciones MLP de las capas 0-55) y 144 objetos FP8 E4M3 con escalas por canal (proyecciones de atencion y GDN de todas las capas, mas las MLP de las capas 56-63). Despues, el conversor NInfer V3 (receta `qwen3_8_27b_nvfp4_orcarouter`, ejecutada en CPU en unos 12 minutos) importo esos pesos de forma bit-exacta sin re-cuantizacion, y solo re-cuantizo a FP8 con escala por fila (`fp8_row_maxabs`) el embedding y la cabeza de salida, con error relativo maximo de dequantizacion de 0,034 y 0,023 respectivamente frente al BF16 fuente (limite: 0,07, medio ULP de FP8 E4M3). Las proyecciones a/b de GDN permanecen en BF16, igual que normas, convoluciones y `dt_bias`/`a_log`.

La innovacion tecnica del artefacto son los componentes de decodificacion especulativa anadidos: el companero MTP de Qwen3.5 (cabeza abliterada del modelo fuente), un modelo borrador DFlash2 de 5 capas con atencion deslizante (ventana 2048, selector de rango 256 / top-16) y una cabeza de propuesta indexada de 131.072 filas extraida de la cabeza de salida original, que habilita borrador por copia/propuesta con `--lm-head-draft`. En tiempo de ejecucion, las proyecciones NVFP4 alimentan kernels W4A4 que dequantizan pesos al vuelo contra las escalas almacenadas y cuantizan activaciones dentro del kernel.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) segun las etiquetas del modelo.
- Capacidad multimodal: entrada de imagen y video mediante la torre de vision qwen3_5_vision.
- Comprension de codigo y matematicas, orientada a cargas agénticas segun las etiquetas `agentic` y `reasoning`.
- Soporte de contexto largo: 262.144 tokens nativos, adecuado para repositorios completos o documentos extensos.
- Decodificacion especulativa integrada: MTP, DFlash2 y cabeza de propuesta indexada para reducir latencia de decodificacion.
- Multilingue limitado a ingles y chino.
- Comportamiento sin rechazo (abliterated): el modelo cumple solicitudes que el Qwen3.8-27B original rechazaria.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; las etiquetas `agentic` sugieren compatibilidad con flujos de agentes, pero no se detalla.

## Casos de uso

- Investigacion de mecanismos de rechazo e interpretabilidad: el modelo permite estudiar como la abliteration modifica el comportamiento de rechazo en un backbone Qwen3.5 de 27B, comparando respuestas frente al checkpoint original en tareas controladas de red-teaming y evaluacion de robustez.
- Analisis de documentos largos con imagenes: con 262.144 tokens de contexto y torre de vision, se pueden procesar informes extensos con figuras, tablas escaneadas o capturas de pantalla en una sola pasada sin troceado.
- Servicio de inferencia de baja latencia en RTX 5090: el artefacto `.ninfer` se carga directamente con `infernix-serve` o `ninfer-serve` sin conversion, y las rutas especulativas (MTP, DFlash2, `--lm-head-draft`) reducen el tiempo hasta el primer token y aceleran la decodificacion en cargas interactivas.
- Replay agéntico de codigo: segun el autor, Infernix sirvio el 90 % de los tokens de prompt desde su cache de prefijo y alcanzo el primer token en aproximadamente la mitad del tiempo medio de NInfer en un replay agéntico de codigo sobre el modelo de 27B.
- Prefill de prompts largos en pipelines de evaluacion: Infernix prefija prompts largos entre 1,3 y 1,5 veces mas rapido que NInfer con la misma calidad, lo que resulta util en baterias de evaluacion con muchos documentos de entrada.
- Cuantizacion y despliegue en GPUs Blackwell: el formato NVFP4 W4A4 esta pensado para sm_120a (RTX 5090) y arquitecturas Blackwell de datacenter, lo que permite servir un modelo de 27B en 23,7 GB de pesos.
- Estudio de cuantizacion de precision mixta: el fichero `qwen3_8_27b_nvfp4-uncensored.ninfer.conversion.json` incluido documenta el tratamiento por tensor y sirve como referencia para reproducir recetas NVFP4/FP8 con `compressed-tensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es comparativo entre motores, no frente a otros modelos: en un replay agéntico de codigo sobre el modelo de 27B, Infernix sirvio el 90 % de los tokens de prompt desde su cache de prefijo, alcanzo el primer token en aproximadamente la mitad del tiempo medio de NInfer y prefija prompts largos entre 1,3 y 1,5 veces mas rapido, medido sobre el artefacto oficial de 27B de NInfer.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 23,7 GB, por lo que la inferencia requiere al menos unos 24 GB de VRAM para los pesos, mas overhead de contexto KV y buffers de activacion; con 262.144 tokens de contexto el consumo de KV crece de forma significativa y no se dispone de cifra exacta.
- GPU objetivo: NVIDIA RTX 5090 (sm_120a) segun el autor; el formato NVFP4 esta disenado para arquitecturas Blackwell.
- GPU de datacenter Blackwell: compatible por arquitectura, aunque no se documenta soporte explicito en la informacion disponible.
- GPUs consumer: cabe en RTX 5090 (32 GB); en GPUs Ampere o Ada sin soporte NVFP4 nativo no se garantiza la ejecucion de los kernels W4A4.
- Opciones de despliegue: Infernix (recomendado por el autor, `infernix-serve`), NInfer (`ninfer-serve`) y ninfer-custom. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo la comparativa relativa Infernix frente a NInfer descrita en la seccion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-NVFP4-NInferV3 | 27B | 262.144 | NVFP4/FP8 mixta, `.ninfer` | Apache 2.0 | Hugging Face, 6.452 descargas |
| orcarouter/Qwen3.8-27B-Uncensored-NVFP4 | 27B | no disponible | `compressed-tensors` NVFP4/FP8 | no disponible | Hugging Face (modelo base) |
| Qwen3.8-27B original | 27B | no disponible | no disponible | no disponible | no disponible en la informacion |

La comparativa se limita al modelo base y al checkpoint fuente, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. El artefacto NInferV3 se distingue del checkpoint orcarouter por el formato de fichero unico, la inclusion de los componentes de decodificacion especulativa (DFlash2 y cabeza de propuesta) y la re-cuantizacion a FP8 del embedding y la cabeza de salida.

## Limitaciones y advertencias

- Abliteration: la alineacion de seguridad fue eliminada sustancialmente del checkpoint fuente por orcarouter, por lo que el modelo cumplira solicitudes que el Qwen3.8-27B original rechazaria. El autor lo libera estrictamente para investigacion legitima (interpretabilidad, estudio de mecanismos de rechazo, red-teaming y evaluacion de robustez) y exige anadir capas propias de seguridad y moderacion antes de exponerlo a otros usuarios.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de 27B cuantizado a 4 bits, puede generar contenido incorrecto con aparente confianza.
- Error de cuantizacion: el embedding y la cabeza de salida se re-cuantizaron a FP8 con error relativo maximo de 0,034 y 0,023 frente al BF16 fuente; el resto de pesos NVFP4 y FP8 se importaron bit-exactos.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: 262.144 tokens nativos, pero el consumo de memoria KV a esa longitud no esta cuantificado en la informacion disponible.
- Compatibilidad de hardware: el formato NVFP4 requiere GPUs Blackwell (sm_120a); no se documenta funcionamiento en GPUs anteriores.
- Ecosistema: solo se mencionan Infernix, NInfer y ninfer-custom; no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Tool calling: no confirmado explicitamente; las etiquetas `agentic` sugieren soporte, pero no se detalla.
- Licencia: Apache 2.0 permite uso comercial, pero la naturaleza abliterated del modelo traslada al usuario la responsabilidad legal y etica del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-Uncensored-NVFP4-NInferV3
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-NVFP4
- Repositorio Infernix: https://github.com/Wallawalla47/Infernix
- Benchmarks Infernix vs NInfer: https://github.com/Wallawalla47/Infernix#qwen38-27b-infernix-vs-ninfer
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio ninfer-custom: https://github.com/Wallawalla47/ninfer-custom
- Receta de conversion: https://github.com/Wallawalla47/ninfer-custom/blob/master/tools/convert/official_recipes.py
