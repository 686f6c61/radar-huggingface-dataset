# sensix-zo/zo-translate-own-125m-ct2

## Resumen

zo-translate-own-125m-ct2 es una conversión a CTranslate2 en cuantización int8 del modelo de traducción `sensix-zo/zo-translate-own-125m`, un transformer tipo MBart de 125 millones de parámetros entrenado desde cero por el autor (sensix-zo) para traducir entre inglés y las lenguas Zo (un grupo de lenguas tibetano-birmanas habladas en el noreste de la India). El modelo original no deriva de un checkpoint preentrenado de MBart, sino que se ha entrenado específicamente para este par de familias lingüísticas.

La relevancia de esta versión concreta es de despliegue: al estar convertida a CTranslate2 con cuantización int8, reduce el peso del repositorio a unos 0,1 GB y permite servir traducciones con latencia baja en CPU o GPU modesta mediante la librería CTranslate2, sin necesidad de stack de PyTorch en producción. El modelo está pensado para traducir inglés a una lengua Zo y de una lengua Zo a inglés, seleccionando el idioma destino mediante una etiqueta especial al inicio del texto fuente (por ejemplo `<2pck>` para paite).

La licencia es "free-to-use-and-fine-tune" (uso y ajuste fino libres según el propietario), aunque la ficha de Hugging Face la clasifica genéricamente como "other". No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo MBart (entrenado desde cero) |
| Parametros totales | 125M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_decoding_length configurado a 256 tokens en generación) |
| Tipos de cuantizacion | int8 (CTranslate2); el repo original podría ofrecer otras, no disponible |
| Idiomas soportados | Inglés y lenguas Zo (p. ej. paite, etiqueta `<2pck>`); lista completa no disponible |
| Licencia | free-to-use-and-fine-tune (etiquetada como "other" en HF) |
| Formato de pesos | CTranslate2 (modelo convertido); original en formato transformers, no disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder con arquitectura MBart de 125M de parámetros, entrenado desde cero por el autor para traducción inglés ↔ lenguas Zo. La model card indica explícitamente que no se parte de un MBart preentrenado multilingüe, sino de un entrenamiento propio. Esta versión ct2 es una conversión a CTranslate2 con cuantización int8, que preserva la arquitectura pero reemplaza los pesos por versiones de 8 bits optimizadas para inferencia.

El flujo de uso es característico de los modelos de traducción multilingüe con etiquetas de idioma: se antepone la etiqueta del idioma destino al texto fuente (por ejemplo `<2pck> Good morning` para traducir al paite), se tokeniza con el tokenizer incluido (que añade `</s>`) y la decodificación arranca desde `</s>` según `config.json`. La generación recomendada usa `beam_size=4`, `patience=2`, `no_repeat_ngram_size=4` y `max_decoding_length=256`. No hay información disponible sobre número de tokens de entrenamiento, composición del corpus, ni si se aplicó RLHF o DPO.

## Capacidades

- Traducción inglés → lengua Zo seleccionando la etiqueta del idioma destino al inicio del texto fuente.
- Traducción lengua Zo → inglés (sin etiqueta de idioma fuente, según la model card).
- Traducción directa entre lenguas Zo: la model card la califica como "casi inútil", por lo que no debe considerarse una capacidad fiable.
- Generación con beam search configurable (beam_size, patience, no_repeat_ngram_size, max_decoding_length).
- Inferencia optimizada en CTranslate2 con cuantización int8 para CPU y GPU.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación y materiales comunitarios: el modelo permite convertir textos ingleses a lenguas Zo (p. ej. paite) para proyectos de preservación lingüística, con un coste de inferencia muy bajo gracias a int8 y 125M de parámetros.
- Localización de interfaces y contenidos digitales: integrado en un pipeline de publicación, traduce cadenas cortas inglés → lengua Zo seleccionando la etiqueta adecuada por locale.
- Traducción de correspondencia y textos administrativos: para organismos que atienden a hablantes de lenguas Zo, el modelo puede pre-traducir comunicaciones al inglés para su revisión humana.
- Servicio de traducción en CPU: al ser CTranslate2 int8, puede desplegarse en servidores sin GPU con latencia aceptable, útil para APIs de bajo volumen.
- Ajuste fino específico de dominio: la licencia permite fine-tuning, por lo que equipos con corpus propios (médico, legal, educativo) pueden adaptar el modelo a su terminología.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible para experimentos de traducción automática en lenguas tibetano-birmanas, comparando arquitecturas o estrategias de etiquetado.
- Pre-traducción asistida por humanos: en herramientas CAT, el modelo genera borradores inglés ↔ Zo que un traductor revisa, reduciendo el tiempo de primera pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8 (125M de parámetros a 8 bits ≈ 0,125 GB de pesos más overhead de activaciones y caché).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 no son necesarias y estarían sobredimensionadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa, Python, con soporte CPU/GPU), servidor HTTP de CTranslate2, o integración en servicios propios; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; por el tamaño (125M int8) se espera latencia de decenas de milisegundos por frase corta en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zo-translate-own-125m-ct2 | 125M | no disponible | Inglés ↔ lenguas Zo | free-to-use-and-fine-tune | CTranslate2 int8 |
| Helsinki-NLP/opus-mt-en-mul | ~77M–300M según variante | ~512 tokens | Múltiples, no específico de Zo | CC-BY-4.0 (mayoría) | PyTorch / safetensors |
| NLLB-200-distilled-600M | 600M | 512 tokens | 200 idiomas (cobertura Zo limitada) | CC-BY-NC-4.0 | PyTorch / safetensors |
| M2M100-418M | 418M | 1024 tokens | 100 idiomas | MIT | PyTorch / safetensors |

La ventaja principal de este modelo frente a alternativas multilingües genéricas es su especialización en lenguas Zo y su formato CTranslate2 int8, que simplifica el despliegue. Como contrapartida, carece de la cobertura idiomática y de los benchmarks públicos de NLLB o M2M100. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- La traducción directa entre lenguas Zo es, según el autor, "casi inútil"; debe evitarse en producción.
- No se documentan sesgos concretos, pero al entrenarse desde cero con corpus presumiblemente limitado puede reflejar sesgos de las fuentes utilizadas.
- Riesgo de alucinación y de traducciones fluidas pero incorrectas en dominios alejados del corpus de entrenamiento; se recomienda revisión humana.
- Longitud de contexto no documentada; la generación se limita a 256 tokens, insuficiente para documentos largos sin segmentación.
- La lista completa de lenguas Zo soportadas y sus etiquetas no está disponible en la información proporcionada; hay que consultar `tokenizer.json`.
- La licencia "free-to-use-and-fine-tune" es una declaración del propietario etiquetada como "other" en Hugging Face; conviene verificar los términos exactos antes de uso comercial.
- El modelo es una conversión de terceros (sensix-zo); la calidad depende del modelo original y del proceso de cuantización int8, que puede introducir una ligera degradación frente a fp32/fp16.
- Sin benchmarks publicados, no es posible comparar su calidad objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensix-zo/zo-translate-own-125m-ct2
- Modelo original (referenciado en la model card): https://huggingface.co/sensix-zo/zo-translate-own-125m
- CTranslate2 (librería de inferencia): https://github.com/OpenNMT/CTranslate2
