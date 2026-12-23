# WindyTranslate/translate-zh-sv

## Resumen

`WindyTranslate/translate-zh-sv` es un modelo de traduccion automatica neuronal para el par chino (zh) a sueco (sv), publicado por Windstorm Labs dentro de su catalogo abierto de modelos. Se trata de un derivado de `Helsinki-NLP/opus-mt-zh-sv`, un modelo Marian de seq2seq orientado a traduccion, y conserva la licencia Apache 2.0 del original. El repositorio contiene un unico build de transformers en formato safetensors, cargable directamente con `AutoModelForSeq2SeqLM`.

Su relevancia es limitada y de nicho: cubre una direccion linguistica poco frecuente (chino a sueco) y se distribuye como una variante modificada numericamente del modelo original, no como un modelo entrenado desde cero. Los pesos han sido alterados mediante una transformacion numerica documentada (`epsilon-noise-fog`) sobre 72 de los 254 tensores, con una delta maxima absoluta de 5.225e-07, lo que indica que los cambios son minimos y no equivalen a un proceso de fine-tuning.

Con 77,5 millones de parametros, el modelo es ligero y apto para despliegue en CPU, pero su evaluacion publicada es una puntuacion de cribado sobre 48 frases (chrF++ 27,45, BLEU 5,47), clasificada como "Limited", por lo que su calidad en produccion debe validarse antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (el autor menciona builds CTranslate2 INT8 fuera del repositorio) |
| Idiomas soportados | chino (zh) como origen, sueco (sv) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder de traduccion automatica neuronal con atencion, derivado de `Helsinki-NLP/opus-mt-zh-sv`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

Windstorm Labs no entreno el modelo original. Los pesos de este repositorio han sido modificados respecto al original mediante un metodo denominado `epsilon-noise-fog`, aplicado a 72 de los 254 tensores, con una diferencia maxima absoluta de peso de 5.225e-07, verificado tensor a tensor contra el original el 2026-07-26. El autor indica explicitamente que no es un entrenamiento y que la transformacion es deliberada, documentada y reproducible. No hay innovaciones tecnicas adicionales destacadas (sin decodificacion especulativa ni atencion lineal).

## Capacidades

- Traduccion automatica de texto de chino a sueco en una unica direccion.
- Generacion de texto condicionada a la tarea de traduccion (pipeline `translation`).
- Inferencia por lotes mediante `generate` con padding, compatible con la libreria transformers.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del par zh-sv.
- No se documentan capacidades especiales (vision, audio, modo de razonamiento o etiquetas think).

## Casos de uso

- Traduccion de documentacion tecnica de chino a sueco: el modelo puede traducir por lotes articulos o manuales con `batch_decode`, aprovechando su tamano reducido (77,5 M de parametros) para procesar volumenes medios en CPU.
- Localizacion de interfaces y cadenas de producto: al ser un modelo ligero y con licencia Apache 2.0, puede integrarse en pipelines de localizacion para traducir cadenas cortas de zh a sv, aunque requiere revision humana por su calidad limitada.
- Traduccion de correos y mensajes de soporte: util en escenarios de atencion al cliente donde el volumen de texto es bajo y se acepta una primera pasada automatica antes de revision.
- Prototipado de sistemas de traduccion: sirve como linea base rapida para comparar con modelos mayores en el par zh-sv, dado su coste de inferencia bajo.
- Traduccion de subtitulos o contenido editorial de bajo riesgo: con 77,5 M de parametros cabe en entornos modestos y permite generar borradores traducidos que despues se editan.
- Investigacion sobre robustez de modelos Marian: al ser una variante con perturbacion numerica documentada, puede usarse para estudiar el impacto de transformaciones minimas de pesos en la calidad de traduccion.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (zh → sv) | 27,45 | 5,47 | Limited |

Medido el 2026-08-04. El autor lo describe como una puntuacion de cribado, no como un resultado de publicacion. Bandas declaradas: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 77,5 M de parametros en fp32 el modelo ocupa aproximadamente 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es sobrada, y tambien es viable en CPU.
- Cabe en consumer GPU: si, dado su tamano reducido (repo de 0,3 GB).
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`); el autor menciona builds CTranslate2 INT8 fuera de este repositorio. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WindyTranslate/translate-zh-sv | 77,5 M | no disponible | Apache 2.0 | Hugging Face (25 descargas) |
| Helsinki-NLP/opus-mt-zh-sv | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos Marian zh-sv | no disponible | no disponible | no disponible | no disponible |

La unica alternativa claramente comparable es el modelo base `Helsinki-NLP/opus-mt-zh-sv`, del que este deriva; no se dispone de datos de rendimiento del original en la informacion proporcionada para comparar. No se identifican otros modelos comparables en los datos disponibles.

## Limitaciones y advertencias

- Una unica direccion linguistica: zh a sv; no soporta la direccion inversa.
- La evaluacion es una puntuacion de cribado sobre 48 frases, no un resultado de publicacion; la banda "Limited" sugiere calidad baja y requiere validacion en el dominio de uso.
- Los pesos estan modificados respecto al original; la verificacion de diferencias es una afirmacion sobre procedencia, no sobre mejora de calidad.
- La calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado, segun el autor.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma adicionales: no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial, con obligacion de atribucion al modelo base `Helsinki-NLP/opus-mt-zh-sv` (el autor incluye el aviso de atribucion correspondiente).
- Caveat para produccion: al tratarse de una variante con perturbacion numerica minima y sin fine-tuning, no hay evidencia de mejora frente al original; se recomienda evaluar ambos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-sv
- Pagina del modelo en Windstorm Labs: https://windytranslate.com/models/translate-zh-sv
- Aplicacion web del autor: https://windytraveler.com
