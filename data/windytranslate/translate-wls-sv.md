# WindyTranslate/translate-wls-sv

## Resumen

`translate-wls-sv` es un modelo de traducción automática neuronal para la dirección walser (`wls`) a sueco (`sv`), publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-wls-sv`. Se trata de un fine-tune de `Helsinki-NLP/opus-mt-wls-sv`, un modelo Marian de tipo encoder-decoder con aproximadamente 64,6 millones de parámetros, adaptado mediante LoRA y fusionado posteriormente en los pesos base.

El modelo resuelve un par de traducción de bajos recursos: el walser es una variedad germánica hablada en comunidades de Suiza e Italia, y el sueco es una lengua escandinava con recursos abundantes. La relevancia de este modelo radica en que cubre una dirección lingüística poco representada en los modelos de traducción generalistas y lo hace con una licencia permisiva (Apache 2.0) y un formato directamente cargable con `transformers`.

El repositorio ocupa aproximadamente 0,3 GB y contiene únicamente una build en safetensors. El autor advierte explícitamente de que el modelo no ha sido evaluado con benchmarks de calidad y de que los cambios respecto al original son mínimos (36 de 254 tensores modificados, con una delta máxima absoluta de 6,590e-05).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 64.631.820 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no incluidos en el repo; el autor menciona builds externas en CTranslate2 INT8 |
| Idiomas soportados | walser (`wls`) y sueco (`sv`), unica direccion `wls` a `sv` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de `Helsinki-NLP/opus-mt-wls-sv`: un transformer encoder-decoder con atención estándar, pensado para traducción automática neuronal. El número total de parámetros registrado en los metadatos del Hub es de 64.631.820, coherente con un modelo Marian de tamaño base.

Sobre esa base, Windstorm Labs aplicó un fine-tune con LoRA sobre datos de corpus paralelo, utilizando un método propio denominado `windy-hallmark`, y fusionó los adaptadores en los pesos originales. Según la model card, se modificaron 36 de los 254 tensores y la delta máxima absoluta de pesos fue de 6,590e-05, verificado tensor a tensor frente al original el 26 de julio de 2026. No se especifican el volumen de tokens de entrenamiento, la composición del corpus paralelo ni si hubo etapas de ajuste adicionales como RLHF o DPO.

## Capacidades

- Traducción automática de texto de walser a sueco en una única dirección.
- Generación de texto secuencia a secuencia mediante `AutoModelForSeq2SeqLM` y `generate()`.
- Procesamiento por lotes con tokenizador y padding, tal como muestra el ejemplo de la model card.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al par `wls`-`sv`; no se documentan otros idiomas.

## Casos de uso

- Traducción de documentación comunitaria: el modelo puede traducir textos administrativos o culturales en walser a sueco para su publicación en portales institucionales, aprovechando que cubre una dirección lingüística ausente en traductores generalistas.
- Digitalización de patrimonio oral y escrito: transcripciones de grabaciones o manuscritos en walser pueden pasar a sueco para su catalogación en archivos y bibliotecas.
- Subtitulado y localización de contenido audiovisual: generación de subtítulos en sueco a partir de guiones o transcripciones en walser, con revisión humana posterior dado que el modelo no está evaluado.
- Asistencia a investigadores de lingüística comparada: traducción de corpus de referencia para estudios diacrónicos o comparativos entre variedades germánicas.
- Integración en pipelines de publicación multilingüe: al cargarse con `transformers` en safetensors, puede incorporarse a flujos automatizados de traducción por lotes en servidores sin GPU dedicada, dado su tamaño reducido (0,3 GB).
- Prototipado de aplicaciones de traducción para hablantes de walser: el modelo sirve como base para demos o servicios web que necesiten una primera aproximación a la traducción a sueco, con la advertencia de que la calidad no está medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no ha sido puntuado con ningún benchmark de calidad y que la verificación de los pesos es una afirmación sobre procedencia, no sobre calidad de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 260 MB para los pesos (64,6 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU consumer.
- En cuantización INT8 (build externa en CTranslate2 mencionada por el autor, no incluida en el repo): el uso de memoria se reduce a la mitad, en torno a 65 MB para pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para lotes pequeños. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (formato incluido); el autor menciona builds en CTranslate2 INT8 fuera del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son habituales para modelos Marian.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-wls-sv | 64,6 M | no disponible | wls -> sv | Apache 2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-wls-sv | no disponible en la informacion | no disponible | wls -> sv | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos OPUS-MT para pares germánicos | variable (tipicamente 70-80 M) | no disponible | pares especificos | Apache 2.0 o similar | Hugging Face |

El competidor directo es el modelo base `Helsinki-NLP/opus-mt-wls-sv`, del que este fine-tune deriva. La diferencia verificada es de 36 tensores modificados con delta máxima de 6,590e-05, por lo que el cambio respecto al original es muy pequeño. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo entrenado sobre corpus paralelo de OPUS, puede heredar los sesgos de dichos datos.
- Riesgo de alucinación: no evaluado; en traducción automática el riesgo se manifiesta como omisiones, adiciones o traducciones incorrectas, y no hay benchmark que lo cuantifique.
- Limitación de dirección: solo traduce de `wls` a `sv`; no soporta la dirección inversa.
- Limitación de idioma: no se documentan otros idiomas distintos del par `wls`-`sv`.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el autor incluye una sección de atribución hacia `Helsinki-NLP/opus-mt-wls-sv` que debe mantenerse.
- Caveat para producción: el modelo no ha sido puntuado; la verificación de pesos solo acredita que difiere del original, no que traduzca mejor. Cualquier despliegue en producción debería ir precedido de una evaluación propia sobre el dominio objetivo.
- El autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-wls-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-wls-sv
- Ficha del catalogo del autor: https://windytranslate.com/models/translate-wls-sv
- Aplicacion web del autor: https://windytraveler.com
