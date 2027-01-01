# ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4

## Resumen

Volta Max uPLIft es un paquete de pesos cuantizados de DeepSeek-V4.1-Flash-1017, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado originalmente por DeepSeek y redistribuido por Nick Mermiges (PLI Labs) bajo el identificador ProprietaryLegal. El objetivo del paquete es servir el modelo en ocho GPU NVIDIA V100-SXM2 de 32 GB con NVLink, hardware Volta (sm70) que no dispone de soporte nativo de FP4 ni de las instrucciones tensor core de generaciones posteriores.

La propuesta tecnica consiste en una cuantizacion mixta: los expertos enrutados mas utilizados se almacenan con los valores exactos de NVIDIA NVFP4 (reescritos como MXFP4), mientras que el resto de expertos y el cuerpo del modelo usan registros GGUF de clase IQ2 e IQ4_NL. Segun el autor, en pruebas iniciales el grupo NVFP4 absorbe entre el 79 % y el 85 % del trabajo de expertos durante la generacion. El paquete ocupa 556,2 GB e incluye 196.613.849.600 parametros segun los metadatos del Hub.

El repositorio es relevante como caso de ingenieria de cuantizacion extrema y de despliegue de MoE de gran tamano sobre hardware legacy, pero tambien como advertencia: el propio autor lo marca como superado (superseded) por una version posterior, la revision original fue retirada por ISTA-DASLab el 27 de diciembre de 2026, y el servidor no es reproducible solo con los ficheros publicados, ya que requiere un motor vLLM parcheado compilado desde fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia DeepSeek V4.1; 15.360 expertos enrutados; incluye tablas Engram y un drafter de decodificacion especulativa (dspark) |
| Parametros totales | 196.613.849.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: NVFP4 (valores exactos del pack de NVIDIA, escritos como MXFP4) para expertos mas usados; GGUF GSQ-RCO con registros de clase IQ2 para el resto; tablas Engram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (directorio `experts-mxfp4/`, 299,5 GB), GGUF (138,2 GB), tablas Engram (110,6 GB), drafter dspark (7,9 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer MoE de DeepSeek con expertos enrutados por token. El paquete no reentrena el modelo: redistribuye pesos cuantizados. La arquitectura de despliegue se distribuye en paralelismo de pipeline y tensor con topologia PP2 x TP4 sobre ocho V100-SXM2 de 32 GB repartidas en dos placas NVLink de cuatro GPU.

La innovacion principal es el esquema de cuantizacion por niveles (tiering). Todos los 15.360 expertos enrutados se almacenan en `experts-mxfp4/` con los valores de NVFP4 de NVIDIA, con 44.696.862.720 valores comparados y todos iguales segun el autor. En ejecucion, un mapa de niveles (`tier_maps/`, con perfiles `slots2` por defecto, `slots1`, `slots3` y `native-slots1`) decide que expertos se leen a precision NVFP4/MXFP4 y cuales desde registros GGUF IQ2 mas pequenos. El drafter `dspark` habilita decodificacion especulativa. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponderian al modelo base DeepSeek.

## Capacidades

- Generacion de texto autoregresiva en modo base (pipeline `text-generation`).
- Razonamiento y generacion de codigo: heredados del modelo base DeepSeek, sin evaluacion especifica publicada en este paquete.
- Decodificacion especulativa mediante el drafter incluido en `dspark/`.
- Atencion a prompt a precision completa NVFP4 en el perfil `native-slots1` y lectura rapida de prompt en el perfil por defecto.
- Servido multi-peticion con el motor vLLM parcheado (perfiles `slots1`, `slots2`, `slots3`).
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling, function calling y agentes: no disponible.

## Casos de uso

- Ejecucion de un MoE de ~196.600 millones de parametros sobre infraestructura V100 existente: el tiering permite mantener todos los expertos en memoria de tarjeta (ocho V100 de 32 GB con NVLink) en lugar de migrar a H100 o B200, lo que es util en centros de calculo con flotas Volta amortizadas.
- Investigacion en cuantizacion mixta: el repositorio publica el test de cercania, sus reglas y sus registros, lo que permite reproducir la comparacion frente al pack NVFP4 de NVIDIA y estudiar el impacto de bajar expertos poco usados a IQ2.
- Evaluacion de decodificacion especulativa en hardware sin FP4 nativo: el drafter `dspark` y los perfiles de slots sirven para medir latencia y throughput por peticion en modo single-slot frente a multi-slot.
- Servicio de generacion de texto self-hosted con requisitos de soberania de datos: al ser pesos locales bajo licencia MIT, se puede desplegar on-premise con vLLM y controlar el trafico sin depender de una API externa.
- Banco de pruebas de motores de inferencia: sirve para validar parches de vLLM sobre arquitecturas Volta, comparando el comportamiento de los perfiles `slots1`, `slots2`, `slots3` y `native-slots1` con cargas sinteticas.
- Referencia forense y de auditoria de artefactos: el paquete incluye `manifest.json` y `SHA256SUMS` con hashes de 213 ficheros, util para verificar integridad y trazabilidad de pesos redistribuidos de terceros.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos el 2026-11-11 frente al pack NVFP4 de NVIDIA servido en las mismas tarjetas (perfil de primera release, un solo slot y prompt a precision NVFP4 completa; intervalos al 95 %):

| Metrica | Volta Max uPLIft | Pack NVFP4 de NVIDIA |
|---|---|---|
| Mismo siguiente token (4.818 tokens, 320 textos publicos) | 95,1 % (94,4-95,7 %) | referencia |
| Primer token identico | 320 de 320 textos | referencia |
| 32 tokens escritos identicos | 25,6 % de los textos (20,9-30,0 %) | referencia |
| MMLU (513 preguntas) | 83,6 % (80,5-86,5 %) | 83,8 % (80,7-86,7 %) |
| Respuestas distintas del pack | 1,6 % (0,6-2,7 %) | referencia |

El autor indica que la cercania no se midio para el perfil por defecto (dos slots, lectura rapida de prompt). No hay resultados publicados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: ocho GPU NVIDIA V100-SXM2 de 32 GB (256 GB en total), obligatoriamente en dos placas NVLink de cuatro GPU. El paquete de pesos ocupa 556,2 GB en disco.
- Memoria de host: el perfil `native-slots1` requiere 180,8 GB de RAM adicional para los expertos.
- GPU recomendadas: exclusivamente V100-SXM2 de 32 GB segun el diseno del autor; no hay datos de soporte en A100, H100 ni RTX 4090. No cabe en GPU consumer.
- Topologia: PP2 x TP4 (pipeline 2 x tensor 4) sobre ocho tarjetas.
- Despliegue: motor vLLM parcheado (denominado 1Cat-vLLM en la model card) compilado desde fuente, con los parches del repositorio de GitHub y el codigo multi-peticion de la rama archivada `volta-split-1017`. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta que la primera release arranco en las ocho tarjetas del autor el 2026-11-11 y reprodujo token a token la salida del build medido en 17 prompts de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Volta Max uPLIft (este paquete) | 196,6 mil millones | no disponible | Mixta NVFP4/MXFP4 + GGUF IQ2/IQ4_NL | MIT | 8 x V100-SXM2 32 GB, NVLink |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | Pesos originales safetensors | no disponible | GPU con soporte de la arquitectura DeepSeek |
| V100 Megaspeed Honeypot V-8 (reemplazo del autor) | no disponible | no disponible | EXL3, 8 x 32 GB, PP2 x TP4, con RAM de host | no disponible | 8 x V100 de 32 GB |
| ISTA-DASLab GSQ-RCO GGUF (fuente de los GGUF) | no disponible | no disponible | GGUF GSQ-RCO | no disponible | no disponible |

## Limitaciones y advertencias

- Paquete superado: el propio autor lo declara reemplazado por V100 Megaspeed Honeypot V-8, y recomienda esta ultima para ocho V100.
- No reproducible solo con los ficheros: la model card advierte de que los ficheros publicados no bastan para reproducir el servidor de noviembre; hacen falta los parches del repositorio GitHub y el motor compilado.
- Retirada de la revision original: ISTA-DASLab elimino la revision original el 27 de diciembre de 2026; los GGUF y el fichero Engram se conservan aqui con el diseno anterior al cambio del 2026-10-27 y exigen el motor 1Cat-vLLM.
- Cercania no medida en el perfil por defecto: los datos de fidelidad frente a NVFP4 corresponden al perfil de un slot con prompt a precision completa; para `slots2` no hay medicion.
- Riesgo de degradacion por cuantizacion: parte de los expertos se ejecuta en registros de clase IQ2, lo que puede introducir divergencias en tareas sensibles a precision (codigo, matematicas) no evaluadas en la informacion disponible.
- Riesgo de alucinacion: no hay evaluacion de veracidad ni de sesgos en la informacion disponible.
- Restricciones de hardware: dependencia estricta de V100-SXM2 de 32 GB con NVLink; no se documenta funcionamiento en otras GPU.
- Licencia MIT declarada en el Hub y en la model card, pero la procedencia de los pesos derivados del modelo base y las condiciones de uso comercial de este ultimo no estan detalladas en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Reemplazo declarado: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Repositorio del motor y parches: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-8x32GB-PP2xTP4
- Instrucciones de ejecucion (RUNNING.md): https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-8x32GB-PP2xTP4/blob/7ccbffd782da9239582e56ce165b01593d6fe71e/RUNNING.md
- Test de cercania y registros: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/tree/7ccbffd782da9239582e56ce165b01593d6fe71e/quality/closeness-test
- Rama archivada volta-split: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4/tree/volta-split-1017
- Tablas de medicion del 13 de noviembre de 2026: https://huggingface.co/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4/blob/6f00e027406bd104cdafc58593b8de076b1b2bda/README.md
- Sitio del autor (PLI Labs): https://proprietarylegal.ai/labs.html
- Sitio del autor: https://proprietarylegal.ai
