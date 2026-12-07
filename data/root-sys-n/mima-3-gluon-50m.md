# root-sys-n/Mima-3-Gluon-50m

## Resumen

Mima 3 Gluon 50M Chat es un modelo de generacion de texto en turco de tipo encoder-decoder, desarrollado por el usuario root-sys-n, que parte del checkpoint base Mima 3 Gluon 50M Base. Con aproximadamente 50 millones de parametros, esta pensado como un modelo pequeno y ligero para conversacion en turco, entrenado sobre 2,39 mil millones de tokens en ese idioma. Su interes reside en demostrar que un modelo de escala muy reducida puede ofrecer un comportamiento de chat coherente cuando se le aplica un pipeline cuidadoso de pre-entrenamiento, mid-training y ajuste supervisado.

El modelo incorpora una fase de mid-training sobre Wikipedia turca y datos factuales compilados, que reduce la perplejidad de validacion de 67,42 a 28,22, seguida de un SFT sobre dialogos depurados. El repositorio ofrece dos checkpoints: una version v3 de baja tasa de rechazo (recomendada) y una version v1 que obtuvo el mejor resultado en la MicroBench v2 propia del autor. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

Es relevante ahora porque ocupa un nicho poco cubierto: modelos conversacionales en turco de menos de 100 millones de parametros, desplegables en hardware muy modesto. No obstante, conviene tratarlo como un modelo experimental de autor individual, sin validacion independiente y con benchmarks propios, por lo que su adopcion en produccion debe acompanarse de evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) |
| Parametros totales | 50,02 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo distribuye checkpoints en formato .pt) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder, segun la etiqueta `encoder-decoder` de la model card, con 50,02 millones de parametros. El modelo base se pre-entreno sobre 2,39 mil millones de tokens en turco. Sobre esa base se aplico una fase de mid-training con Wikipedia turca y datos factuales compilados, que hizo descender la perplejidad de validacion (Wiki+Fact Val PPL) de 67,42 a 28,22. Posteriormente se realizo un ajuste supervisado (SFT) sobre dialogos depurados para obtener el comportamiento conversacional.

La model card menciona dos checkpoints de chat: la version v3 (Low-Refusal), con una tasa de rechazo del 0,52 % en el segmento evaluado, y la version v1, que obtuvo un 51,19 % en la MicroBench v2 propia del autor. No se detalla en la informacion disponible la composicion exacta del dataset de SFT, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto conversacional en turco, con un estilo descrito como natural y conversador en la version v3.
- Respuesta a instrucciones y dialogos multi-turno basicos, gracias al ajuste SFT sobre dialogos.
- Baja tasa de rechazo en la version v3 (0,52 % en el segmento evaluado), lo que reduce las negativas a responder.
- Capacidades de comprension evaluadas mediante XCOPA-TR, Belebele-TR y XNLI-TR, con resultados cercanos al azar en la mayoria de casos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Chatbot de atencion al cliente en turco para consultas sencillas: el modelo puede gestionar conversaciones basicas y respuestas factuales sobre dominios acotados, aunque requiere validacion humana por su tendencia a la alucinacion en un modelo de este tamano.
- Prototipado rapido de asistentes conversacionales: sirve para validar flujos de producto y diseno de dialogos antes de invertir en modelos mayores, gracias a su bajo coste de inferencia.
- Generacion de respuestas en aplicaciones de mensajeria o foros en turco: util para sugerencias de respuesta o borradores que un humano revisa despues.
- Educacion y practica de idioma: puede emplearse como interlocutor de practica de turco en entornos controlados, con la advertencia de que sus respuestas factuales pueden ser incorrectas.
- Investigacion sobre modelos pequenos: util como linea base para estudiar tecnicas de mid-training y SFT en lenguas de recursos medios como el turco.
- Despliegue en dispositivos con recursos limitados: al tener 50 M de parametros, puede ejecutarse en CPU o en GPU de gama baja para tareas de generacion de texto de baja latencia.
- Filtrado y clasificacion de texto turco: puede adaptarse mediante fine-tuning a tareas de etiquetado o moderacion, aunque no es su proposito declarado.

## Benchmarks y rendimiento

Resultados publicados en la model card (benchmarks propios del autor y tareas de comprension multilingue):

| Checkpoint | MicroBench v1 | MicroBench v2 | XCOPA-TR | Belebele-TR | XNLI-TR |
|---|---|---|---|---|---|
| Gluon 50M Base (73K) | 32,25 % | 29,19 % | 52,60 % | 26,89 % | 33,73 % |
| Gluon 50M Chat v1 (Ep2) | 31,65 % | 51,19 % | 53,20 % | 25,44 % | 33,45 % |
| Gluon 50M Chat v3 (Low-Refusal) | 30,90 % | 46,94 % | 54,40 % | 25,44 % | 33,98 % |

Los resultados en Belebele-TR y XNLI-TR se situan cerca del azar, lo que sugiere una comprension limitada en tareas de razonamiento y inferencia. La MicroBench es una evaluacion propia del autor, sin validacion externa conocida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (50 M de parametros, unos 200 MB en fp32 y unos 100 MB en fp16), segun el tamano del modelo; no se publican mediciones especificas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en dispositivos de borde.
- Opciones de despliegue: al distribuirse en formato .pt, requiere cargar los pesos con PyTorch; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI. Seria necesario convertir los pesos a GGUF u otro formato para usarlos con esas herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, los modelos multilingues pequenos de la familia Qwen2.5 (0,5 B) o SmolLM2 (135 M) ofrecen tamanos superiores y cobertura multilingue mas amplia, pero no hay resultados comparables publicados para turco en esta ficha.

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| Mima 3 Gluon 50M Chat | 50,02 M | No disponible | Turco | Apache 2.0 |
| Qwen2.5-0.5B | 0,5 B | 32K (tipico) | Multilingue | Apache 2.0 |
| SmolLM2-135M | 135 M | 8K (tipico) | Ingles principalmente | Apache 2.0 |

Los datos de Qwen2.5-0.5B y SmolLM2-135M son orientativos y no proceden de una evaluacion directa frente a este modelo.

## Limitaciones y advertencias

- Modelo de 50 M de parametros: la capacidad de razonamiento, conocimiento factual y coherencia es muy limitada; los resultados en Belebele-TR y XNLI-TR estan cerca del azar.
- Riesgo elevado de alucinacion en respuestas factuales, especialmente fuera del dominio de Wikipedia turca.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; al entrenarse sobre Wikipedia y dialogos compilados, puede heredar sesgos de esas fuentes.
- Limitacion idiomatica: solo turco; no se garantiza un comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones de contexto largo sin verificacion previa.
- Benchmarks propios del autor (MicroBench) sin validacion independiente; los resultados deben interpretarse con cautela.
- Formato de pesos .pt: requiere conversion para usarse con herramientas de inferencia estandar como llama.cpp u Ollama.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la model card actualizada antes de desplegar.
- Modelo de autor individual con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root-sys-n/Mima-3-Gluon-50m
- Modelo base: https://huggingface.co/root-sys-n/Mima-3-Gluon-50m-Base
