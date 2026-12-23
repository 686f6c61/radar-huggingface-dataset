# WindyTranslate/translate-yap-en

## Resumen

`translate-yap-en` es un modelo de traducción automática neuronal del par yapés-inglés publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-yap-en`. Se trata de un fine-tune de `Helsinki-NLP/opus-mt-yap-en`, un modelo Marian de tipo seq2seq, sobre el que se ha aplicado un ajuste LoRA entrenado con datos de corpus paralelo y fusionado posteriormente en los pesos base. El resultado es un checkpoint de 65.471.601 parámetros en formato safetensors, listo para cargarse directamente con `transformers`.

El modelo resuelve una tarea muy concreta: la traducción de una lengua de baja recursos como el yapés (idioma micronesio hablado en los Estados Federados de Micronesia) al inglés. Es relevante porque los modelos multilingües generalistas suelen tener una cobertura muy pobre del yapés, y los Marian especializados de OPUS representan una de las pocas alternativas abiertas para este par lingüístico. La licencia Apache 2.0 y el hecho de que los pesos estén verificados tensor a tensor frente al original facilitan su reutilización en proyectos de documentación lingüística o de investigación.

No obstante, el propio autor advierte de que el modelo aún no ha sido evaluado con ningún benchmark de calidad: la verificación realizada es de procedencia (los pesos difieren del original), no de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq, `AutoModelForSeq2SeqLM`) |
| Parámetros totales | 65.471.601 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no se incluye build CTranslate2 INT8 en el repositorio) |
| Idiomas soportados | yapés (yap) como origen, inglés (en) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredado de `Helsinki-NLP/opus-mt-yap-en`. El modelo base fue entrenado originalmente por Helsinki-NLP dentro del proyecto OPUS con corpus paralelos multilingües; Windstorm Labs no entrenó el modelo original, sino que partió de él.

Sobre ese base se aplicó un ajuste LoRA entrenado con datos de corpus paralelo, que se fusionó en los pesos del modelo. Según la model card, el método se denomina `windy-hallmark` y modificó 36 de los 254 tensores del checkpoint, con un delta absoluto máximo de peso de 6,690e-05. La verificación se realizó tensor a tensor contra el original el 26 de julio de 2026, ya que comparar hashes de fichero no es informativo cuando los contenedores safetensors y `.bin` difieren aunque los tensores sean idénticos. No se detalla el número de tokens de entrenamiento, la composición del corpus paralelo empleado, ni si hubo fases de RLHF o DPO.

## Capacidades

- Traducción de texto de yapés a inglés en una única dirección (`yap` → `en`).
- Generación de texto seq2seq mediante el pipeline `translation` de `transformers`.
- Carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los metadatos del Hub).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par yapés-inglés; no se declaran otros idiomas.

## Casos de uso

- Documentación lingüística y preservación del yapés: el modelo permite traducir transcripciones, textos orales o material etnográfico del yapés al inglés para su catalogación en archivos y proyectos académicos, aprovechando que es uno de los pocos modelos abiertos que cubre este par.
- Traducción de materiales educativos o administrativos: textos breves de escuelas, avisos comunitarios o formularios en yapés pueden convertirse a inglés para su revisión por parte de personal no hablante.
- Investigación en lenguas de bajos recursos: sirve como punto de partida o línea base para experimentos de fine-tuning adicional, comparación de estrategias LoRA o evaluación de corpus paralelos.
- Procesamiento por lotes de corpus: al ser un modelo de 65 millones de parámetros en safetensors, puede ejecutarse en CPU o en GPU de gama baja para traducir grandes volúmenes de frases cortas sin coste elevado.
- Integración en aplicaciones de traducción de bajo consumo: su tamaño reducido permite desplegarlo en entornos con recursos limitados (por ejemplo, servidores pequeños o dispositivos edge) mediante `transformers` o conversión posterior a CTranslate2.
- Servicio de traducción de frases para plataformas comunitarias: con la API de `transformers` y un endpoint compatible, puede exponerse como microservicio para consultas puntuales de hablantes o investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo "no ha sido puntuado" y que la verificación realizada se refiere a la procedencia de los pesos, no a la calidad de la traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precisión nativa (el tamaño del repositorio es de 0,3 GB), lo que corresponde a unos 260 MB de pesos en fp32; en fp16 o int8 el consumo sería aún menor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona también en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3050 o superiores, así como en portátiles integrados.
- Opciones de despliegue: `transformers` (nativo), y conversión a CTranslate2, ONNX o TorchScript para optimización. No se incluye build CTranslate2 INT8 en el repositorio, pero puede generarse a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-yap-en | 65,5 M | no disponible | sin evaluar | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-yap-en | ~65 M (modelo base) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| NLLB-200 (Meta) | 600 M a 54 B (según variante) | no disponible | cubre yapés dentro de 200 idiomas | CC-BY-NC 4.0 | Hugging Face |

El modelo aquí descrito es un fine-tune del primero; frente a NLLB-200, la ventaja es el tamaño (65 M frente a cientos de millones o miles de millones) y una licencia permisiva para uso comercial, mientras que NLLB-200 ofrece cobertura multilingüe pero con licencia no comercial en la mayoría de sus variantes.

## Limitaciones y advertencias

- Dirección única: solo traduce de yapés a inglés; no hay soporte inverso.
- Sin evaluación de calidad: no se ha ejecutado ningún benchmark, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- La calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado, según advierte el autor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; al ser un modelo seq2seq de traducción, el riesgo típico es la omisión o invención de contenido en frases largas o poco representadas.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de entrada; el yapés es una lengua de muy bajos recursos, por lo que la cobertura léxica puede ser limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el autor incluye la atribución requerida a Helsinki-NLP/opus-mt-yap-en.
- Caveat para producción: al no existir benchmarks, se recomienda validar manualmente con hablantes nativos antes de desplegar en un servicio al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-yap-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-yap-en
- Catálogo de modelos y puntuaciones: https://windytranslate.com/models/translate-yap-en
- Aplicación de traducción en navegador: https://windytraveler.com
