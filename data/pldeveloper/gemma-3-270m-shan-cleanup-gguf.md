# pldeveloper/gemma-3-270m-shan-cleanup-GGUF

## Resumen
El modelo `pldeveloper/gemma-3-270m-shan-cleanup-GGUF` es un fine-tuning de `google/gemma-3-270m-it` desarrollado por el usuario pldeveloper, orientado a la limpieza de transcripciones de dictado en shan (shn). Convierte texto shan "oído" por un reconocedor de voz —sin espacios, con muletillas, tartamudeos, autocorrecciones y arranques falsos— en texto shan limpio, con espacios, puntuación y correcciones aplicadas. Es relevante porque aborda una tarea muy concreta de post-procesado para una lengua de bajos recursos, empaquetada en GGUF para su uso con llama.cpp tanto en CLI como en Python.

El modelo hereda la arquitectura de Gemma 3 270M, por lo que es extremadamente ligero: el Hub reporta 435.870.336 parámetros en sus metadatos. Se ofrece en dos cuantizaciones GGUF (Q8_0 y F16) y se distribuye bajo los términos de uso de Gemma. Su utilidad práctica está acotada al idioma shan y a la tarea de limpieza de dictado, pero se ajusta muy bien a entornos locales o aplicaciones de dictado donde no se quiere depender de modelos grandes.

Dado que se trata de un modelo de 270M y de un fine-tune especializado, sus resultados deben interpretarse como un asistente de limpieza que requiere validación en producción, especialmente con ortografía, nombres propios y terminología fuera del dominio del diccionario de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 270M); no se detalla la configuración interna en la información proporcionada |
| Parametros totales | 435.870.336 (según metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la model card (el ejemplo de uso emplea `n_ctx=1024`) |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | Shan (`shn`) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (safetensors de origen convertidos con llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-3-270m-it`, un transformer de Gemma 3 de 270M parámetros. El autor realizó un fine-tuning completo de todos los pesos en MLX sobre Apple Silicon, en `bf16`, enmascarando los tokens de prompt. El conjunto de entrenamiento es sintético: se construyeron pares `(heard → clean)` a partir de unos 60.792 entradas y aproximadamente 46.396 frases limpias de *The Tai Learner's Dictionary*; las frases se dividieron en 43.382 de entrenamiento, 1.159 de validación y 1.855 de test, y luego se corrompieron para generar el texto "oído" mediante eliminación de espacios, espaciado incorrecto aleatorio, inserción de muletillas, tartamudeos, autocorrecciones y arranques falsos.

El entrenamiento usó 24.000 pares de entrenamiento y 1.000 de validación con longitud máxima de secuencia 320, durante 5.000 pasos de optimizador AdamW (LR 1e-5 y posteriormente 8e-6) con tamaño de lote efectivo 8. La exportación a GGUF se realizó desde pesos fusionados de HF a F16 y luego a Q8_0; se corrigió el tipo de token de los byte-fallback de Gemma 3 270M (marcando `<0xXX>` como `BYTE`) en el conversor para que caracteres como `ႊ` se decodifiquen correctamente en llama.cpp.

## Capacidades
- Limpieza de transcripciones de dictado en shan: restaura espacios entre palabras a partir de texto sin separar o mal separado.
- Restauración de puntuación shan: `။` como fin de oración y `၊`.
- Eliminación de muletillas habladas (`ဢူမ်`, `ဢႃး`, `ဢႃႈ`, `မိုဝ်ႈ`, `ဢိုဝ်ႈ`).
- Eliminación de tartamudeos (palabras repetidas).
- Aplicación de autocorrecciones del hablante con el patrón `X ဢမ်ႇၸႂ်ႈ W` → `W`.
- Eliminación de arranques falsos marcados con `ဢၼ်ၼႆ့ မွတ်ႇပႅတ်ႈ`.
- Generación de texto con el chat template de Gemma (turno de usuario único).
- No se documentan capacidades de visión, audio, tool calling ni agentes; la tarea es de reescritura texto a texto.
- Recomendación explícita de decodificación greedy (`--temp 0`).

## Casos de uso
- Post-procesado de dictado en shan en aplicaciones de voz: integrar el GGUF como paso posterior al ASR para restaurar espacios, puntuación y eliminar muletillas; su ventana de contexto de 1024 tokens en los ejemplos de la model card es suficiente para transcripciones cortas por turno.
- Subtitulado y transcripción de reuniones: limpiar segmentos de salida del reconocedor antes de almacenar o mostrar, usando `Q8_0` en local para no depender de servicios en la nube.
- Generación de corpus anotados: usar el modelo como normalizador para preparar textos shan con espaciado y puntuación consistentes antes de entrenar modelos de voz o de traducción.
- Evaluación de ASR en shan: comparar la salida bruta del reconocedor con la salida limpia y medir errores de espaciado y puntuación en pipelines de evaluación.
- Aplicaciones de dictado offline en portátiles: desplegar con `llama-cpp-python` o `llama-completion` en equipos sin GPU dedicada e imponer validación de consistencia entre lo oído y lo generado.
- Procesamiento por lotes de transcripciones: mediante llama.cpp con decodificación greedy y el chat template incrustado, procesar archivos de texto shan y producir una versión puntuada.
- Normalización previa a búsqueda o indexación: unificar espaciado shan para que los índices de texto y los motores de búsqueda obtengan resultados más predecibles.

## Benchmarks y rendimiento

| Conjunto de evaluación | n | Exact match | Mismas palabras (ignorando espacios y `။၊`) |
|---|---:|---:|---:|
| Test sintético reservado | 1.855 | 302 (16,3 %) | 1.506 (81,2 %) |
| Comprobaciones etiquetadas a mano | 29 | 5 (17,2 %) | 24 (82,8 %) |

Comprobación de cordura de `Q8_0` sobre los 100 primeros ejemplos sintéticos: 13 % exact match, 72 % mismas palabras y 93 % idéntico a la salida del modelo en MLX; los byte-fallback como `ႊ` se decodifican correctamente. La model card indica que la mayoría de los errores restantes son de espaciado y de colocación de `၊`, no de palabras incorrectas.

## Requisitos de hardware
- VRAM estimada: el archivo `Q8_0` ocupa unos 456 MB y el `F16` unos 846 MB; en CPU o GPU el consumo de memoria es del orden de megabytes, muy inferior a una GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre, o incluso CPU; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en modelos de gama baja y en Apple Silicon; también en CPU.
- Despliegue: `llama.cpp` reciente (`llama-completion`), `llama-cpp-python` con `Llama` o `create_chat_completion`; el chat template está incrustado en el GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el uso recomendado es greedy (`--temp 0`) con `n_ctx=1024` en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pldeveloper/gemma-3-270m-shan-cleanup-GGUF | 435.870.336 (metadatos Hub) | No disponible | Limpieza de dictado en shan | Gemma | GGUF (Q8_0, F16) en HF |
| google/gemma-3-270m-it | No disponible en esta ficha | No disponible | Generación de texto e instrucciones | Gemma | HF (modelo base) |
| saturngod/gemma-3-270m-burmese-fix-GGUF | No disponible en esta ficha | No disponible | Limpieza de dictado en birmano, modelo análogo | No disponible | GGUF en HF |

La comparación se limita a estas referencias porque la información disponible no incluye otros modelos comparables de limpieza de dictado en shan.

## Limitaciones y advertencias
- Ortografía antigua: el diccionario emplea convenciones shan antiguas (`ၼၼ့်`, `ယဝ့်`, `ႁွင့်`, …) y el modelo reproduce esa convención; para ortografía moderna en producción hay que hacer fine-tuning adicional.
- Fuera de dominio: los nombres de marca en inglés, las listas habladas que deben convertirse en líneas numeradas y los dígitos no forman parte de los datos de entrenamiento, ya que el diccionario no contiene texto latino ni cifras.
- Tamaño reducido: con 270M parámetros conviene usar decodificación greedy; la model card recomienda, en aplicaciones de dictado, aceptar solo salidas cuyos términos sean coherentes con lo escuchado.
- Evaluación modesta: exact match de 16,3 % en test sintético y 17,2 % en comprobaciones manuales, con la mayoría de errores en espaciado y puntuación; no debe tratarse como un normalizador perfecto.
- Sesgos del corpus: entrenado con frases derivadas de un diccionario, por lo que nombres y terminología específicos de dominio deben verificarse antes de confiar en él en producción.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los Gemma Terms of Use; revisar sus condiciones antes de integrarlo en un producto.
- Idioma restringido: solo shan (`shn`); no está pensado para otros idiomas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/pldeveloper/gemma-3-270m-shan-cleanup-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Copia MLX bf16 del base: https://huggingface.co/mlx-community/gemma-3-270m-it-bf16
- Modelo similar en birmano: https://huggingface.co/saturngod/gemma-3-270m-burmese-fix-GGUF
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
