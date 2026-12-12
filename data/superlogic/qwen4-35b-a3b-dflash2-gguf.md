# SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF

## Resumen

Qwen4-35B-A3B-Dflash2-GGUF es una distribución de pesos en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.037.607.040 parámetros totales y aproximadamente 3B activos por token (según la nomenclatura A3B). La publica el usuario SuperLogic y deriva de la cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab, reempaquetada en un layout denominado "trunk-40" e incrementada con una cabeza de borrador (draft head) DFlash2 para decodificación especulativa basada en sufijos.

El objetivo del artefacto es habilitar inferencia local de un modelo de 35B con contexto muy largo en hardware de consumo: la model card reporta 110 tok/s en chat y 200 tok/s en edición de código sobre una RTX 4060 Laptop de 8.188 MiB de VRAM, con un contexto medido de 247.855 tokens (80% de una ventana de 307.200) sosteniendo 111,5 tok/s. Es relevante porque demuestra que un MoE de 35B con ventana de 300K puede ejecutarse en 8 GB de VRAM mediante caché de expertos por capa, K/V parcialmente residente y decodificación especulativa.

La advertencia central del autor es que esas cifras de velocidad **no se obtienen con los pesos por sí solos**: requieren el motor Flash2 (fork de Strata) y un conjunto concreto de flags documentados. Los ficheros de la carpeta `standard/` son GGUF convencionales que cargan en llama.cpp o cualquier runtime compatible con Qwen4, pero a velocidad ordinaria. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.037.607.040 (dato real de safetensors) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base; no se detalla el número exacto en la información disponible) |
| Longitud de contexto | 307.200 tokens (300K) en el perfil medido; 524.288 (512K) disponible con `--max-context 524288` |
| Tipos de cuantizacion | IQ3_XXS (trunk, GSQ-RCO); IQ4_NL (tabla de memoria n-gram/PLE, 11,5 GB frente a 40,96 GB en BF16); imatrix |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards en `standard/`); layout propietario `trunk40`, `packs/`, `dflash2/`, `expert-profile` para el motor Flash2 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y activación de aproximadamente 3B por token, lo que reduce el coste computacional por paso frente a un denso del mismo tamaño. Esta distribución no reentrena ni modifica los pesos: según la model card, "the numerics are unchanged", es decir, se trata de una release de layout más drafter, no de una nueva cuantización. El trunk corresponde a la cuantización IQ3_XXS de ISTA-DASLab y el segundo shard contiene la tabla de memoria n-gram/PLE cuantizada a IQ4_NL.

La innovación técnica principal es la decodificación especulativa con una cabeza DFlash2 y un suffix drafter: cuando el modelo edita código que ya ha visto en el contexto, el drafter propone continuaciones basadas en coincidencias de sufijos (n-gramas de 24 tokens, configurables con `QWEN4_SUFFIX_MIN/MAX_MATCH=24`) que el modelo principal verifica. Se complementa con una caché de expertos por capa (`--expert-cache-per-layer`), que eleva la tasa de acierto del 46% al 82%, y con una política de K/V en fp16 con 4.096 celdas residentes en VRAM y el resto en RAM fijada (pinned). El autor documenta también callejones sin salida medidos: K/V en int8 decodifica el doble de lento (37,5 frente a 91,8 tok/s) y `--kv-grow` está desactivado en Windows por falta de VMM.

## Capacidades

- Generación de texto conversacional y prosa, con velocidades reportadas de ~110 tok/s en una RTX 4060 Laptop de 8 GB.
- Edición de código sobre contexto ya visto, con decodificación especulativa por sufijos que alcanza ~200 tok/s en el caso medido (edición real de un HTML de 259 líneas, 2,18x sobre generación desde cero).
- Razonamiento y generación de código en general, heredados del modelo base Qwen4-35B-A3B.
- Contexto largo efectivo: 247.855 tokens medidos con decodificación estable a 111,5 tok/s y sin degradación aparente de la salida (ejemplo de tablero de ajedrez chino generado a esa profundidad).
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- Soporte de tool calling y function calling: **no disponible** en la información proporcionada (los tags no lo mencionan y la model card no lo detalla).
- Capacidades de agente y razonamiento multi-paso: **no disponible** en la información proporcionada.
- Capacidades de visión o audio: **no disponibles**; el pipeline es text-generation.

## Casos de uso

- Edición de código asistida en local sobre repositorios ya cargados en contexto: gracias al suffix drafter, las modificaciones sobre ficheros que el modelo ya ha visto se generan a ~200 tok/s, lo que hace viable un bucle de edición interactivo en un portátil con 8 GB de VRAM.
- Asistente de programación con contexto de proyecto completo: con 300K tokens de ventana se puede cargar un conjunto amplio de ficheros y mantener coherencia entre módulos sin recuperación externa, algo útil para refactorizaciones que cruzan varios archivos.
- Análisis de documentos largos en inglés o chino: informes, contratos o expedientes de hasta ~247K tokens que caben en una sola ventana, con decodificación sostenida por encima de 110 tok/s en hardware de consumo.
- Prototipado e investigación de decodificación especulativa: el repositorio publica los flags, su efecto medido y los callejones sin salida, lo que lo convierte en una base reproducible para estudiar suffix drafting y caché de expertos por capa.
- Despliegue de un MoE de 35B en estaciones de trabajo modestas: la combinación de expertos en RAM (12 GB), K/V parcialmente residente y reserva de VRAM de ~900 MiB permite servir el modelo en una única GPU de 8 GB junto con 32 GB de RAM del sistema.
- Generación de contenido estructurado de gran longitud (por ejemplo, tableros o representaciones gráficas en texto) verificada a 300K de contexto, según el ejemplo del tablero de ajedrez incluido en la model card.
- Evaluación comparativa de runtimes: la carpeta `standard/` permite medir el mismo modelo en llama.cpp u Ollama como línea base frente al motor Flash2, útil para decidir si merece la pena adoptar un runtime especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia, medidos por el autor en el siguiente entorno: RTX 4060 Laptop de 8.188 MiB (sm_89), Ryzen 7 8845H, 32 GB DDR5, Windows 11 (WDDM), driver 621.47, contexto de 307.200 tokens con K/V fp16.

| Metrica | Valor | Condiciones |
|---|---|---|
| Prefill | 1.300+ tok/s | Prompts cortos |
| Prefill | 650 tok/s | Prompt de 247K tokens |
| Chat / prosa | 110 tok/s | 2.529 tokens en 27 s |
| Edición de código | 200 tok/s | Edición real de 259 líneas, 2,18x sobre generación desde cero |
| Contexto 300K | 111,5 tok/s estable | 247.855 tokens activos (80% de 307.200), caché de expertos con 71,6% de acierto |
| Contexto 512K | Disponible | Misma configuración con `--max-context 524288` |
| K/V en int8 (descartado) | 37,5 tok/s frente a 91,8 tok/s | Decodificación 2x más lenta |

## Requisitos de hardware

- VRAM: 8 GB o más en GPU NVIDIA con sm_89 o superior; el perfil medido usa 8.188 MiB con ~900 MiB reservados libres (`--vram-reserve-mib 900`) para evitar paginación de WDDM.
- RAM: 32 GB recomendados; el perfil medido asigna 2,5 GiB de K/V en RAM fijada y 12 GB a expertos (`--ram-experts-gb 12`, 11,3 GiB cubiertos, 0 lecturas de fichero por petición).
- Disco: ~30 GB para los pesos más el shard PLE.
- GPU recomendadas: el autor valida RTX 4060 Laptop; por requisito de sm_89 encajan también RTX 4090, L4, L40S, A100 y H100, aunque no hay cifras publicadas para estas.
- Cabe en GPU de consumo: sí, en tarjetas NVIDIA de 8 GB o más de la generación Ada o posterior; no se documenta soporte para AMD o Apple Silicon.
- Opciones de despliegue: motor Flash2 (fork de Strata, https://github.com/zgsndzq/qwen4-35b-flash2) para las cifras de la model card; llama.cpp u otro runtime compatible con Qwen4 para los shards de `standard/`, con velocidad ordinaria. Ollama se menciona como runtime genérico, sin garantía de las cifras.
- Software: Windows 10/11 o Linux, Python 3.12+, CUDA con `cublas64_12.dll` o wheels cu12/cu13; el zip de release incluye el motor ya compilado.
- Latencia y throughput: los indicados en la tabla de benchmarks; no hay datos para otros tamaños de prompt ni para GPUs distintas de la RTX 4060 Laptop.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo frente a alternativas. La comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-GGUF (esta ficha) | 35B totales, ~3B activos | 307.200 (hasta 524.288) | Apache 2.0 | GGUF + layout Flash2; requiere motor propio para máximas velocidades |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | No disponible en la información proporcionada | Apache 2.0 (heredada) | Pesos originales en safetensors; sin drafter ni optimizaciones de layout |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | No disponible en la información proporcionada | Apache 2.0 (heredada) | GGUF IQ3_XXS estándar; sin DFlash2 ni perfil de expertos |

## Limitaciones y advertencias

- Las velocidades anunciadas (200 tok/s en edición de código, 111 tok/s a 300K) dependen del motor Flash2 y de flags concretos; en llama.cpp, Ollama u otros runtimes se obtiene "velocidad ordinaria", según el propio autor.
- Los ficheros de la raíz (`trunk40`, `packs/`, `dflash2/`, `expert-profile`) no son intercambiables con los shards de `standard/`; usar unos con el runtime equivocado impide cargar el modelo.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otras lenguas, por lo que la calidad fuera de esos idiomas es incierta.
- No hay resultados publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no puede verificarse independientemente la calidad frente al modelo base ni frente a alternativas.
- Las cifras de rendimiento proceden de un único entorno (RTX 4060 Laptop, Windows 11, driver 621.47) y de un solo publicador; no se han replicado de forma independiente.
- El modelo hereda los sesgos y el riesgo de alucinación del modelo base Qwen4-35B-A3B, no evaluados en la información disponible.
- El contexto de 512K se ofrece como opción de configuración, pero solo se ha medido hasta 247.855 tokens; el comportamiento más allá de esa profundidad no está verificado.
- En Windows no está disponible `--kv-grow` (sin VMM) y el K/V en int8 degrada la decodificación a la mitad, lo que restringe las alternativas de configuración.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la cuantización de ISTA-DASLab antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Flash2 (fork de zgsndzq): https://github.com/zgsndzq/qwen4-35b-flash2
- Motor Strata original de Niko1221: https://github.com/Niko1221/Strata
