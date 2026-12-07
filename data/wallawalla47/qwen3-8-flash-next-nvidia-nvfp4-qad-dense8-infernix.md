# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix es un artefacto de pesos cuantizados publicado por el usuario wallawalla47 (Wallawalla47 en Hugging Face), derivado de la conversión NVFP4-QAD de NVIDIA del modelo Qwen3.8-Flash-Next. No es un modelo entrenado desde cero: es un empaquetado específico para Infernix, un motor de inferencia C++/CUDA desarrollado por el mismo autor, cuyo objetivo es ejecutar un modelo MoE multimodal de gran tamaño en una única GPU de consumo RTX 5090 con 32 GB de VRAM.

El modelo subyacente es un transformer MoE de 48 capas con 512 expertos enrutados por capa (top 10), un experto compartido en NVFP4 por capa, un drafter MTP para decodificación especulativa y una torre de visión. Los 24.576 expertos enrutados (63,3 GiB) se reparten entre una caché en VRAM y RAM del host fijada, y la tabla n-gram de PLE (52 GB en FP8) se lee desde una unidad NVMe. La conversión mantiene bit-exactos los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram de NVIDIA, y almacena en 8 bits las clases que el checkpoint original guarda en BF16.

Su relevancia es fundamentalmente práctica: demuestra una ruta para servir un MoE multimodal de escala grande en hardware de consumo mediante offloading selectivo, decodificación especulativa y cuantización agresiva. Es trabajo de aficionado, con advertencia explícita del autor sobre su exhaustividad y precisión, y requiere una versión concreta del motor Infernix y un volumen n-gram externo que no está incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con 48 capas, 512 expertos enrutados por capa (top 10), experto compartido NVFP4 por capa, drafter MTP y torre de visión |
| Parametros totales | no disponible (24.576 expertos enrutados, 63,3 GiB en el artefacto) |
| Parametros activos | no disponible (top 10 de 512 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atención e indexer), 8 bits (clases BF16 originales: mixers de hiperconexión, proyecciones PLE, mixer final y lm_head), FP8 (tabla n-gram PLE) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (con aviso de atribución adicional y Qwen Community License 1.0 en el repositorio) |
| Formato de pesos | `.infernix` propietario del motor Infernix (3 partes de 32 GB, 32 GB y 12,5 GB), más informe de conversión JSON |

## Arquitectura y entrenamiento

El modelo base procede de la destilación con reconocimiento de cuantización (QAD) que NVIDIA aplicó sobre Qwen3.8-Flash-Next: según la card de NVIDIA, son 100 actualizaciones de optimizador partiendo de un profesor BF16 congelado, con expertos enrutados en NVFP4, expertos compartidos también en NVFP4 y proyecciones GDN, de atención e indexer en MXFP8 (el indexer congelado). La tabla n-gram PLE, el drafter MTP, la torre de visión, los routers y el `lm_head` se mantienen congelados desde la release NVFP4 previa. NVIDIA validó el checkpoint en GB300 con vLLM y MTP desactivado, y no reporta una ganancia estadísticamente estable frente a la misma receta sin QAD.

La conversión de wallawalla47 preserva bit-exactos los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram FP8, y reduce a 8 bits las clases que el checkpoint guarda en BF16. El motor Infernix trata el experto compartido NVFP4 como un registro de experto adicional por capa, residente en VRAM, ejecutado como última tarea de la llamada a los expertos enrutados y con la aritmética de 4 bits y las escalas de activación de estos. La decodificación especulativa con el drafter MTP solo afecta a la velocidad: el modelo completo verifica cada borrador. El artefacto exige Infernix compilado desde `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`; versiones anteriores fallan al cargar por falta del parámetro `text/layers/0/moe/shared/gate`.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado `image-text-to-text`.
- Procesamiento de imagen y texto combinados gracias a la torre de visión incluida.
- Razonamiento multi-paso y modo agente en la línea Qwen3.8, aunque no se detallan en la información disponible.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Decodificación especulativa mediante drafter MTP integrado (aceleración, no capacidad nueva).
- Soporte multilingüe: no disponible.
- Capacidad de ejecución en hardware de consumo mediante offloading de expertos a RAM del host y lectura de la tabla PLE desde NVMe.

## Casos de uso

- Inferencia local de un MoE multimodal de gran escala en una RTX 5090: el artefacto está diseñado para servir el modelo completo en 32 GB de VRAM con caché de expertos calientes y el resto en RAM fijada, útil para experimentación e investigación sin clúster.
- Evaluación de recetas de cuantización: comparar este artefacto Dense8 con la alternativa bit-exacta permite medir el impacto de comprimir a 8 bits las clases BF16 en perplejidad y velocidad (3,4385 frente a 3,4422 de perplejidad; 254,0 y 269,4 tok/s frente a 249,4 y 250,8 tok/s).
- Desarrollo y validación del motor Infernix: sirve como caso de prueba de soporte de expertos compartidos NVFP4, decodificación especulativa MTP y volúmenes n-gram externos.
- Prototipado de asistentes multimodales en estación de trabajo: la entrada image-text-to-text permite experimentar con flujos que combinan imagen y texto sin depender de APIs externas.
- Investigación sobre decodificación especulativa: el drafter MTP con verificación del modelo completo permite medir la ganancia real de throughput en un entorno MoE con offloading.
- Despliegue de bajo coste para pruebas de concepto: al requerir una sola GPU de consumo más NVMe y RAM suficiente, reduce la barrera de entrada frente a servir el checkpoint original en GB300 con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible. Los únicos datos numéricos son de calidad y velocidad medidos por el autor:

| Metrica | Dense8 (este artefacto) | Alternativa bit-exacta |
|---|---|---|
| Perplejidad | 3,4385 | 3,4422 |
| Throughput run 1 (tok/s) | 254,0 | 249,4 |
| Throughput run 2 (tok/s) | 269,4 | 250,8 |

NVIDIA no reporta ganancia de precisión estadísticamente estable de QAD frente a la receta sin QAD, y no evaluó MTP sobre estos pesos.

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090; los 24.576 expertos enrutados (63,3 GiB) se reparten entre caché en VRAM y RAM del host fijada.
- RAM del sistema: debe alojar la parte no cacheada de los expertos enrutados; no se especifica la cifra exacta, pero el total de expertos es de 63,3 GiB.
- Almacenamiento: unidad NVMe para el volumen n-gram PLE de 52 GB en FP8, que no está incluido en el repositorio y debe descargarse aparte.
- GPU recomendadas: RTX 5090 (Blackwell) es el objetivo declarado; no se documentan otras GPU compatibles.
- Despliegue: exclusivamente mediante el motor Infernix (C++/CUDA) con la versión mínima indicada; no hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput estimado: 254,0 a 269,4 tok/s en las dos ejecuciones reportadas.
- Cabe en GPU de consumo: sí, en RTX 5090, con requisitos adicionales de RAM y NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix (este) | MoE 48 capas, 512 expertos top 10 | no disponible | Perplejidad 3,4385; 254,0-269,4 tok/s | NVIDIA Open Model License | Hugging Face, formato Infernix |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix (bit-exacto) | Idénticos | no disponible | Perplejidad 3,4422; 249,4-250,8 tok/s | NVIDIA Open Model License | Hugging Face, formato Infernix |
| nvidia/Qwen3.8-Flash-Next-NVFP4-QAD (original) | Idénticos | no disponible | Validado en GB300 con vLLM, sin MTP | NVIDIA Open Model License | Hugging Face, pesos NVIDIA |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | Idénticos | no disponible | Menos componentes cuantizados que QAD | NVIDIA Open Model License | Hugging Face, pesos NVIDIA |

## Limitaciones y advertencias

- El autor advierte que el artefacto, la receta de conversión, el motor y buena parte de la card se hicieron con IA y que es trabajo de aficionado, probablemente incompleto o no del todo exacto.
- Requiere un volumen n-gram PLE externo de 52 GB que no está en el repositorio; sin él el modelo no funciona según lo documentado.
- Dependencia estricta de una versión concreta de Infernix; versiones anteriores fallan al cargar.
- No hay soporte documentado para motores estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide planificar despliegues multilingües o de contexto largo.
- Licencia NVIDIA Open Model License con obligaciones de atribución; revisar los términos antes de cualquier uso comercial, junto con el aviso de Qwen Community License 1.0.
- El rendimiento reportado (254-269 tok/s) procede de dos ejecuciones del propio autor, sin protocolo de benchmark reproducible.
- La cuantización a 8 bits de clases BF16 y el uso de NVFP4/MXFP8 pueden degradar tareas sensibles aunque la perplejidad medida sea equivalente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 previa de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Alternativa bit-exacta: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Volumen n-gram PLE: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
