# veeso/usem-lab-embedded-en-vocab-size

## Resumen

µSEM Lab embedded English vocabularies es un estudio experimental publicado por el autor veeso (no un modelo de producción) que explora hasta qué punto se puede reducir el vocabulario de un modelo de embeddings estáticos de tipo model2vec sin perder calidad en una tarea concreta de enrutamiento y clasificación. El modelo parte de `veeso/usem-lab-potion-2m-embedded-en`, que a su vez deriva de `minishlab/potion-base-2M`, y ofrece tres variantes de vocabulario: 4.000, 8.000 y 16.000 entradas, todas con anchura de 64 dimensiones y en formatos F32 e INT8 con una escala por fila.

El interés técnico reside en la metodología de selección de vocabulario: se parte de un vocabulario de referencia de 16.000 entradas (denominado C3), se añaden caracteres obligatorios, palabras nuevas del corpus de entrenamiento y se rellenan los huecos con piezas de Potion ordenadas por cercanía semántica, restringiendo el alfabeto a caracteres ASCII y símbolos vistos al menos cinco veces en el corpus. Las filas se copian por cadena de token (nunca por id) desde C3 o Potion, sin reentrenamiento, lo que permite aislar el efecto del tamaño del vocabulario.

Es relevante como referencia metodológica para quienes despliegan embeddings estáticos en entornos embebidos con presupuesto de memoria muy ajustado, y como evidencia empírica de los límites prácticos de la compresión de vocabulario: 16.000 y 8.000 entradas mantienen la calidad en validación, mientras que 4.000 fallan los umbrales de Hit@3 y de acción incorrecta en ambos splits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec), sin transformer; tabla de embeddings de 64 dimensiones |
| Parametros totales | Depende de la variante: 4.000 × 64, 8.000 × 64 o 16.000 × 64 (256.000, 512.000 y 1.024.000 valores respectivamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings estáticos, sin ventana de contexto definida) |
| Tipos de cuantizacion | F32 e INT8 con una escala por fila |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin (imagen versión 2 de esp-agent-pack), tokenizer.json, config.json, plan.json, recipe.json, reference.json |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual: el modelo es una tabla de embeddings estáticos de 64 dimensiones por token, generada por model2vec a partir de `minishlab/potion-base-2M`. Las filas se copian por cadena de token desde el vocabulario de referencia C3 (16.000 entradas) o, si el token no existe allí, desde Potion; en ningún caso se reentrena. Los tokens que el entrenamiento nunca vio conservan la fila de Potion (`unused_rows_changed` es 0 en todos los `recipe.json`).

La selección de vocabulario sigue el método `build_vocab` del estudio C3: primero 185 caracteres obligatorios y sus formas `##`, después hasta 1.000 palabras completas nuevas del texto de entrenamiento (con al menos 20 ocurrencias y fragmentadas en dos o más piezas de Potion; 517 cumplen), y finalmente las piezas de Potion más usadas por el corpus. La innovación es una regla de relleno para los huecos sin uso en entrenamiento: solo se admiten piezas que el texto inglés pueda producir, es decir, que todos sus caracteres tras un `##` inicial pertenezcan al alfabeto conservado (ASCII 33 a 126 más todo carácter visto al menos cinco veces en el corpus, 119 caracteres en total). En la variante de 16.000 entradas, 9.827 están usadas por el entrenamiento y 6.124 son relleno; frente a C3, la regla sustituye 1.564 entradas con caracteres no ASCII (1.546 de ellas caracteres sueltos como `##§` o `##½`) por piezas ASCII como `##33` o `##6th`.

El corpus de selección es el split de entrenamiento de `veeso/usem-lab-en-splits`, y el empaquetado lo realiza `esp-agent-pack` de esp-agent. Cada carpeta incluye comprobaciones de integridad: los ids del tokenizador coinciden con las filas, los tokens especiales `[PAD]`, `[UNK]`, `[CLS]`, `[SEP]` y `[MASK]` mantienen los ids 0 a 4, y la decodificación de `packed.bin` reproduce exactamente las filas de `model.safetensors` con diferencia vectorial inferior a 1e-7.

## Capacidades

- Generación de embeddings estáticos de frases y tokens en inglés para similitud semántica, clasificación y recuperación.
- Enrutamiento y selección de acciones en un agente embebido (tarea evaluada en el estudio, issue `veeso/esp-agent#86`).
- Manejo de vocabulario técnico: identificadores, nombres propios y unidades como `°C` y `µs` (incluidos en los fixtures de referencia).
- Tres tamaños de vocabulario intercambiables (4k, 8k, 16k) para ajustar el equilibrio entre memoria y calidad.
- Cuantización INT8 por fila para reducir el espacio de almacenamiento en dispositivos embebidos.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento: es un modelo de embeddings, no un modelo generativo.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Enrutamiento de intenciones en agentes embebidos: el modelo clasifica la intención del usuario y selecciona la acción adecuada; el estudio mide precisamente la tasa de acción incorrecta y el Hit@3 en validación y test, y las variantes de 16k y 8k mantienen la calidad del candidato de referencia.
- Clasificación de texto en microcontroladores: con 4.000 entradas y 64 dimensiones en INT8, la tabla ocupa unos pocos cientos de kilobytes, lo que permite ejecutarla en dispositivos con RAM muy limitada.
- Búsqueda semántica en documentación técnica: los embeddings permiten recuperar fragmentos por similitud, y el vocabulario conserva identificadores y unidades frecuentes en texto técnico.
- Deduplicación y agrupación de mensajes: la similitud entre embeddings estáticos sirve para agrupar consultas o tickets repetidos sin necesidad de un transformer.
- Filtrado previo en pipelines de NLP: como primera etapa de bajo coste antes de un modelo mayor, reduciendo el número de llamadas a modelos generativos.
- Selección de vocabulario para otros modelos: la metodología `build_vocab` y la regla de relleno ASCII son reutilizables para construir vocabularios reducidos en dominios concretos.
- Evaluación de compromisos memoria/calidad: las tres variantes permiten medir empíricamente cuánto se puede recortar el vocabulario antes de degradar la tarea objetivo.

## Benchmarks y rendimiento

El estudio reporta resultados cualitativos sobre los splits de validación y test de `veeso/usem-lab-en-splits`, pero la información proporcionada no incluye la tabla numérica completa de `scores/validation.json` ni la de test. Los hallazgos descritos son:

| Variante | Validación | Test |
|---|---|---|
| v16k | Mantiene la calidad del candidato de 16.000 entradas | No disponible en detalle |
| v8k | Mantiene la calidad en validación | Una acción incorrecta más que el candidato y unas dos décimas de punto menos de Hit@3 manual |
| v4k | No cumple los límites de Hit@3 ni de acción incorrecta | No cumple los límites de Hit@3, acción incorrecta ni enrutamiento |

Los subconjuntos de nombres no vistos e identificadores técnicos se puntúan por separado y son pequeños, según advierte el propio autor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable; la tabla completa en F32 para 16.000 entradas ocupa aproximadamente 4 MB (16.000 × 64 × 4 bytes) y en INT8 unos 1 MB más escalas. La variante de 4.000 entradas en INT8 ronda los 256 KB.
- GPU recomendadas: no requiere GPU; está pensado para ejecución en CPU y en dispositivos embebidos.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente RAM/flash.
- Opciones de despliegue: la librería `model2vec` para Python; el formato `packed.bin` está pensado para el host Rust de esp-agent, que verifica la decodificación contra `model.safetensors`.
- Latencia y throughput: no disponibles en la información proporcionada; al ser una tabla de búsqueda con pooling, la latencia es del orden de microsegundos por consulta en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veeso/usem-lab-embedded-en-vocab-size (v16k) | 16.000 × 64 | No aplica | Inglés | MIT | Hugging Face |
| veeso/usem-lab-potion-2m-embedded-en (C3) | 16.000 × 64 | No aplica | Inglés | No disponible en la información | Hugging Face |
| minishlab/potion-base-2M | 29.528 entradas × 64 | No aplica | Inglés | No disponible en la información | Hugging Face |

El propio estudio señala que el vocabulario de 16.000 entradas ya supera a las 29.528 entradas de Potion en texto embebido, lo que motiva no construir la variante de 32.000. No se dispone de datos de rendimiento comparativos numéricos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un estudio, no un release: el autor lo declara explícitamente y lo vincula a un issue concreto de esp-agent.
- Solo inglés; no hay soporte multilingüe.
- Los subconjuntos de evaluación de nombres no vistos e identificadores técnicos son pequeños, por lo que las conclusiones sobre ellos tienen poca potencia estadística.
- La variante de 4.000 entradas no cumple los umbrales de calidad en ninguno de los dos splits y falla también en enrutamiento en test.
- La variante de 8.000 pierde aproximadamente dos puntos de Hit@3 manual y comete una acción incorrecta más que el candidato en test.
- Al ser embeddings estáticos, no hay razonamiento, generación libre ni tool calling; el riesgo de alucinación no aplica en el sentido generativo, pero sí el de asignar una acción incorrecta en enrutamiento.
- La licencia MIT permite uso comercial, pero al tratarse de un estudio sin garantías de mantenimiento conviene evaluar su idoneidad antes de integrarlo en producción.
- El vocabulario está optimizado para el corpus de entrenamiento de `usem-lab-en-splits`; en dominios distintos la cobertura de identificadores y nombres puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-embedded-en-vocab-size
- Modelo base: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en
- Modelo Potion original: https://huggingface.co/minishlab/potion-base-2M
- Dataset de splits: https://huggingface.co/datasets/veeso/usem-lab-en-splits
- Issue del estudio: https://github.com/veeso/esp-agent/issues/86
