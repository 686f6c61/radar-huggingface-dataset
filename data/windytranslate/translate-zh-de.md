# WindyTranslate/translate-zh-de

## Resumen

WindyTranslate/translate-zh-de es un modelo de traducción automática neuronal para la dirección chino a alemán, publicado por Windstorm Labs (WindyTranslate) dentro de su catálogo abierto de modelos. Está derivado del modelo Marian de Helsinki-NLP `Helsinki-NLP/opus-mt-zh-de`, con licencia Apache 2.0, y se distribuye en formato safetensors para la librería transformers.

No se trata de un modelo entrenado desde cero: los pesos originales han sido modificados mediante una transformación numérica deliberada y documentada denominada `epsilon-noise-fog`, que afecta a 72 de los 254 tensores con una delta máxima absoluta de 5,225e-07. El autor declara explícitamente que no es un proceso de entrenamiento. El modelo tiene 77.484.009 parámetros y ocupa 0,3 GB en el repositorio.

Su relevancia es limitada: se trata de un modelo de nicho con 17 descargas y 0 likes en el momento de la consulta, y una evaluación de cribado que lo sitúa en la banda "Limited" (chrF++ 28,29). Es útil como ejemplo de derivación documentada y trazable de un modelo Marian, más que como alternativa competitiva de traducción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (seq2seq transformer, encoder-decoder) |
| Parametros totales | 77.484.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (el autor menciona builds CTranslate2 INT8 externos, no incluidos) |
| Idiomas soportados | chino (zh) a aleman (de), direccion unica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es una instancia de Marian, la arquitectura encoder-decoder de tipo transformer secuencial empleada por la familia OPUS-MT de Helsinki-NLP para traducción automática neuronal. El modelo base, `Helsinki-NLP/opus-mt-zh-de`, fue entrenado por Helsinki-NLP sobre corpus paralelos de OPUS; Windstorm Labs no entrenó el modelo original y así lo declara en la model card.

La modificación aplicada por Windstorm Labs consiste en la técnica `epsilon-noise-fog`, una transformación numérica sobre los pesos: 72 de los 254 tensores fueron alterados con una delta máxima absoluta de 5,225e-07. La verificación se realizó tensor a tensor contra el original el 26 de julio de 2026. No se documenta ningún proceso de fine-tuning, RLHF, DPO ni datos de entrenamiento adicionales. Tampoco se detalla la naturaleza matemática exacta de la transformación más allá de su nombre y sus magnitudes.

## Capacidades

- Traducción de texto de chino a alemán en una única dirección.
- Generación de texto secuencia a secuencia mediante `AutoModelForSeq2SeqLM.generate`.
- Procesamiento por lotes con tokenizador propio (`padding=True`).
- Compatible con el pipeline `translation` de transformers y con endpoints.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento.
- Capacidad multilingüe limitada a la pareja zh-de; no se documentan otros idiomas.

## Casos de uso

- Traducción de documentación técnica china a alemán en entornos internos: el modelo puede cargarse con transformers en pocas líneas y ejecutarse en CPU o GPU modesta para lotes de frases cortas, aunque la calidad de cribado (chrF++ 28,29) limita su uso a borradores revisables.
- Preprocesado de corpus paralelos: útil como generador inicial de traducciones zh-de para construir conjuntos de datos que después se filtran o se revisan manualmente.
- Prototipado de pipelines de traducción en investigación: sirve para validar infraestructura de inferencia seq2seq con Marian y comparar frente al modelo base original.
- Traducción de consultas o mensajes cortos en aplicaciones de bajo volumen: con 77 millones de parámetros y 0,3 GB, cabe en cualquier máquina y permite despliegues locales sin dependencia de API.
- Evaluación de derivaciones de modelos: el repositorio documenta trazabilidad tensor a tensor frente a `Helsinki-NLP/opus-mt-zh-de`, lo que lo convierte en un caso de estudio para auditoría de procedencia de pesos.
- Integración en demos web o herramientas de navegador: el autor enlaza Windy Traveler como interfaz sin código, por lo que el modelo puede servir de backend para pruebas de traducción interactiva.
- Base para fine-tuning posterior: al ser un Marian pequeño con licencia Apache 2.0, puede adaptarse a dominios específicos (por ejemplo, terminología técnica zh-de) con recursos de entrenamiento reducidos.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (chino a aleman) | 28,29 | 6,86 | Limited |

El autor indica que la medición se realizó el 4 de agosto de 2026 y que se trata de una puntuación de cribado, no de un resultado publicable. Las bandas definidas por el autor son: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,31 GB solo para pesos (77,5 M de parámetros), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en cuantización INT8 (CTranslate2, no incluida en el repo): entorno a 0,1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin problemas dado el tamaño.
- Cabe en GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (safetensors, incluido en el repo); CTranslate2 INT8 mencionado por el autor pero no incluido; no se documentan builds GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zh-de | 77,5 M | no disponible | chrF++ 28,29 / BLEU 6,86 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face, 17 descargas |
| Helsinki-NLP/opus-mt-zh-de | no disponible en la informacion | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face (modelo base) |
| Google Traduction | no disponible | no disponible | no disponible | servicio propietario | Servicio web gratuito |

El modelo base `Helsinki-NLP/opus-mt-zh-de` es la referencia directa: comparte arquitectura, licencia y origen, y las diferencias de pesos son mínimas (delta máxima 5,225e-07 en 72 tensores). Google Traduction aparece en los resultados de búsqueda como servicio alternativo de traducción, pero no se dispone de datos comparativos de parámetros ni de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Dirección única: solo traduce de chino a alemán; no soporta la dirección inversa.
- La evaluación es una puntuación de cribado sobre 48 frases de FLORES-200 dev, no un resultado publicable; la banda "Limited" indica calidad baja para producción sin revisión humana.
- Los pesos están modificados respecto al original mediante `epsilon-noise-fog`; aunque la delta es mínima, no se documenta el efecto cualitativo de la transformación sobre la calidad.
- La verificación de procedencia es tensor a tensor, no por hash de fichero; el autor advierte que safetensors y `.bin` producen hashes distintos aunque los tensores sean idénticos.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto más allá de las propias de Marian.
- Licencia Apache 2.0: permite uso comercial con atribución; el autor incluye el aviso de atribución exigido por la licencia.
- El modelo tiene 17 descargas y 0 likes, por lo que no existe validación comunitaria significativa.
- No se incluyen builds CTranslate2 INT8 en el repositorio; quien los necesite debe generarlos por su cuenta.
- La calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado, según advierte el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-de
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-de
- Catálogo del autor: https://windytranslate.com/models/translate-zh-de
- Interfaz sin código (Windy Traveler): https://windytraveler.com
- Google Traduction (referencia de servicio alternativo): https://translate.google.fr/
