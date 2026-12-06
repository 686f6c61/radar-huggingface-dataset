# punalmanalan/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters

## Resumen

MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters es una coleccion de artefactos binarios ligeros (unos 18,4 MB en total) publicada por el usuario punalmanalan para ejecutar el modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer MoE de 15 000 millones de parametros totales y 2 500 millones activos, en hardware de borde con memoria muy limitada, principalmente una Jetson Orin Nano Super de 8 GB. El paquete no contiene pesos completos: incluye adaptadores "looped" que reutilizan capas intermedias para simular una red de 34 capas efectivas, un overlay BF16 a F16 para las capas 20 a 27, un delta de programacion en espacio de pesos para cuantizacion Q8_0 y una lista de expertos calientes para precalentamiento.

La propuesta tecnica consiste en mantener los pesos originales de OpenBMB intactos y en disco de solo lectura, aplicando en memoria, en tiempo de carga, pequenos artefactos reversibles que mejoran precision, velocidad y estabilidad. Segun la model card, el stack completo alcanza 41 de 42 tareas correctas (97,62 %) con un presupuesto de razonamiento optativo de 700 tokens, una velocidad de decodificacion de 9,78 a 13,3 tok/s en Jetson y soporte de contexto de hasta 524 288 tokens con recarga de cache KV desde NVMe.

El modelo resulta relevante porque demuestra que un MoE de 15B puede operar con calidad razonable en dispositivos de 8 GB mediante tecnicas combinadas de transformer con bucles, compresion de cache KV y ajuste fino por RLVR, sin necesidad de reentrenar el modelo base ni de redistribuir pesos modificados. La licencia del repositorio es Apache-2.0, aunque algunos adaptadores se marcan como "Research" y remiten a un aviso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptadores de bucle (looped transformer) aplicados en tiempo de carga |
| Parametros totales | 15 000 millones (modelo base MiniCPM5-15B-A2.5B) |
| Parametros activos | 2 500 millones (MoE) |
| Longitud de contexto | Hasta 524 288 tokens (512K) |
| Tipos de cuantizacion | Q4_K_M-LCO (base), Q8_0-LCO (con delta WSP), overlay BF16 a F16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 (adaptadores RLVR marcados como Research) |
| Formato de pesos | GGUF para el modelo base; artefactos propietarios .loopbin, .f16ovl y .wspbin para los adaptadores |
| Capas efectivas | 34 (mediante bucle de capas 12 a 17, T=2) |
| Tamano del repositorio | 0,0 GB (solo artefactos, sin pesos completos) |
| Libreria | gguf / llama.cpp-omni (motor parcheado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15B parametros totales y 2,5B activos. Sobre el se aplica una tecnica de "looped transformer": las capas 12 a 17 se ejecutan dos veces (T=2) para producir una red efectiva de 34 capas, lo que incrementa la profundidad computacional sin anadir parametros. Los adaptadores .loopbin se entrenaron con RLVR (aprendizaje por refuerzo con recompensas verificables) sobre tareas de matematicas, codigo y abstencion, usando 1171 tareas de HF decontaminadas y pruebas unitarias de Python en sandbox como senal de recompensa. Tambien se empleo SPSA/MeZO para una variante puramente Apache-2.0.

El stack incorpora tres innovaciones adicionales: un overlay que convierte de BF16 a F16 las capas 20 a 27 del modulo ffn_down_shexp para eliminar el acoplamiento de superbloques de 256 pesos en Q4_K y Q6_K; un delta de programacion en espacio de pesos que amortigua 48 columnas atipicas en Q8_0 para eliminar ciclos de repeticion; y una lista empirica de expertos calientes que acelera un 55,8 % la decodificacion del primer turno en arranque en frio. La compresion de cache KV permite recargar contextos de 10K en 75,8 ms y de 512K en 2,81 s desde NVMe.

## Capacidades

- Generacion de texto y razonamiento determinista con modo de pensamiento optativo (think_budget=700).
- Razonamiento matematico: 12 de 12 tareas correctas en el conjunto de evaluacion de la model card.
- Generacion de codigo: 10 de 10 tareas correctas con el stack completo.
- Control de alucinacion: 12 de 12 tareas de abstencion correctas y 0 alucinaciones registradas.
- Mitigacion del "repeat curse": 0,0 % de ciclos de repeticion en las 42 tareas de control.
- Soporte de contexto largo de hasta 512K tokens con recarga de cache KV desde disco.
- Ejecucion en hardware de borde: Jetson Orin Nano Super (8 GB), iPhone 17 Pro Max (12 GB), MacBook Air M1 (8 GB) y AMD Ryzen 5 PRO 3400GE con Vega 11.
- Integracion con llama.cpp-omni parcheado y llama-cpp.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo puede ejecutarse en una Jetson Orin Nano Super de 8 GB con 9,78 a 13,3 tok/s, lo que permite asistentes de voz o texto sin conexion en robots, drones o terminales industriales.
- Razonamiento matematico en entornos sin nube: con 12 de 12 tareas correctas en el conjunto de evaluacion, es adecuado para tutoria o verificacion de calculos en dispositivos aislados.
- Generacion y revision de codigo en estaciones de trabajo modestas: las 10 de 10 tareas de codigo y la integracion con llama.cpp permiten usarlo en portatiles M1 de 8 GB sin swap.
- Procesamiento de documentos largos: el contexto de 512K tokens con recarga KV de 2,81 s desde NVMe habilita el analisis de contratos, informes o bases de codigo extensas en hardware limitado.
- Sistemas de abstencion y control de alucinacion: las 12 de 12 tareas de abstencion y las 0 alucinaciones lo hacen apto para pipelines donde una respuesta incorrecta es costosa, como atencion al cliente regulada o verificacion de datos.
- Despliegue en movilidad: verificado en iPhone 17 Pro Max con 7,86 a 10,64 tok/s, sirve para aplicaciones iOS que requieran inferencia local sin enviar datos a servidores.
- Investigacion en tecnicas de bucle y RLVR: los adaptadores y scripts publicados en GitHub permiten reproducir y extender los experimentos de transformer con bucles y ajuste por recompensas verificables.

## Benchmarks y rendimiento

Resultados publicados en la model card para Jetson Orin Nano Super (8 GB, MAXN_SUPER):

| Metrica | Base Q4_K_M | Stack final (looped + F16 + 512K) | Ganancia |
|---|---|---|---|
| Precision global (42 tareas) | 34/42 (81,0 %) | 41/42 (97,6 %) con tb=700 | +16,6 pp |
| Precision sin forzar (tb=0) | 34/42 (81,0 %) | 36/42 (85,7 %) | +4,7 pp |
| Matematicas | no disponible | 12/12 | no disponible |
| Codigo | no disponible | 10/10 | no disponible |
| Alucinacion | no disponible | 12/12, 0 alucinaciones | no disponible |
| Ciclos de repeticion | no disponible | 0,0 % | no disponible |
| Generalizacion OOD (hfval48) | no disponible | 39/48 (81,3 %, +10,4 pp sobre spsa_v1) | +10,4 pp |
| Velocidad de decodificacion | 5,97 tok/s | 9,78-13,3 tok/s (34 capas) / 13,38 tok/s (28 capas) | +64 % a +124 % |

Rendimiento por plataforma con el adaptador jetson_stageb_v1 y tb=700: iPhone 17 Pro Max 41/42 (97,62 %) a 7,86-10,64 tok/s; MacBook Air M1 41/42 (97,62 %) sin swap; AMD Vega 11 39/42 (92,9 %) a 9,09 tok/s. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base en Q4_K_M ocupa aproximadamente 9 GB, pero el stack esta disenado para ejecutarse en 8 GB mediante el motor parcheado y los artefactos ligeros; el overlay F16 anade 16 MiB de GPU.
- GPU recomendadas: Jetson Orin Nano Super (8 GB) como plataforma principal verificada; tambien funciona en iPhone 17 Pro Max (12 GB), MacBook Air M1 (8 GB) y AMD Ryzen 5 PRO 3400GE con Vega 11.
- Cabe en GPU de consumo: si, en Jetson Orin Nano Super de 8 GB y en MacBook Air M1 de 8 GB; no se documenta su comportamiento en RTX 4090, A100 o H100.
- Opciones de despliegue: llama.cpp-omni parcheado (motor propio del autor), llama-cpp; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 9,78-13,3 tok/s en Jetson con 34 capas y 13,38 tok/s con 28 capas; recarga de cache KV de 10K en 75,8 ms y de 512K en 2,81 s desde NVMe; 6,59 GiB de RAM para contexto de 32K.
- Precalentamiento de expertos: la lista hot_experts reduce un 55,8 % el tiempo de decodificacion del primer turno en arranque en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base OpenBMB) | 15B totales / 2,5B activos | no disponible en la informacion | Apache-2.0 | Hugging Face (openbmb) | Pesos GGUF Q4_K_M-LCO; 34/42 en el conjunto de evaluacion del autor |
| MiniCPM5-15B-A2.5B + adaptadores Jetson (este repositorio) | 15B totales / 2,5B activos | 512K | Apache-2.0 (adaptadores RLVR como Research) | Hugging Face (punalmanalan) | 41/42 con tb=700; requiere motor llama.cpp-omni parcheado |
| MiniCPM5-15B-A2.5B + spsa_v1 | 15B totales / 2,5B activos | 512K | Apache-2.0 | Hugging Face (punalmanalan) | 37/42 sin forzar; 40/42 con F16 y tb=700 |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para una comparacion mas amplia.

## Limitaciones y advertencias

- El repositorio no contiene pesos completos: requiere descargar el modelo base desde openbmb y aplicar los artefactos con un motor llama.cpp-omni parcheado, lo que limita su uso a entornos que puedan compilar o instalar dicho motor.
- Los adaptadores RLVR (jetson_stageb_v1 y rlvr_v1) estan marcados como "Research" y remiten a un aviso adicional; conviene revisarlo antes de un uso comercial.
- El modelo base solo declara soporte de ingles; no se documentan capacidades multilingues.
- Los resultados de precision provienen de un conjunto de 42 tareas definido por el autor, no de benchmarks estandar, por lo que no son directamente comparables con MMLU, HumanEval o GSM8K.
- El delta WSP para Q8_0 no debe aplicarse sobre Q4; usarlo con la cuantizacion incorrecta puede degradar el rendimiento.
- El modo de razonamiento optativo (think_budget=700) es necesario para alcanzar el 97,62 %; sin el, la precision baja a 85,7 %, lo que implica mayor latencia por token generado.
- Riesgo de alucinacion inherente al modelo base; aunque el stack reporta 0 alucinaciones en las tareas de control, no hay garantia fuera de ese conjunto.
- No se han publicado datos de sesgos, comportamiento en dominios especializados ni evaluaciones independientes.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/punalmanalan/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters
- Modelo base en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Repositorio GitHub con parches, scripts, entrenadores y benchmarks: https://github.com/punal100/MiniCPM5-Jetson-Orin-Looped-512K
