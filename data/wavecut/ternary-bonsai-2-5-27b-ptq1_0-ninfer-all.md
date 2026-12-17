# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all

## Resumen

Ternary Bonsai 2.5 27B PTQ1_0 NInfer-all es un artefacto de inferencia en formato `.ninfer` (versión v3) generado por el usuario WaveCut a partir del modelo cuantizado Ternary Bonsai 2.5 27B de PrismML, en su variante PTQ1_0 de 1,75 bits por peso. Se trata de un modelo multimodal de tipo imagen-texto-a-texto derivado de la familia Qwen3.8-27B, con proyecciones de texto ternarias (64 capas) y una torre de visión heredada de Qwen3.8-27B. El artefacto empaqueta en un único fichero de 6,17 GiB el modelo de texto ternario, la torre de visión, la cabeza MTP (multi-token prediction) y una cabeza de propuesta para decodificación especulativa.

Su relevancia radica en que permite ejecutar un modelo de 27.000 millones de parámetros en GPUs de consumo (RTX 3090, RTX 4090, RTX 5090) y de estación de trabajo (RTX PRO 6000) gracias a la cuantización ternaria extrema combinada con rotaciones de Hadamard. La contrapartida es que el artefacto solo funciona con NInfer-all, un fork del motor NInfer mantenido por el propio autor, que añade el soporte del formato `gguf_ptq1_0` y del auxiliar `hadamard_signs`; las compilaciones estándar de NInfer rechazan el fichero. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con cabeza MTP; 64 capas en las proyecciones de texto |
| Parámetros totales | 27B (según la denominación del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | PTQ1_0 ternario (1,75 bits por peso, bloques de 128 valores ternarios en 28 bytes con escala binary16); MTP en Q4_0; torre de visión en Q4/Q5/Q6/Q8; controles GDN A/B en BF16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 6.625.487.872 bytes, 6,17 GiB); modelo base en GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Ternary Bonsai 2.5 27B de PrismML, una variante ternaria de Qwen3.8-27B. Las proyecciones de texto (64 capas), la cabeza de salida y la tabla de tokens se almacenan en bloques PTQ1_0: 128 valores ternarios comprimidos en 28 bytes mediante cinco dígitos en base 3 por byte más una escala binary16. Las proyecciones están rotadas con Hadamard tal como las almacena PrismML, y cada proyección incluye el vector de signos correspondiente a su anchura de entrada; el motor restaura cada fila de token con los signos de la anchura oculta. Los controles GDN A/B, las normalizaciones, la convolución, `A_log` y `dt_bias` se guardan en BF16 y FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` a partir de `-exp(A_log)`).

La cabeza MTP procede del bloque 64 del GGUF `-mtp` de PrismML, con matrices en bloques Q4_0 copiadas byte a byte; PrismML la ajustó a partir de la cabeza de Bonsai 2. La cabeza de propuesta reutiliza las filas de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, con la rotación de la cabeza, y se usa para el borrador MTP salvo que se pase `--full-draft-head`. La torre de visión es el `mmproj` de Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. La plantilla de chat es la `qwen3_8.jinja` fijada por NInfer. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Bonsai 2.5 no incluye adaptador DFlash2.

## Capacidades

- Generación de texto y razonamiento en un modelo de 27B con ventana de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión de Qwen3.8-27B.
- Decodificación especulativa con cabeza MTP y cabeza de propuesta, que acelera la generación de un único request sin necesidad de un modelo borrador externo.
- Soporte de plantilla de chat Qwen3.8, lo que implica compatibilidad con el formato de conversación de la familia Qwen3.8.
- Ejecución en GPUs de consumo y de estación de trabajo (RTX 3090, RTX 4090, RTX 5090, RTX PRO 6000) gracias a la cuantización ternaria.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o capacidades multilingües específicas.

## Casos de uso

- Inferencia local de un modelo de 27B en una RTX 4090 o RTX 5090: el fichero de 6,17 GiB cabe en la VRAM de estas tarjetas, lo que permite ejecutar un modelo de gran tamaño sin infraestructura de servidor.
- Análisis de documentos largos: la ventana de 262.144 tokens permite procesar informes, contratos o bases de código extensas en una sola pasada sin técnicas de troceado.
- Procesamiento multimodal de capturas y documentos: la torre de visión de Qwen3.8-27B permite extraer texto e interpretar imágenes en pipelines de digitalización.
- Generación de código asistida en local: un modelo de 27B con contexto largo y cuantización ternaria es adecuado para autocompletado y refactorización en entornos sin conexión.
- Despliegue en estación de trabajo con RTX PRO 6000: la combinación de 6,17 GiB de pesos y decodificación especulativa MTP reduce la latencia en uso interactivo de un solo usuario.
- Evaluación de técnicas de cuantización extrema: el artefacto sirve como banco de pruebas para medir la pérdida de calidad de PTQ1_0 frente a PQ2_0 y frente al modelo en BF16.
- Investigación en decodificación especulativa: la cabeza MTP y la cabeza de propuesta permiten estudiar el rendimiento de draft-and-verify sin un modelo borrador separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona comparativas cualitativas entre PTQ1_0 y PQ2_0 (PTQ1_0 decodifica un request más rápido sin borrador en todas las tarjetas medidas y deja espacio para ventanas más largas; PQ2_0 es más rápido con MTP, con varios requests simultáneos y en prompts), pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 6,17 GiB; con caché KV para 262.144 tokens y el resto de componentes, el consumo real será mayor, pero no se dispone de cifras exactas.
- GPUs mencionadas en la model card: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000.
- Cabe en GPU de consumo: sí, según los tags y la model card, en las tarjetas citadas.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` del fork de iamwavecut), disponible en releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan el fichero.
- Latencia y throughput: no se han publicado cifras concretas; la model card indica que PTQ1_0 es más rápido que PQ2_0 en decodificación de un único request sin borrador, pero sin números.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0 (este) | 27B | 262.144 | Ternaria PTQ1_0 (1,75 bits/peso) | Apache 2.0 | NInfer-all |
| Ternary Bonsai 2.5 27B PQ2_0 | 27B | 262.144 | PQ2_0 | Apache 2.0 | NInfer-all |
| Ternary Bonsai 2.5 27B GGUF (base) | 27B | no disponible | GGUF (PTQ1_0, MTP, mmproj) | Apache 2.0 | llama.cpp y otros |
| Qwen3.8-27B | 27B | no disponible | BF16 y cuantizaciones estándar | no disponible | múltiples |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el fichero no funciona con NInfer estándar ni con llama.cpp, vLLM, Ollama o TGI, ya que el formato `gguf_ptq1_0` y el auxiliar `hadamard_signs` solo existen en ese fork.
- La cuantización ternaria de 1,75 bits por peso implica una pérdida de precisión frente al modelo en BF16; no se han publicado evaluaciones cuantitativas de esa pérdida.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el mantenimiento del motor depende de un único desarrollador que solicita patrocinio para costear las GPUs de prueba.
- El artefacto está vinculado a una compilación concreta de NInfer-all (2026-12-17.4); cambios en el motor pueden romper la compatibilidad.
- Bonsai 2.5 no incluye adaptador DFlash2, lo que limita las opciones de aceleración disponibles.
- No se dispone de información sobre el soporte de tool calling ni de agentes, lo que debe verificarse antes de usarlo en pipelines que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- Contacto del autor: https://selit.ski/#contact
