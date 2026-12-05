# sensix-zo/zo-translate-own-125m

## Resumen

zo-translate-own-125m es un modelo de traducción automática de tipo encoder-decoder con arquitectura mBART, desarrollado por sensix-zo y publicado en Hugging Face el 30 de noviembre de 2026. Con 124,6 millones de parámetros, está entrenado desde cero (no es un fine-tune de ningún modelo existente) para traducir entre inglés y 24 lenguas kuki-chin del grupo zo, habladas principalmente en el noreste de la India, Birmania y Bangladés. El modelo emplea su propio vocabulario BPE a nivel de byte de 32.000 piezas, construido a partir del corpus del proyecto.

La relevancia del modelo radica en su enfoque en lenguas de muy bajos recursos, para las que apenas existen sistemas de traducción disponibles. El autor es explícito sobre el alcance: el modelo funciona bien en inglés hacia y desde paite, mizo, tedim y hmar, pero es débil en la traducción directa entre dos lenguas zo, en palabras sueltas de diccionario, en texto técnico y en las lenguas con menos datos. Se presenta como un punto de partida para quien quiera hacer fine-tuning de un modelo pequeño para estas lenguas.

La selección del idioma de salida se realiza mediante una etiqueta prefijada al texto de origen, con el formato `<2xx> ` seguido de la frase. El modelo no requiere etiqueta de idioma de origen: deduce la lengua del texto de entrada por sí mismo. La licencia es "free-to-use-and-fine-tune", sin texto legal formal adjunto, y el autor advierte de que parte del corpus de entrenamiento tiene restricciones de uso educativo, no comercial, o pertenece a sus editores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo mBART (seq2seq) |
| Parametros totales | 124.641.536 (124,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (máximo visto en entrenamiento); salida recomendada de hasta 200 tokens nuevos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés y 24 lenguas kuki-chin: pck, lus, cnh, ctd, tcz, hmr, smt, vap, cfm, zom, gnb, csy, bgr, cnk, hlt, mrh, zyp, lmk, dao, cnw, czt, biu, kmm, aim |
| Licencia | free-to-use-and-fine-tune (license: other, sin texto legal formal) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder con forma de mBART, entrenado desde cero con un vocabulario BPE a nivel de byte propio de 32.000 piezas generado a partir del texto del proyecto. Cuenta con 124,6 M de parámetros y se distribuye en formato safetensors para su uso con la librería transformers. La versión subida corresponde al guardado final (paso 120.330) de la ejecución de entrenamiento `zo-translate-own-125m-full`.

La regla que rige la composición del corpus es que el modelo solo aprende a escribir texto que personas reales escribieron: el inglés generado por máquina se usa únicamente como origen (pregunta) y nunca como destino (respuesta), y el texto zo generado por máquina se usa igualmente solo como origen. Los pares en los que ambos lados son reales (traducciones humanas como versos bíblicos y escritura zo real con inglés añadido) se emplean en ambas direcciones. El conjunto de entrenamiento continuado contiene 2.319.482 filas para paite, 352.911 para mizo, 267.958 para hakha chin, 222.123 para tedim, 205.794 para thadou-kuki, 190.105 para hmar y cantidades decrecientes hasta las 1.599 filas de aimol. No se documentan detalles sobre RLHF, DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática inglés a 24 lenguas kuki-chin y de esas lenguas al inglés, con etiqueta de destino `<2xx> `.
- Detección implícita del idioma de origen: no se necesita etiqueta de lengua fuente.
- Buen rendimiento declarado en inglés hacia y desde paite, mizo, tedim y hmar, incluidos pasajes largos.
- Generación de texto seq2seq estándar mediante beam search (4 haces recomendados) con `no_repeat_ngram_size=4`.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, visión ni audio.
- Capacidad multilingüe limitada al par inglés–zo; la traducción directa entre dos lenguas zo es, según el autor, prácticamente inútil.
- No soporta etiquetas de razonamiento tipo think ni funcionalidades de agente.

## Casos de uso

- Traducción de documentación y materiales educativos del inglés al paite o al mizo: el modelo maneja pasajes largos si se dividen en frases o párrafos cortos de hasta 256 tokens, lo que lo hace útil para digitalizar material escolar o sanitario en estas lenguas.
- Localización de contenido religioso y comunitario: dado que parte del corpus son versos bíblicos y escritura zo real, el modelo es adecuado para traducir textos devocionales o comunitarios del inglés a paite, mizo, tedim o hmar, siempre con revisión humana.
- Traducción de noticias y blogs hacia el inglés: permite a hablantes de lenguas zo publicar contenido en inglés traduciendo textos originales, ya que el modelo acepta cualquier lengua zo como origen y detecta el idioma automáticamente.
- Punto de partida para fine-tuning: investigadores que trabajen con lenguas kuki-chin pueden partir de estos pesos (licencia free-to-use-and-fine-tune) y ajustarlos con corpus propios para mejorar lenguas con pocos datos, como biate, kom o aimol.
- Atención ciudadana multilingüe en zonas del noreste de la India: integrado en un formulario o chatbot, puede traducir consultas de ciudadanos en paite o mizo al inglés para que el personal las procese, con la ventaja de su tamaño reducido para despliegue en CPU.
- Preservación lingüística y estudio académico: el modelo y su vocabulario propio permiten experimentar con traducción automática de lenguas sin apenas recursos digitales, sirviendo como referencia en trabajos de lingüística computacional sobre el grupo kuki-chin.
- Traducción asistida en dispositivos con recursos limitados: con 124,6 M de parámetros y pesos de aproximadamente 0,5 GB, puede ejecutarse en CPU (el autor lo probó en un Mac) para traducciones puntuales sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente tres ejemplos cualitativos de salida generados con el código de ejemplo (inglés a paite, inglés a mizo y paite a inglés), sin métricas BLEU, chrF ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precisión completa (fp32) para los 124,6 M de parámetros; menos de 0,3 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el modelo se ejecutó en CPU de un Mac en los ejemplos del autor, por lo que una RTX 4090, A100 o H100 están sobradamente dimensionadas.
- Cabe en GPU consumer: sí, en todas las GPU modernas, e incluso en CPU para uso puntual.
- Opciones de despliegue: transformers (versión 5.22 o superior; las versiones 4.x pueden no cargar el tokenizer, que usa la clase `TokenizersBackend`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el autor solo indica que los ejemplos se ejecutaron en CPU de un Mac sin dar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zo-translate-own-125m | 124,6 M | 256 tokens de entrada | Inglés + 24 lenguas kuki-chin | free-to-use-and-fine-tune | Hugging Face, transformers |
| mBART-50 (facebook) | ~610 M | 1024 tokens | 50 idiomas, sin lenguas kuki-chin específicas | MIT | Hugging Face, transformers |
| NLLB-200-distilled-600M (Meta) | ~600 M | 512 tokens | 200 idiomas, cobertura zo muy limitada | CC-BY-NC 4.0 | Hugging Face, transformers |

La comparación es orientativa: mBART-50 y NLLB-200 no incluyen la mayoría de las lenguas kuki-chin en su cobertura declarada, por lo que zo-translate-own-125m cubre un nicho que esos modelos generales no atienden. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Traducción directa entre dos lenguas zo: el propio autor la califica de prácticamente inútil; el modelo está pensado para pares inglés–zo.
- Lenguas con pocos datos: por debajo de unas 30.000 filas, y especialmente en bawm, khumi, matu, mara, zyphe, lamkang, daai, ngawn, zotung, biate, kom y aimol (con entre 0 y unos pocos cientos de pares reales), la salida puede ser débil o inutilizable.
- Texto técnico y palabras sueltas de diccionario: el modelo es débil en ambos casos según la model card.
- Riesgo de repetición: sin `no_repeat_ngram_size=4` el modelo puede quedarse repitiendo una palabra, algo observado en salidas largas en thadou, tedim y hmar.
- Límite de contexto: las entradas de más de 256 tokens no se vieron en entrenamiento; hay que dividir textos largos en frases o párrafos cortos.
- Licencia: no hay texto legal formal adjunto; parte del corpus de entrenamiento es solo para uso educativo y de investigación no comercial, y las noticias, blogs y escrituras pertenecen a sus editores, lo que debe ponderarse antes de construir un producto comercial.
- Compatibilidad: requiere transformers 5.22 o superior; versiones 4.x pueden no cargar el tokenizer.
- Sesgos y alucinaciones: no se documentan sesgos específicos ni tasas de alucinación en la información disponible; dado el dominio acotado del corpus (textos religiosos, educativos y comunitarios), es previsible un sesgo hacia ese registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensix-zo/zo-translate-own-125m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
