# Xylolabs/clef-flash-Tenstorrent-Tensix

## Resumen

Clef-flash-Tenstorrent-Tensix es una versión cuantizada del modelo Cloudflare/clef-flash, adaptada específicamente para su ejecución en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo desarrolla Xylolabs, que aplica su propia técnica de cuantización de bloque en coma flotante (block-floating-point) denominada BFP4, empaquetando los pesos en el formato de tiles nativo de Tensix (TT-NN). El modelo base es un clasificador de texto (decision-model) orientado a tareas de clasificación, no un generador de texto generalista.

La relevancia de esta ficha radica en que ilustra un caso de despliegue de inferencia en hardware no-GPU: los pesos originales en bf16 se reducen a bfloat4_b en las capas de atención, DeltaNet y MLP, mientras el resto se mantiene en bf16, logrando un tamaño empaquetado de 9,14 GB con una divergencia media KL de 0,0084616933 frente al modelo en BF16. El modelo soporta inglés y coreano, se distribuye bajo licencia Apache 2.0 y requiere el runtime tensix-runner (build e4361257 o posterior) para cargar los pesos.

No se dispone de información sobre el número de parámetros, la longitud de contexto máxima ni la composición del dataset de entrenamiento en la documentación proporcionada; la model card se centra en el proceso de cuantización y despliegue más que en las características del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion, DeltaNet y MLP (modelo base Cloudflare/clef-flash); pesos empaquetados en tiles Tensix (TT-NN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los registros de evaluacion van de 152 a 16.384 tokens) |
| Tipos de cuantizacion | BFP4 (block-floating-point bfloat4_b) en atencion, DeltaNet y MLP; resto en bf16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempacables a bf16 para Transformers |
| Tamano del repo | 9,1 GB (carpeta `bfp4-packed/`) |
| Hardware objetivo | NPU Tenstorrent Wormhole y Blackhole (Tensix) |
| Runtime requerido | tensix-runner e4361257 o posterior |
| Modelo base | Cloudflare/clef-flash (relacion: quantized) |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash emplea una arquitectura transformer que combina capas de atención, capas DeltaNet y capas MLP. Esta versión de Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo block-floating-point (BFP4) sobre los pesos de atención, DeltaNet y MLP, manteniendo el resto de tensores en bf16. Los pesos resultantes se almacenan como bytes de tiles Tensix, el formato nativo de las NPU de Tenstorrent, lo que permite cargarlos directamente con el runtime tensix-runner sin conversión intermedia.

La innovación técnica principal es el empaquetado en tiles y la representación bfloat4_b, que reduce el peso del checkpoint a 9,14 GB manteniendo una divergencia media KL de 0,0084616933 respecto al modelo en BF16, medida sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Clasificación de texto: el modelo está etiquetado como decision-model y pipeline text-classification, orientado a tareas de decisión y etiquetado.
- Evaluación sobre opciones permitidas: la métrica KL se calcula sobre distribuciones de opciones permitidas, lo que sugiere uso en selección entre alternativas.
- Soporte multilingüe limitado a inglés y coreano.
- Ejecución en NPU Tenstorrent (Wormhole, Blackhole) mediante tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers 5.23.0 y PyTorch con CUDA.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de documentos en inglés y coreano: el modelo puede etiquetar textos en pipelines de procesamiento por lotes, aprovechando su naturaleza de decision-model y su ventana de evaluación de hasta 16.384 tokens.
- Moderación de contenido en plataformas bilingües (en/ko): asignación de categorías de decisión sobre mensajes de usuario en entornos con hardware Tenstorrent.
- Enrutamiento de consultas en sistemas de atención al cliente: selección entre opciones predefinidas de intención, dado que el modelo se evalúa sobre distribuciones de opciones permitidas.
- Despliegue en infraestructura NPU de bajo consumo: ejecución en Wormhole o Blackhole para reducir dependencia de GPU en centros de datos con hardware Tenstorrent.
- Evaluación comparativa de cuantización: uso del checkpoint como referencia para medir el impacto de BFP4 frente a BF16 en tareas de clasificación, gracias a la métrica KL publicada.
- Prototipado de clasificación en entornos de investigación con Transformers: desempacando los pesos a bf16 se puede integrar en flujos estándar de PyTorch con CUDA.
- Clasificación de tickets o formularios estructurados: el modelo puede procesar entradas de hasta 16.384 tokens según la ventana evaluada, adecuado para documentos largos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 (BFP4) | 0,0084616933 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de registros | 152 a 16.384 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La comparación completa con rivales se remite a BENCHMARKS.md, no incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; el modelo está pensado para NPU Tenstorrent, no para GPU.
- GPU recomendadas: no disponible para ejecución nativa; para uso con Transformers tras desempacar a bf16 se requiere PyTorch con CUDA (GPU no especificada).
- Cabe en consumer GPU: no disponible; el checkpoint empaquetado de 9,14 GB requiere hardware Tensix.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para NPU; Transformers 5.23.0 con PyTorch y CUDA tras desempacar a bf16.
- Latencia y throughput estimados: no disponible.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix | no disponible | no disponible | Apache 2.0 | NPU Tenstorrent | Cuantizado BFP4, 9,14 GB |
| Cloudflare/clef-flash | no disponible | no disponible | Apache 2.0 | GPU/CPU | Modelo base en bf16 |
| Alternativas de clasificación en NPU Tenstorrent | no disponible | no disponible | no disponible | no disponible | No se dispone de datos |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y coreano; no se garantiza calidad en otros idiomas.
- Es un modelo de clasificación/decisión, no un generador de texto generalista; no debe usarse para generación libre.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni tasas de alucinación en la información disponible.
- La cuantización BFP4 introduce una divergencia media KL de 0,0084616933 frente a BF16; puede degradar la precisión en casos límite.
- Requiere hardware Tenstorrent específico (Wormhole, Blackhole) y el runtime tensix-runner e4361257 o posterior; no es ejecutable directamente en GPU sin desempacar a bf16.
- El empaquetado pierde la información del signo del cero (-0.0 se carga como +0.0).
- Licencia Apache 2.0 permite uso comercial, pero se debe citar la release original de Cloudflare/clef-flash y respetar los términos del código genérico de Cloudflare.
- No se documentan garantías de producción, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md (referenciado en la model card, no incluido en los datos)
