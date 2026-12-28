# ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4

## Resumen

V100 Mega Speed Honeypot V-12 es un conjunto de pesos redistribuidos y cuantizados de Inkling 2 Small (modelo de arquitectura MoE) preparado por Nick Mermiges, fundador de PLI Labs, para ejecutarse exclusivamente sobre doce tarjetas Tesla V100-SXM2 de 32 GB. La redistribución divide el modelo en tres grupos NVLink de cuatro GPUs cada uno (paralelismo de pipeline 3 × paralelismo tensorial 4) y reorganiza los pesos de los expertos en un diseño específico para la arquitectura Volta (SM70). No se trata de un checkpoint estándar de Transformers: requiere el motor CUDA propio del autor.

El modelo base es `btbtyler09/Inkling-2-Small-NVFP4`, del que hereda la arquitectura MoE y la cuantización NVFP4. El repositorio ocupa 354 GB (594 ficheros) e incluye pesos cuantizados a 8 y 9 bits calibrados para las matrices densas, shards de ranking, emulador de decodificación especulativa (drafter) y programas de conversión y calibración. Es relevante para desarrolladores que quieran ejecutar modelos MoE grandes sobre hardware Volta fuera de soporte oficial en los stacks modernos, a cambio de un despliegue muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Transformer con mezcla de expertos), segun etiquetas del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 420K tokens en lectura de prompt y 252K en generacion (segun mediciones del autor) |
| Tipos de cuantizacion | NVFP4 (modelo base) y matrices densas calibradas a 8 y 9 bits; pesos de expertos en formato Volta |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | formato propio empaquetado en directorios `pack` y `pack-89` (no es un checkpoint Transformers estandar; no incluye procesado de imagen) |

## Arquitectura y entrenamiento

El modelo base, Inkling 2 Small, es un MoE cuyas etiquetas indican cuantizacion NVFP4. Este repositorio no entrena un modelo nuevo: es una redistribucion y recuantizacion del checkpoint `btbtyler09/Inkling-2-Small-NVFP4` orientada a Volta. Los pesos se dividen en tres estadios de pipeline (DP 3) y cuatro particiones tensoriales (TP 4) dentro de cada estadio, con los kernels CUDA propios leyendo los pesos de expertos en un layout disenado para SM70. Se incluyen matrices densas calibradas a 8 y 9 bits en `pack-89`, un drafter para decodificacion especulativa y scripts de calibracion y conversion.

No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni el uso de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas del propio Inkling 2 Small; el aporte tecnico de este repositorio es la ingenieria de distribucion multitarjeta y la compatibilidad con Volta.

## Capacidades

- Generacion de texto en dominios como prosa, texto legal y codigo (segun las mediciones del autor).
- Modo razonamiento activable (etiquetas think), medido en el benchmark de razonamiento del autor.
- Decodificacion especulativa mediante un drafter incluido en el repositorio.
- Ejecucion de chats multiples concurrentes (medidos hasta 6-8 chats simultaneos).
- Procesamiento de contextos muy largos (hasta 420K tokens de prompt y 252K de generacion).
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Analisis de documentos legales extensos: el repositorio incluye prompts legales de referencia y soporta ventanas de hasta 420K tokens, lo que permite procesar contratos o expedientes completos sin troceado.
- Generacion de codigo asistida en pipelines internos: el autor reporta hasta 510 tokens/s con contextos de 1K en tareas de codigo, adecuado para asistentes de autocompletado con baja latencia.
- Razonamiento multi-paso con modo think: el modelo activa razonamiento explicitamente y mantiene velocidades de 320-414 tokens/s en las mediciones del autor.
- Redaccion de prosa y textos legales a escala: medido con prompts de derecho y prosa a 218-327 tokens/s, util para generacion de borradores en despachos o equipos editoriales.
- Atender varios usuarios simultaneamente: el autor midio chats concurrentes (hasta 6-8) con velocidad combinada creciente, adecuado para servicios de atencion con multiples sesiones abiertas.
- Reaprovechar hardware Volta obsoleto: permite ejecutar un MoE grande sobre V100-SXM2 32 GB cuando los stacks modernos ya no ofrecen soporte optimizado para SM70.
- Experimentacion con decodificacion especulativa: el drafter incluido permite estudiar tecnicas de aceleracion sobre arquitecturas Volta.
- Evaluacion de cuantizacion 8/9 bits en matrices densas: los scripts de calibracion permiten reproducir y variar la calibracion sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de rendimiento de inferencia propias (tokens/s por contexto, temperatura 0 y 1, 500 tokens de salida por pregunta, servidor loopback HTTP sobre 12 V100-SXM2 32 GB):

| Contexto inicial (tokens) | Temp. | Prosa | Legal | Codigo | Razonamiento |
|---|---|---|---|---|---|
| 1.024 | 0 | 277,2 | 327,0 | 509,9 | 413,7 |
| 1.024 | 1 | 274,9 | 327,0 | 488,6 | 387,1 |
| 61.440 | 0 | 267,6 | 296,6 | 332,1 | 360,8 |
| 61.440 | 1 | 256,7 | 282,6 | 302,7 | 346,5 |
| 127.642 | 0 | 256,2 | 277,0 | 383,0 | 370,2 |
| 127.642 | 1 | 242,4 | 281,1 | 313,8 | 347,9 |
| 251.893 | 0 | 232,9 | 271,4 | 289,6 | 321,1 |
| 251.893 | 1 | 218,1 | 250,5 | 290,5 | 320,2 |

Configuracion de medicion: tres grupos NVLink de cuatro tarjetas; grupo de entrada a 185 W y 1.053 MHz de memoria, grupo intermedio a 185 W y 877 MHz, grupo de salida a 200 W y 1.053 MHz; comunicacion entre grupos por PCIe. No se reportan datos de calidad (perplejidad, exactitud en benchmarks).

## Requisitos de hardware

- 12 tarjetas Tesla V100-SXM2 de 32 GB (384 GB de VRAM agregada), organizadas en tres grupos NVLink de cuatro GPUs (PP=3, TP=4); la comunicacion entre grupos va por PCIe.
- x86-64 Linux obligatorio; no funciona en otras plataformas segun la documentacion del autor.
- Al menos 130 GiB de memoria de host disponible y unos 400 GB de almacenamiento libre.
- No cabe en GPUs de consumo: requiere el conjunto completo de 12 V100-SXM2.
- Despliegue: exclusivamente con el motor CUDA propio del autor (repositorio `V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4`), mediante `scripts/install.sh`, `scripts/bench.sh` y `scripts/stop.sh`; no es compatible con vLLM, llama.cpp, Ollama ni TGI como checkpoint Transformers convencional.
- Rendimiento medido: 218-510 tokens/s por chat segun dominio y contexto (ver tabla); soporta varios chats concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| V100 Mega Speed Honeypot V-12 (este) | no disponible (MoE) | hasta 420K prompt / 252K generacion | apache-2.0 | Hugging Face + motor CUDA propio, solo 12x V100-SXM2 |
| btbtyler09/Inkling-2-Small-NVFP4 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de otros MoE del mismo tamano | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento de calidad (benchmarks) ni parametros frente a alternatives; las etiquetas indican que el modelo base es de la familia Inkling 2, pero no se documentan modelos hermanos.

## Limitaciones y advertencias

- Dependencia total del motor CUDA propio: el repositorio no se puede cargar como checkpoint de Transformers ni con backends estandar (vLLM, TGI, llama.cpp, Ollama).
- Hardware muy especifico: solo probado en un servidor con 12 V100-SXM2 32 GB; no hay garantia en otras configuraciones.
- No incluye procesado de imagen, por lo que no soporta entradas visuales.
- Idiomas soportados no documentados; no hay evidencias de capacidad multilingue publicada.
- No se han probado ni publicado benchmarks de calidad; el riesgo de alucinacion no esta cuantificado.
- La calibracion local puede producir bytes distintos a los publicados, segun el propio autor.
- Aunque la licencia es apache-2.0, el modelo base y sus datos de entrenamiento no estan documentados en esta ficha, por lo que conviene verificar las condiciones del checkpoint original antes de uso comercial.
- El nombre del repositorio incluye "Honeypot" y la cuenta se llama "ProprietaryLegal": conviene revisar la procedencia y el codigo del motor antes de desplegarlo en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4)
- [Modelo base btbtyler09/Inkling-2-Small-NVFP4](https://huggingface.co/btbtyler09/Inkling-2-Small-NVFP4)
- [Repositorio del motor CUDA en GitHub](https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4)
- [Documento de diseno (docs/design.md)](https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/docs/design.md)
- [Guia de ejecucion (RUNNING.md)](https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/RUNNING.md)
- [Fichero SHA256SUMS](https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/SHA256SUMS)
- [Herramienta de descarga (tools/model.py)](https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/tools/model.py)
- [PLI Labs](https://proprietarylegal.com/labs.html)
- [Builds para V100](https://proprietarylegal.com/v100-builds.html)
