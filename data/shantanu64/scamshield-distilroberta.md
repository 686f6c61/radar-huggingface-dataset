# Shantanu64/scamshield-distilroberta

## Resumen

ScamShield DistilRoBERTa es un modelo de clasificacion de texto en ingles, un fine-tuning de `distilbert/distilroberta-base` (82.119.938 parametros) especializado en detectar mensajes SMS fraudulentos o spam (`spam`) frente a mensajes legitimos (`ham`). Lo desarrolla el usuario de Hugging Face Shantanu64 y se publica bajo licencia Apache 2.0.

El modelo resuelve una tarea acotada de moderacion y filtrado: clasificar SMS de forma binaria para senalar posibles estafas. Su relevancia practica esta en el bajo coste de inferencia (arquitectura encoder de 82 M de parametros, ventana de 128 tokens) y en que supera a un baseline clasico de TF-IDF + regresion logistica en el conjunto de test reservado (accuracy 0.9922 frente a 0.9767; F1 de spam 0.9688 frente a 0.9091).

El entrenamiento se hizo sobre un dataset propio derivado de UCI SMS Spam Collection, con normalizacion de espacios, eliminacion de duplicados exactos, particion estratificada 80/10/10 y columnas de senales derivadas (`has_url`, `has_phone`, `has_money`, `length`). El autor lo posiciona explicitamente como una senal de aviso, no como decision final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa destilado, `distilroberta-base`) |
| Parametros totales | 82.119.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_len usado en entrenamiento; no se declara otro limite) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 0.3 GB, pipeline `text-classification`, tags `spam-detection`, `scam-detection`, `sms`, `fraud`, `distilroberta`, `text-classification`. Descargas y likes registrados en el Hub: 0.

## Arquitectura y entrenamiento

Arquitectura de encoder transformer basada en DistilRoBERTa, con cabeza de clasificacion binaria para `spam`/`ham`. No hay componentes MoE, SSM ni hibridos, ni se documentan mecanismos de decodificacion especulativa, atencion lineal u otras innovaciones: es un fine-tuning estandar de clasificacion de secuencias.

Hiperparametros declarados en la model card: 3 epocas, learning rate 3e-5, batch size 32, longitud maxima de secuencia 128, entrenamiento en fp16 y seleccion del mejor checkpoint segun F1 de validacion. El dataset es `Shantanu64/scamshield-sms-refined`, una version refinada de UCI SMS Spam Collection con espacios normalizados, eliminacion de duplicados exactos para evitar fuga entre train y test, particion estratificada 80/10/10 y columnas de senales derivadas (`has_url`, `has_phone`, `has_money`, `length`). No se indica el numero de tokens ni el tamano exacto del conjunto, ni si se aplico RLHF o DPO (no procede en un clasificador de este tipo).

## Capacidades

- Clasificacion binaria de texto: distingue `spam` (fraude/estafa) de `ham` (mensaje normal).
- Entrada orientada a SMS individuales, con secuencias de hasta 128 tokens.
- Deteccion de indicios de estafa presentes en el texto: URLs, numeros de telefono y referencias monetarias, segun las senales usadas en el dataset de entrenamiento.
- Uso directo mediante `transformers.pipeline("text-classification", ...)`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se declara soporte de tool calling, function calling ni comportamiento de agente.
- Multilingue: no; solo ingles.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtrado previo de SMS en pasarelas de mensajeria: clasificar cada mensaje entrante antes de entregarlo al usuario o a un bot, usando la salida `spam` como senal de cuarentena o aviso. Es adecuado porque el coste de inferencia de un encoder de 82 M es muy bajo y la ventana de 128 tokens cubre SMS tipicos.
- Aviso al usuario en aplicaciones de banca o pagos: marcar mensajes con URLs o solicitudes de datos como sospechosos antes de que el usuario interactue, apoyandose en el F1 de spam de 0.9688 en test.
- Enriquecimiento de bandejas de entrada corporativas: puntuar mensajes SMS reenviados a un sistema de ticketing para priorizar revision humana de posibles fraudes.
- Analisis retrospectivo de incidentes: procesar en lote historicos de SMS para identificar patrones de campanas de estafa y alimentar informes de seguridad.
- Base para modelos mas especificos: usar el checkpoint como punto de partida para fine-tuning con datos propios de fraude (por ejemplo, UPI/OTP) cuando se disponga de etiquetas locales.
- Componente de un sistema de alertas: combinarlo con reglas de negocio (remitente desconocido, URL acortada) para reducir falsos positivos, dado que el autor recomienda tratarlo como senal de aviso y no como decision final.
- Filtrado de datasets de mensajes: separar automaticamente SMS spam de ham al construir corpus de entrenamiento o evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado:

| Modelo | Accuracy | F1 (spam) |
|---|---|---|
| TF-IDF + LogReg (baseline) | 0.9767 | 0.9091 |
| ScamShield DistilRoBERTa | 0.9922 | 0.9688 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un clasificador binario de esta naturaleza.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0.3 GB y el modelo tiene 82,1 M de parametros; en fp32 son aproximadamente 0,33 GB de pesos, y en fp16 alrededor de 0,16 GB. Con activaciones y overhead de runtime, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso CPU; para lotes grandes, A100 o H100 no aportan ventaja significativa frente a GPUs de gama media.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), y en general servidores de inferencia compatibles con modelos de `transformers` como TGI; no se documentan conversiones a GGUF ni soporte verificado en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScamShield DistilRoBERTa (este) | 82,1 M | 128 tokens (entrenamiento) | Clasificacion spam/ham en SMS en ingles | Apache 2.0 | Hugging Face (`Shantanu64/scamshield-distilroberta`) |
| `distilbert/distilroberta-base` (base) | 82,1 M | 512 tokens (modelo base) | Modelo de lenguaje enmascarado, sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| TF-IDF + LogReg (baseline del autor) | no disponible | no aplica | Clasificacion spam/ham | no disponible | No publicado como modelo |
| Otros clasificadores de spam SMS basados en BERT | no disponible | no disponible | Clasificacion spam/ham | no disponible | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para una comparativa mas amplia; los unicos numeros comparables son los del baseline TF-IDF + LogReg incluidos en la model card.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Dominio restringido a SMS: no hay evidencia de rendimiento en correo, mensajes de chat, publicaciones en redes u otros formatos.
- Sesgo de datos antiguos y centrados en Reino Unido: el autor advierte que los estilos de estafa nuevos (fraude UPI/OTP, criptomonedas) pueden pasar desapercibidos.
- Riesgo de falsos negativos y falsos positivos: el propio autor indica que debe usarse como senal de aviso, no como decision final; conviene acompanarlo de reglas o revision humana.
- Contexto limitado a 128 tokens: mensajes mas largos se truncan, lo que puede eliminar senales relevantes.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales declaradas, pero tampoco se ofrece soporte ni mantenimiento.
- Repositorio sin traccion (0 descargas, 0 likes en el momento de la consulta): no hay evidencia de uso en produccion ni de validacion independiente.
- No se documentan evaluaciones de robustez frente a ataques adversariales (ofuscacion de texto, sustitucion de caracteres) ni calibracion de probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shantanu64/scamshield-distilroberta
- Dataset de entrenamiento: https://huggingface.co/datasets/Shantanu64/scamshield-sms-refined
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Paper de DistilRoBERTa (referencia del modelo base): https://arxiv.org/abs/1910.01108
- UCI SMS Spam Collection (origen del dataset): https://archive.ics.uci.edu/dataset/228/sms+spam+collection
