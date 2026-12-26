# ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4

## Resumen

Volta-Max-uPLIft-FP4 es una cuantizacion mixta del modelo MoE DeepSeek-V4.1-Flash-1017 (196.613.849.600 parametros segun los metadatos del Hub) disenada para ejecutarse en ocho GPU NVIDIA V100-SXM2 de 32 GB conectadas en dos placas NVLink de cuatro tarjetas (paralelismo PP2 x TP4). La desarrolla Nick Mermiges (PLI Labs / ProprietaryLegal) y su aportacion tecnica es un esquema de precision mixta en el que los expertos enrutados mas utilizados conservan exactamente los valores del empaquetado NVFP4 de NVIDIA, mientras el resto se sirve desde registros IQ2/GGUF mas pequenos.

El problema que resuelve es concreto: servir un modelo MoE de casi 200.000 millones de parametros en hardware Volta (sm70), que carece de unidades nativas FP4 y no puede cargar el modelo en su precision original. La propuesta evita el colapso de calidad concentrando la precision en los expertos que realizan entre el 79 % y el 85 % del trabajo de enrutamiento, medido en el primer lanzamiento.

Es relevante ahora por dos motivos: demuestra que es viable ejecutar modelos frontera cuantizados en flotas V100 amortizadas (infraestructura barata frente a H100), y publica mediciones verificables de velocidad y de fidelidad frente al empaquetado NVFP4 de referencia. Ademas, el autor marca esta build de noviembre de 2026 como reemplazada por Volta 8X AmPLIfy (1214, EXL3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek V4.1), con expertos enrutados y tablas Engram; cuantizacion mixta MXFP4/NVFP4 + IQ2-class + GGUF + IQ4_NL |
| Parametros totales | 196.613.849.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; las mediciones del autor cubren prompts de 1K a 256K tokens |
| Tipos de cuantizacion | MXFP4 (valores NVFP4 reescritos), IQ2-class, IQ4_NL, GGUF GSQ-RCO; etiquetas mxfp4 y nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (MIT en la model card y en los tags del Hub) |
| Formato de pesos | safetensors y GGUF (repo de 556,2 GB; directorios `experts-mxfp4/`, `gguf/`, `engram/`, `dspark/`, `base/`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer de mezcla de expertos. Esta derivacion no reentrena pesos: es una cuantizacion del modelo base (`base_model_relation: quantized`). El reparto es el siguiente: 299,5 GB en `experts-mxfp4/` con los 15.360 expertos enrutados a los valores NVFP4 de NVIDIA escritos como MXFP4 (44.696.862.720 valores comparados, todos iguales); 138,2 GB en `gguf/` con el resto del modelo y los registros reducidos de expertos (GSQ-RCO de ISTA-DASLab, sin cambios); 110,6 GB en `engram/` con las tablas Engram en IQ4_NL; 7,9 GB en `dspark/` con el drafter de DeepSeek para decodificacion especulativa; y 14 MB en `base/` con ajustes, tokenizador y codificacion de chat.

La innovacion es el criterio de asignacion de precision: primero se colocan en las tarjetas los registros pequenos de todos los expertos y despues se elevan a valores NVFP4 en orden de uso por byte hasta que el siguiente no cabe. Cada perfil (`slots2` por defecto, `slots1`, `slots3`, `native-slots1`) tiene sus ajustes y su lista de expertos en `tier_maps/`. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en tareas de codigo, JSON estructurado, texto legal y prosa/chat (perfiles de evaluacion del propio autor).
- Razonamiento con modo thinking desactivable: las mediciones se hicieron con temperature 0 y thinking off.
- Decodificacion especulativa mediante el drafter `dspark/` incluido en el paquete.
- Capacidad multilingue: no disponible (el Hub no declara idiomas).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia de codigo en servidores con V100: el perfil por defecto alcanza 143 a 175 tok/s escribiendo codigo con prompts de 1K a 256K tokens, lo que permite asistencia de programacion interactiva sobre hardware Volta ya amortizado.
- Generacion de JSON para pipelines de extraccion de datos: 140 a 189 tok/s con salida estructurada; el modelo mantiene el 95,1 % de coincidencia de siguiente token con el empaquetado NVFP4 de NVIDIA.
- Procesamiento de documentos legales de contexto largo: 79 a 99 tok/s en texto legal y lectura de prompts de 256K a 2.876-3.132 tok/s, adecuado para revision de contratos con contexto extenso.
- Sustitucion de un despliegue NVFP4 en H100/B200 por una flota V100 cuando el presupuesto de GPU es el limitante: el autor reporta 83,6 % en 513 preguntas MMLU frente a 83,8 % del empaquetado de NVIDIA, con solo un 1,6 % de respuestas distintas.
- Servicio multiusuario ligero en un nucleo de ocho tarjetas: con dos peticiones simultaneas mide 158,7 tok/s totales y con el perfil de tres slots, 176,2 tok/s.
- Evaluacion academica de tecnicas de cuantizacion mixta: el repositorio publica el test de fidelidad, sus reglas y registros, util como referencia reproducible para estudiar el impacto de asignar precision por frecuencia de uso de expertos.
- Prototipado de chat conversacional: 69 a 87 tok/s en prosa y chat con prompts de hasta 256K tokens, suficiente para pruebas de concepto internas con latencia de primer token de 0,85 s en prompts de 1K.

## Benchmarks y rendimiento

Velocidad medida el 2026-11-13 con ocho V100-SXM2 de 32 GB a limites por defecto (300 W, 1.530 MHz), perfil por defecto, una peticion a la vez salvo indicacion, temperature 0, thinking off, hasta 1.024 tokens generados:

| Prueba | Resultado |
|---|---:|
| Codigo (prompts de 1K a 256K tokens) | 143 a 175 tok/s |
| JSON (mismos prompts) | 140 a 189 tok/s |
| Texto legal | 79 a 99 tok/s |
| Prosa y chat | 69 a 87 tok/s |
| Dos peticiones simultaneas (total) | 158,7 tok/s |
| Tres peticiones con perfil de tres slots (total) | 176,2 tok/s |
| Lectura de prompt de 256K tokens | 2.876 a 3.132 tok/s |
| Primer token tras prompt de 1K / 256K | 0,85 s / 86,7 s |

Fidelidad frente al empaquetado NVFP4 de NVIDIA servido en las mismas tarjetas, medida el 2026-11-11:

| Metrica | Resultado |
|---|---:|
| Mismo siguiente token (4.818 tokens, 320 textos publicos) | 95,1 % (IC 95 %: 94,4-95,7 %) |
| Primer token identico | 320 de 320 textos |
| 32 tokens generados identicos | 25,6 % de los textos (20,9-30,0 %) |
| MMLU (513 preguntas) | 83,6 % (80,5-86,5 %) frente a 83,8 % (80,7-86,7 %) del pack de NVIDIA |
| Respuestas distintas del pack | 1,6 % (0,6-2,7 %) |

Estos numeros corresponden al primer lanzamiento (un slot, lectura de prompt en precision NVFP4 completa, perfil `native-slots1`). El autor indica que para el perfil por defecto (dos slots, lectura rapida de prompt) no se midio la fidelidad. No se han publicado otros benchmarks como HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: ocho GPU V100-SXM2 de 32 GB en dos placas NVLink de cuatro tarjetas, con paralelismo PP2 x TP4. El paquete completo ocupa 556,2 GB de disco.
- GPU recomendadas: NVIDIA V100-SXM2 32 GB (arquitectura Volta, sm70). No se indica que funcione en otras arquitecturas con este motor.
- GPU de consumo: no cabe; el requisito es de 8 x 32 GB (256 GB de VRAM agregada) mas interconexion NVLink por placa.
- Memoria host adicional: el perfil `native-slots1` requiere 180,8 GB de RAM de sistema para los expertos.
- Despliegue: vLLM con un motor propio compilado desde el codigo fuente del repositorio GitHub (RUNNING.md); el GGUF y los archivos Engram tienen el diseno anterior al cambio de ISTA-DASLab del 2026-10-27, por lo que llama.cpp no los carga. Ollama y TGI no aparecen como opciones disponibles.
- Latencia y throughput: primer token de 0,85 s (prompt de 1K) y 86,7 s (prompt de 256K); 69-189 tok/s segun el tipo de salida; 2.876-3.132 tok/s leyendo un prompt de 256K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta-Max-uPLIft-FP4 (esta build) | 196,6 B (metadatos) | no disponible; pruebas hasta 256K | MMLU 83,6 %; 69-189 tok/s en 8xV100 | MIT | HF, 9.929 descargas, 2 likes; build reemplazada por Volta 8X AmPLIfy (1214, EXL3) |
| Empaquetado NVFP4 de NVIDIA de DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MMLU 83,8 %; coincide con este modelo en el 95,1 % de siguiente token | no disponible | Requiere hardware con soporte NVFP4 nativo |
| Volta 8X AmPLIfy 1214-EXL3 (misma familia, sucesor) | no disponible | no disponible | no disponible | no disponible | Enlazado desde la model card como reemplazo recomendado |
| DeepSeek-V4.1-Flash-1017 base | no disponible | no disponible | no disponible | MIT reproducida en `base/` | Repositorio de DeepSeek en el Hub |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Build reemplazada: la model card desaconseja usarla y remite a Volta 8X AmPLIfy (1214-EXL3); ademas, indica que esta version no puede ejecutarse solo con el repositorio y necesita el motor compilado del build anterior con los cambios incluidos.
- Hardware tasado: exige exactamente ocho V100-SXM2 32 GB en dos placas NVLink de cuatro; el perfil `native-slots1` necesita 180,8 GB de RAM de sistema.
- La fidelidad de 95,1 % solo esta medida para el perfil de un slot con lectura NVFP4 completa; no hay medicion para el perfil por defecto de dos slots, que es el que se propone en produccion.
- Solo el 25,6 % de los textos mantiene identicos los 32 tokens generados frente al empaquetado de NVIDIA, una divergencia relevante si se depende de salidas byte a byte.
- El reparto de precision se eligio con datos de uso de un tipo de texto concreto; el comportamiento fuera de esos dominios no esta documentado.
- El GGUF no es cargable con llama.cpp por el cambio de diseno de ISTA-DASLab del 2026-10-27, lo que limita las herramientas de servido.
- Riesgo de alucinacion, sesgos e idiomas soportados: no documentados en la informacion disponible.
- Licencia MIT en model card y tags del Hub, pero el autor es una entidad legal y es recomendable verificar los terminos del modelo base en `base/` antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4
- Repositorio GitHub con motor, pasos y mediciones: https://github.com/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-NVFP4-8xV100-SXM2-PP2xTP4
- Instrucciones de ejecucion (RUNNING.md): https://github.com/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-NVFP4-8xV100-SXM2-PP2xTP4/blob/main/RUNNING.md
- Mediciones de velocidad: https://github.com/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-NVFP4-8xV100-SXM2-PP2xTP4/blob/main/docs/measurements.md
- Test de fidelidad y registros: https://github.com/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-NVFP4-8xV100-SXM2-PP2xTP4/tree/main/quality/closeness-test
- Sucesor Volta 8X AmPLIfy: https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- PLI Labs: https://proprietarylegal.ai/labs.html
- Sitio del autor: https://proprietarylegal.ai
