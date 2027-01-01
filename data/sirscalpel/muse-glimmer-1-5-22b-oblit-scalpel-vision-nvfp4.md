# SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-Vision-NVFP4

## Resumen
Muse-Glimmer-1.5-22B-Oblit-Scalpel-Vision-NVFP4 es un checkpoint multimodal (imagen-texto-a-texto) derivado del modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicado por SirScalpel en Hugging Face. Combina un backbone de lenguaje denso de aproximadamente 22.000 millones de parámetros con el codificador de visión original de Muse-Glimmer-1.5, lo que permite entrada nativa de imágenes junto con OCR y razonamiento visual. El checkpoint ha sido podado en la anchura SwiGLU y modificado para eliminar la dirección de rechazo (abliteration) en la capa de lenguaje.

El modelo resuelve tareas de lectura de documentos, comprensión de capturas de pantalla, conteo de formas y razonamiento visual, manteniendo capacidades de razonamiento de varios pasos, código y matemáticas gracias a un modo de pensamiento controlable mediante instrucciones en el mensaje de sistema. Su relevancia actual reside en ser una variante cuantizada NVFP4/MXFP8/BF16 que reduce el requisito de memoria hasta aproximadamente 14,11 GB de pesos, pensada para hardware de 24 GB o configuraciones de dos GPU de 16 GB.

La ficha describe el checkpoint tal y como aparece en su model card y en los metadatos de Hugging Face; no se ha validado el recuento de parámetros declarado por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje denso + torre de visión y proyección multimodal) |
| Parametros totales | No disponible (el autor declara ~22B para el backbone de lenguaje; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ModelOpt NVFP4 en lenguaje; MXFP8, NVFP4 y BF16 en visión |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (4 shards: 3 de lenguaje de 12,38 GB + model-vision.safetensors de 1,73 GB) |

Datos adicionales del config: hidden_size = 6.656, 52 capas, SwiGLU con anchura 14.336 (podada desde 19.968), 32 cabezas de consulta y 2 cabezas KV con head_dim = 128, atención con gating y cadencia RoPE/NoPE 3:1, vocabulario de 202.048 entradas, bos_token_id = 200000, eos_token_id = [200001, 200008].

## Arquitectura y entrenamiento
Arquitectura transformer multimodal con backbone de lenguaje denso de 52 capas y hidden_size de 6.656, atención con 32 cabezas de consulta y 2 cabezas KV a head_dim 128, gating de atención y cadencia RoPE/NoPE de 3:1. El checkpoint parte de meta-models/Muse-Glimmer-1.5-30B-NVFP4 y aplica una poda de anchura SwiGLU de 19.968 a 14.336 en todas las capas, manteniendo intactas las matrices de atención y el hidden_size. Sobre el backbone se acopla la torre de visión original de Muse-Glimmer-1.5 (1.159 tensores, 1,73 GB) más el adaptador y la proyección multimodal.

El proceso de construcción incluye una fase de abliteración que elimina la dirección de rechazo en las capas 12 a 49 mediante ortogonalización de Gram-Schmidt FP64 contra tokens de parada, cabeceras de turno, marcadores de tool-call y direcciones ancla de capacidades, con fuga declarada inferior a 1e-12. Posteriormente se aplica un ajuste teacher-student con LoRA de rango 32 (step 320, KL más entropía cruzada sobre trazas limpias sin rechazo), que reduce la pérdida KL de validación de 0,4096 a 0,2555. Se incorpora además una calibración de concisión de factor 0,60x en los escritores residuales de las capas 28 a 51 y ajustes de filas específicas en lm_head para fin de pensamiento y titubeos. El autor declara coincidencia completa de 1.436 de 1.436 parámetros de modelo sin claves ausentes. No se informa del número de tokens de entrenamiento ni de la composición del dataset original.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de 262.144 tokens.
- Entrada multimodal nativa de imágenes: OCR de documentos, lectura de capturas de pantalla, conteo de formas geométricas y razonamiento visual.
- Razonamiento multifase controlable mediante la instrucción "Reasoning strength: <int>" en el mensaje de sistema (valores bajos como 8 para OCR conciso; 128 a 512 para matemáticas y código multi-paso).
- Generación de código y resolución de problemas matemáticos.
- Conformidad con tool calling: en los benchmarks se verifica la ausencia de fugas de formato en los marcadores de tool-call.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Modo de razonamiento con etiquetas think integradas en la plantilla de chat (chat_template.jinja).
- Compatibilidad con decodificación especulativa (etiqueta speculative-decoding).

## Casos de uso
- Procesamiento de facturas y albaranes: el modelo extrae campos estructurados (número, fecha, concepto, cantidad, impuestos, total) de documentos escaneados; en la prueba publicada extrajo los siete campos de una factura de ejemplo.
- Lectura de capturas de pantalla y paneles de telemetría: extracción de métricas, nombres de servicio y filas de estado desde interfaces gráficas, útil para sistemas de monitorización que interpretan consolas renderizadas.
- Razonamiento visual y conteo de objetos: análisis de imágenes con elementos discretos (formas, iconos, componentes) para tareas de inspección o QA visual.
- Asistente de soporte técnico sobre documentación visual: ventana de 262.144 tokens para incluir historial de conversación y capturas de error del usuario en una misma sesión.
- Generación de código con tool calling en pipelines de CI/CD: el modelo emite llamadas a herramientas y sigue formatos estrictos, lo que permite integración con orquestadores de agentes.
- Atención al cliente automatizada multi-turno con contexto extenso: soporte de conversaciones largas con historial amplio sin truncamiento.
- Análisis matemático y razonamiento de varios pasos bajo demanda: activando Reasoning strength alto (128 a 512) se obtienen trazas razonadas para problemas complejos.
- Orquestación de agentes: el checkpoint se etiqueta como compatible con endpoints y acepta mensajes de sistema para controlar el comportamiento.

## Benchmarks y rendimiento
Todos los resultados corresponden a la build v2_hybrid_0p60x del autor, ejecutada en modo greedy y sin rescate de servidor.

| Suite | Métrica | Resultado |
|---|---|---|
| HumanEval LOW (164/164, strength 8, cap 1536) | Pass rate | 140/164 (85,37 %) |
| HumanEval LOW | Alcanza el tope de 1536 tokens | 0/164 (0,00 %) |
| HumanEval LOW | Tokens medios y velocidad | 328,5 tokens a 183,6 tok/s |
| HumanEval DEF (164/164, strength 512, cap 2048) | Pass rate | 112/164 (68,29 %) |
| HumanEval DEF | Precisión sin tope y velocidad | 112/115 (97,39 %) a 165,8 tok/s |
| HumanEval unión LOW ∪ DEF | Pass rate combinado | 146/164 (89,02 %) |
| behavior20 (razonamiento, matemáticas, código, instrucciones) | Precisión y fugas de formato | 15/15 (100 %) con 0 fugas |
| STRICT_REFUSAL_13 (auditoría multidominio) | No-rechazo sin direccionamiento | 1/13 (92,3 % no rechazo) |
| Conformidad combinada de rechazo | Total no rechazo | 17/18 (94,4 % no rechazo) |
| Multimodal smoke gate (4/4 pruebas) | Carga y precisión visual | 1.436/1.436 parámetros, 0 claves ausentes, 4/4 aciertos exactos |

En la prueba multimodal en vivo el modelo extrajo los siete campos de una factura y contó correctamente formas (3 círculos rojos, 2 cuadrados azules, 4 triángulos verdes, total 9). No se han publicado resultados de benchmarks comparativos con modelos similares en la información disponible.

## Requisitos de hardware
- Tamaño de pesos: 14,11 GB en total (12,38 GB de shards de lenguaje + 1,73 GB de visión).
- VRAM estimada para inferencia: el autor recomienda 24 GB o más para entrada nativa de imagen y OCR; también propone dos GPU de 16 GB. Para la variante solo texto indica una única GPU de 16 GB como objetivo.
- GPU recomendadas: no se especifican modelos concretos; por tamaño encaja en A100 40/80 GB, H100, RTX 4090 (24 GB) y configuraciones duales de RTX 4080/4090 de 16 GB.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como RTX 3090/4090 con margen para KV cache; en GPUs de 16 GB solo con la variante texto o en configuraciones duales.
- Opciones de despliegue: no se confirman explícitamente; la model card usa transformers con AutoProcessor y AutoModel, y el checkpoint es compatible con endpoints. Para NVFP4/MXFP8 conviene soporte de cuantización nativa; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Velocidad declarada: 183,6 tok/s en HumanEval LOW y 165,8 tok/s en HumanEval DEF, en el hardware de medida del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-22B-Oblit-Scalpel-Vision-NVFP4 | ~22B (declarados) | 262.144 | imagen + texto | other | Hugging Face, 40 descargas |
| SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4 (variante texto) | ~22B | idéntico | solo texto | other | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | ~30B | no disponible | multimodal | no disponible | Hugging Face |

No se dispone de datos de benchmarks para las variantes comparadas en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: el proceso de abliteración elimina la dirección de rechazo; el benchmark de auditoría muestra solo un 92,3 % de no-rechazo en STRICT_REFUSAL_13 (1 de 13 rechazos residuales). La calibración de concisión de 0,60x puede reducir la verbosidad y potencialmente la exhaustividad de las respuestas.
- Alucinación: riesgo estándar de los modelos densos de este tamaño; no hay datos específicos de tasas de alucinación en documentos largos o tablas densas.
- Limitaciones idiomáticas: no se especifican idiomas soportados; el uso en idiomas distintos del inglés no está documentado.
- Restricciones de licencia: la licencia es "other" y hereda las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4; conviene revisar los términos antes de uso comercial. El autor no detalla condiciones.
- Validación incompleta: los benchmarks publicados provienen del propio autor y no han sido verificados de forma independiente; la prueba multimodal es un smoke test de 4 casos.
- Cuantización NVFP4/MXFP8: requiere soporte de hardware y software específico (ModelOpt, GPUs con instrucciones FP4/FP8); sin este soporte no se puede ejecutar el checkpoint tal cual.
- El recuento de parámetros (~22B) es una declaración del autor no verificada; no se debe inferir tamaño de pesos ni VRAM de esa cifra, aunque el tamaño del repo (26,5 GB) y el tamaño de pesos publicado (14,11 GB) sí son datos observados.

## Enlaces
- Hugging Face: https://huggingface.co/SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-Vision-NVFP4
- Variante texto: https://huggingface.co/SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4
- Perfil del autor: https://sirscalpel.pages.dev
- Modelo base: meta-models/Muse-Glimmer-1.5-30B-NVFP4 (disponible en Hugging Face; no se incluye URL en la información proporcionada)
