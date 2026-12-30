# ScAGI/Dory2.0-4B-Q1_0-Experimental

## Resumen

Dory2.0-4B-Q1_0-Experimental es una cuantizacion extrema experimental del modelo NVIDIA Nemotron-Labs Dory2.0-4B (4.116.202.816 parametros), publicada por el usuario ScAGI el 27 de diciembre de 2026 en formato GGUF para llama.cpp. El objetivo del artefacto es reducir el peso del modelo original en BF16 (8,24 GB) hasta 593,1 MB aplicando cuantizacion Q1_0 a 468 tensores y manteniendo 306 tensores en FP32, lo que da una media efectiva de 1,153 bits por parametro en todo el fichero.

La relevancia de esta ficha es principalmente negativa: el propio autor documenta que el candidato supera las comprobaciones estructurales y de carga en CPU, pero falla las tres pruebas basicas de comportamiento (aritmetica elemental, memoria conversacional y una instruccion de palabra exacta), con una puntuacion combinada de 0/3 frente a 3/3 del control Q4_K_M. El modelo no esta validado para chat general ni como sustituto del modelo original, y no se ha realizado ninguna recuperacion de calidad ni reentrenamiento.

Se trata, por tanto, de un artefacto de investigacion sobre los limites practicos de la cuantizacion a ~1 bit en modelos de 4B, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Transformer de NVIDIA Nemotron-Labs Dory2.0-4B; detalles de atencion y capas no disponibles) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la validacion se ejecuto con contexto 2.048, sin evaluacion de contexto largo) |
| Tipos de cuantizacion | Q1_0 en 468 tensores; 306 tensores retenidos en FP32; 1,1528094033 bits efectivos por parametro en el fichero completo |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base mas alla de su identificacion como NVIDIA Nemotron-Labs Dory2.0-4B, desarrollado por NVIDIA. La ficha del candidato no describe tipo de atencion, numero de capas, dimensiones de embedding ni mecanismos especiales (MoE, SSM, atencion lineal, decodificacion especulativa). Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

El proceso de produccion de este artefacto es exclusivamente de cuantizacion: se parte del GGUF oficial en BF16 de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` (revision `a08b6fd522cfca5b2a5d63cb075073da944125c9`, fichero de 8.243.634.912 bytes) y se aplica el cuantizador de la rama `nemotron-academia` de `shan18/llama.cpp` (revision `c7a2009584dce855eb7dece379010e89f1ceb521`) con las opciones `--pure --max-buffer-size 128`, tipo de salida Q1_0 y dos hilos de CPU. No se realizo reentrenamiento ni calibracion para recuperar calidad. Los valores de escala de cuantizacion (32.144.896 entradas) se reportan finitos y no negativos.

## Capacidades

- Generacion de texto en ingles: el pipeline declarado es text-generation, pero el comportamiento generativo observado es repetitivo y sin sentido en las pruebas realizadas.
- Razonamiento aritmetico basico: fallido (prueba con resultado esperado 42, respuesta incorrecta).
- Memoria conversacional: fallida (prueba con resultado esperado "apricot", respuesta incorrecta).
- Seguimiento de instrucciones de palabra exacta: fallido (prueba con resultado esperado "amber", respuesta incorrecta).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no hay evaluacion multilingue.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Estudio de los limites de la cuantizacion a ~1 bit: el artefacto sirve como evidencia empirica de que Q1_0 puro sobre un modelo de 4B destruye el comportamiento basico, y permite comparar frente al control Q4_K_M (3/3 frente a 0/3) en un entorno reproducible con semilla 42 y temperatura 0.
- Validacion de cadenas de herramientas de cuantizacion: util para comprobar que un build concreto de llama.cpp (aqui la rama `nemotron-academia` de shan18) genera GGUF estructuralmente validos, con inventario de tensores correcto y escalas finitas, antes de aplicar el mismo pipeline a otros modelos.
- Pruebas de carga en CPU con memoria muy restringida: con 593 MB de fichero y cero capas en GPU, permite verificar que llama-server arranca y responde a `/health` en entornos con RAM minima, aunque la salida no sea util semantica.
- Reproduccion de artefactos y auditoria de procedencia: el repo incluye SHA-256, manifiesto de origen y recibo de validacion, lo que lo hace apto como caso de estudio de trazabilidad en publicacion de modelos cuantizados.
- Benchmark de infraestructura de inferencia: util para medir tiempos de carga y throughput en CPU con dos hilos y contexto 2.048, sin pretender extraer conclusiones de calidad.
- Docencia sobre evaluacion de modelos: las tres sondas de sanity check (aritmetica, memoria, instruccion exacta) son un ejemplo compacto de bateria minima de rechazo antes de publicar un modelo.

No se recomienda ningun caso de uso en produccion, atencion al cliente, generacion de codigo ni aplicaciones conversacionales con este artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion es una bateria de tres sanity checks con 16 tokens maximos de respuesta, contexto 2.048, dos hilos de CPU, cero capas en GPU, dos bucles recurrentes, semilla 42 y temperatura 0:

| Prueba | Resultado esperado | Q1_0 experimental | Control Q4_K_M |
|---|---|---|---|
| Aritmetica basica | 42 | Fallo | Paso |
| Memoria conversacional | apricot | Fallo | Paso |
| Instruccion de palabra exacta | amber | Fallo | Paso |
| Indice combinado (0-100) | — | 0 | 100 |

El autor advierte explicitamente de que este indice ordena solo tres comprobaciones sinteticas y no constituye una medida de calidad general ni de inteligencia del modelo. No se presentan resultados de BF16 como si fueran de Q1_0, y no se ha realizado evaluacion de calidad amplia ni de inferencia en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 593.149.664 bytes (0,6 GB), por lo que cabe holgadamente en cualquier GPU consumer; la validacion se hizo con cero capas en GPU y dos hilos de CPU.
- GPU recomendadas: no hay datos de evaluacion en GPU; por tamano, cualquier GPU con al menos 1 GB de VRAM libre seria suficiente en teoria, pero no esta verificado.
- GPU consumer: si, cabe en cualquier GPU consumer actual por tamano de pesos, aunque el rendimiento y la correccion no estan establecidos.
- Opciones de despliegue: llama.cpp (libreria declarada), llama-server (usado en la validacion con endpoint `/health`), y cualquier runtime compatible con GGUF; vLLM, Ollama y TGI no estan verificados para este artefacto.
- Latencia y throughput: no disponibles. El autor indica que las diferencias de tiempos y de cache de tokens del recibo no deben interpretarse como mejora de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Resultado sanity check | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ScAGI/Dory2.0-4B-Q1_0-Experimental | 4.116.202.816 | no disponible | Q1_0 + 306 tensores FP32 (1,15 bits/param efectivos) | 0/3 | openmdw-1.1 | Hugging Face y GitHub prerelease |
| Control Q4_K_M del mismo modelo | 4.116.202.816 | no disponible | Q4_K_M | 3/3 | openmdw-1.1 (derivada) | Referenciado en el recibo de validacion |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4.116.202.816 | no disponible | BF16 (8.243.634.912 bytes) | no evaluado en esta ficha | openmdw-1.1 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto falla las tres pruebas de comportamiento basicas (0/3): produce salida repetitiva y sin sentido en aritmetica elemental, memoria conversacional e instruccion de palabra exacta.
- No esta validado para chat general ni como sustituto del modelo original de NVIDIA.
- No se ha realizado recuperacion de calidad ni reentrenamiento tras la cuantizacion; los 306 tensores en FP32 se conservan sin cambios, pero los 468 tensores Q1_0 degradan gravemente la generacion.
- Los benchmarks, la validacion de longitud de contexto y las capacidades del modelo original de NVIDIA no se han establecido para este candidato.
- No hay evaluacion en GPU ni de contexto largo; toda la validacion se hizo en CPU con dos hilos y contexto 2.048.
- Riesgo de alucinacion y de degeneracion de salida: alto, dado que la salida observada es repetitiva; no debe usarse en produccion.
- Solo ingles declarado; no hay soporte multilingue verificado.
- Licencia openmdw-1.1: es necesario revisar los terminos completos en el enlace de licencia antes de cualquier uso, incluido el comercial; el Hub la etiqueta como "other".
- El nombre de fichero local validado incluia el sufijo `.part`; la identidad del contenido viene dada por el tamano (593.149.664 bytes) y el SHA-256 `b03c508286efd5320f759b9445bffe39c381ac46f994d4285940a17cd83effc2`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/Dory2.0-4B-Q1_0-Experimental
- GGUF en commit inmutable: https://huggingface.co/ScAGI/Dory2.0-4B-Q1_0-Experimental/resolve/dd641a1c8f415895187211b10af21b3e2b5ebe69/NVIDIA-Nemotron-Labs-Dory2.0-4B-Q1_0.gguf
- Prerelease en GitHub con GGUF, licencia y SHA256SUMS: https://github.com/Marxist-Leninist/Dory2.0-4B-Q1_0-Experimental/releases/tag/q1-0-experimental-20261227
- Modelo base GGUF de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/a08b6fd522cfca5b2a5d63cb075073da944125c9
- Checkpoint BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Build de llama.cpp utilizado: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
