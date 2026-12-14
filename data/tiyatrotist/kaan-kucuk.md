# Tiyatrotist/kaan-kucuk

## Resumen

Kaan-küçük v0.3.3 es un modelo de lenguaje pequeño de 109,5 millones de parámetros entrenado desde cero exclusivamente con texto en turco. Lo publica el usuario Tiyatrotist en Hugging Face bajo una licencia genérica "other" y con la etiqueta `from-scratch`, lo que indica que no deriva de ningún modelo base existente. El repositorio ocupa 0,4 GB y contiene los pesos en formato PyTorch (`model.pt`), junto con el tokenizador (`tokenizer.model`, `tokenizer.vocab`) y un fichero de configuración de ejecución (`komut.json`).

El modelo resuelve un caso de uso muy concreto: disponer de un LM en turco de tamaño reducido, entrenado íntegramente en ese idioma y ejecutable en hardware modesto mediante un script de Python (`baslat.py`) alojado en un repositorio de GitHub externo. Es relevante como ejemplo de entrenamiento desde cero para una lengua de recursos medios, aunque su escala (109,5 M de parámetros) lo sitúa en la categoría de modelos pequeños con capacidades limitadas y alta propensión al error, tal como advierte el propio autor.

La información pública disponible es muy escasa: la model card no detalla arquitectura, longitud de contexto, datos de entrenamiento ni resultados de evaluación, y remite a un fichero `MODEL_KARTI.md` del repositorio de GitHub que no forma parte de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje, inferido por la etiqueta `language-model`; no se especifica en la model card) |
| Parametros totales | 109,5 millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model.pt`; no se mencionan GGUF ni otras cuantizaciones) |
| Idiomas soportados | turco (tr) |
| Licencia | other (licencia personalizada no detallada en la información disponible) |
| Formato de pesos | PyTorch (`model.pt`); tokenizador en `tokenizer.model` y `tokenizer.vocab`; configuración en `komut.json` |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un modelo de lenguaje de 109,5 millones de parámetros entrenado desde cero con texto en turco ("sıfırdan Türkçe metinle eğitilmiş"). No se especifica el tipo de arquitectura (transformer denso, MoE, híbrido, SSM), el número de capas, la dimensión oculta, el número de cabezas de atención, la función de activación ni el esquema de normalización. Tampoco se detalla el volumen de tokens de entrenamiento, la composición del corpus, la existencia de fases de ajuste fino supervisado, RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

El autor remite a un fichero `MODEL_KARTI.md` en el repositorio de GitHub para consultar las fuentes de los datos de entrenamiento y sus límites, pero ese contenido no está incluido en la información disponible. La etiqueta `from-scratch` confirma que el entrenamiento no parte de pesos preentrenados de terceros, lo que implica que todas las capacidades del modelo provienen de su corpus turco y de su presupuesto de cómputo, no especificado.

## Capacidades

- Generación de texto en turco, como única tarea declarada en la model card.
- Entrenamiento monolingüe en turco (`language: [tr]`), sin soporte declarado de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think.
- No se documentan capacidades de visión, audio ni multimodalidad.
- No se documentan capacidades específicas de código o matemáticas.
- El autor advierte explícitamente de que el modelo es pequeño y falible ("Model küçüktür ve yanılabilir").

## Casos de uso

- Generación de texto turco en entornos con recursos muy limitados: con 109,5 M de parámetros y pesos de 0,4 GB, el modelo puede ejecutarse en CPU o en GPU de gama baja para prototipos de generación de texto en turco sin depender de servicios en la nube.
- Experimentación educativa con entrenamiento desde cero: sirve como referencia reproducible para estudiar el ciclo completo de entrenamiento de un LM monolingüe (tokenizador propio con `tokenizer.model` y `tokenizer.vocab`, pesos en PyTorch y script de arranque `baslat.py`).
- Investigación sobre lenguas de recursos medios: al estar entrenado íntegramente en turco, puede utilizarse como línea base para comparar técnicas de tokenización o de preentrenamiento aplicadas a esa lengua.
- Pruebas de infraestructura de despliegue: su tamaño reducido permite validar pipelines de inferencia en PyTorch, scripts de carga de pesos y flujos de empaquetado (`releases/guncel/`) antes de escalar a modelos mayores.
- Generación de borradores o completados de texto en turco para tareas internas no críticas, asumiendo revisión humana obligatoria por la advertencia de falibilidad del autor.
- Evaluación comparativa de modelos pequeños monolingües: puede emplearse como punto de partida en estudios que midan el efecto del tamaño y del corpus en la calidad del turco generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en precisión de 32 bits para los pesos (109,5 M de parámetros), más el overhead de activaciones y del tokenizador; no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en GPUs de gama de entrada.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del repositorio (0,4 GB).
- Opciones de despliegue: la model card solo documenta ejecución mediante el script `baslat.py` del repositorio de GitHub con pesos PyTorch (`model.pt`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaan-küçük v0.3.3 | 109,5 M | no disponible | turco | other | Hugging Face (0 descargas, 1 like) |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han incluido alternativas para no inventar datos.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es pequeño y falible, por lo que la probabilidad de alucinación y de errores factuales es alta.
- No se han publicado datos de sesgos; al entrenarse solo con texto en turco, no hay cobertura declarada de otros idiomas.
- La licencia es "other" y no se detallan sus términos en la información disponible, por lo que el uso comercial queda sujeto a revisar el repositorio de GitHub del autor antes de cualquier despliegue.
- No se especifica la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- El modelo no tiene descargas registradas y solo 1 like en Hugging Face, lo que indica ausencia de validación comunitaria.
- La documentación de entrenamiento (fuentes de datos, límites) está en un fichero externo (`MODEL_KARTI.md`) no incluido en la información disponible.
- No se documentan cuantizaciones ni formatos alternativos a PyTorch, lo que limita las opciones de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Tiyatrotist/kaan-kucuk
- Repositorio de GitHub con código y script de ejecución (`baslat.py`): mencionado en la model card, URL no disponible en la información proporcionada.
