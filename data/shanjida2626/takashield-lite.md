# shanjida2626/takashield-lite

## Resumen

TakaShield Lite es un clasificador de texto especializado en la deteccion de SMS fraudulentos de caracter financiero, disenado para funcionar en dispositivos locales (navegador o Android) sin necesidad de enviar el contenido del mensaje a un servidor. Lo desarrolla el autor identificado como shanjida2626 en el contexto de la tesis TakaShield, y esta construido sobre una base XLM-R fine-tuneada y adaptada de forma continua para el dominio de estafas financieras en bangla, banglish (bangla romanizado), ingles y texto code-mixed.

El modelo resuelve un problema concreto: la clasificacion binaria de mensajes SMS como `not_scam` o `scam` en un entorno linguistico donde la mezcla de idiomas y la transliteracion son la norma, algo que los clasificadores genericos no cubren bien. Para ello se exporta a ONNX y se cuantiza a int8, lo que reduce el peso del repositorio a unos 0,3 GB y permite inferencia en el propio dispositivo mediante transformers.js.

Es relevante ahora porque el fraude por SMS financiero (phishing, smishing, falsas entidades de pago movil) es un vector de ataque creciente en el sur de Asia, y una solucion on-device evita los problemas de privacidad y latencia de enviar mensajes personales a la nube. Se publica como prototipo de investigacion, no como producto con garantias de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R fine-tuneado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX); se menciona tambien version fp32 |
| Idiomas soportados | bn, en (incluye banglish y texto code-mixed) |
| Licencia | no disponible |
| Formato de pesos | ONNX (repo de 0,3 GB); compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo parte de XLM-R, un transformer encoder multilingue, y se somete a un proceso de fine-tuning y adaptacion continua en el marco de la tesis TakaShield. El objetivo de la adaptacion es el dominio de estafas financieras en SMS, con especial atencion a texto bangla, banglish y code-mixed, que es donde los modelos multilingues genericos suelen fallar por la transliteracion y la mezcla de idiomas dentro del mismo mensaje.

La innovacion tecnica principal no esta en la arquitectura sino en el pipeline de despliegue: exportacion a ONNX y cuantizacion a int8 para inferencia on-device en navegador o Android mediante transformers.js. La model card solo aporta la precision sobre una muestra de validacion (fp32 91,10 %, int8 90,10 %), sin detallar el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. No se dispone de informacion sobre el mecanismo de atencion ni sobre innovaciones adicionales.

## Capacidades

- Clasificacion binaria de texto SMS en dos etiquetas: `not_scam` y `scam`.
- Deteccion de estafas financieras en bangla, banglish, ingles y texto code-mixed.
- Inferencia on-device en navegador y Android mediante transformers.js y ONNX.
- Ejecucion con cuantizacion int8, con una perdida de precision de aproximadamente un punto porcentual frente a fp32.
- Procesamiento de mensajes SMS de longitud corta a media (propio del dominio).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Filtrado de SMS en el cliente de mensajeria movil: el modelo se ejecuta en el propio dispositivo y clasifica cada mensaje entrante como `scam` o `not_scam` antes de mostrarlo, evitando enviar contenido personal a un servidor y protegiendo la privacidad del usuario.
- Extension de navegador o web app de alerta de fraude: gracias a la exportacion ONNX y transformers.js, la clasificacion puede correr en el navegador sin backend, lo que simplifica el despliegue y elimina costes de infraestructura.
- Moderacion en plataformas de mensajeria locales: integrado en el pipeline de recepcion para marcar mensajes sospechosos en tiempo real en entornos con mucho texto banglish y code-mixed, donde los filtros basados en palabras clave fallan.
- Aplicacion Android de proteccion financiera: el formato int8 y el tamano reducido del repo (0,3 GB) permiten empaquetar el modelo en una app movil para advertir al usuario antes de que pulse un enlace de phishing.
- Investigacion en NLP code-mixed: sirve como baseline reproducible para estudiar deteccion de fraude en bangla/banglish y comparar tecnicas de cuantizacion en entornos on-device.
- Prefiltrado en sistemas de atencion al cliente: clasificar mensajes entrantes para enrutar los sospechosos a revision humana, reduciendo la carga de analistas en entidades financieras que operan en la region.

## Benchmarks y rendimiento

La model card unicamente reporta precision sobre una muestra de validacion, sin detallar el tamano de la muestra ni el conjunto de evaluacion.

| Metrica | fp32 | int8 |
|---|---|---|
| Precision en muestra de validacion | 91,10 % | 90,10 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de clasificacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un encoder XLM-R cuantizado a int8, el peso del repo es de 0,3 GB, lo que sugiere un consumo de memoria reducido y apto para CPU.
- GPU recomendadas: no se especifican; el diseno on-device apunta a ejecucion en CPU de movil o navegador, sin necesidad de GPU dedicada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer, aunque el objetivo declarado es la inferencia en dispositivo sin GPU.
- Opciones de despliegue: transformers.js (libreria declarada), runtime ONNX; no se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparaciones con otros clasificadores de scam SMS ni con variantes de XLM-R.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TakaShield Lite | no disponible | no disponible | no disponible | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un prototipo de investigacion; el propio autor advierte que no garantiza seguridad.
- La precision reportada (91,10 % fp32 / 90,10 % int8) procede de una muestra de validacion no detallada, por lo que no debe interpretarse como rendimiento en produccion.
- Riesgo de falsos negativos: un SMS fraudulento clasificado como `not_scam` deja al usuario expuesto; no debe usarse como unica capa de proteccion.
- Riesgo de falsos positivos que bloqueen mensajes legitimos, especialmente en texto code-mixed o con vocabulario financiero ambiguo.
- Sesgos conocidos: no documentados, pero el dominio limitado a bangla, banglish e ingles restringe su validez fuera de ese contexto linguistico.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan limitaciones de longitud de contexto ni el tamano maximo de entrada soportado.
- Al ser un clasificador binario, no ofrece explicaciones ni puntuaciones calibradas de confianza mas alla de la etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanjida2626/takashield-lite
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
