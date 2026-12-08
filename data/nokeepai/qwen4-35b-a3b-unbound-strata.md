# nokeepai/Qwen4-35B-A3B-Unbound-Strata

## Resumen

Qwen4-35B-A3B-Unbound-Strata es un paquete de cuantización nativa en formato `.strata` v1.2 del modelo `nokeepai/Qwen4-35B-A3B-Unbound`, un derivado "abliterated" (sin capa de seguridad) del Qwen4-35B-A3B de Alibaba. Lo publica el colectivo nokeep labs y su objetivo es hacer desplegable un modelo MoE de gran tamano en GPUs de consumo, desde 6 GB de VRAM en adelante mediante streaming, hasta 32 GB para la variante de mayor calidad.

La relevancia practica esta en el empaquetado: tres niveles de cuantizacion (`Compact` de 11,49 GB, `Balanced` de 22,64 GB y `Ultra` de 28,08 GB), una torre de vision independiente de 0,89 GB, tablas de lookup PLE en GGUF que residen en RAM del sistema y un drafter de decodificacion especulativa MTP de 0,38 GB. Todo ello para ejecutarse con el motor Strata (`strata-q4-lite`), no con llama.cpp ni vLLM.

El modelo base declara 35B de parametros en su nombre, pero los pesos safetensors reales del repositorio suman 20.480.395.008 parametros (20,48B), lo que sugiere que la cifra "35B" del nombre comercial corresponde a parametros totales del MoE original y no a los efectivamente almacenados en este checkpoint. Conviene tratar esa discrepancia con cautela. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision y capa MTP para decodificacion especulativa |
| Parametros totales | 20.480.395.008 (segun safetensors del repo); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del nombre; no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de arranque (`--max-ctx 65536`); maximo nativo no confirmado |
| Tipos de cuantizacion | `.strata` v1.2 en tres niveles: Compact (S2_E8P/S1.5/S3_K/S4_K), Balanced (S4_K/S5_K/S6_K), Ultra (S6_K/S8_K); PLE en Q4 y Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (packs de cuantizacion), `.gguf` (tablas PLE), safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) al que se le ha practicado una ablacion de la capa de rechazo ("abliterated"), de modo que responde a instrucciones que el Qwen4-35B-A3B original declina. La variante Strata no reentrena nada: es una cuantizacion del checkpoint BF16 verificado con MTP `1207`. El pack incorpora el tronco S1 rotado con FWHT-128, los 40x256 expertos enrutados S4 con suavizado por canal `sq_xd_dn`, la tabla PLE intacta en Q4 o Q8_0 y la torre de vision sin tocar.

La innovacion tecnica principal es el uso de una capa MTP (multi-token prediction) como drafter especulativo, transplantada del MTP `1207` de Qwen. Segun la verificacion en una NVIDIA L4 con `strata-q4-lite-0.1.76`, el modo `--spec 2` eleva el throughput de 63,5 a 80,3 tok/s (factor 1,26x) con 2,07 tokens por ronda y tasas de aceptacion del 66,7% en el primer paso y del 60,0% en el segundo, manteniendo coincidencia exacta con la generacion greedy sin especulacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 65.536 tokens en la configuracion de ejemplo.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de vision `Vision.strata` de 0,89 GB.
- Decodificacion especulativa con MTP para acelerar la generacion en un solo stream.
- Modo sin censura: sigue instrucciones que el modelo original rechaza, sin capa de seguridad reincorporada.
- Orientacion a roleplay y conversacion creativa, segun los tags del autor.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado y desbloqueado para personajes y conversaciones largas; los 65.536 tokens de contexto permiten mantener historiales extensos sin truncar.
- Despliegue en estaciones de trabajo con GPU de 24 GB: el pack `Balanced` (22,64 GB) entra en una RTX 3090 o 4090 y ofrece la relacion calidad/espacio recomendada por el autor.
- Prototipado en portatiles con GPU de 12 GB: el pack `Compact` (11,49 GB) mas la tabla PLE Q4 en RAM del sistema permite ejecutar el modelo completo con streaming desde 6 GB de VRAM.
- Generacion acelerada en un solo stream: el drafter MTP de 0,38 GB aporta un 1,26x de throughput verificado en L4, util para asistentes interactivos donde la latencia importa.
- Analisis de imagenes con descripcion textual: la torre de vision separada permite cargar el modelo de texto sin vision y activarla solo cuando se necesita, ahorrando VRAM.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capa de rechazo y para construir clasificadores o filtros de moderacion externos.
- Experimentacion con cuantizacion nativa: util para comparar la perdida de calidad entre los tres niveles `.strata` y frente a las variantes GGUF, FP8, Basalt y MLX del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El unico dato de rendimiento medido es la verificacion en NVIDIA L4 con `strata-q4-lite-0.1.76`:

| Metrica | Sin especulacion | Con MTP `--spec 2` |
|---|---|---|
| Throughput (tok/s) | 63,5 | 80,3 (1,26x) |
| Tokens por ronda | 1 | 2,07 |
| Aceptacion paso 1 | no aplica | 66,7% |
| Aceptacion paso 2 | no aplica | 60,0% |
| Coincidencia greedy | referencia | exacta (lossless) |

## Requisitos de hardware

- VRAM para inferencia: 6-12 GB con `Compact` y streaming; 24 GB con `Balanced`; 32 GB o mas con `Ultra`.
- RAM del sistema: 16-32 GB con la tabla PLE Q4 (11,52 GB); 32-64 GB o mas con la PLE Q8_0 (21,76 GB).
- GPU recomendadas: NVIDIA L4, A10G, RTX 3090 y RTX 4090 para `Balanced`; RTX 5090, RTX PRO 6000 o tarjetas de 48 GB o mas para `Ultra`; cualquier GPU CUDA o ROCm para el drafter MTP.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 y 5090 con el pack adecuado; en GPUs de 12 GB con `Compact`.
- Apple Silicon: Macs con 16 GB o mas de RAM unificada para `Compact`; 32 GB o mas para `Balanced`; 48 GB o mas para `Ultra`.
- Opciones de despliegue: motor Strata (`strata-q4-lite` en CUDA y ROCm, o la aplicacion Strata); para otras rutas existen los repos hermanos en GGUF (llama.cpp, LM Studio, Ollama), FP8 (vLLM, SGLang), Basalt (Blackwell) y MLX (Apple Silicon).
- Latencia y throughput: 80,3 tok/s con especulacion en una L4 con el pack `Compact` y PLE Q4; no hay datos para el resto de combinaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Strata | 20,48B (safetensors reales) | 65.536 en ejemplo | `.strata` / Strata | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-Unbound (BF16) | 20,48B | No disponible | safetensors / vLLM, SGLang, Transformers | Apache 2.0 | Hugging Face, requiere 96 GB+ de VRAM |
| Qwen4-35B-A3B-Unbound-FP8 | No disponible | No disponible | FP8 block-128 / vLLM, SGLang | Apache 2.0 | Hugging Face, H100, 2x48 GB, RTX 5090, L40S |
| Qwen4-35B-A3B-Unbound-GGUF | No disponible | No disponible | GGUF / llama.cpp, Ollama, LM Studio | Apache 2.0 | Hugging Face |

Las cuatro variantes comparten pesos base y licencia; la diferencia esta en el motor de inferencia y el consumo de VRAM. No se dispone de datos de benchmarks que permitan comparar calidad frente a modelos de otros autores.

## Limitaciones y advertencias

- Modelo abliterated: acepta instrucciones daninas que el Qwen4 original rechaza y no incorpora capa de seguridad. El propio autor advierte de no desplegarlo directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede inventar hechos, especialmente en contextos largos.
- Discrepancia de parametros: el nombre indica 35B-A3B pero los safetensors suman 20,48B; conviene verificar el conteo real antes de planificar recursos.
- Ecosistema cerrado: los packs `.strata` solo se ejecutan con el motor Strata (`strata-q4-lite` 0.2.26 o superior); no son compatibles con llama.cpp, vLLM ni Ollama.
- Dependencia de la tabla PLE: sin el fichero PLE Q4 o Q8_0 en RAM del sistema el modelo no funciona; esto anade 11,52 o 21,76 GB de requisito de memoria no reflejados en la VRAM.
- Idiomas soportados no documentados: no hay lista oficial de lenguas, por lo que el rendimiento fuera del ingles y el chino es incierto.
- Sin benchmarks de calidad publicados: no se puede comparar su rendimiento real frente a alternativas del mismo tamano.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria del empaquetado.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Basalt (Blackwell): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX 8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA y kit de reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Motor Strata (repositorio): https://github.com/Niko1221/Strata
- Aplicacion Strata (ultima release): https://github.com/Niko1221/Strata/releases/latest
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
