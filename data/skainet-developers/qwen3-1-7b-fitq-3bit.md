# SKaiNET-developers/Qwen3-1.7B-FITQ-3bit

## Resumen

Qwen3-1.7B-FITQ-3bit es un checkpoint experimental derivado de Qwen/Qwen3-1.7B, publicado por SKaiNET-developers, que aplica cuantizacion de pesos con FITQ 2.0.2 (formato propio de compresion de pesos). El modelo original lo desarrollo el equipo de Qwen; SKaiNET se limito a convertir los pesos de la revision `70d244cc86` de Qwen3-1.7B sin realizar ningun fine-tuning adicional. La conversion se ejecuto en una NVIDIA DGX Spark y se enmarca en un experimento de evaluacion de SKaiNET Labs.

La particularidad de esta variante es que fija las 196 matrices de proyeccion principales a 3 bits (`--role-widths core=3`), mientras que embeddings, cabeza de salida, otras tensiones y la informacion de decodificacion ocupan almacenamiento adicional. El shard de pesos ocupa 1.076,69 MB, equivalentes a 5,006 bits por parametro unico (contando los embeddings atados una sola vez), y el repositorio completo suma 1,1 GB. El checkpoint declara 502.668.096 parametros en los metadatos del Hub, un dato que no concuerda con la denominacion 1.7B del modelo base y que debe interpretarse con cautela, probablemente por contar solo los parametros almacenados de forma explicita tras la cuantizacion.

Su relevancia ahora es metodologica: frente a GGUF Q3_K_M, FITQ W3A16 obtiene una KL forward de 0,152779 nats por token y un 88,99 % de acuerdo top-1, mientras que GGUF Q3_K_M se queda en 0,429815 y 80,96 %. No es un modelo listo para produccion con cargadores genericos, sino una referencia para investigar compresion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (arquitectura del modelo base Qwen/Qwen3-1.7B; detalles no disponibles en la model card) |
| Parametros totales | 502.668.096 segun metadatos del Hub para los pesos del checkpoint; el modelo base se denomina 1.7B |
| Parametros activos | no disponible (no es MoE, no procede) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | FITQ 3 bits en las 196 matrices de proyeccion principales; embeddings, cabeza de salida y otros tensores en precision adicional; evaluado con activaciones A16 y A8 simuladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados por FITQ (requiere `fitq_manifest.json` y herramienta compatible con FITQ 2.0) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion directa de los pesos de Qwen3-1.7B, sin entrenamiento ni fine-tuning posterior. La arquitectura subyacente es la de Qwen3-1.7B (no se detalla en la model card), y la innovacion esta en la metodologia FITQ: se cuantizan a 3 bits las 196 matrices de proyeccion del bloque central (`core`) con amplitudes de activacion de 16 bits, dejando el resto de tensores en mayor precision. El espacio de pesos resultante es de 5,006 bits por parametro unico, lo que permite almacenar el shard en 1.076,69 MB.

No hay datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO: todo eso pertenece al modelo original, no documentado aqui. La validacion se hizo con el corpus de calibracion y evaluacion empaquetado con FITQ: 93.447 posiciones en 84 documentos, 12 de ellos de contexto largo. La evaluacion compara la divergencia KL forward frente al BF16 de referencia, el acuerdo top-1 y el numero de cambios en posiciones de alta confianza.

## Capacidades

- Generacion de texto y conversacion, heredadas de Qwen3-1.7B (pipeline `text-generation`).
- Etiquetas think del modelo original: la model card no detalla su comportamiento tras cuantizar.
- Cuantizacion compatible con activaciones A16 y A8 simuladas para evaluacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso o atencion a contexto largo en la model card del checkpoint, aunque el modelo base podria tenerlas.
- Multilingue: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Estudio de metodos de cuantizacion: reproducir la comparativa FITQ W3A16 frente a GGUF Q3_K_M con `fitq verify` y `fitq eval` sobre el corpus incluido, para analizar el impacto de 3 bits en la distribucion de predicciones.
- Investigacion de memoria en GPUs de gama media: el shard de ~1,08 GB permite experimentar con reduccion de huella de pesos frente al BF16 original (~3,4 GB) en tarjetas de 4-8 GB.
- Calibracion de metodologias de bajo bit: usar el corpus de 84 documentos y la metrica de KL forward como referencia para ajustar parametros de cuantizacion.
- Evaluacion reproducible sin GPU: `python3 evaluation/verify.py` reproduce las comparativas estadisticas (intervalo bootstrap de 0,250210 a 0,306589 nats/token) en CPU con NumPy 2.
- Prototipado de decodificacion con FITQ 2.0: validar el flujo `fitq verify` / `fitq eval` antes de integrar el loader en aplicaciones reales.
- Benchmarking de conversiones: comparar recetas (3 vs 4 bits, A16 vs A8) sobre el mismo checkpoint mediante los ficheros `evaluation/report.pdf` y `evaluation/data/provenance.json`.
- Docencia y formacion: mostrar de forma practica la diferencia entre cuantizacion K-quant estandar y esquemas con calibracion y pesos por rol.

## Benchmarks y rendimiento

Los datos publicados son de evaluacion de fidelidad frente al BF16 de referencia sobre 93.447 posiciones de 84 documentos:

| Receta | Forward KL (nats/token) | Acuerdo top-1 | Cambios confiables | Perplejidad |
|---|---:|---:|---:|---:|
| Qwen3-1.7B BF16 (referencia) | 0 | 100 % | 0 | 7,137 |
| FITQ W3A16 | 0,152779 | 88,99 % | 855 | 8,105 |
| GGUF Q3_K_M | 0,429815 | 80,96 % | 2.791 | 9,395 |
| FITQ W4A16 | 0,038034 | 94,36 % | 136 | 7,404 |
| GGUF Q4_K_M | 0,106962 | 90,56 % | 495 | 7,854 |
| FITQ W3A8, simulado | 0,152703 | 88,96 % | 836 | 8,087 |
| FITQ W4A8, simulado | 0,038385 | 94,32 % | 141 | 7,431 |

En la comparativa 3 bits A16, FITQ mejora a GGUF en los 84 documentos, con una diferencia combinada de 0,277036 nats por token e intervalo bootstrap del 95 % entre 0,250210 y 0,306589. No hay valores de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el shard de pesos pesa 1.076,69 MB; con el resto de ficheros, el repo suma 1,1 GB. La memoria total de inferencia depende del runtime, no medida en la model card.
- El checkpoint se convirtio en una NVIDIA DGX Spark; no se conocen otros requisitos de GPU.
- Caben en GPU de consumo tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 por tamano de pesos, aunque el requisito real lo marca el soporte de FITQ.
- No existe validacion nativa de inferencia con FITQ en SKaiNET; solo se valida el flujo de verificacion y evaluacion con `fitq verify` e `fitq eval`.
- Cargadores genericos de safetensors no pueden decodificar estos pesos empaquetados.
- Latencia y throughput no disponibles; la comparativa no mide velocidad ni memoria pico.

## Comparativa con modelos similares

| Modelo | Bits por parametro | KL forward | Acuerdo top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen3-1.7B-FITQ-3bit | 5,006 (efectivo); core a 3 bits | 0,152779 | 88,99 % | Apache 2.0 | Hub, tool FITQ 2.0 |
| FITQ Qwen3-1.7B W4A16 | no disponible | 0,038034 | 94,36 % | Apache 2.0 | Hub, tool FITQ 2.0 |
| GGUF Q3_K_M de Qwen3-1.7B | 3 bits (K-quant) | 0,429815 | 80,96 % | Apache 2.0 | Hub, llama.cpp |
| GGUF Q4_K_M de Qwen3-1.7B | 4 bits (K-quant) | 0,106962 | 90,56 % | Apache 2.0 | Hub, llama.cpp |

## Limitaciones y advertencias

- Modelo experimental: la propia model card indica que SKaiNET no ha validado inferencia nativa con FITQ; no esta listo para produccion con herramientas estandar.
- Requiere la herramienta FITQ 2.0 (version 2.0.2) y el directorio completo: manifest, shard, configuracion y tokenizer.
- La evaluacion solo cubre fidelidad de prediccion frente a BF16; no mide velocidad, memoria pico, precision en tareas reales ni seguridad.
- El baseline GGUF usa K-quants sin importance matrix, lo que puede subestimar su rendimiento; la comparativa cubre una sola receta y un solo modelo.
- El conteo de 502.668.096 parametros del Hub no coincide con la denominacion 1.7B del modelo base; conviene verificar el manifiesto FITQ antes de confiar en esa cifra.
- Alucinaciones y sesgos: no documentados para el checkpoint; debe consultarse la model card original de Qwen/Qwen3-1.7B.
- Restricciones de licencia: Apache 2.0 del modelo original; los pesos estan modificados por cuantizacion y se redistribuyen bajo la misma licencia.
- Cualquier uso en contexto de produccion debe pasar validaciones de calidad y latencia propias, porque no existen datos publicados al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKaiNET-developers/Qwen3-1.7B-FITQ-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Repositorio FITQ: https://github.com/Morrowmake/fitq/tree/d39814ecbb72ffe7cfaeb223f8dd32cb801e76e8
- Experimento SKaiNET Labs: https://github.com/mocarancan/SKaiNET-labs/tree/fd93302e28e16e2bcf380790fd25b7e6c1abf409/fitq
- Pull request de SKaiNET Labs: https://github.com/SKaiNET-developers/SKaiNET-labs/pull/7
- Baseline llama.cpp: https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
