# temp-anon/xlmr-langid-sinhala-script-lid-rehearsal

## Resumen

El modelo `temp-anon/xlmr-langid-sinhala-script-lid-rehearsal` es un adaptador PEFT (LoRA) sobre el checkpoint `papluca/xlm-roberta-base-language-detection`, un XLM-RoBERTa base entrenado para identificacion de idioma. Su proposito concreto es resolver un fallo conocido del modelo base: la incapacidad de distinguir entre sinhala, pali y sanscrito cuando estos se escriben en escritura sinhala (`sin_Sinh`, `pli_Sinh`, `san_Sinh`), casos que el modelo original etiquetaba indiscriminadamente como sinhala.

El modelo se entrena con un regimen de *rehearsal* multilingue: los datos objetivo (las tres lenguas en escritura sinhala) se mezclan con datos de ocho lenguas de replay procedentes de OpenLID-v2 (`san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn`, `deu_Latn`) para evitar el olvido catastrofico de las etiquetas originales. El resultado es un clasificador de 11 etiquetas que conserva las etiquetas del modelo base y anade las que le faltaban, con un rendimiento casi perfecto en el conjunto de test objetivo (exactitud 0,9995).

Es relevante porque la identificacion de idioma en escrituras compartidas es un problema practico en corpus budistas, textos canonicos en pali y sanscrito, y pipelines de procesamiento de lenguaje de baja recursos, donde la confusion entre estas tres lenguas degrada tareas posteriores de traduccion, indexacion o analisis filologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con adaptador PEFT/LoRA |
| Parametros totales | no disponible (XLM-RoBERTa base: ~278 M; adaptador LoRA: no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de (11 etiquetas evaluadas: sin_Sinh, pli_Sinh, san_Sinh, san_Deva, eng_Latn, tam_Taml, hin_Deva, ben_Beng, arb_Arab, fra_Latn, deu_Latn) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre el encoder XLM-RoBERTa base de `papluca/xlm-roberta-base-language-detection` (revision `9865598389ca9d95637462f743f683b51d75b87b`). La tarea es clasificacion de secuencia multietiqueta con 11 clases. El entrenamiento sigue un regimen de *rehearsal*: los datos objetivo (sinhala, pali y sanscrito en escritura sinhala) se mezclan con ocho lenguas de replay extraidas de OpenLID-v2, de modo que el adaptador aprende las nuevas clases sin degradar las originales.

Los hiperparametros documentados son: semilla 42, learning rate seleccionado 0,0001 (rejilla de busqueda [2e-05, 5e-05, 0,0001]), 3 epocas de un maximo de 3, metrica de seleccion `macro_all` sobre validacion = 0,9918. El conjunto de entrenamiento tiene 231.979 filas y el de validacion 28.999. La regla de seleccion es maxima metrica de validacion, con desempate a favor del learning rate menor y luego de la epoca anterior. El registro completo de la rejilla esta en `training/selection_log.csv`.

La innovacion tecnica destacable es el propio esquema de rehearsal para preservar el rendimiento en las etiquetas originales mientras se anaden clases nuevas en una escritura compartida, un escenario habitual en identificacion de idioma de bajos recursos.

## Capacidades

- Identificacion de idioma a nivel de secuencia entre 11 etiquetas, incluyendo la separacion fina de sinhala, pali y sanscrito en escritura sinhala.
- Preservacion de las etiquetas del modelo base (replay) gracias al entrenamiento con datos mezclados.
- Clasificacion robusta en textos cortos y en dominios variados (FLORES+, CommonLID, WiLI-2018).
- Normalizacion de entrada documentada (`lidpipe.text.normalise`: NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios).
- No soporta generacion de texto, tool calling, agentes ni vision; es exclusivamente un clasificador.
- Capacidades multilingues limitadas a las 11 etiquetas evaluadas; no cubre otras lenguas ni otras escrituras.

## Casos de uso

- Filtrado y enrutado en corpus budistas: separar textos canonicos en pali de comentarios en sinhala y de obras en sanscrito antes de indexarlos o traducirlos, usando la clasificacion por secuencia del adaptador.
- Preprocesamiento en pipelines de traduccion automatica: asignar el idioma correcto a cada segmento para seleccionar el modelo de traduccion adecuado, evitando que el pali o el sanscrito se enruten erroneamente como sinhala.
- Curacion de datasets filologicos: etiquetar automaticamente grandes colecciones de manuscritos digitalizados en escritura sinhala para su catalogacion.
- Analisis de codigo mezclado en redes sociales y foros de Sri Lanka: detectar segmentos en sinhala, ingles y tamil dentro de un mismo documento.
- Control de calidad en pipelines de OCR: verificar que el texto reconocido corresponde al idioma esperado segun la fuente, marcando discrepancias para revision manual.
- Investigacion en identificacion de idioma de bajos recursos: servir como linea base reproducible (semilla y rejilla documentadas) para experimentos con rehearsal y escrituras compartidas.
- Moderacion y clasificacion de contenido multilingue: etiquetar idioma en sistemas que necesitan aplicar politicas distintas por lengua en el sur de Asia.

## Benchmarks y rendimiento

Resultados publicados en la model card (estimaciones puntuales con intervalos de confianza bootstrap al 95 %):

| Conjunto de evaluacion | n | Exactitud | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Test objetivo (sinhala/pali/sanscrito) | 18.982 | 0,9995 [0,9992, 0,9998] | 0,9995 [0,9991, 0,9998] | 0,9995 [0,9991, 0,9998] | n/a |
| FLORES+ hibrido | 27.078 | 0,9995 [0,9992, 0,9997] | 0,9995 [0,9990, 0,9998] | 0,9995 [0,9991, 0,9998] | 0,9994 [0,9989, 0,9999] |
| CommonLID hibrido | 89.874 | 0,9817 [0,9809, 0,9826] | 0,9723 [0,9680, 0,9761] | 0,9981 [0,9972, 0,9988] | 0,9626 [0,9566, 0,9679] |
| WiLI-2018 hibrido | 22.469 | 0,9957 [0,9948, 0,9965] | 0,9829 [0,9794, 0,9863] | 0,9995 [0,9991, 0,9998] | 0,9758 [0,9707, 0,9807] |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de XLM-RoBERTa base con adaptador LoRA, la huella es pequena y cabe en GPU de consumo, aunque no se documentan cifras.
- GPU recomendadas: no disponible. Por tamano del modelo base, cualquier GPU consumer reciente es suficiente en la practica.
- Cabe en GPU consumer: si, previsiblemente; sin cifras oficiales.
- Opciones de despliegue: el codigo de referencia usa `huggingface_hub.snapshot_download` junto con el cargador `lidpipe.models.load` del repositorio `data_pipeline/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Etiquetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | no disponible (base ~278 M) | no disponible (base 512) | 11 (incluye sin_Sinh, pli_Sinh, san_Sinh) | MIT | Hugging Face, 22 descargas |
| `papluca/xlm-roberta-base-language-detection` | ~278 M | 512 | sin etiquetas finas de escritura sinhala | MIT | Hugging Face |
| CLD3 (Google) | no disponible | no disponible | ~100+ idiomas, sin separacion fina de escritura | BSD | Libreria |
| fastText lid.176 | no disponible | no disponible | 176 idiomas, sin separacion fina de escritura | MIT | Disponible |

No se dispone de datos de rendimiento comparativo directo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo distingue las 11 etiquetas evaluadas; cualquier otra lengua o escritura queda fuera de su alcance.
- La evaluacion se realiza con predicciones sin restriccion y sobre conjuntos hibridos construidos por los autores; los resultados pueden no trasladarse a dominios no vistos.
- Riesgo de confusion en textos muy cortos o ruidosos, especialmente entre las tres lenguas de escritura sinhala, aunque el test objetivo reporta exactitud 0,9995.
- El rendimiento en las etiquetas de replay cae en CommonLID (Macro-F1 0,9626) respecto a las objetivo, lo que indica cierto olvido residual.
- Requiere normalizacion de entrada especifica (`lidpipe.text.normalise`); sin ella el rendimiento puede degradarse.
- La model card esta firmada por un autor anonimo y el codigo apunta a un repositorio anonimo; la reproducibilidad y el mantenimiento a largo plazo no estan garantizados.
- Licencia MIT: permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del checkpoint original.
- No es un modelo generativo: no debe usarse para tareas de texto, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/xlmr-langid-sinhala-script-lid-rehearsal
- Modelo base: https://huggingface.co/papluca/xlm-roberta-base-language-detection
- Codigo del paper: https://anonymous.4open.science/r/Sinhala-LangID/
- Cita: `@misc{sinhala_script_lid, title = {A Benchmark for Sinhala-Script Language Identification: Sinhala, Pali, and Sanskrit}, author = {Anonymous}, year = {2026}}`
