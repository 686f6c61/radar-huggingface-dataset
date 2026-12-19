# s3raphim/llama-3.2-3b-nigeria-aviation-lora

## Resumen

`llama-3.2-3b-nigeria-aviation-lora` es un adaptador LoRA publicado por el usuario s3raphim sobre el modelo base `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`. Su proposito es convertir registros operativos de vuelos domesticos nigerianos, tickets de agencias de viaje y mensajes de pasajeros en ingles nigeriano o pidgin en JSON estricto y legible por maquina, evaluando la disrupcion frente a la regulacion NCAR Part 19 (proteccion al consumidor) y las politicas de aerolineas locales como Air Peace, Ibom Air, United Nigeria y ValueJet.

El adaptador resuelve un problema muy concreto: la clasificacion de retrasos y cancelaciones segun su causa raiz (controlable por la aerolinea frente a circunstancia extraordinaria) y la determinacion de los derechos que corresponden al pasajero segun umbrales estatutarios (aviso de motivo a los 30 minutos, aviso escrito de derechos a la hora, refrescos y llamadas a las 2 horas, reembolso completo a partir de 3 horas, hotel y transporte entre las 22:00 y las 04:00, y compensacion del 25 % en cancelaciones controlables). Es relevante porque demuestra como un modelo de 3B parametros, mediante un LoRA de dominio, puede pasar de una validez de esquema JSON del 0 % en el modelo base a un 100 % en el conjunto de test reservado.

El repositorio ocupa 0,1 GB, se distribuye en formato PEFT/safetensors y esta etiquetado para extraccion JSON y cumplimiento de la normativa NCAA Part 19.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA |
| Parametros totales | 3B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | El modelo base referenciado es bnb-4bit (4 bits); no se detallan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles (etiqueta `en`); la model card menciona mensajes en ingles nigeriano y pidgin |
| Licencia | no disponible |
| Formato de pesos | PEFT con safetensors (adaptador LoRA); el modelo base en formato Hugging Face Transformers |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, un Llama 3.2 3B Instruct cuantizado a 4 bits mediante bitsandbytes y preparado con Unsloth. La arquitectura subyacente es un transformer decoder-only con atencion por grupos (GQA) y embeddings compartidos, propio de la familia Llama 3.2. El adaptador LoRA se carga con `PeftModel.from_pretrained` sobre el modelo base.

El entrenamiento se realizo sobre el dataset `s3raphim/nigeria-aviation-disruption-ncaa19`, orientado a la evaluacion de disrupciones de vuelos domesticos nigerianos frente a la normativa NCAR Part 19 y las politicas de cuatro aerolineas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la configuracion de hiperparametros ni si hubo tecnicas de alineacion como RLHF o DPO. La model card si documenta una evaluacion sobre un conjunto de test reservado estratificado del 10 % (N = 60).

## Capacidades

- Generacion de JSON estricto y valido a partir de registros operativos de vuelos, tickets de agencia y mensajes de pasajeros.
- Clasificacion de la causa raiz de una disrupcion y determinacion de su controlabilidad (por ejemplo, `aircraft_rotation`, `technical_snag` o `jet_a1_fuel_delay` frente a `harmattan_haze`, `vip_airspace_closure` o `atc_congestion`).
- Aplicacion de umbrales estatutarios de NCAA Part 19: aviso de motivo a los 30 minutos, aviso escrito de derechos a la hora, refrescos y llamadas a las 2 horas, reembolso completo a partir de las 3 horas, hotel y transporte entre las 22:00 y las 04:00, y compensacion del 25 % en cancelaciones controlables.
- Aplicacion de reglas especificas por aerolinea: periodo de bloqueo de Air Peace del 15 de diciembre al 15 de enero, umbral de seguro AIICO de Ibom Air y credito de viaje por fuerza mayor de ValueJet.
- Identificacion de canales oficiales de atencion y escalado.
- Comprension de mensajes en ingles nigeriano y pidgin.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje automatizado de disrupciones en mesas de operaciones de aerolineas: el adaptador recibe un registro operativo como el del ejemplo de la model card (`Flt QI 0304 LOS-ABV delayed 3 hrs 15 mins...`) y devuelve un JSON con causa raiz, controlabilidad y derechos aplicables, lo que permite derivar el caso al area correcta sin revision manual inicial.
- Gestion de reclamaciones en agencias de viaje online (OTAs): convierte mensajes de pasajeros en ingles nigeriano o pidgin en una ficha JSON estructurada con la entitlement aplicable, reduciendo el tiempo de respuesta en rutas como `LOS-ABV`, `LOS-PHC`, `LOS-QUO` y `ABV-KAN`.
- Cumplimiento normativo y auditoria: genera un registro trazable de la evaluacion de cada disrupcion frente a NCAR Part 19, util para documentar el cumplimiento ante la autoridad aeronautica.
- Atencion al cliente automatizada: integrado en un chatbot, el adaptador puede informar al pasajero de sus derechos (refrescos, hotel, reembolso) segun el tiempo de retraso y la causa, con salida estructurada que el sistema de ticketing puede consumir.
- Gestion de viajes corporativos: un gestor de viajes puede procesar lotes de tickets y obtener de forma automatica que vuelos son elegibles para reembolso o compensacion del 25 %, priorizando las reclamaciones de mayor valor.
- Escalado y enrutamiento de casos: el campo de canales oficiales y reglas por aerolinea permite enrutar automaticamente cada reclamacion al departamento o seguro correspondiente (por ejemplo, el umbral AIICO de Ibom Air o el credito de viaje de ValueJet).
- Extraccion de datos para analitica operativa: al producir JSON valido al 100 % en el conjunto de test, la salida puede alimentar cuadros de mando sobre causas de disrupcion por ruta y aerolinea sin postprocesado heuristico.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test reservado estratificado del 10 % (N = 60) del dataset `s3raphim/nigeria-aviation-disruption-ncaa19`:

| Metrica | Llama 3.2 3B base | LoRA de aviacion |
|---|---:|---:|
| Validez de esquema JSON (%) | 0,0 | 100,0 |
| Precision de controlabilidad (%) | 0,0 | 100,0 |
| Coincidencia exacta de derechos NCAA Part 19 (%) | 0,0 | 38,3 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base esta cuantizado a 4 bits (bnb-4bit), por lo que la inferencia completa con el adaptador deberia caber en torno a 3-4 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para la version 4 bits; para el modelo base en precision completa (fp16/bf16) se requeririan aproximadamente 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con la cuantizacion 4 bits del modelo base.
- Opciones de despliegue: Transformers con PEFT (segun el ejemplo de la model card), y en principio vLLM, TGI o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF; no se documentan configuraciones especificas para estas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `s3raphim/llama-3.2-3b-nigeria-aviation-lora` | 3B (base) + LoRA | no disponible | Extraccion JSON y cumplimiento NCAA Part 19 | no disponible | Hugging Face (62 descargas) |
| Llama 3.2 3B Instruct (base) | 3B | no disponible en la informacion | Proposito general | Llama 3.2 Community License | Hugging Face |
| Adaptadores LoRA de dominio genericos | variable | variable | Variable | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas equivalentes de dominio; los unicos datos comparativos son los del propio modelo base en la tabla de benchmarks.

## Limitaciones y advertencias

- La coincidencia exacta de derechos NCAA Part 19 es solo del 38,3 % en el conjunto de test, por lo que la salida debe revisarse antes de usarla para decisiones con efecto legal o economico sobre pasajeros.
- El modelo base puede presentar sesgos propios de Llama 3.2; no se documenta un analisis de sesgos especifico del adaptador.
- Riesgo de alucinacion en la aplicacion de reglas de aerolineas y umbrales normativos, especialmente en casos limite no representados en el dataset de entrenamiento.
- La licencia del adaptador no esta declarada; conviene verificar la licencia del modelo base (Llama 3.2 Community License) antes de un uso comercial.
- El alcance es muy especifico: aviacion domestica nigeriana, NCAR Part 19 y cuatro aerolineas; no es fiable fuera de ese dominio.
- El conjunto de evaluacion es pequeno (N = 60), por lo que las metricas tienen alta incertidumbre estadistica.
- El adaptador depende de un modelo base cuantizado a 4 bits; fusionarlo con el modelo base en otra precision puede alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/s3raphim/llama-3.2-3b-nigeria-aviation-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Dataset: https://huggingface.co/datasets/s3raphim/nigeria-aviation-disruption-ncaa19
