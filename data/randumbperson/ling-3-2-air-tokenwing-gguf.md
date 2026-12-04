# RandumbPerson/Ling-3.2-Air-Tokenwing-GGUF

## Resumen

Ling-3.2-Air-Tokenwing-GGUF es una cuantización comunitaria en formato GGUF del modelo Ling 3.2 Air, un transformer de tipo mezcla de expertos (MoE) híbrido desarrollado por inclusionAI bajo licencia MIT. El modelo original cuenta con 124.000 millones de parámetros totales y 5.500 millones de parámetros activos por token, distribuidos en 512 expertos enrutados con activación top-8 más un experto compartido, a lo largo de 42 capas (35 con atención lineal KDA y 7 con atención MLA con compuerta). Esta publicación, obra del usuario RandumbPerson, adapta el modelo al motor de inferencia TokenWing con una cuantización uniforme Q4_K y una serie de parches y ajustes orientados a maximizar el rendimiento en GPU de consumo.

La relevancia de esta ficha radica en que el paquete no es una conversión estándar: incorpora un parche de 16 bytes en la cabecera del GGUF que corrige el tipo de rotación posicional (de NEOX a rotación de pares adyacentes), lo que elimina los bucles de repetición que aparecían a partir de 5.000-15.000 tokens de contexto. Además, fuerza que todos los tensores de expertos (ffn_gate_exps, ffn_up_exps, ffn_down_exps) sean Q4_K uniformes, condición necesaria para que el pool de expertos en VRAM de TokenWing permanezca activo. Sin esta uniformidad, el rendimiento de decodificación cae de unos 30 tok/s a unos 4 tok/s.

El resultado medido en una RTX 5060 Ti de 16 GB es de aproximadamente 30,77 tok/s en decodificación y 21-23 tok/s en procesamiento de prompt, con un 68% de aciertos en el pool de expertos en VRAM. El repositorio ocupa 72,6 GB e incluye ficheros sidecar externos (corrección, lista de expertos en VRAM, semilla de uso y orden de capas) que deben mantenerse junto al GGUF principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (35 capas KDA de atención lineal + 7 capas MLA con compuerta) |
| Parametros totales | 127.486.405.600 (≈124B según model card) |
| Parametros activos | ≈5.5B por token |
| Longitud de contexto | 4.096 tokens por defecto en el preset; ampliable (parche de bucle verificado con prompt de 21k tokens) |
| Tipos de cuantizacion | Q4_K uniforme (gate, up y down de expertos en Q4_K); cuantización mixta estándar Q4_K_M desaconsejada |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base); licencia del repo GGUF no disponible |
| Formato de pesos | GGUF (TokenWing) con sidecars externos: `*.correction.bin`, `*.vram-experts.json`, `*.usage*.json`, `*.layer-order.json` |

## Arquitectura y entrenamiento

El modelo base Ling 3.2 Air es un MoE híbrido con 42 capas: 35 emplean KDA (atención lineal, presumiblemente una variante de atención con decaimiento o kernelizado) y 7 emplean MLA (Multi-head Latent Attention) con compuerta. El enrutamiento activa 8 expertos de los 512 disponibles más 1 experto compartido, lo que da los 5.500 millones de parámetros activos sobre un total de 124.000 millones. Esta relación de activación (≈4,4%) es la que permite que un modelo de este tamaño se ejecute en hardware de consumo cuando se combina con una estrategia de offloading selectivo de expertos a VRAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El paquete TokenWing no modifica los pesos del modelo base: solo altera la cabecera GGUF (parámetro `rope.dimension_sections` cambiado de `[8,12,12,0]` a `[0,0,0,0]`) y reorganiza los tensores de expertos en una cuantización uniforme. La innovación técnica destacable de esta publicación es precisamente ese parche de 16 bytes, que corrige el path de rotación posicional para que el motor use rotación de pares adyacentes (NORM, solo texto) en lugar de NEOX, eliminando los bucles de repetición en contextos largos sin necesidad de recompilar el motor.

## Capacidades

- Generación de texto conversacional multi-turno, con parada natural verificada en prompts de hasta 21.000 tokens tras el parche de rotación.
- Razonamiento y respuesta a instrucciones en formato chat (el repo está etiquetado como conversacional).
- Soporte de API compatible con endpoints (etiqueta `endpoints_compatible`), lo que permite servirlo como servidor HTTP con parámetros de muestreo por defecto.
- Muestreo configurable por petición: los valores enviados en la API sobrescriben los del servidor (`--temp 1.0 --top-k 20 --top-p 0.95 --min-p 0`).
- Capacidades multilingües: no disponible (no se especifican idiomas en la información).
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Capacidades de agente multi-paso: no disponible.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 16 GB de VRAM (RTX 5060 Ti) y el preset `run-optimized.cmd`, el modelo sostiene conversaciones multi-turno a ~30 tok/s de decodificación, suficiente para uso interactivo sin latencia perceptible.
- Despliegue en estación de trabajo con una sola GPU: el offloading selectivo de 3 capas MoE completas a VRAM (68% de aciertos en el pool de expertos) permite ejecutar un modelo de 124B totales en hardware que no podría albergarlo entero, manteniendo un throughput de prompt de 21-23 tok/s.
- Procesamiento de documentos largos: tras el parche de rotación, el modelo maneja contextos de 21.000 tokens sin bucles de repetición, lo que lo hace apto para resumir o extraer información de contratos, informes o hilos de correo extensos (elevando `-c` por encima de 4096, con la contrapartida de menos VRAM para el pool de expertos).
- Servicio de API interno: la etiqueta `endpoints_compatible` y el servidor con parámetros de muestreo por defecto permiten exponer el modelo como endpoint HTTP para integrarlo en aplicaciones internas de chat o generación de texto.
- Experimentación e investigación sobre MoE con offloading: el paquete documenta con mediciones concretas (4,06 → 14,13 → 28,91 → 30,77 tok/s) el impacto de cada optimización, lo que lo convierte en una referencia práctica para estudiar estrategias de streaming de expertos entre CPU, VRAM y SSD.
- Evaluación comparativa de cuantizaciones: la comparación entre Q4_K_M mixta (pool desactivado, ~4 tok/s) y Q4_K uniforme (pool activo, ~30 tok/s) sirve como caso de estudio de cómo la uniformidad de tipos en tensores de expertos condiciona el rendimiento en motores con pool de VRAM.
- Generación de texto por lotes en local: para tareas de redacción, reescritura o clasificación no interactiva donde el throughput de prompt (21-23 tok/s) y la ventana de 4k por defecto sean suficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad de inferencia sobre RTX 5060 Ti de 16 GB con respuestas de 1.300 tokens y 3 pares alternos:

| Configuracion | Decodificacion (tok/s) | Aciertos VRAM | Notas |
|---|---|---|---|
| Q4_K_M mixta estándar (pool desactivado) | 4,06 | 0% | Referencia base |
| Q4_K uniforme, flags mínimos | 14,13 | 35% | — |
| + preset de producción completo | 28,91 | 56,9% | — |
| + 3 capas MoE completas (final) | 30,77 | 68% | Espera SSD +2,9%, prompt sin cambios |
| 0 capas completas | +6,6% decodificación | — | Espera SSD +45% |
| 2 capas completas | +12,9% decodificación | — | Prompt −6,7% |

Throughput de prompt medido: 21-23 tok/s. El preset de producción incluye `--moe-stream-vram-follow 1`, `--moe-stream-vram-parallel 1`, `--moe-stream-vram-copyback 1`, `--moe-stream-gpu-waves 512`, `--moe-stream-plan 1`, `--moe-stream-lookahead 2`, `--moe-stream-cpu-iqk 8`, `--moe-stream-cpu-x4 1`, cinco variables de entorno `GGML_CUDA_*` y `--moe-stream-gpu-layers 3`.

## Requisitos de hardware

- VRAM estimada: 16 GB es el mínimo práctico documentado (RTX 5060 Ti 16 GB con 68% de aciertos en el pool de expertos y 3 capas MoE residentes). Con menos VRAM el pool de expertos se reduce y la decodificación cae hacia los ~14 tok/s del modo mínimo.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida oficial); por capacidad, cualquier GPU con 16 GB o más (RTX 4080/4090, RTX 5070 Ti, A100, H100) debería permitir pools de expertos mayores y más capas residentes, aunque no hay mediciones publicadas para esas tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con el preset TokenWing; no cabe entero en VRAM (72,6 GB de repo), por lo que el streaming de expertos desde CPU/SSD es obligatorio.
- Almacenamiento: el GGUF principal más los sidecars requieren espacio para 72,6 GB; se recomienda SSD por la dependencia del streaming de expertos (la espera de SSD varía entre +2,9% y +45% según las capas residentes).
- Opciones de despliegue: motor TokenWing con `run-optimized.cmd` (preset documentado); motores estilo llama.cpp compatibles con GGUF, teniendo en cuenta que el parche de cabecera está pensado para que estos motores tomen el path NORM. No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp estándar sin verificación.
- Latencia y throughput: ~30,77 tok/s de decodificación y 21-23 tok/s de prompt en RTX 5060 Ti 16 GB con el preset final.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling 3.2 Air (TokenWing GGUF, esta ficha) | 124B / 5,5B | 4k por defecto, verificado a 21k | ~30,8 tok/s decodificación en RTX 5060 Ti 16 GB | MIT (base); GGUF no disponible | Hugging Face (608 descargas) |
| Ling 3.0 Flash | no disponible | no disponible | Referencia de comparación citada por el autor (~28-31 tok/s) | no disponible | no disponible |
| Ling 3.2 Air (conversión GGUF estándar Q4_K_M) | 124B / 5,5B | limitado por bucles de repetición a partir de 5-15k | ~4 tok/s decodificación (pool desactivado) | MIT (base) | conversiones comunitarias |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La conversión estándar Q4_K_M mezcla Q4_K en gate con Q6_K en up, lo que desactiva el pool de expertos en VRAM de TokenWing y hunde la decodificación a ~4 tok/s; es imprescindible usar el fichero uniforme Q4_K de este repo.
- El parche de cabecera (offset 2507) es específico de este GGUF: sustituirlo por una conversión estándar reintroduce los bucles de repetición a partir de 5.000-15.000 tokens de contexto.
- Los ficheros sidecar (`*.correction.bin`, `*.vram-experts.json`, `*.usage*.json`, `*.layer-order.json`) deben permanecer junto al GGUF; su ausencia o desincronización puede degradar el rendimiento o el comportamiento.
- Aumentar `-c` por encima de 4096 consume VRAM de KV cache y reduce el espacio disponible para el pool de expertos, con la consiguiente caída de throughput.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de calidad; al ser una cuantización Q4_K, cabe esperar una degradación de calidad frente a los pesos originales en precisión completa, no cuantificada en la información disponible.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- Licencia del repositorio GGUF no especificada; la licencia MIT del modelo base permite uso comercial, pero conviene verificar los términos de los sidecars y del motor TokenWing antes de desplegar en producción.
- El rendimiento medido corresponde a una única configuración hardware (RTX 5060 Ti 16 GB); no hay datos para otras GPU ni para despliegues multi-GPU.
- No se documentan capacidades de tool calling, agentes, visión ni modo thinking; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RandumbPerson/Ling-3.2-Air-Tokenwing-GGUF
- Modelo base Ling 3.2 Air (inclusionAI): no disponible en la información proporcionada
- Paper, blog o repositorio del modelo base: no disponible en la información proporcionada
- Documentación del motor TokenWing: no disponible en la información proporcionada
- Demo o espacio de prueba: no disponible en la información proporcionada
