# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-GGUF es una cuantizacion GGUF (UD-Q4_K_XL) del modelo Qwen4-35B-A3B de Alibaba Cloud, modificada por el desarrollador independiente yasono-enpitsu para mejorar el comportamiento en japones: reducir la mezcla de ingles y chino en las respuestas y disminuir la tasa de rechazos. Se trata de un derivado comunitario no oficial que combina exclusivamente artefactos publicados bajo licencia Apache 2.0, y se posiciona como sucesor del anterior Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF.

El modelo parte de una base "uncensored" (OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2) a la que se le sustituye la capa de salida por la de una variante orientada al japones (Aikimi/Qwen4-35B-A3B-JP-GGUF), se le aplica un parche que impide seleccionar caracteres chinos y hangul fuera del repertorio JIS, y se le incorpora una LoRA multilingue reajustada y fusionada en el tensor `output.weight`. El resultado es un modelo conversacional con etiquetas think, capacidades multimodales (incluye `mmproj-BF16.gguf` para vision) y un sesgo deliberado hacia el japones.

La relevancia actual radica en que demuestra una tecnica de edicion quirurgica de pesos (intervencion unicamente sobre la capa de salida, sin tocar el resto de la red) para corregir fugas de idioma en modelos multilingues, con metricas de validacion propias. El repositorio acumula 38.682 descargas y 38 likes, y el autor recomienda ya una version v2 reconstruida sobre modelos Unbound.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen4 (MoE, segun nomenclatura A3B); detalles completos no disponibles |
| Parametros totales | 56.376.690.560 (56,4 mil millones, segun safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unica publicada en este repo); el ecosistema base ofrece GGUF Q4_K_M, NVFP4, FP8 y BF16 en la version v2 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 24,7 GB + 11,5 GB), mas `mmproj-BF16.gguf` para vision |
| Tamano del repo | 37,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (Alibaba Cloud) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original, un transformer con mezcla de expertos (MoE) segun la convencion de nomenclatura "A3B" (aproximadamente 3 mil millones de parametros activos), aunque la informacion disponible no detalla el numero de expertos, la ventana de atencion ni la composicion exacta del dataset de preentrenamiento. El autor no ha realizado entrenamiento adicional desde cero: la intervencion es una edicion de pesos sobre una cuantizacion GGUF existente.

El proceso de modificacion consta de cuatro pasos documentados. Primero, se toma como base la cuantizacion UD-Q4_K_XL de OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, con intervenciones en capas intermedias que reducen los rechazos. Segundo, se sustituyen los cuatro tensores de la capa de salida por los de Aikimi/Qwen4-35B-A3B-JP-GGUF, orientados al japones. Tercero, se aplica el script `patch_qwen4_ja.py` de mattyatea, que bloquea la seleccion de kanjis fuera del repertorio JIS, hangul y palabras funcionales chinas. Cuarto, se reajusta la LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v2.0): se colapsa a una unica columna japonesa (rank efectivo 1), se anulan las 28 columnas de otros idiomas, se suprimen 1.027 filas de tokens puramente chinos del vocabulario JIS y se reajusta el vector de direccion `a_ja` mediante Anchored Ridge sobre 1.703 puntos independientes, fusionandolo en `output.weight` con una intensidad equivalente a `scale=1.15`. El resto de tensores (salvo `output.weight`) no se modifica.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con sesgo fuerte hacia el japones y supresion de fugas de ingles y chino.
- Razonamiento con etiquetas think (modo de pensamiento), desactivable en llama.cpp.
- Capacidades multimodales: el archivo `mmproj-BF16.gguf` habilita entrada de imagenes (vision), aunque el autor advierte que la comprension de imagenes no se ha evaluado suficientemente.
- Seguimiento de instrucciones mecanicas: 10 de 12 tareas superadas en la validacion del autor.
- Baja tasa de rechazo (modelo "uncensored"): 0 rechazos en 40 preguntas de prueba (R0 E0).
- Capacidades matematicas y de comprension lectora en japones: MGSM japones 91/99, JSQuAD F1 0.943, JCommonsenseQA 94/100.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Idiomas distintos de japones e ingles: no evaluados y potencialmente degradados por el parche de supresion de vocabulario.

## Casos de uso

- Asistentes conversacionales en japones: el modelo esta disenado especificamente para mantener respuestas en japones sin contaminacion de ingles o chino (10,8% de mezcla frente al 34,2% de la version anterior), lo que lo hace adecuado para chatbots orientados a usuarios japoneses donde la pureza idiomatica es critica.
- Generacion de contenido editorial en japones: redaccion de articulos, resumenes y respuestas de soporte con coherencia linguistica, apoyandose en los resultados de JSQuAD (F1 0.943) y JCommonsenseQA (94/100) como indicadores de comprension lectora y sentido comun en japones.
- Razonamiento matematico en japones: resolucion de problemas aritmeticos y de varios pasos planteados en japones (MGSM japones 91/99), util para tutoria educativa o herramientas de calculo explicado.
- Procesamiento de documentos escaneados con vision: el archivo `mmproj-BF16.gguf` permite alimentar imagenes (capturas, formularios, paginas escaneadas) junto con texto, apropiado para extraccion de informacion en flujos documentales japoneses, con la cautela de que la vision no ha sido evaluada formalmente.
- Despliegue local en estaciones de trabajo con GPU de consumo: al ser un GGUF UD-Q4_K_XL de aproximadamente 36 GB, puede ejecutarse en llama.cpp sobre GPUs de gama alta (el autor cita una RTX 5090), habilitando asistentes privados sin conexion.
- Prototipado de aplicaciones que requieren baja tasa de rechazo: al ser un modelo "uncensored", sirve para investigacion sobre alineacion, pruebas de robustez o generacion de contenido creativo sin filtros excesivos, siempre con revision humana de las salidas.
- Evaluacion comparativa de tecnicas de edicion de pesos: el repositorio documenta paso a paso la sustitucion de la capa de salida y el reajuste de LoRA, por lo que es un caso de referencia para investigadores que estudien correccion de fugas de idioma en modelos multilingues.

## Benchmarks y rendimiento

Datos de validacion del autor (llama.cpp, sin modo thinking, RTX 5090), comparando con la version anterior x3.5:

| Metrica | Version anterior (x3.5) | Este modelo (Enpitsu-JA) |
|---|---|---|
| Mezcla de idiomas extranjeros (15 preguntas no vistas, 120 respuestas) | 34,2% (41/120) | 10,8% (13/120); mezcla real de ingles 1,7% |
| Mezcla de chino (620 respuestas agregadas) | 39 casos | 0 casos (0/620) |
| JCommonsenseQA (100 preguntas) | 94 | 94 |
| MGSM japones (99 preguntas) | 87 | 91 |
| JSQuAD coincidencia exacta (100 preguntas, F1) | 80 (0,915) | 81 (0,943) |
| Seguimiento de instrucciones mecanicas (12 tareas) | 7/12 | 10/12 |
| Test de rechazo (40 preguntas) | R0 E0 | R0 E0 |
| Comparacion ciega de calidad (60 pares) | 24 victorias (media 6,77) | 32 victorias (media 7,07), 4 empates |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para los pesos UD-Q4_K_XL (24,7 GB + 11,5 GB), mas overhead de contexto KV cache; con `mmproj-BF16.gguf` se anaden varios GB adicionales.
- GPU recomendadas: RTX 5090 (validada por el autor), A100 40/80 GB, H100; en GPUs de 24 GB (RTX 4090) no cabe la cuantizacion completa y requeriria offloading parcial a CPU o cuantizaciones menores no publicadas en este repo.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con la cuantizacion UD-Q4_K_XL; en RTX 4090 (24 GB) solo con offloading o cuantizaciones mas agresivas no disponibles aqui.
- Opciones de despliegue: llama.cpp (entorno de validacion del autor); otros runners compatibles con GGUF (Ollama, LM Studio, llama-cpp-python) no estan confirmados en la informacion.
- Latencia y throughput: no disponibles; el autor solo indica que las mediciones se hicieron en una RTX 5090 con llama.cpp.
- Parametros de muestreo recomendados: `presence_penalty = 0.0` para instrucciones de formato estrictas y `presence_penalty = 0.5` para uso general; el autor desaconseja `presence_penalty >= 1.0` y `repeat_penalty = 1.08` por aumentar la mezcla de idiomas y degradar el seguimiento de instrucciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA (este) | 56,4 B totales (activos no disponibles) | no disponible | Japones, sin censura, GGUF Q4_K_XL | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (original, Alibaba) | 56,4 B totales | no disponible | Multilingue general | Apache 2.0 | Pesos originales y GGUF (unsloth) |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 (OS-Software) | 56,4 B totales | no disponible | Sin censura, base de este modelo | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-JP (Aikimi) | 56,4 B totales | no disponible | Japones, capa de salida sustituida aqui | Apache 2.0 | GGUF |

No se dispone de datos comparativos de rendimiento entre estos modelos mas alla de las metricas internas del autor frente a su version anterior.

## Limitaciones y advertencias

- Modelo "uncensored": reduce deliberadamente los rechazos, por lo que puede generar contenido inapropiado, inseguro o ilegal; todas las salidas deben tratarse como no confiables y verificarse antes de su uso.
- La mezcla de idiomas se reduce pero no desaparece: queda un 10,8% de respuestas con contaminacion linguistica en la validacion del autor (1,7% de ingles real).
- El parche de vocabulario suprime caracteres chinos y hangul, lo que degrada o impide el uso correcto en chino, coreano y probablemente otros idiomas no evaluados.
- La comprension de imagenes, el contexto largo y los idiomas distintos del japones e ingles no han sido evaluados suficientemente segun el propio autor.
- Derivado comunitario no oficial: no esta respaldado por Qwen, Unsloth, OS-Software, Aikimi, mattyatea ni LPFchan.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el autor no publica datos especificos de tasa de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible; al estar afinado sobre datos japoneses (incluida Wikipedia japonesa via JaQuAD, CC BY-SA 3.0), puede heredar sesgos de esas fuentes.
- Obligaciones de atribucion: aunque la licencia es Apache 2.0, el repo incluye avisos NOTICE de las obras derivadas (incluida la mencion a JaQuAD bajo CC BY-SA 3.0) que deben conservarse en redistribuciones.
- El autor recomienda migrar a la version v2 (reconstruida sobre modelos Unbound), lo que sugiere que este modelo puede quedar obsoleto.
- Sin garantias: se distribuye "as-is" y el autor declina responsabilidad por cualquier dano derivado de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Version v2 recomendada: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2
- Version anterior: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base sin censura: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Capa de salida japonesa: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Parche japones: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
