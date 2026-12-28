# ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4

## Resumen

V100 Mega Speed Honeypot V-8 es una cuantizacion especializada del modelo DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture of Experts (MoE) desarrollado por DeepSeek. La cuantizacion ha sido creada por Nick Mermiges de PLI Labs (ProprietaryLegal) con el objetivo de hacer caber los 15.360 expertos enrutados del modelo en la memoria de ocho tarjetas Tesla V100-SXM2 de 32 GB, un hardware con arquitectura Volta (SM70) que no recibe soporte en la mayoria de stacks modernos de inferencia.

La ficha destaca por un enfoque hibrido de precision mixta: 7.449 expertos mantienen el formato 4-bit original de DeepSeek (MXFP4), mientras que 7.911 se han cuantizado en EXL3 con una media de 2,4 bits por peso. Ademas, las tablas de busqueda del modelo (Engram, 110,6 GB) se leen desde un disco NVMe rapido. El paquete esta disenado exclusivamente para su propio motor de inferencia, con dos etapas de pipeline y cuatro tarjetas por etapa (PP2xTP4).

La relevancia de esta release radica en que demuestra que es viable servir un modelo MoE masivo en hardware Volta, con velocidades reportadas de 239-340 tokens por segundo en generacion y hasta 11.457 tokens por segundo en procesamiento de prompts de 128.000 tokens, aunque a costa de un ecosistema muy restringido y un despliegue no portable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 524.288 tokens por chat (hasta cuatro chats simultaneos) |
| Tipos de cuantizacion | MXFP4 (4,25 bits/peso) + EXL3 (media de 2,4 bits/peso) en precision mixta |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF (disposicion propia para el motor del autor) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE del que se conoce que contiene 15.360 expertos enrutados. En su forma original de 4 bits (MXFP4), esos expertos ocuparian 279 GiB, cantidad que excede la memoria agregada de ocho V100 de 32 GB (256 GB). Para resolverlo, esta cuantizacion reparte los expertos: 7.449 se conservan sin redondeo en su forma original (y se descargan de la pagina del build de doce tarjetas del mismo autor), mientras que 7.911 se cuantizan en EXL3, con una media de 2,4 bits por peso, codificados por el autor sobre texto publico, mayoritariamente legal. Las tablas de busqueda Engram (110,6 GB) se leen desde un disco rapido en tiempo de respuesta.

El despliegue usa dos etapas de pipeline sobre ocho tarjetas (cuatro por etapa) con tensor parallel de 4, disenado para NVLink. Los scripts de instalacion descargan automaticamente los expertos originales desde el otro repositorio del autor y verifican cada fichero. Se menciona soporte de decodificacion especulativa y un modo de contexto largo. No se dispone de datos publicos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles, con modo de generacion greedy y soporte de decodificacion especulativa.
- Contexto largo: hasta 524.288 tokens por chat, con hasta cuatro chats simultaneos.
- Procesamiento de prompts de gran tamano: 11.457 tokens por segundo en prompts de 128.000 tokens.
- Aplicaciones de razonamiento, codigo, prosa y legal (se midieron velocidades sobre esos cuatro dominios).
- Solo texto: la torre de vision no esta incluida.
- Soporte de tool calling y agentes: no disponible.

## Casos de uso

- Analisis de documentacion legal extensa: la ventana de hasta 524.288 tokens permite procesar contratos y expedientes completos en una sola solicitud, y su cuantizacion sobre `pile-of-law` sugiere afinidad con dominio legal.
- Generacion de codigo en entornos con hardware legado: permtite servir un MoE grande en V100 ya existentes en centros de datos en lugar de requerir H100 o A100.
- Atencion al cliente con historial largo: hasta cuatro conversaciones simultaneas de 128.000 tokens con 340 tokens por segundo agregados.
- Procesamiento por lotes de corpus: con 11.457 tokens por segundo en lectura de prompts y 239-245 tokens por segundo en generacion, es adecuado para tareas batch de resumen y extraccion.
- Razonamiento multi-turno con follow-ups frecuentes: el primer token de follow-ups de 900 tokens tarda 0,33 s, util en conversaciones interactivas.
- Evaluacion y prototipado de tecnicas de cuantizacion de MoE: la release documenta una referencia concreta de precision mixta MXFP4/EXL3 que sirve para comparar estrategias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento disponibles son las metricas de inferencia reportadas por el autor, medidas el 2026-12-26 sobre sus propias V100-SXM2 32 GB (230 W en las cuatro primeras, 185 W en las cuatro restantes, reloj de memoria 1.053 MHz):

| Metrica | Valor |
|---|---|
| Generacion, un chat, tras 1.024 tokens | 239 tokens/s |
| Generacion en chat de 128.000 tokens | 245 tokens/s |
| Lectura de prompt nuevo de 128.000 tokens | 11,2 s (11.457 tokens/s) |
| Primer token de follow-up de 900 tokens en chat de 128.000 | 0,33 s |
| Primer token de follow-up de 4.200 tokens en chat de 128.000 | 0,73 s |
| Cuatro chats de 128.000 tokens simultaneos | 340 tokens/s en suma |
| Concordancias de siguiente token con el modelo completo | 95,2 % (media de seis tipos de texto publico; el modelo completo concuerda consigo mismo en 98,5 %) |

## Requisitos de hardware

- **Caso de tarjetas:** ocho Tesla V100-SXM2 32 GB obligatorias, configuradas en dos placas NVLink de cuatro tarjetas.
- **VRAM:** los expertos enrutados se distribuyen en la memoria de las ocho tarjetas; las tablas Engram (110,6 GB) residen en un disco NVMe rapido que el servidor lee durante la generacion.
- **GPU consumer:** no es viable en GPU consumer. Ni las RTX 4090 ni otras tarjetas de <24 GB podrian alojar los expertos, y la arquitectura SM70 no esta soportada por dicho hardware.
- **Sistema operativo:** Ubuntu 24.04 para ejecutar los scripts de instalacion.
- **Despliegue:** unicamente mediante el motor propietario del autor, disponible en el repositorio de GitHub vinculado. ExLlamaV3, Transformers, llama.cpp, Ollama, LM Studio y una instalacion estandar de vLLM no pueden cargar estos ficheros debido a su disposicion PP2xTP4 y su formato propietario.
- **Latencia y throughput:** ver la tabla de benchmarks; el primer token de follow-ups largos en contexto de 128.000 tokens se situa entre 0,33 y 0,73 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| V100 Mega Speed Honeypot V-8 | no disponible (15.360 expertos) | 524.288 tokens | MIT | Hugging Face + GitHub (motor propio) | Solo 8 V100, formato propietario PP2xTP4 |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | MIT | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) | Checkpoint completo recomendado para otras maquinas |
| DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw (Avifenesh) | no disponible | no disponible | no disponible | Hugging Face (`Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw`) | Pack EXL3 alternativo; portabilidad limitada |
| V100 Mega Speed Honeypot V-12 (mismo autor) | no disponible | no disponible | MIT | Hugging Face (`ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4`) | Build de doce tarjetas; fuente de los 7.449 expertos MXFP4 |

## Limitaciones y advertencias

- **No es un checkpoint general:** los ficheros estan cortados para dos etapas de pipeline de cuatro tarjetas y solo cargan con el motor del autor. ExLlamaV3, Transformers, llama.cpp, Ollama, LM Studio y un vLLM estandar no pueden usarlos.
- **Solo texto:** la torre de vision del modelo base no se incluye.
- **Unico idioma soportado:** ingles.
- **Calidad degradada respecto al original:** el siguiente token coincide con el modelo completo en un 95,2 % de las posiciones, frente al 98,5 % de autoconsistencia del modelo original; en un 4,8 % de posiciones la salida difiere.
- **Dependencia de un disco NVMe rapido:** las tablas Engram (110,6 GB) se leen durante la generacion, por lo que un almacenamiento lento penalizaria la latencia.
- **Hardware muy especifico:** requiere exactamente ocho V100-SXM2 32 GB en dos placas NVLink de cuatro tarjetas; no es portable.
- **Dependencia de la pagina del build de doce tarjetas:** 7.449 expertos se descargan desde el repositorio de doce tarjetas del mismo autor; si ese repositorio se retira, la instalacion se rompe.
- **Riesgo de alucinacion:** no se han publicado evaluaciones de fiabilidad o alucinacion para esta cuantizacion especifica.
- **Licencia MIT:** permite uso comercial, pero la disponibilidad depende del mantenimiento de los repositorios y del motor propietario del autor.

## Enlaces

- [Hugging Face: V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4](https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4)
- [GitHub del proyecto](https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Build de doce tarjetas del mismo autor](https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-DeepSeek-V4.1-Flash-1214-NVFP4-12x32GB-PP3xTP4)
- [Pack EXL3 alternativo (Avifenesh)](https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw)
- [PLI Labs](https://proprietarylegal.ai/labs.html)
- [proprietarylegal.ai](https://proprietarylegal.ai)
- Dataset referenciado: pile-of-law/pile-of-law
- Dataset referenciado: brandonmusic/DeepSeek-V4.1-Flash-1214-OnPolicy-T1-Rollouts
