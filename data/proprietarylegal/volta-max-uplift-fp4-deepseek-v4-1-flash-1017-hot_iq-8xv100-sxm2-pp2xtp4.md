# ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4

## Resumen
Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017 es un paquete de pesos cuantizado del modelo DeepSeek-V4.1-Flash-1017 (arquitectura MoE de 196.613.849.600 parametros totales), construido por Nick Mermiges (PLI Labs) para servir el modelo con vLLM sobre ocho tarjetas V100-SXM2 de 32 GB, hardware Volta (SM70) sin soporte nativo de tipos de precision de cuarta generacion en NVIDIA. El problema que resuelve es de encaje y de precision: mantiene todos los expertos enrutados (15.360) en memoria de tarjeta y copia los valores exactos del pack NVFP4 de NVIDIA para los expertos mas usados, mientras los demas se leen desde registros GGUF de clase IQ2, de modo que el modelo cabe en ocho V100 sin renunciar a la precision cuantizada.

La relevancia actual es practica: permite ejecutar un MoE de entorno a 200.000 millones de parametros en GPUs Volta de segunda mano con un throughput medido de 143 a 175 tok/s en generacion de codigo y 2.876 a 3.132 tok/s de lectura de prompt, algo que normalmente se asocia a H100 o a tarjetas con soporte NVFP4 nativo. Incluye un drafter de DeepSeek (dspark) para decodificacion especulativa y perfiles de servicio (`slots2` por defecto, `slots1`, `slots3`, `native-slots1`).

Aviso importante: la model card marca esta build de noviembre de 2026 como **superseded** y no ejecutable a partir del repositorio por si solo; remite a la build V100 Megaspeed Honeypot V-8 para ocho V100, y al motor del repositorio GitHub anterior, que hay que compilar desde fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con experts enrutados y tablas Engram; el autor indica 15.360 experts enrutados |
| Parametros totales | 196.613.849.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256.000 tokens en las pruebas medidas (pruebas con prompts de 1K a 256K) |
| Tipos de cuantizacion | NVFP4/MXFP4 (values de NVFP4 de NVIDIA escritos como MXFP4), GGUF GSQ-RCO (clase IQ2), Engram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`experts-mxfp4/`), GGUF (`gguf/`, `engram/`), ficheros de configuracion y tokenizer (`base/`), drafter (`dspark/`) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion de DeepSeek-V4.1-Flash-1017, base MoE con expertos enrutados por token. La innovacion de este repositorio no esta en el entrenamiento (no se aportan datos de preentrenamiento, tokens, RLHF ni DPO) sino en el esquema de precision mixta para Volta: los 15.360 expertos enrutados se almacenan en `experts-mxfp4/` (299,5 GB) con exactamente los valores del pack NVFP4 de NVIDIA, reescritos como MXFP4; se compararon 44.696.862.720 valores y todos resultaron iguales. Los expertos mas usados se ejecutan a esos valores NVFP4 y el resto desde registros GGUF GSQ-RCO mas pequenos de ISTA-DASLab (commit `ad1e8991`), junto con las tablas Engram en IQ4_NL (110,6 GB) procedentes de la misma fuente.

El reparto entre expertos de alta y baja precision se fija mediante `tier_maps` y `tier_map.json` por perfil, elegido a partir de cuatro tipos de texto. En cuatro pruebas de primera release, el grupo NVFP4 absorbio entre el 79 % y el 85 % del trabajo de expertos durante la generacion. Incluye el drafter de DeepSeek (`dspark/`, 7,9 GB, ficheros 44 a 46 en `1bae0e10`) para decodificacion especulativa, y los ficheros de configuracion, tokenizer y chat encoding originales (`base/`, 14 MB, commit `1bae0e10`). Se proporciona un `manifest.json` y un `SHA256SUMS` con tamano y SHA-256 de 213 ficheros.

## Capacidades
- Generacion de texto en los dominios medidos por el autor: codigo, JSON, texto legal, prosa y chat.
- Contexto largo: lectura de prompts de 256.000 tokens con throughput de 2.876 a 3.132 tok/s.
- Decodificacion especulativa mediante el drafter incluido (`dspark`).
- Servicio multi-request: perfiles de 1, 2 y 3 slots (`slots1`, `slots2`, `slots3`, `native-slots1`).
- Ejecucion en GPUs Volta (SM70) sin soporte nativo de FP4, con vLLM y motor compilado desde fuente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible; las pruebas se hicieron con thinking off.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso
- **Autocompletado y generacion de codigo en IDE o CI**: con 143 a 175 tok/s en codigo y prompts de 1K a 256K tokens, el modelo puede servir sustituciones de codigo o generacion de parches en pipelines internos sobre hardware V100 ya amortizado.
- **Generacion de JSON estructurado para integraciones**: el rango medido de 140 a 189 tok/s escribiendo JSON lo hace apto para tareas de extraccion y formateo en background, con temperatura 0 para reducir variabilidad.
- **Analisis de documentos largos (hasta 256K tokens)**: la lectura de prompts a 2.876-3.132 tok/s permite resumir, clasificar o consultar contratos y expedientes extensos; el primer token tras 256K tarda 86,7 s, por lo que conviene en tareas por lotes mas que interactivas.
- **Redaccion juridica asistida**: 79 a 99 tok/s en texto legal; encaja en borradores de clausulas o comparativas de documentos con revision humana posterior.
- **Chat y prosa a baja concurrencia**: 69 a 87 tok/s con un request a la vez; sirve como asistente interno para un equipo reducido que ya dispone de nodos V100.
- **Servicio concurrente moderado**: 158,7 tok/s sumando dos requests y 176,2 tok/s con el perfil de tres slots, adecuado para un servicio de inferencia compartido de baja escala.
- **Investigacion sobre cuantizacion FP4 en Volta**: el paquete incluye los tests de cercania y las reglas publicas, lo que permite reproducir la comparacion entre NVFP4 de NVIDIA y un despliegue FP4-emulado en SM70.

## Benchmarks y rendimiento

Rendimiento medido el 2026-11-13 sobre ocho V100-SXM2 32 GB a 300 W y 1.530 MHz, temperatura 0, thinking off, hasta 1.024 tokens generados:

| Prueba | Resultado |
|---|---:|
| Codigo, prompts de 1K a 256K tokens | 143 a 175 tok/s |
| JSON, mismos prompts | 140 a 189 tok/s |
| Texto legal, mismos prompts | 79 a 99 tok/s |
| Prosa y chat, mismos prompts | 69 a 87 tok/s |
| Dos requests simultaneos (total) | 158,7 tok/s |
| Tres requests con perfil de tres slots (total) | 176,2 tok/s |
| Lectura de prompt de 256K tokens | 2.876 a 3.132 tok/s |
| Primer token tras prompt de 1K y de 256K | 0,85 s y 86,7 s |

Cercania respecto al pack NVFP4 de NVIDIA servido en las mismas tarjetas (medido el 2026-11-11):

| Metrica | Resultado |
|---|---:|
| Mismo siguiente token (4.818 tokens, 320 textos publicos) | 95,1 % (IC 95 %: 94,4 a 95,7 %) |
| Primer token identico | 320 de 320 textos |
| Los 32 tokens escritos identicos | 25,6 % de los textos (20,9 a 30,0 %) |
| MMLU (513 preguntas) | 83,6 % (80,5 a 86,5 %); pack NVFP4: 83,8 % (80,7 a 86,7 %) |
| Respuestas distintas al pack | 1,6 % (0,6 a 2,7 %) |

Estos datos corresponden a la primera release (perfil `native-slots1`, un slot, lectura de prompt a precision NVFP4 completa). Para el perfil por defecto (`slots2`, lectura rapida de prompt) el autor indica que no se midio la cercania. No hay datos publicados de HumanEval, GSM8K ni de otros benchmarks de conocimiento.

## Requisitos de hardware
- **GPU**: ocho V100-SXM2 de 32 GB repartidas en dos placas NVLink de cuatro; requisito explicito del autor. No cabe en GPUs consumer.
- **Memoria**: el paquete completo ocupa 556,2 GB en disco (repositorio de 556,2 GB); los expertos enrutados deben residir en memoria de tarjeta. El perfil `native-slots1` necesita ademas 180,8 GB de memoria de host para los expertos.
- **VRAM estimada**: no disponible de forma explicita; ocho tarjetas de 32 GB implican 256 GB de VRAM total.
- **Despliegue**: vLLM con motor compilado desde fuente segun RUNNING.md del repositorio GitHub. Los ficheros GGUF tienen el formato previo al cambio de ISTA-DASLab del 2026-10-27, por lo que llama.cpp no los carga; no se documenta soporte de Ollama ni TGI.
- **Latencia y throughput**: segun la tabla de benchmarks (0,85 s de primer token tras 1K y 86,7 s tras 256K; 69 a 189 tok/s de generacion segun dominio).
- **Perfiles**: `slots2` (por defecto), `slots1`, `slots3`, `native-slots1`, con sus propios ficheros en `serve/` y `tier_maps/`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017 | 196,6 B (Hub) | hasta 256K en pruebas | MMLU 83,6 %; 143-175 tok/s en codigo sobre 8xV100 | MIT | Hugging Face + motor en GitHub, compilado desde fuente |
| DeepSeek-V4.1-Flash-1017 (base, sin cuantizar) | no disponible | no disponible | no disponible | no disponible (modelo base) | no disponible en la informacion |
| Pack NVFP4 de NVIDIA para DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MMLU 83,8 % en las mismas 8xV100 | no disponible | no disponible en la informacion |
| V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4 | no disponible | no disponible | no disponible | no disponible | Sustituto recomendado para 8xV100; tamano y enlaces no detallados en la informacion |

La comparativa de latencia y throughput frente a despliegues en H100 o A100 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- La model card declara esta build como superseded: el paquete de noviembre de 2026 no puede ejecutarse solo desde este repositorio y el autor remite a la build V100 Megaspeed Honeypot V-8 y al motor GitHub anterior.
- Licencia MIT declarada en metadatos y model card; aun asi, no hay informacion sobre la licencia del modelo base DeepSeek-V4.1-Flash-1017 ni sobre restricciones adicionales de uso comercial derivadas de el.
- Idiomas soportados no declarados en la informacion; no se puede asumir cobertura multilingue.
- La cuantizacion es agresiva (NVFP4/MXFP4 para los expertos mas usados, IQ2/IQ4_NL para el resto), con un 25,6 % de coincidencia en los 32 tokens escritos frente al pack NVFP4; los intervalos de confianza son amplios (80,5 a 86,5 % en MMLU).
- La cercania frente al pack NVFP4 solo se midio en el perfil `native-slots1`; para el perfil por defecto `slots2` no esta medida, por lo que la calidad real de produccion con la configuracion recomendada es desconocida.
- Los ficheros GGUF usan el layout previo al cambio de ISTA-DASLab del 2026-10-27: llama.cpp no los carga y el despliegue queda restringido a vLLM con el motor compilado desde fuente.
- Dependencia de hardware muy especifica (8xV100-SXM2 32 GB en dos placas NVLink de cuatro) y de compilacion propia, lo que eleva el coste operativo y la dificultad de reproducir el entorno.
- Riesgo de alucinacion comun en modelos cuantizados; no se han publicado evaluaciones de toxicidad, sesgos ni robustez.

## Enlaces
- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio del motor: https://github.com/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-NVFP4-8xV100-SXM2-PP2xTP4
- Instrucciones de ejecucion: https://github.com/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-NVFP4-8xV100-SXM2-PP2xTP4/blob/main/RUNNING.md
- Mediciones de velocidad: https://github.com/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-NVFP4-8xV100-SXM2-PP2xTP4/blob/main/docs/measurements.md#speed-bench-2026-11-13-close-out
- Tests de cercania: https://github.com/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-NVFP4-8xV100-SXM2-PP2xTP4/tree/main/quality/closeness-test
- Build sustituta: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Autor y laboratorio: https://proprietarylegal.ai/labs.html y https://proprietarylegal.ai
