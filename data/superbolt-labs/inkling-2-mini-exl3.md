# superbolt-labs/Inkling-2-Mini-EXL3

## Resumen

Inkling-2-Mini-EXL3 es una cuantización EXL3-SC (cuantización con sensibilidad KL por tensor) del modelo multimodal `thinkingmachines/Inkling-2-Mini` de Thinking Machines Lab, publicada por SuperBolt Labs bajo licencia Apache 2.0. El modelo base tiene 7.142.714.704 parámetros (aproximadamente 7,1 mil millones) y está orientado a tareas de imagen-texto-a-texto (`image-text-to-text`) y conversación, por lo que combina comprensión visual con generación de texto.

La relevancia de esta versión radica en que comprime el modelo base (47,64 GiB en BF16) hasta cinco presupuestos de bits distintos que van de 4,00 bpw (12,39 GiB de pesos) a 2,00 bpw (6,55 GiB), permitiendo su despliegue en GPUs de consumo como RTX 3090 o RTX 5090 con velocidades de decodificación medidas de entre 105 y 132 tokens por segundo. La familia de cuantizaciones está verificada mediante métricas de divergencia KL (KLD) frente a la referencia BF16, con una frontera de calidad documentada por el autor.

El modelo base emplea una arquitectura híbrida de atención con 8 capas de atención completa global y 40 capas de ventana deslizante con ventana de 1024 tokens, lo que reduce el coste de la caché KV a 17,00 KiB por token en Q8_0. La ventana de contexto nativa es de 1M tokens para una sola petición, y el paquete de cuantizaciones está diseñado para su uso con ExLlamaV3, TabbyAPI, vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 8 capas de atención completa global + 40 capas de atención de ventana deslizante (w=1024) |
| Parametros totales | 7.142.714.704 (aprox. 7,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens en una sola petición (capacidad de caché KV combinada superior en streams concurrentes) |
| Tipos de cuantizacion | EXL3-SC en 5 presupuestos: 4,00 bpw (`main`), 3,50 bpw, 3,00 bpw, 2,50 bpw y 2,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

Datos adicionales del repositorio: tamaño del repo de 55,8 GB, librería `exllamav3`, 58 descargas y 1 like en el momento de la consulta. La cuantización en `main` (4,0 bpw) ocupa 12,39 GiB de pesos y requiere una GPU de al menos 16 GiB; la variante de 2,0 bpw ocupa 6,55 GiB y puede ejecutarse en GPUs de 8 GiB.

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido con 8 capas de atención completa global y 40 capas de atención de ventana deslizante limitada a 1024 tokens. Esta combinación permite mantener un contexto efectivo de hasta 1M tokens en una única petición mientras limita el crecimiento de la caché KV: 17,00 KiB por token en Q8_0, 32,00 KiB por token en BF16 y 9,00 KiB por token en Q4_0. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo procesa entradas multimodales (imagen y texto) y genera texto.

El proceso de cuantización empleado por SuperBolt Labs es EXL3-SC, basado en LDLQ con sensibilidad KL por tensor: se mide la sensibilidad mediante `sc_trace`, se mide con `sc_measure --shaped` y se optimiza con `sc_optimize --alpha 2.0`. Las cuantizaciones están verificadas frente a una referencia BF16 de 47,64 GiB con perplejidad en dominio de 1,7457, perplejidad en WikiText-2 de 6,3201 y suelo de ruido KLD de 0,00195. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multimodal (imagen-texto-a-texto) y comprensión visual de documentos, capturas, fotografías y diagramas.
- Conversaciones multi-turno con contexto largo, gracias a la ventana nativa de 1M tokens.
- Procesamiento de texto de entrada con mezcla de contenido visual y textual en una misma petición.
- Despliegue optimizado para inferencia de baja huella de memoria (6,55–12,39 GiB de pesos según cuantización), con viabilidad en consumidores.
- Ejecución en ExLlamaV3 y TabbyAPI, además de plugins de vLLM y SGLang indicados por el autor.
- Soporte de cuantización de caché KV en Q8_0, Q4_0 y FP8 (mediante `--kv-cache-dtype` en vLLM y SGLang).
- Capacidades de razonamiento y agentes no documentadas explícitamente en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones con 1M tokens de contexto y recibir capturas de pantalla o fotos de productos del cliente, lo que hace viable la resolución de dudas combinando imagen y texto sin truncar el historial.
- Análisis de documentos escaneados: procesamiento de facturas, contratos o informes con OCR implícito y resumen en texto, con la ventaja de caber en una RTX 3090 (16 GiB) en la variante de 2,0 bpw (6,55 GiB de pesos y 15,9 GiB libres para caché KV).
- Asistentes conversacionales en producción con TabbyAPI: la cuantización EXL3 reduce la VRAM frente a BF16 (de 47,64 GiB a 12,39 GiB en `main`), lo que permite sustituir modelos más pequeños con mayor capacidad visual.
- Automatización de QA visual: integración en pipelines que evaluan interfaces de usuario o maquetas a partir de capturas, con decodificación medida de 120–132 tok/s en RTX 5090.
- Procesamiento de vídeo y galerías de imágenes: análisis de lotes de imágenes con una única instancia, usando la caché KV en Q4_0 (9,00 KiB/tok) para maximizar el número de streams concurrentes en GPUs de 12–24 GiB.
- Evaluación de agentes visuales y prototipos de investigación: despliegue en vLLM o SGLang con `--kv-cache-dtype fp8_e4m3` para pruebas a escala con un modelo cuantizado verificado por KLD frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. El autor sí publica métricas de calidad de cuantización (KLD frente a BF16) y de throughput en RTX 5090:

| Rama HF | VRAM de pesos | KLD en dominio | KLD WikiText-2 | Decode RTX 5090 (4K / 32K) | KV libre (3090 / 5090 · Q8) | GPU mínima |
|---|---:|---:|---:|---:|---|---|
| `main` (4,0 bpw) | 12,39 GiB | 0,00701 | 0,00827 | 121,7 / 120,6 tok/s | 10,1G (601K) / 18,1G (1,11M) | 16 GiB |
| 3,50 bpw | 10,89 GiB | 0,01060 | 0,01308 | 117,7 / 126,0 tok/s | 11,6G (691K) / 19,6G (1,20M) | 16 GiB |
| 3,00 bpw | 9,47 GiB | 0,01754 | 0,02127 | 105,9 / 118,2 tok/s | 13,0G (777K) / 21,0G (1,29M) | 12 GiB |
| 2,50 bpw | 7,97 GiB | 0,03504 | 0,04173 | 122,2 / 131,6 tok/s | 14,5G (867K) / 22,5G (1,38M) | 12 GiB |
| 2,00 bpw | 6,55 GiB | 0,07610 | 0,09425 | 132,6 / 122,2 tok/s | 15,9G (953K) / 23,9G (1,47M) | 8 GiB |

Referencia BF16: 47,64 GiB de VRAM, perplejidad en dominio 1,7457, perplejidad WikiText-2 6,3201, suelo de ruido KLD 0,00195.

## Requisitos de hardware

- VRAM de pesos según cuantización: 12,39 GiB (4,0 bpw), 10,89 GiB (3,50 bpw), 9,47 GiB (3,00 bpw), 7,97 GiB (2,50 bpw) y 6,55 GiB (2,00 bpw). La referencia BF16 requiere 47,64 GiB.
- Caché KV en Q8_0: 17,00 KiB por token; en BF16: 32,00 KiB por token; en Q4_0: 9,00 KiB por token.
- GPU mínima declarada: 16 GiB para las ramas de 4,0 y 3,50 bpw; 12 GiB para las de 3,0 y 2,5 bpw; 8 GiB para la de 2,0 bpw.
- Rendimiento medido por el autor en RTX 5090: 105,9–132,6 tok/s en decodificación con 4K y 32K de contexto según rama.
- Capacidad KV disponible indicada en la tabla del autor para RTX 3090 y RTX 5090 con caché Q8: hasta 953K tokens en la rama de 2,0 bpw con 3090 y hasta 1,47M tokens en la misma rama con 5090.
- Opciones de despliegue documentadas: ExLlamaV3 / TabbyAPI, vLLM con el plugin `yeasah/vllm-exl3-plugin` (NVIDIA sm_80+) y SGLang mediante `sybil-solutions/trellis-serve` (`sglang-exl3`).
- Compatibilidad con llama.cpp, Ollama o TGI: no disponible (el formato EXL3 requiere ExLlamaV3 o plugins compatibles).
- Latencia estimada: no disponible más allá del throughput de decodificación por token publicado.

## Comparativa con modelos similares

No se dispone de datos de otros modelos multimodales de 7B en la información proporcionada para construir una comparativa rigurosa con números. La única comparación directa disponible es con el propio modelo base en BF16:

| Modelo | Parámetros | Contexto | VRAM de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-EXL3 (`main`, 4,0 bpw) | 7,14B | Hasta 1M tokens | 12,39 GiB | Apache 2.0 | Hugging Face (superbolt-labs) |
| Inkling-2-Mini (base, BF16) | 7,14B | Hasta 1M tokens | 47,64 GiB | Apache 2.0 | Hugging Face (thinkingmachines) |
| Alternativas multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce degradación progresiva: el KLD en dominio pasa de 0,00701 en 4,0 bpw a 0,07610 en 2,0 bpw, aproximadamente 10 veces más, y el de WikiText-2 de 0,00827 a 0,09425, por lo que las ramas de 2,0 y 2,5 bpw no son recomendables para tareas sensibles a fidelidad.
- Los benchmarks de calidad publicados son métricas de fidelidad frente a BF16 (KLD y perplejidad), no evaluaciones de capacidad (MMLU, HumanEval, tareas visuales), por lo que no hay evidencia numérica de competencia en dichas tareas.
- La ventana de 1M tokens está limitada por la caché KV disponible: en configuraciones con menos VRAM, el máximo real puede quedar por debajo de ese valor.
- No se especifican idiomas soportados, lo que impide garantizar calidad multilingüe, incluido el castellano.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base procesa imágenes, por lo que los errores de percepción visual pueden propagarse al texto generado.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue debe respetar las condiciones de atribución y redistribución de la licencia.
- El uso requiere ExLlamaV3 o plugins específicos de vLLM/SGLang; no es compatible de forma directa con runtimes de cuantización estándar sin dichos plugins.
- Las velocidades de decodificación publicadas se midieron en RTX 5090 y pueden no ser representativas de GPUs de consumo inferiores.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Inkling-2-Mini-EXL3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección de SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/inkling-2-mini-6b2fcc2d2164d6df3f06cf88
- Recetas y lanzadores de SuperBolt Labs: https://github.com/superbolt-labs/recipes/tree/main/models/thinkingmachines/inkling-2-mini
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
