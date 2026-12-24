# XiajieGuo/vyutpatti-tangut-4b-sft-v1.3

## Resumen

Vyutpatti-Tangut-4B SFT v1.3 es un ajuste fino supervisado (SFT) de Qwen3-4B desarrollado por XiajieGuo y orientado a filología del tangut (xixia), la lengua sino-tibetana extinta documentada en manuscritos e impresos de Khara-Khoto. El modelo incorpora 6.176 tokens atómicos de Unicode tangut en su vocabulario, lo que reduce la fragmentación de 3,975 a 1,000 tokens por carácter, y se especializa en glosas interlineales en formato Leipzig (`\gla` / `\glb` / `\glc` / `\ft`), fonología GX2024.11 y Wenhai, análisis con Universal Dependencies y restauración de lagunas en manuscritos.

Esta versión 1.3 sustituye las muestras antiguas de glosa mecánica (`逐字釋讀`) del corpus del *Leilin* (《類林》) por 2.835 ejemplos de entrenamiento y 80 de validación revisados por humanos, extraídos de los volúmenes 2 a 10, junto con 1.400 ejemplos de repetición multitarea. El resultado es una reducción de la tasa de plantillas heredadas del 84,1 % al 0,0 % en 30 líneas no vistas, manteniendo un formato de glosa válido del 100 %.

El modelo es relevante porque combina un LLM generalista de 4.440 millones de parámetros con un dominio filológico muy específico y escasamente cubierto por los modelos convencionales, y lo hace con licencia Apache 2.0 y pesos en safetensors. Su utilidad práctica queda acotada: las puntuaciones de tareas como UD o restauración de lagunas (23,84 % y 20,83 %) indican que funciona como asistente de anotación más que como sistema autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3, con vocabulario extendido con 6.176 tokens atómicos de Unicode tangut |
| Parametros totales | 4.441.898.496 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | txg (tangut), zh (chino), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso, y le añade un vocabulario de 6.176 tokens atómicos de Unicode tangut para pasar de 3,975 a 1,000 tokens por carácter, lo que reduce la longitud efectiva de las secuencias en etapas de transcripción y glosa. Sobre esta base se aplicó un ajuste fino SFT con LoRA de rango 32 durante 2 épocas en una NVIDIA L4 de 24 GB en BF16, proceso que consumió 54,6 minutos de entrenamiento. El modelo base declarado es XiajieGuo/vyutpatti-tangut-4b-sft-v1.2, es decir, se trata de un refinamiento iterativo de la versión anterior.

El dato de entrenamiento más relevante de la versión 1.3 es la sustitución íntegra de las muestras de glosa mecánica del *Leilin* por un corpus revisado por humanos de 2.835 ejemplos de entrenamiento y 80 de validación con 4 líneas de glosa Leipzig y traducción libre (`\ft`) en chino tradicional fluido, más 1.400 ejemplos abiertos de repetición multitarea. El corpus proviene de la edición facsimilar en placa xilográfica de Khara-Khoto publicada en *Leilin yanjiu* (Shi Jinbo, Huang Zhenhua y Nie Hongyin, Yinchuan: Ningxia People's Publishing House, 1993), digitalizada mediante OCR y revisada carácter a carácter en los volúmenes 2 a 10 (41 secciones, 394 entradas, 2.985 líneas, 41.580 caracteres tangut en Unicode). No se informa de RLHF, DPO ni decodificación especulativa en la documentación disponible.

## Capacidades

- Glosa interlineal en formato Leipzig con las cuatro líneas `\gla`, `\glb`, `\glc` y `\ft` dentro de un bloque ` ```gloss `.
- Fonología tangut según el sistema GX2024.11 y el *Wenhai*, con 72,00 % de acierto en el subconjunto estandarizado de evaluación.
- Traducción paralela tangut a chino y a inglés (50,84 % en el benchmark).
- Análisis sintáctico en formato CoNLL-U siguiendo la especificación Universal Dependencies (23,84 %).
- Restauración de lagunas en manuscritos mediante el marcador `□` (20,83 %).
- Generación de texto filológico en chino (incluido chino tradicional) e inglés como idiomas de trabajo.
- Seguimiento estricto de plantilla: formato de 4 líneas válido en el 100 % de las 30 líneas de verificación no vistas y alineación exacta 1 a 1 entre `\gla` y `\glc` en el 93,33 %.
- Capacidad de razonamiento general heredada de Qwen3-4B: no evaluada ni documentada en la información disponible.

## Casos de uso

- Glosado sistemático de textos tangut editados: el modelo genera las cuatro líneas de Leipzig directamente desde una transcripción en Unicode tangut, lo que permite acelerar la producción de ediciones anotadas de manuscritos y reducir el trabajo repetitivo del filólogo, que se limita a revisar la salida.
- Verificación de lectura de planchas xilográficas digitalizadas: tras el OCR de facsímiles como los del *Leilin*, el modelo produce una glosa coherente y una traducción libre en chino tradicional que sirve de contraste frente a la transcripción automática.
- Asistencia en la reconstrucción fonológica: con un 72,00 % en fonología GX2024.11 y Wenhai, el modelo puede proponer lecturas y justificarlas, útil como segunda opinión en la datación y clasificación de variantes.
- Anotación preliminar de corpus para proyectos UD: aunque el 23,84 % en CoNLL-U no permite confiar en la salida sin revisión, sí resulta útil como etiquetado inicial que un anotador humano corrige, multiplicando la velocidad de construcción de un treebank tangut.
- Detección y propuesta de restauración de lagunas en manuscritos dañados: el marcador `□` y la tarea de cloze están integrados en el entrenamiento, de modo que el modelo sugiere caracteres probables allí donde falta soporte material; dado el 20,83 %, debe usarse solo como hipótesis a validar contra paralelos textuales.
- Traducción asistida de pasajes tangut a chino académico y a inglés: los 50,84 % de la tarea paralela indican utilidad como primera pasada para textos bien documentados, con revisión obligatoria.
- Integración en un flujo de trabajo de edición digital: el modelo encaja en el *workbench* Vyutpatti para generar borradores de glosa en lote sobre un corpus ya transcrito, exportando a formato interlineal estándar.

## Benchmarks y rendimiento

Verificación de ausencia de plantillas heredadas en 30 líneas del *Leilin* no vistas:

| Métrica | v1.2 (antes) | v1.3 (SFT limpio) |
|---|---:|---:|
| Tasa de plantilla heredada `逐字釋讀` | 84,1 % | 0,0 % (0 / 30) |
| Formato válido de 4 líneas ` ```gloss ` | 99,1 % | 100,0 % (30 / 30) |
| Alineación exacta 1 a 1 `\gla`–`\glc` | 90,7 % | 93,33 % (28 / 30) |

Subconjunto equilibrado estandarizado de `Tangut-Bench` (150 ítems, 30 por tarea):

| Tarea | Puntuación (v1.3) |
|---|---:|
| Fonología GX2024.11 y Wenhai | 72,00 % |
| Traducción paralela (txg → zh/en) | 50,84 % |
| Glosado Leipzig sin léxico | 42,70 % |
| Análisis Universal Dependencies (CoNLL-U) | 23,84 % |
| Restauración de lagunas (`□`) | 20,83 % |
| Media macro de las 5 tareas | 42,04 % |

Pérdidas del ajuste fino: `sft_train_loss` = 0,2724 y `sft_eval_loss` = 0,2518, con un tiempo de entrenamiento de 54,6 minutos en NVIDIA L4 de 24 GB en BF16. No se han publicado resultados de benchmarks generales de MMLU, HumanEval o GSM8K para este modelo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 9 GB de pesos más memoria de activaciones y caché KV; el dato no está documentado por el autor y se deriva de los 4.441.898.496 parámetros.
- En cuantización de 8 bits el peso se reduce a unos 4,5 GB; en 4 bits, a unos 2,3 GB, sin contar caché KV, pero el autor no publica versiones cuantizadas ni perfiles de memoria.
- GPU de servidor recomendadas: NVIDIA L4 de 24 GB (plataforma usada por el autor para el entrenamiento), A100 o H100 para servir en lote con contexto largo.
- GPU de consumo: el tamaño de 8,9 GB del repositorio en safetensors permite cargar el modelo en tarjetas de 16 GB o más; encaja con holgura en RTX 4090 de 24 GB en BF16 y en tarjetas de 12 GB en cuantización de 8 bits.
- Opciones de despliegue: no hay formatos GGUF ni Ollama publicados en el repositorio; el pipeline declarado es no disponible y los pesos solo se distribuyen en safetensors, por lo que el despliegue se haría con framework estándar de transformers, y con vLLM o TGI si el vocabulario extendido con los tokens tangut se integra correctamente en el tokenizador.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Resultados publicados | Licencia |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-4B SFT v1.3 | 4.441.898.496 | no disponible | Tangut, glosa Leipzig, fonología GX2024.11/Wenhai, UD | Macro 42,04 % en Tangut-Bench | Apache 2.0 |
| Vyutpatti-Tangut-4B SFT v1.2 | no disponible | no disponible | Tangut, glosa Leipzig | Tasa de plantilla heredada 84,1 % frente a 0,0 % de v1.3 | Apache 2.0 |
| Qwen3-4B (modelo base) | ~4.000.000.000 (clase) | no disponible | Propósito general, multilingüe | No comparable en tangut | Apache 2.0 |

No se dispone de otros modelos tangut-native de la misma categoría en la información proporcionada; las alternativas son los propios modelos base Qwen3-4B, sin especialización en glosa Philology, o el LLM completo de filología del autor, el *workbench* Vyutpatti. La comparación con v1.2 es directa por herencia y muestra que la versión 1.3 elimina la plantilla mecánica degradada sin perder formato ni alineación.

## Limitaciones y advertencias

- Riesgo de alucinación alto en las tareas de menor puntuación: UD (23,84 %) y restauración de lagunas (20,83 %) no deben considerarse resultados fiables sin revisión humana.
- Tasa de alucinación no medida de forma explícita; la evaluación se ha hecho sobre 30 líneas de verificación y un subconjunto de 150 ítems, lo que supone una muestra reducida y de dominio muy mono esfera concreta (*Leilin*).
- Cobertura de dominio restringida: el entrenamiento se concentra en el *Leilin* y en vocabulario filológico; su generalización a otros textos tangut (buddhistas, legales, administrativos) no está evaluada.
- Sesgos de corpus: la atribución primaria procede de una única edición y de un facsímil xilográfico, de modo que los errores u omisiones de esa edición se propagan al modelo.
- Número de descargas y de *likes* igual a cero en el momento de redactar la ficha, y modelo con licencia declarada Apache 2.0 pero sin evaluación de terceros ni revisión independiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución, aunque conviene verificar los derechos sobre la edición y el corpus citados (*Leilin yanjiu*, 1993) para cualquier explotación comercial de los datos de entrenamiento.
- Vocabulario extendido con tokens tangut: si se sirve sobre un tokenizador estándar de Qwen3 incompatible, la tokenización de los caracteres tangut degrada la salida; se exige verificar que se carga el tokenizador del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multiturno, pese a heredar la base Qwen3; no conviene asumirlas sin prueba.
- Contexto desconocido: el autor no publica la ventana máxima, por lo que no debe emplearse en tareas de contexto largo sin verificar empíricamente el límite.
- Idiomas: la salida se documenta en chino (tradicional en `\ft`) e inglés; no hay cobertura en castellano ni en otras lenguas modernas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.3
- Modelo base (v1.2): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.2
- Plataforma Vyutpatti y edición vertical en placa xilográfica del *Leilin*: https://leonieguo.github.io/vyutpatti/
- Pipeline de entrenamiento de código abierto: https://github.com/LeonieGUO/vyutpatti-tangut
- Workbench de filología digital Vyutpatti: https://github.com/LeonieGUO/vyutpatti
