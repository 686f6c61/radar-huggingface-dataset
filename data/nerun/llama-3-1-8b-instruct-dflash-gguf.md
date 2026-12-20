# nerun/Llama-3.1-8B-Instruct-DFlash-GGUF

## Resumen

`nerun/Llama-3.1-8B-Instruct-DFlash-GGUF` es el repositorio de cuantizaciones GGUF del modelo borrador (draft) `z-lab/LLaMA3.1-8B-Instruct-DFlash-UltraChat`, un modelo de decodificacion especulativa basado en difusion disenado para acelerar la inferencia de Llama 3.1 8B Instruct en llama.cpp. No es un modelo generativo autonomo: se carga junto a un modelo objetivo (por ejemplo, `bartowski/Meta-Llama-3.1-8B-Instruct-GGUF`) mediante el parametro `--spec-type draft-dflash` para proponer tokens que el modelo principal verifica en bloque.

El modelo base emplea una arquitectura de diffusion language model, una variante que genera tokens mediante pasos de denoising en lugar de autoregresion pura, lo que permite proponer varios tokens por paso y reducir el numero de evaluaciones del modelo objetivo. El repositorio ofrece 15 niveles de cuantizacion, desde Q2_K (373 MiB) hasta BF16 (2007,7 MiB), lo que facilita su despliegue en GPUs de consumo.

Su relevancia practica radica en el ahorro medido: en la configuracion de referencia (AMD RX 6600M de 8 GB, IQ4_XS), el autor reporta un incremento de velocidad de hasta 1,92x con `--spec-draft-n-max 3` (82,99 t/s frente a 43,13 t/s sin draft), con una tasa de aceptacion de 0,74. El proyecto esta bajo licencia MIT y su uso requiere una compilacion de llama.cpp con soporte DFlash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion language model (draft model para decodificacion especulativa DFlash), segun tags del repo |
| Parametros totales | 1.048.626.432 (~1,05 B, segun metadatos del Hub para los pesos del draft) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el autor prueba con `-c 16384`) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.1) |
| Licencia | MIT |
| Formato de pesos | GGUF (weighted/imatrix) |
| Modelo base | z-lab/LLaMA3.1-8B-Instruct-DFlash-UltraChat |
| Repositorio | 10,9 GB en total (todas las cuantizaciones) |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es un draft model de decodificacion especulativa con enfoque de difusion (tags `dflash`, `speculative-decoding`, `diffusion-language-model`, `flash-decoding`). En lugar de generar tokens secuencialmente, propone una secuencia de tokens candidatos que el modelo objetivo (Llama 3.1 8B Instruct) valida en una sola pasada. El repositorio no documenta el proceso de entrenamiento, el numero de tokens ni la composicion del dataset del modelo base; el autor deriva estos pesos de `z-lab/LLaMA3.1-8B-Instruct-DFlash-UltraChat` y solo aporta las cuantizaciones GGUF ponderadas con imatrix.

La innovacion tecnica destacable es el soporte de `--spec-type draft-dflash` en llama.cpp, que integra el drafter en el servidor de inferencia y permite configurar el numero maximo de tokens propuestos por paso (`--spec-draft-n-max`, con maximo documentado de 9). El autor indica que el draft y el modelo objetivo pueden usar cuantizaciones distintas, siempre que haya VRAM suficiente para cargar ambos. El rendimiento optimo depende del backend y del hardware: en su prueba con Vulkan, el rendimiento se degrada a partir de n-max 8 porque el backend cambia a un kernel mas lento cuando el lote supera los 8 tokens.

## Capacidades

- Aceleracion de inferencia de Llama 3.1 8B Instruct mediante decodificacion especulativa con draft DFlash.
- Generacion de tokens candidatos por difusion, con hasta 9 tokens propuestos por paso (`--spec-draft-n-max 9`).
- Compatibilidad con cuantizaciones GGUF arbitrarias del modelo objetivo (por ejemplo, las de bartowski).
- Integracion con `llama-server` y el endpoint compatible con OpenAI (`/v1/chat/completions`).
- Soporte de contextos largos en la practica: el autor ejecuta con `-c 16384` y cache KV cuantizada (`-ctk q8_0 -ctv q8_0`).
- No es un modelo para uso autonomo: no genera respuestas por si mismo, solo acelera al modelo objetivo.
- Capacidades multilingues, tool calling, agentes o vision: no disponibles en la informacion proporcionada (dependen del modelo objetivo Llama 3.1 8B Instruct).

## Casos de uso

- Servidor de chat compatible con OpenAI: desplegar `llama-server` con Llama 3.1 8B Instruct como modelo objetivo y este repositorio como draft para servir un endpoint `/v1/chat/completions` con latencia reducida en aplicaciones conversacionales.
- Generacion de codigo en produccion: el autor mide el rendimiento con un prompt de generacion de una funcion Python para parsear INI sin `configparser`; el modelo acelera tareas de generacion de codigo de 512 tokens con temperatura 0.
- Asistentes en tiempo real con GPU de consumo: en una RX 6600M de 8 GB se alcanzan 82,99 t/s con n-max 3, suficiente para interfaces de chat interactivas en local.
- Reduccion de coste en inferencia por lotes: al aumentar el throughput entre 1,4x y 1,92x segun n-max, se reduce el tiempo de GPU por peticion en pipelines de generacion masiva de texto.
- Evaluacion de configuraciones de decodificacion especulativa: el repositorio incluye un script de benchmark reproducible (10 ejecuciones con semilla fija y calculo de media, desviacion estandar y tasa de aceptacion) util para comparar configuraciones de n-max y cuantizacion.
- Despliegue en entornos con VRAM limitada: las cuantizaciones desde Q2_K (373 MiB) hasta Q4_K_M (597 MiB) permiten cargar el draft junto al modelo objetivo en GPUs de 8 GB o menos, usando cache KV cuantizada si hace falta.
- Experimentacion con diffusion language models: el repositorio sirve como punto de entrada para probar drafters basados en difusion dentro de llama.cpp sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

El autor publica un benchmark de velocidad de inferencia (no de calidad) con el modelo objetivo `bartowski/Meta-Llama-3.1-8B-Instruct-GGUF` en IQ4_XS y el draft en IQ4_XS, con `-c 16384 -ctk q8_0 -ctv q8_0`. Hardware: AMD Ryzen 5-5500, 32 GB DDR4-3200, AMD RX 6600M 8 GB VRAM. Prompt: "Write a Python function that parses an INI file without configparser", `max_tokens` 512, `seed` 42, temperatura 0, 10 ejecuciones.

| n-max | Media (t/s) ± desv. tipica | Aceptacion | Speedup |
|---|---|---|---|
| sin draft | 43,13 ± 0,32 | — | 1,00x |
| 1 | 60,25 ± 0,21 | 0,90 | 1,40x |
| 2 | 76,63 ± 0,96 | 0,80 | 1,78x |
| 3 | 82,99 ± 1,06 | 0,74 | 1,92x |
| 4 | 79,06 ± 0,96 | 0,64 | 1,83x |
| 5 | 77,22 ± 1,07 | 0,56 | 1,79x |
| 6 | 75,59 ± 1,04 | 0,52 | 1,75x |
| 7 | 73,51 ± 1,02 | 0,49 | 1,70x |
| 8 | 42,41 ± 0,14 | 0,41 | 0,98x |
| 9 | 42,48 ± 0,13 | 0,36 | 0,98x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte de que los resultados varian segun hardware y parametros y recomienda probar varias configuraciones.

## Requisitos de hardware

- VRAM del draft: entre ~391 MB (Q2_K) y ~2105 MB (BF16); Q4_K_M ocupa ~626 MB y Q8_0 ~1122 MB.
- VRAM total: debe sumarse la del modelo objetivo Llama 3.1 8B Instruct (en IQ4_XS, aproximadamente 4,5-5 GB) mas la del draft mas la cache KV. El autor usa `-c 16384 -ctk q8_0 -ctv q8_0` para no agotar la VRAM con valores altos de n-max.
- GPU probada: AMD RX 6600M de 8 GB con backend Vulkan, donde se obtienen los 82,99 t/s del benchmark.
- Cabe en GPU de consumo: si, con cuantizaciones Q4 o inferiores del modelo objetivo y del draft; el ejemplo del autor cabe en 8 GB con cache KV cuantizada.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo documenta la RX 6600M. Por el perfil de consumo de VRAM, tarjetas de 8 GB o mas son el minimo practico.
- Opciones de despliegue: llama.cpp (`llama-server`) con compilacion que incluya soporte DFlash (`--spec-type draft-dflash`). No se mencionan vLLM, Ollama ni TGI.
- Comando de referencia: `llama-server -hf bartowski/Meta-Llama-3.1-8B-Instruct-GGUF:<QUANT> -hfd nerun/Llama-3.1-8B-Instruct-DFlash-GGUF:<QUANT> --spec-type draft-dflash --spec-draft-n-max 3 --temp 0.6 --top-p 0.9 --top-k 0 --min-p 0 -ngl all -fa on -np 1`.
- Latencia y throughput: 82,99 t/s de media con n-max 3 en la configuracion indicada; el rendimiento cae a ~42 t/s (nivel sin draft) con n-max 8 y 9 por un cambio de kernel en el backend Vulkan.
- Nota de compatibilidad: el draft y el objetivo pueden usar cuantizaciones distintas, pero ambos se cargan en VRAM.

## Comparativa con modelos similares

No se dispone de datos de otros drafters DFlash ni de modelos equivalentes en la informacion proporcionada. La comparacion se limita a la configuracion sin draft del mismo modelo objetivo:

| Configuracion | Modelo objetivo | Draft | Throughput (t/s) | Speedup | Licencia |
|---|---|---|---|---|---|
| Sin decodificacion especulativa | Llama 3.1 8B Instruct (IQ4_XS) | — | 43,13 | 1,00x | Llama 3.1 Community License (objetivo) |
| DFlash n-max 3 | Llama 3.1 8B Instruct (IQ4_XS) | Este repo (IQ4_XS) | 82,99 | 1,92x | MIT (draft) |
| DFlash n-max 7 | Llama 3.1 8B Instruct (IQ4_XS) | Este repo (IQ4_XS) | 73,51 | 1,70x | MIT (draft) |

Otros mecanismos de aceleracion (draft models autoregresivos, decodificacion especulativa clasica en llama.cpp) no estan documentados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo compatible y una compilacion de llama.cpp con soporte DFlash, no produce respuestas utiles.
- La ganancia de velocidad depende fuertemente del hardware y del backend; en Vulkan, n-max 8 y 9 anulan la mejora por un cambio de kernel.
- La tasa de aceptacion cae al aumentar n-max (de 0,90 en n-max 1 a 0,36 en n-max 9), por lo que valores altos no implican mayor velocidad.
- El benchmark publicado usa un unico prompt, temperatura 0 y un solo modelo objetivo; no hay datos de calidad ni de generalizacion a otras tareas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del draft; estas propiedades dependen del modelo objetivo.
- La licencia MIT del draft no exime de cumplir la licencia del modelo objetivo Llama 3.1 (Llama 3.1 Community License) en uso comercial.
- El repositorio no documenta el proceso de entrenamiento del modelo base ni sus datos, lo que limita la evaluacion de riesgos.
- La fecha de creacion del repositorio en el Hub es 2026-12-20, posterior a la fecha actual; conviene verificar la disponibilidad y el estado del proyecto antes de integrarlo en produccion.
- El tag `qwen` aparece en los metadatos del repo sin explicacion en la model card; no debe interpretarse como que el modelo derive de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/Llama-3.1-8B-Instruct-DFlash-GGUF
- Modelo base (draft original): https://huggingface.co/z-lab/LLaMA3.1-8B-Instruct-DFlash-UltraChat
- Modelo objetivo recomendado (GGUF): https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF
- Lista de cuantizaciones de Llama 3.1 8B Instruct: https://huggingface.co/models?other=base_model:quantized:meta-llama%2FLlama-3.1-8B-Instruct&sort=downloads
