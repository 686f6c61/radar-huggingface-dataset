# Supernovallc/Supernova-TinyArc-Support-Mailer

## Resumen

Supernova-TinyArc-Support-Mailer es un modelo de generacion de texto de dominio muy especifico, desarrollado por Supernova (Supernovallc), orientado a la redaccion estructurada de correos electronicos de atencion al cliente. Se trata de un fine-tuning de Supernova-tinyArc, un transformer de aproximadamente 9,5 millones de parametros con 6 capas, dimension oculta de 256 y una ventana de contexto maxima de 512 tokens. El sistema se completa con un formateador independiente que inserta los datos exactos del destinatario y estandariza el diseno final del correo.

El modelo resuelve un problema acotado: dada una ficha estructurada con destinatario, nombre del cliente, categoria de incidencia, descripcion del problema y estado, genera el cuerpo de un correo de soporte en ingles. Por su tamano minimo (repo de 0,2 GB y checkpoint en formato PyTorch), es capaz de ejecutarse en CPU o en cualquier GPU consumer, lo que lo hace interesante para prototipos de automatizacion de soporte sin infraestructura dedicada.

Su relevancia es limitada y experimental: apenas tiene descargas ni interacciones en Hugging Face, el entrenamiento se realizo sobre un dataset sintetico y basado en plantillas de 10.000 ejemplos, y la licencia es propietaria (supernova-horizon), lo que restringe su uso comercial. Debe evaluarse como una prueba de concepto de generacion de correos de soporte, no como un asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyArc) |
| Parametros totales | ~9,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en `checkpoints/best.pt`) |
| Idiomas soportados | Ingles (en) |
| Licencia | supernova-horizon (propietaria, `license: other`) |
| Formato de pesos | PyTorch (`.pt`); no se distribuyen safetensors ni GGUF |
| Vocabulario | 16.000 tokens |
| Dimension oculta | 256 |
| Capas transformer | 6 |
| Cabezas de atencion | 8 |
| Tamano intermedio | 832 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo TinyArc, con 6 capas, 8 cabezas de atencion, dimension oculta de 256 y capa intermedia de 832, para un total de aproximadamente 9,5 millones de parametros. El tokenizador propio maneja un vocabulario de 16.000 tokens y la secuencia maxima esta limitada a 512 tokens. La implementacion se distribuye como codigo Python (`src/model.py`) junto con una configuracion JSON (`config/model.json`), de modo que la carga del modelo requiere importar la clase `SupernovaTinyArc` y restaurar el state dict del checkpoint.

El fine-tuning se realizo sobre un dataset sintetico y basado en plantillas de 10.000 ejemplos, dividido en 9.000 de entrenamiento, 500 de validacion y 500 de test, durante 3 epocas y 843 pasos de optimizador. Los resultados reportados son una mejor perdida de validacion de 0,056346, una perdida de test de 0,056228 y una precision a nivel de token del 96,79% en test. El propio autor advierte que esta metrica de precision por token no equivale a que el 96,79% de los correos generados sean correctos. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a correos de atencion al cliente.
- Rellenado de plantillas estructuradas a partir de campos como destinatario, nombre del cliente, categoria, incidencia y estado.
- Estandarizacion del formato final del correo mediante el modulo `formatter.py` (`format_support_email`).
- Generacion condicionada por categoria de incidencia (por ejemplo, "Technical Support") y estado ("Received").
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento explicito (sin etiquetas think).
- No soporta vision, audio ni multimodalidad.
- Capacidad multilingue no disponible: solo ingles.
- No esta disenado para conversaciones multi-turno; la interfaz es de una sola peticion por correo.

## Casos de uso

- Acuse de recibo automatico de tickets: el modelo recibe la ficha del cliente con estado "Received" y genera un correo de confirmacion en ingles; su contexto de 512 tokens es suficiente porque la entrada es una ficha corta y la salida un correo breve.
- Respuestas de primer nivel en mesas de ayuda: clasificada la incidencia por un sistema externo, el modelo redacta el correo con la categoria y el nombre del cliente insertados por el formateador, reduciendo el tiempo de redaccion del agente.
- Prototipado de flujos de soporte en entornos de desarrollo: al ocupar 0,2 GB y ~9,5 M de parametros, puede ejecutarse en CPU o en una GPU consumer para validar pipelines de correo antes de invertir en un modelo mayor.
- Generacion de notificaciones transaccionales: para estados concretos ("Received", cambios de estado) el modelo produce textos consistentes con el formato estandarizado del formateador.
- Pruebas de evaluacion de calidad de plantillas: el checkpoint permite comparar la salida del modelo con plantillas fijas para decidir si conviene mantener generacion o volver a plantillas estaticas.
- Educacion y demostracion tecnica: sirve como ejemplo minimo de fine-tuning de un transformer pequeno con tokenizador propio y pipeline de inferencia autocontenido, reproducible en Google Colab segun el script incluido.
- Generacion de borradores para revision humana: el correo generado se entrega a un agente que lo revisa antes del envio, aprovechando la estructura fija y la velocidad de inferencia en hardware modesto.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de entrenamiento y evaluacion del propio fine-tuning:

| Metrica | Resultado |
|---|---|
| Mejor perdida de validacion | 0,056346 |
| Perdida de test | 0,056228 |
| Precision a nivel de token (test) | 96,79% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene ~9,5 millones de parametros (unos 38 MB en float32 para los pesos) y una ventana de 512 tokens.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100, H100 ni similar. Una RTX 4090 o incluso una GPU integrada es sobrada.
- Cabe en GPU consumer: si, en cualquier modelo consumer e incluso en CPU.
- Opciones de despliegue: el repositorio esta pensado para PyTorch puro con `torch` y `transformers` (tokenizador `PreTrainedTokenizerFast`). No se distribuyen pesos en GGUF ni safetensors, por lo que llama.cpp, Ollama, vLLM o TGI no son utilizables sin conversion previa. El tag `text-generation-inference` aparece en los metadatos, pero no hay artefactos compatibles documentados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. El modelo es un fine-tuning de dominio muy acotado sobre una arquitectura propia de ~9,5 M de parametros, sin benchmarks publicados que permitan compararlo con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supernova-TinyArc-Support-Mailer | ~9,5 M | 512 tokens | supernova-horizon (propietaria) | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos y basados en plantillas: es probable que reproduzca el estilo y las limitaciones de esas plantillas y falle ante incidencias fuera de distribucion.
- La precision del 96,79% es a nivel de token; no garantiza que los correos generados sean correctos en su conjunto, como advierte el propio autor.
- Riesgo de alucinacion: al ser un modelo pequeno entrenado en un dominio estrecho, puede inventar detalles o producir texto incoherente si la ficha de entrada es ambigua o incompleta.
- Ventana de contexto de solo 512 tokens: no admite historiales de conversacion ni correos largos.
- Solo ingles: no soporta castellano ni otros idiomas.
- Licencia propietaria "supernova-horizon" (`license: other`): es necesario revisar el archivo `LICENSE` del repositorio antes de cualquier uso comercial; no se garantiza permiso de uso en produccion.
- Formato de pesos PyTorch (`.pt`) con codigo de arquitectura propio: requiere cargar `src/model.py` manualmente, lo que complica la integracion con servidores de inferencia estandar.
- Repositorio con 0 descargas y 0 interacciones: no hay evidencia de uso en produccion ni soporte de la comunidad.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- El checkpoint se carga con `torch.load` y `weights_only=False` en el script de ejemplo, lo que implica riesgos de seguridad si se ejecuta codigo de terceros sin revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernovallc/Supernova-TinyArc-Support-Mailer
- Modelo base: https://huggingface.co/Supernovallc/Supernova-tinyArc
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/Supernovallc/Supernova-TinyArc-Support-Mailer/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
