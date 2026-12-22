# WaveCut/Ternary-Bonsai-2-27B-NInfer-v3

## Resumen

Ternary Bonsai 2 27B NInfer v3 es un artefacto de inferencia en formato `.ninfer` (v3) del modelo PrismML Ternary Bonsai 2 27B, publicado por el usuario WaveCut. El modelo base es un transformer de 27.000 millones de parámetros con proyecciones de texto cuantizadas en ternario (2 bits por peso, una escala fp16 cada 128 columnas) y rotación Hadamard, derivado de la familia Qwen3.8-27B. El artefacto empaqueta en un único fichero de 9,52 GB (8,87 GiB) el modelo de texto, la torre de visión de Qwen3.8-27B, una cabeza MTP, un adaptador DFlash2 y una cabeza de propuesta para decodificación especulativa.

La relevancia de este artefacto es doble: por un lado, demuestra que un modelo de 27B puede servirse con un peso de ~9 GB gracias a la cuantización ternaria, lo que lo hace viable en GPU de consumo como la RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell; por otro, introduce un formato y un motor específicos (NInfer-all, fork de NInfer) que no son compatibles con las herramientas estándar de despliegue. El contexto declarado es de 262.144 tokens, y el pipeline es `image-text-to-text`.

Se trata, por tanto, de un artefacto experimental orientado a rendimiento en hardware NVIDIA concreto, no de un modelo de propósito general listo para producción con vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B) con proyecciones ternarias, capas GDN (gated delta network) y torre de visión |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternario 2-bit (`t2_g128_fp16`, escala fp16 por cada 128 columnas) en proyecciones de texto, cabeza de salida y embeddings; BF16/FP32 en controles GDN, normas, convolución, `A_log` y `dt_bias`; MTP en Q8; DFlash2 en Q4 con proyección QKV fusionada en Q8; torre de visión en precisión original de Qwen3.8-27B |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 9.520.051.456 bytes / 8,87 GiB); modelo base también disponible en GGUF y safetensors en repositorios derivados |

## Arquitectura y entrenamiento

El modelo es un transformer de 64 capas con proyecciones de texto ternarias obtenidas de PrismML (códigos de 2 bits con una escala fp16 por cada 128 columnas), rotadas mediante Hadamard. Cada proyección lleva asociado un vector de signos de Hadamard correspondiente al ancho de su entrada, y el motor restaura cada fila de token recuperada aplicando los signos del ancho oculto. Los controles de las capas GDN (A/B), las normas, la convolución, `A_log` y `dt_bias` se mantienen en BF16/FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` a partir de `-exp(A_log)`).

El artefacto integra además tres componentes adicionales: una cabeza MTP (ProCreations/Ternary-Bonsai-2-27B-MTP, cabeza de Qwen3.8-27B ajustada sobre características congeladas de Bonsai 2, en Q8), un adaptador DFlash2 (ProCreations/Ternary-Bonsai-2-27B-DFlash2, adaptador de z-lab entrenado contra Bonsai 2, en Q4 con la proyección QKV fusionada en Q8) y una cabeza de propuesta que reutiliza las filas ternarias de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer. La torre de visión es la de Qwen3.8-27B sin modificar.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es la combinación de cuantización ternaria con rotación Hadamard y decodificación especulativa mediante MTP y DFlash2; con el flag `--lm-head-draft`, los drafters puntúan candidatos sobre la cabeza de propuesta, lo que acelera la decodificación MTP un 4 % manteniendo la misma tasa de aceptación, mientras que DFlash2 no obtiene mejora medible.

## Capacidades

- Generación de texto y razonamiento en el rango de 27B de parámetros, con ventana de contexto de 262.144 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) gracias a la torre de visión de Qwen3.8-27B incluida en el artefacto.
- Decodificación especulativa con dos drafters: MTP (multi-token prediction) y DFlash2.
- Cabeza de propuesta optimizada para los 131.072 tokens más frecuentes, activable con `--lm-head-draft`.
- Plantilla de chat fijada `qwen3_8.jinja`, orientada a la convención de Qwen3.8.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling y modo agente: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un modelo de 27B en GPU de consumo: el artefacto ocupa 8,87 GiB, por lo que puede cargarse en una RTX 3090, RTX 4090, RTX 5090 o RTX PRO 6000 Blackwell con el motor NInfer-all, algo inviable con pesos en BF16 (que rondarían los 54 GB).
- Procesamiento de documentos largos con contexto de 262.144 tokens: análisis de repositorios de código, contratos extensos o transcripciones largas en una sola pasada, gracias a la ventana completa que el motor sirve en un único stream.
- Descripción y razonamiento sobre imágenes: la torre de visión integrada permite tareas de image-text-to-text, como extracción de información de capturas o descripción de diagramas, sin cargar un segundo modelo.
- Aceleración de la generación mediante decodificación especulativa: en escenarios de baja concurrencia, activar MTP con `--lm-head-draft` reduce el coste por token generado un 4 % según las mediciones del autor, útil en asistentes interactivos.
- Investigación sobre cuantización ternaria: el artefacto y su informe de conversión permiten reproducir la conversión desde el GGUF de PrismML con el comando documentado (`python3 -m tools.convert --recipe bonsai2_27b_ternary`) y evaluar el impacto de la rotación Hadamard y las escalas por grupo de 128.
- Evaluación comparativa de motores de inferencia: sirve para medir el rendimiento de NInfer-all frente a otras rutas de despliegue en las GPU soportadas, con perfiles de dispositivo predefinidos en cada tarjeta.
- Despliegue en contenedor en entornos con NVIDIA: la imagen `ghcr.io/iamwavecut/ninfer-all` permite levantar el servicio sin compilar el motor, adecuado para entornos de laboratorio o demostraciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una medición relativa: MTP decodifica un 4 % más rápido con `--lm-head-draft`, manteniendo la tasa de aceptación de drafts, y DFlash2 no muestra mejora medible con ese flag.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 8,87 GiB; con overhead del motor, caché KV para 262.144 tokens y buffers de activación, la VRAM necesaria será superior, aunque la información disponible no cuantifica el total.
- GPU soportadas explícitamente por el motor: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, en las cuatro tarjetas anteriores según el autor; no hay datos para GPUs de gama inferior.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), en binario desde sus releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el fichero porque `t2_g128_fp16` y el uso auxiliar `hadamard_signs` solo existen en esa línea. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La única cifra publicada es la mejora del 4 % en decodificación MTP con `--lm-head-draft`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer v3 (este) | 27B | 262.144 | `.ninfer` v3, ternario 2-bit + Hadamard | Apache 2.0 | Solo NInfer-all |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | GGUF, ternario | no disponible | llama.cpp y ecosistema GGUF |
| Qwen3.8-27B | 27B | no disponible | safetensors, BF16 | no disponible | Motores estándar (vLLM, TGI, etc.) |
| ProCreations/Ternary-Bonsai-2-27B-MTP | 27B | no disponible | safetensors (cabeza MTP en Q8) | no disponible | Componente auxiliar de este artefacto |

La comparativa se limita a los derivados directos del mismo modelo base, ya que la información disponible no incluye otros modelos de la misma categoría con datos verificables. Frente al GGUF de PrismML, este artefacto añade torre de visión, MTP, DFlash2 y cabeza de propuesta en un único fichero, a cambio de quedar atado a un motor no estándar. Frente a Qwen3.8-27B en BF16, reduce el peso de ~54 GB a 8,87 GiB, con el coste de la cuantización ternaria y de la dependencia de NInfer-all.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estándar de NInfer rechazan el fichero, y no hay soporte en vLLM, llama.cpp, Ollama ni TGI. Esto limita la portabilidad y complica el mantenimiento en producción.
- Motor mantenido por un único desarrollador: la model card indica que el autor paga de su bolsillo los alquileres de GPU y busca patrocinadores a largo plazo, lo que supone un riesgo de continuidad.
- Cuantización ternaria agresiva: 2 bits por peso con una escala fp16 por cada 128 columnas implica una pérdida de precisión frente al modelo base en BF16; no se han publicado benchmarks que cuantifiquen esa degradación.
- Riesgo de alucinación: no disponible en la información proporcionada; se aplican las precauciones habituales de un modelo de 27B sin datos de evaluación publicados.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la plantilla de chat está fijada a `qwen3_8.jinja`, sin documentación sobre cobertura lingüística.
- Licencia Apache 2.0: permite uso comercial del artefacto, pero los componentes derivados (MTP, DFlash2, torre de visión) provienen de repositorios de terceros cuya licencia no se detalla en la información disponible; conviene verificarla antes de un despliegue comercial.
- Compatibilidad de hardware restringida a las GPU listadas por el autor; no hay datos de funcionamiento en otras tarjetas.
- Contexto de 262.144 tokens: la caché KV a esa longitud puede consumir VRAM adicional significativa, no cuantificada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- Motor NInfer original: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.13
- Commit de referencia de las mediciones: https://github.com/iamwavecut/ninfer-all/commit/2172a598
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
- Contacto del autor para patrocinio: https://selit.ski/#contact
