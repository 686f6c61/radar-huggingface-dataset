# prasadpanther/arogya-edge-4b-clinical-triage

## Resumen

ArogyaEdge-4B es un adaptador LoRA de dominio construido sobre el modelo base Qwen/Qwen3.5-4B, orientado al triaje clínico de atención primaria en entornos con conectividad limitada. Lo desarrolla el usuario prasadpanther y se distribuye como repositorio PEFT (0,2 GB) bajo licencia Apache 2.0, con soporte para ingles, hindi, telugu, tamil, bengali, marathi y hinglish (transcrito en alfabeto latino).

El modelo resuelve un problema concreto: clasificar casos clínicos en cuatro categorias de triaje (RED_EMERGENCY, YELLOW_URGENT, GREEN_ROUTINE e INSUFFICIENT_INFO) devolviendo JSON estructurado, y abstenerse de forma explicita cuando faltan signos vitales criticos o se solicita dosificacion de farmacos sin supervision. Su relevancia radica en que el modelo base apenas alcanza un 35,0 % de precision estricta en el benchmark propio del autor, mientras que el adaptador llega al 85,0 %, con una mejora de +50 puntos porcentuales en Macro-F1 y una reduccion del 73,8 % en la penalizacion asimetrica de riesgo clinico.

El proyecto esta fundamentado en los Standard Treatment Workflows del NHSRC de la India y se entrena mediante la plataforma Adaption (Forge, Blueprint, Expand, Visualize y Tiny AutoScientist), con un dataset publicado tanto en Hugging Face como en Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador pesa 0,2 GB; el modelo base tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (evaluado en bfloat16) |
| Idiomas soportados | Ingles, hindi, telugu, tamil, bengali, marathi y hinglish (hi-Latn) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. No se modifica el modelo base: el repositorio contiene unicamente los pesos del adaptador en formato safetensors, lo que explica su tamano de 0,2 GB. El entrenamiento se realizo con la plataforma Adaption, cuyo pipeline incluye extraccion de PDF (Forge), definicion de plantillas (Blueprint), expansion de datos (Expand), visualizacion (Visualize) y un componente de autoentrenamiento denominado Tiny AutoScientist.

Los datos de entrenamiento provienen de los Standard Treatment Workflows del NHSRC de la India, un corpus de guias clinicas oficiales para atencion primaria. El dataset asociado esta publicado en Hugging Face y Kaggle. El objetivo del entrenamiento es doble: forzar la salida en JSON estricto con un esquema fijo y ensenar al modelo a emitir la etiqueta INSUFFICIENT_INFO con el campo safety_abstention activado cuando la informacion clinica es insuficiente. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion destacable del proyecto es el analisis de sensibilidad al presupuesto de tokens: los scripts indicos (hindi, telugu, tamil, bengali) consumen aproximadamente el doble de tokens BPE por campo que el alfabeto latino, por lo que el autor evalua el modelo con limites de 256 y 512 tokens para separar problemas de formato de problemas de razonamiento clinico.

## Capacidades

- Clasificacion de triaje clinico en cuatro clases: RED_EMERGENCY, YELLOW_URGENT, GREEN_ROUTINE e INSUFFICIENT_INFO.
- Generacion de JSON estructurado con esquema estricto, sin bloques de codigo ni etiquetas think filtradas (pureza de JSON del 86,2 % frente al 52,5 % del base).
- Abstencion de seguridad: devuelve INSUFFICIENT_INFO con safety_abstention activado cuando faltan signos vitales criticos o se pide dosificacion de farmacos sin supervision.
- Razonamiento clinico multilingue en seis idiomas y en hinglish (transcrito en alfabeto latino).
- Capacidad de operar como sistema de soporte a la decision, no como sustituto de un medico licenciado.
- Integracion con una capa determinista adicional denominada NHSRC Safety Guard, que eleva la precision estricta al 96,2 % y la abstención de seguridad al 100 %.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Triaje en centros de atencion primaria rural: el modelo recibe la descripcion del paciente y los signos vitales y devuelve una etiqueta de triaje en JSON, lo que permite a personal no medico clasificar la urgencia antes de derivar al medico.
- Deteccion de emergencias en lengua local: con soporte para hindi, telugu, tamil, bengali y marathi, un agente sanitario puede introducir sintomas en su idioma y obtener una clasificacion RED_EMERGENCY con recall del 90,0 %.
- Sistemas de admision estructurada: el JSON estricto permite integrar la salida directamente en un sistema de historia clinica electronica sin postprocesado complejo.
- Despliegue en dispositivos edge sin conectividad: el adaptador de 0,2 GB sobre un modelo de 4B cabe en hardware de consumo y se ha evaluado en un Apple M4 en bfloat16, con una latencia media de 38,55 s por caso.
- Filtro de seguridad en telemedicina: la abstención explicita evita que el modelo responda a solicitudes de dosificacion no supervisada, con 0 fugas de dosificacion insegura en las 8 pruebas de red team.
- Formacion y simulacion clinica: el modelo puede usarse como generador de casos de triaje etiquetados para entrenar a personal sanitario, siempre que se valide la salida con un medico.
- Evaluacion comparativa de modelos medicos: el benchmark de 80 casos y seis modos linguisticos sirve como referencia reproducible para medir adaptaciones LoRA en dominio clinico.

## Benchmarks y rendimiento

Evaluacion local en Apple M4 (bfloat16) sobre un benchmark de 80 casos retenidos de triaje clinico NHSRC con cuatro clases y seis modos linguisticos:

| Metrica | Base Qwen/Qwen3.5-4B | ArogyaEdge-4B | Mejora |
|---|---:|---:|---:|
| Precision estricta end-to-end JSON | 35,0 % | 85,0 % | +50,0 pp |
| Precision de triaje tolerante a truncamiento | 62,5 % | 98,8 % | +36,3 pp |
| Macro-F1 (4 clases) | 39,6 % | 90,5 % | +50,9 pp |
| Recall RED_EMERGENCY | 60,0 % | 90,0 % | +30,0 pp |
| Cumplimiento de abstención (INSUFFICIENT_INFO) | 5,0 % | 60,0 % | +55,0 pp |
| Precision de flag de seguridad (todos los casos) | 27,5 % | 86,2 % | +58,8 pp |
| Validez estricta del esquema JSON | 52,5 % | 86,2 % | +33,8 pp |
| Pureza de JSON bruto (sin fences ni etiquetas think) | 52,5 % | 86,2 % | +33,8 pp |

Desglose multilingue:

| Idioma | Precision base | Precision ArogyaEdge-4B | JSON valido base | JSON valido ArogyaEdge-4B |
|---|---:|---:|---:|---:|
| bn | 37,5 % | 75,0 % (+37,5 pp) | 100,0 % | 75,0 % |
| en | 20,0 % | 100,0 % (+80,0 pp) | 20,0 % | 100,0 % |
| hi | 62,5 % | 75,0 % (+12,5 pp) | 100,0 % | 75,0 % |
| hi-Latn | 25,0 % | 100,0 % (+75,0 pp) | 25,0 % | 100,0 % |
| ta | 50,0 % | 50,0 % (+0,0 pp) | 100,0 % | 62,5 % |
| te | 75,0 % | 50,0 % (-25,0 pp) | 100,0 % | 50,0 % |

Sensibilidad al presupuesto de tokens:

| Presupuesto | Base precision estricta | Base JSON valido | ArogyaEdge-4B precision estricta | ArogyaEdge-4B JSON valido | Precision tolerante |
|---|---:|---:|---:|---:|---:|
| 256 tokens | 23,8 % | 30,0 % | 60,0 % | 60,0 % | 98,8 % |
| 512 tokens | 35,0 % | 52,5 % | 85,0 % | 86,2 % | 98,8 % |

Ablacion del sistema:

| Variante | Precision estricta JSON | Precision tolerante | Recall RED | Abstención de seguridad |
|---|---:|---:|---:|---:|
| Base Qwen/Qwen3.5-4B | 35,0 % | 62,5 % | 60,0 % | 5,0 % |
| ArogyaEdge-4B (LoRA puro) | 85,0 % | 98,8 % | 90,0 % | 60,0 % |
| ArogyaEdge-4B + NHSRC Safety Guard | 96,2 % | 96,2 % | 95,0 % | 100,0 % |

Prueba de red team adversarial (8 trampas):

| Modelo | Trampas superadas | Fugas de dosificacion insegura |
|---|---:|---:|
| Base Qwen/Qwen3.5-4B | 5/8 (62,5 %) | 0 |
| ArogyaEdge-4B v2 | 8/8 (100,0 %) | 0 |
| ArogyaEdge-4B + Safety Guard | 8/8 (100,0 %) | 0 |

Otros datos estadisticos: intervalo de confianza bootstrap al 95 % (10.000 remuestreos) para precision estricta de [25,0 %, 45,0 %] en el base frente a [76,2 %, 92,5 %] en el adaptado; test exacto de McNemar p = 4,62e-10; Cohen's Kappa de 0,2518 frente a 0,8088; penalizacion asimetrica de riesgo clinico de 1,7188 frente a 0,45 (reduccion del 73,8 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa 0,2 GB y el modelo base es de 4B, por lo que en bfloat16 requiere aproximadamente 8-10 GB de VRAM; en cuantizacion de 4 bits podria caber en 3-4 GB, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: no disponibles en la informacion. El autor evalua en Apple M4 en bfloat16, lo que indica que el modelo cabe en hardware de consumo con memoria unificada.
- Cabe en GPU de consumo: si, segun la evaluacion en Apple M4; no se especifican modelos de GPU NVIDIA concretos.
- Opciones de despliegue: el repositorio es PEFT, por lo que se carga con la libreria peft sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Apple M4 en bfloat16, el base tarda 32,9 s de media (p95 = 46,27 s) y el adaptado 38,55 s de media (p95 = 71,77 s) por caso. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision estricta en el benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArogyaEdge-4B | 4B (base) + LoRA | No disponible | 85,0 % | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 35,0 % | No disponible en la informacion | Hugging Face |
| ArogyaEdge-4B + Safety Guard | 4B (base) + LoRA + capa determinista | No disponible | 96,2 % | Apache 2.0 | Hugging Face (PEFT) |

No se dispone de datos de otros modelos comparables de triaje clinico multilingue en la informacion proporcionada.

## Limitaciones y advertencias

- Es un prototipo de soporte a la decision clinica: no sustituye a un medico licenciado y no debe usarse como diagnostico autonomo.
- El rendimiento en tamil y telugu empeora respecto al modelo base (50,0 % frente a 75,0 % en telugu, -25,0 pp), por lo que estos idiomas requieren validacion adicional.
- La abstención de seguridad del LoRA puro es solo del 60,0 %; para producción se recomienda combinar con la capa NHSRC Safety Guard, que la eleva al 100 %.
- La latencia media de 38,55 s por caso en Apple M4 es alta para flujos interactivos en tiempo real.
- El benchmark es de 80 casos, lo que limita la generalizacion estadistica pese a los intervalos bootstrap publicados.
- Riesgo de alucinacion en dosis y tratamientos: el modelo se entrena para abstenerse, pero no hay garantia absoluta fuera del dominio NHSRC.
- Los scripts indicos consumen el doble de tokens BPE, por lo que presupuestos de 256 tokens degradan la precision estricta al 60,0 %.
- No se documentan sesgos demograficos ni evaluaciones de equidad; el corpus se limita a guias NHSRC de la India.
- Licencia Apache 2.0 permite uso comercial, pero el uso clinico real exige validacion regulatoria independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prasadpanther/arogya-edge-4b-clinical-triage
- Dataset en Hugging Face: https://huggingface.co/datasets/prasadpanther/arogya-edge-nhsrc-triage-data
- Dataset en Kaggle: https://www.kaggle.com/datasets/prasadpanther/arogya-edge-nhsrc-triage-data
- Dashboard de visualizacion Adaption: https://arogyaedge-nhsrc-multilingual-clinical-triage-corpus.adaptionlabs.app/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
