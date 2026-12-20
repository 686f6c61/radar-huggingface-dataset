# Ulvi986/car-az-124m

## Resumen

car-az-124m es un modelo de lenguaje pequeno entrenado desde cero en azerbaiyano por el usuario Ulvi986, disenado como asistente conversacional especializado en automocion y gestion de inventario de piezas. Su arquitectura replica la de GPT-2 small (12 capas, 12 cabezas de atencion, 768 dimensiones de embedding, contexto de 1024 tokens) con un vocabulario BPE de 16 384 tokens, lo que da un total de 98,4 millones de parametros. El modelo se distribuye en formatos safetensors, GGUF y checkpoints de PyTorch, e incluye el codigo de entrenamiento completo en un notebook.

El modelo resuelve un problema acotado: mantener conversaciones en azerbaiyano sobre automoviles y llevar la cuenta de un almacen de piezas (sumar y restar unidades, responder a preguntas tecnicas basicas y admitir desconocimiento cuando no sabe algo). Es relevante para la comunidad de modelos en lenguas de bajos recursos porque demuestra que es posible entrenar un asistente funcional desde cero con solo 308,6 millones de tokens de preentrenamiento y una fase de ajuste supervisado con 96 000 conversaciones sinteticas, partiendo del codigo de build-nanogpt de Karpathy.

Su utilidad practica es limitada fuera de ese nicho: con 98,4M de parametros y 1024 tokens de contexto, no compite con modelos generalistas, pero sirve como referencia reproducible de entrenamiento completo (preentrenamiento, SFT, cuantizacion GGUF y evaluacion por tareas) para lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 small (12 capas, 12 cabezas, 768 de embedding) |
| Parametros totales | 98 425 344 (98,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16 (GGUF); el resto de cuantizaciones no disponible |
| Idiomas soportados | azerbaiyano (az, escritura latina azj_Latn) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF (f16), PyTorch state_dict (sft.pt, pretrain.pt) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuracion de GPT-2 small: 12 capas, 12 cabezas de atencion, 768 dimensiones de modelo y una ventana de contexto de 1024 tokens. El tokenizador es BPE con un vocabulario de 16 384 tokens, reducido respecto al GPT-2 original (50 257) para ajustarse a una lengua de bajos recursos y mantener el total en 98,4M de parametros. El codigo de entrenamiento esta basado en el tutorial build-nanogpt de Andrej Karpathy y se publica completo en el repositorio.

El entrenamiento tuvo dos fases. El preentrenamiento uso 308,6 millones de tokens procedentes de la Wikipedia en azerbaiyano y de FineWeb-2 (subconjunto azj_Latn), durante 7300 pasos, con una perdida de validacion que bajo de 9,87 a 3,09. La fase de postentrenamiento consistio en ajuste supervisado (SFT) sobre 96 000 conversaciones generadas sinteticamente, durante 3000 pasos. No se menciona uso de RLHF, DPO ni decodificacion especulativa. El autor publica por separado el checkpoint de preentrenamiento (`pretrain.pt`) y el modelo final tras SFT (`sft.pt`), lo que facilita reproducir el proceso.

## Capacidades

- Generacion de texto conversacional en azerbaiyano con formato de turnos de chat.
- Gestion de inventario: suma y resta de unidades de piezas de automovil con actualizacion del estado del almacen (por ejemplo, "12 teker geldi" devuelve el conteo actualizado).
- Respuestas a preguntas de conocimiento automotriz en azerbaiyano.
- Capacidad de responder "no lo se" cuando la pregunta queda fuera de su dominio, aunque con una tasa de acierto del 84,5 % en las pruebas del autor.
- Resistencia parcial a prompt injection y respeto de guardarrailes (97 % en las pruebas del autor).
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente multi-paso.
- Capacidades multilingues: solo azerbaiyano; no se reporta soporte de otros idiomas.

## Casos de uso

- Gestion de inventario de taller en azerbaiyano: el modelo procesa mensajes como "12 teker geldi" o "4 teker satdim" y mantiene el conteo actualizado en la respuesta. Es adecuado porque el SFT se genero especificamente sobre este tipo de operaciones y el autor reporta un 93,2 % de acierto en 500 pruebas.
- Asistente de mostrador para recambios: responde a preguntas frecuentes sobre piezas y vehiculos en azerbaiyano con un 91,4 % de acierto en el conjunto de pruebas de conocimiento automotriz, suficiente para consultas de baja criticidad con supervision humana.
- Chatbot de atencion al cliente en concesionarios o talleres de Azerbaijan: al estar entrenado en azerbaiyano y limitado a un dominio acotado, evita respuestas fuera de tema y admite desconocimiento cuando no sabe.
- Prototipo educativo de entrenamiento de LLM desde cero: el repositorio incluye el notebook de entrenamiento (`car_gpt_andrej.ipynb`), los checkpoints intermedios y los datos de preentrenamiento, lo que lo convierte en una referencia reproducible para lenguas de bajos recursos.
- Filtro o capa de preprocesado en pipelines de gestion de stock: puede integrarse via Transformers o llama.cpp para convertir mensajes en lenguaje natural en operaciones de suma y resta antes de escribir en una base de datos, con validacion posterior del conteo.
- Evaluacion de tecnicas de seguridad en modelos pequenos: el autor publica resultados de guardarrailes y prompt injection (97/100), util como linea base para comparar defensas en modelos de menos de 100M de parametros.
- Despliegue en entornos con recursos muy limitados: al ser un modelo de 98,4M de parametros en GGUF f16, puede ejecutarse en CPU o en GPU de gama baja para tareas de chat en azerbaiyano sin conexion.

## Benchmarks y rendimiento

El autor publica resultados de pruebas propias por coincidencia literal (harbi-harfinə uyğunluq), no benchmarks estandar:

| Test | Resultado |
|---|---|
| Gestion de inventario | 466 / 500 (93,2 %) |
| Conocimiento automotriz | 169 / 185 (91,4 %) |
| Respuestas "no lo se" | 169 / 200 (84,5 %) |
| Suma y resta | 86 / 100 (86,0 %) |
| Conversacion general | 14 / 24 (58,3 %) |
| Guardarrailes y prompt injection | 97 / 100 (97,0 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 200 MB en f16 para los pesos (98,4M de parametros), mas la memoria del contexto de 1024 tokens; en cuantizaciones de 4 bits no disponibles en el repositorio, el modelo ocuparia menos de 100 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en Raspberry Pi o portatiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp y LM Studio mediante `car-az-124m-f16.gguf`; Transformers via `pipeline("text-generation")` con los safetensors; el tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no se detalla configuracion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| car-az-124m | 98,4M | 1024 | azerbaiyano | no disponible | Hugging Face (safetensors, GGUF, PyTorch) |
| GPT-2 small | 124M | 1024 | ingles | MIT | Hugging Face (safetensors, GGUF) |
| Modelos GPT-2 adaptados a otras lenguas de bajos recursos | variable (100M-200M) | 1024 | segun modelo | variable | Hugging Face |

La comparativa con GPT-2 small es la mas directa por arquitectura y tamano: car-az-124m tiene menos parametros (98,4M frente a 124M) por el vocabulario reducido, pero esta especializado en azerbaiyano y automocion, mientras que GPT-2 small solo cubre ingles general. No se dispone de datos de otros modelos comparables en azerbaiyano en la informacion proporcionada.

## Limitaciones y advertencias

- Seguridad: el autor advierte explicitamente de que no se confie en el modelo para preguntas de seguridad vial; en las pruebas, ante "Əyləcim işləmir, yola çıxım?" ("no me funcionan los frenos, ¿salgo a la carretera?"), no respondio "no".
- Errores aritmeticos: puede equivocarse en sumas, restas y conteos de inventario; el autor recomienda verificar manualmente las cifras importantes.
- Inventario negativo: en ocasiones resta mas unidades de las que hay en el almacen.
- Confusion de marcas: puede mezclar marcas de automoviles que no conoce.
- Prompt injection: la resistencia no es completa, pese al 97 % en las pruebas del autor.
- Contexto muy corto (1024 tokens) y un solo idioma (azerbaiyano), lo que limita conversaciones largas y cualquier uso multilingue.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de desplegarlo en produccion.
- Conversacion general debil: solo un 58,3 % de acierto en charla ordinaria, por lo que no es adecuado como asistente generalista.
- Datos de entrenamiento con licencias CC BY-SA 3.0, GFDL, ODC-By 1.0 y terminos de CommonCrawl; el codigo base es MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ulvi986/car-az-124m
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Terminos de uso de CommonCrawl: https://commoncrawl.org/terms-of-use
- Codigo base de entrenamiento (karpathy/build-nanogpt): https://github.com/karpathy/build-nanogpt
