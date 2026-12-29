# sarkuruengti/karbinmt-english-to-karbi

## Resumen

KarbiNMT es un modelo experimental de traduccion automatica de ingles a karbi (codigo ISO `mjw`), una lengua minoritaria hablada en el nordeste de la India. Lo desarrolla Sarkuru Engti Kathar (usuario `sarkuruengti` en Hugging Face) y se publica como un fine-tuning del modelo multilingue Helsinki-NLP/opus-mt-en-mul de la familia OPUS-MT.

El modelo emplea una arquitectura Marian de tipo encoder-decoder para traduccion (text2text-generation) con 77.026.926 parametros y esta pensado para frases cortas, con una longitud maxima de entrada probada de 48 tokens. Su relevancia radica en cubrir un par de lenguas practicamente ausente en los sistemas de traduccion comerciales: el ingles y el karbi.

Es un modelo de caracter experimental, entrenado en CPU con solo 933 pares de frases y vocabulario, y el propio autor advierte de que requiere revision por hablantes nativos. Los resultados en un conjunto de 40 pares reservados son 32,50 chrF y 3,57 BLEU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (modelo base Helsinki-NLP/opus-mt-en-mul) |
| Parametros totales | 77.026.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maxima de entrada probada: 48 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) y karbi (`mjw`) |
| Licencia | Apache 2.0 heredada del modelo base (no consta campo de licencia en el Hub) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Helsinki-NLP/opus-mt-en-mul (revision 726538fe4eb42fe49a0b6667f7e768cd632e85a0), un MarianMT multilingue. Solo se fine-tuneo la ultima capa del decoder, en CPU, con el optimizador AdamW, tasa de aprendizaje 0,0003, batches de 12 y semilla 42. Las logits se restringieron a los 1889 tokens de destino del entrenamiento, y se selecciono la epoca 3 de 5 segun la perdida de validacion sobre tokens conocidos.

El conjunto de entrenamiento consta de 933 pares locales de frase y vocabulario, en gran parte sin verificar, procedentes de WMT, LDC-IL y fuentes de frases; la validacion utilizo 32 pares. No se emplearon correcciones privadas. Al ser un ajuste de una unica capa del decoder sobre un modelo multilingue, la innovacion tecnica es minima: se limita a especializar el vocabulario de salida hacia el karbi.

## Capacidades

- Traduccion de texto de ingles a karbi para frases cortas (hasta 48 tokens de entrada).
- Generacion de texto secuencial mediante decodificacion beam (se reportan resultados con dos haces).
- Entrada en ingles sencillo, sin etiqueta de idioma destino.
- Inferencia offline con transformers (MarianMTModel y MarianTokenizer), PyTorch 5.5.4 y SentencePiece 0.2.3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta soporte multilingue mas alla del par ingles-karbi.

## Casos de uso

- Traduccion de frases cortas en aplicaciones de mensajeria o chat: el modelo puede traducir preguntas y respuestas breves en tiempo real gracias a su tamano reducido (77 millones de parametros) y a su despliegue en CPU.
- Apoyo a la documentacion de lenguas minoritarias: investigadores pueden generar borradores de traduccion para corpus de karbi que despues revisan hablantes nativos, acelerando la creacion de recursos linguisticos.
- Herramientas educativas para aprendizaje de karbi: el modelo puede ofrecer traducciones orientativas de frases basicas en materiales didacticos, siempre con supervision humana.
- Prototipado de interfaces de traduccion offline: al caber en un repositorio de 0,3 GB y ejecutarse en CPU, sirve para demos locales sin conexion en zonas con conectividad limitada.
- Investigacion en traduccion de bajos recursos: sirve como punto de partida para experimentos de fine-tuning sobre lenguas con pocos datos, dado que solo se ajusta la ultima capa del decoder.
- Sistemas de atencion ciudadana en zonas donde se habla karbi: puede generar traducciones preliminares de formularios o avisos cortos que un revisor valida antes de publicarse.
- Evaluacion comparativa de modelos OPUS-MT adaptados: util como referencia para medir el impacto de fine-tunings minimos en pares de lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 40 pares reservados (held-out), con decodificacion de dos haces y SacreBLEU 2.5.1 por defecto:

| Metrica | Valor |
|---|---|
| chrF | 32,50 |
| BLEU | 3,57 |
| Coincidencias exactas | 0 |

No hay comparativas con otros modelos de traduccion al karbi en la informacion disponible. El autor advierte de que estas metricas miden solapamiento de texto y no la probabilidad de que la traduccion sea correcta, y que la muestra pequena y las referencias ruidosas limitan las conclusiones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en pesos fp32 (77 millones de parametros); menor aun con cuantizacion, aunque no se documentan tipos de cuantizacion.
- GPU recomendadas: no se requiere GPU; el modelo se entreno en CPU y la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso GPUs integradas) y en CPU convencional.
- Opciones de despliegue: transformers (MarianMTModel/MarianTokenizer) con PyTorch 5.5.4 y SentencePiece 0.2.3; endpoints compatibles segun los tags del Hub. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| KarbiNMT (este modelo) | 77.026.926 | 48 tokens probados | en, mjw | Apache 2.0 (heredada) | 32,50 chrF / 3,57 BLEU en 40 pares |
| Helsinki-NLP/opus-mt-en-mul (base) | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | no disponible para el par en-mjw |
| Otros modelos de traduccion al karbi | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa posible es con su modelo base, del que hereda arquitectura, licencia y pesos del encoder. No se identifican alternativas especificas para la traduccion ingles-karbi en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor indica que requiere revision por hablantes nativos.
- Riesgo de alucinacion: puede inventar palabras, repetir frases, cambiar nombres o alterar el significado.
- Entrada maxima probada de 48 tokens: no se garantiza el comportamiento con frases largas.
- Entrenamiento con solo 933 pares, en gran parte sin verificar, y validacion con 32 pares; los datos proceden de WMT, LDC-IL y fuentes de frases.
- Resultados de 0 coincidencias exactas y 3,57 BLEU en 40 pares reservados: idoneidad muy limitada para produccion sin revision humana.
- No se emplearon correcciones privadas; se recomienda verificar los derechos de los datos subyacentes antes de redistribuir.
- La licencia heredada es Apache 2.0, pero el campo de licencia del Hub no esta cumplimentado; conviene confirmar los terminos antes de uso comercial.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/sarkuruengti/karbinmt-english-to-karbi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-mul
