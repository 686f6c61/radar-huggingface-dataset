# Tonic/halo-full-luciole1b-i4-dq

## Resumen

`Tonic/halo-full-luciole1b-i4-dq` es una copia de evaluacion en bf16 de un artefacto cuantizado a int4 (4 bits) derivado de `OpenLLM-France/Luciole-1B-Instruct-1.1`, un modelo conversacional de aproximadamente 1.319 millones de parametros. Lo publica el usuario Tonic dentro de la coleccion EuskaQuant y de la competicion Halo (pista ft-hf, weight-space), y su proposito no es ofrecer un modelo listo para produccion, sino servir como forma ejecutable del artefacto int4 para comparaciones cara a cara contra el modelo ancestro en bf16.

El modelo resuelve un problema muy concreto: permitir que un artefacto cuantizado a 4 bits (codigos int8 con escalas por bloque de 64 pesos) pueda cargarse directamente con `transformers` sin necesidad de implementar un cargador nativo de cuantizacion. Para ello, todos los codigos int4 se des-cuantizan de vuelta a bf16, manteniendo la misma arquitectura que el modelo original.

Es relevante ahora porque documenta de forma transparente el coste de fidelidad de una cuantizacion generada por un escritor de pesos en espacio de pesos (weight-space), comparandola contra el padre bf16 y contra una cuantizacion GGUF Q4_K_M de referencia. Los resultados publicados muestran una degradacion notable frente al padre, lo que convierte a esta ficha en un caso de estudio sobre cuantizacion agresiva mas que en una recomendacion de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura de `OpenLLM-France/Luciole-1B-Instruct-1.1`); detalles internos no disponibles |
| Parametros totales | 1.319.309.312 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Artefacto original en int4 (bits=4, bloque=64, codigos int8 + escalas); esta copia `-dq` esta des-cuantizada a bf16 |
| Idiomas soportados | No disponibles en la model card (el modelo base Luciole-1B es de OpenLLM-France, orientado a frances, pero no se confirma en esta ficha) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16 en esta copia `-dq`; el artefacto `-i4` usa safetensors con codigos int8 + `quant_meta.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `OpenLLM-France/Luciole-1B-Instruct-1.1`, un transformer de ~1.3B parametros. No se han publicado en la informacion disponible detalles sobre numero de capas, dimensiones de atencion, datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO en el modelo base.

Lo destacable de este artefacto es su proceso de generacion: los 1.282 bloques de pesos del modelo Luciole-1B-Instruct-1.1 fueron emitidos por un escritor F (`Tonic/halo-ws-f-sft-luciole1b`) como cargas cuantizadas por bloques int4 (bits=4, bloque=64, `pin=True`, 256 pesos por bloque emitido) a lo largo de 192 shards reanudables en el dataset `Tonic/halo-full-luciole1b`. El script `competition/daytona_fullgen.py matfull --bits 4` reensambla los codigos emitidos en el artefacto int4 (`model.safetensors` con codigos int8 + `quant_meta.json` con escalas, bloque=64) y publica esta copia des-cuantizada a bf16 para evaluacion. No se generaron tokens nuevos para el artefacto int4: es el dato generado, empaquetado.

La innovacion tecnica es, por tanto, el enfoque de "weight-space generation": en lugar de entrenar o afinar de forma convencional, un escritor genera directamente los pesos cuantizados del modelo. La fidelidad relativa Frobenius frente al modelo bf16 completo es de 0.0059, lo que indica que los pesos reconstruidos estan muy cerca de los originales en norma, aunque el rendimiento downstream se degrada de forma apreciable.

## Capacidades

- Generacion de texto conversacional (el modelo base es `-Instruct`).
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU en formato 0-shot letter).
- Capacidades multilingues: no confirmadas en la informacion disponible; el modelo base es de origen frances (OpenLLM-France), pero no se detalla el conjunto de idiomas soportados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Nota importante: al ser una copia des-cuantizada de un artefacto int4 degradado, sus capacidades practicas son inferiores a las del modelo Luciole-1B-Instruct-1.1 original.

## Casos de uso

- Evaluacion comparativa de cuantizacion: usar este modelo como referencia ejecutable para medir la perdida de fidelidad de una cuantizacion int4 generada en espacio de pesos frente al padre bf16 y frente a GGUF Q4_K_M, con el mismo harness de perplexity y MMLU.
- Investigacion en weight-space generation: reproducir el pipeline de emision de bloques int4 (192 shards, bloque=64) y validar que la reconstruccion `q * scale` produce pesos funcionales.
- Desarrollo de cargadores nativos int4: el repositorio hermano `Tonic/halo-full-luciole1b-i4` incluye un `QuantLinear` de referencia (matmul por bloques por columna en fp32) que sirve para implementar y depurar kernels de cuantizacion en produccion.
- Docencia y divulgacion sobre cuantizacion: el espacio `Tonic/halo-weightspace` y el EXPLAINER del repositorio permiten ilustrar el coste real de cuantizar a 4 bits con escalas por bloque.
- Pruebas de regresion de pipelines de inferencia: al ser un modelo bf16 estandar cargable con `AutoModelForCausalLM`, puede integrarse en tests de humo de infraestructura (vLLM, TGI, transformers) sin dependencias de cuantizacion.
- Baseline negativo en benchmarks: util como suelo de rendimiento (MMLU ~0.10 en el harness de la model card) para calibrar la sensibilidad de un benchmark a la degradacion de pesos.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismo harness, comparacion cara a cara contra el ancestro):

| Metrica | Producido (`-i4-dq`) | Ancestro (bf16) | Delta |
|---|---|---|---|
| Perplexity | 2.6501 | 1.4383 | ratio 1.843 |
| MMLU val QA (n=300) | 0.110 | 0.120 | -0.010 |
| MMLU val QA (n=1000) | 0.098 | 0.130 | -0.032 |
| rel Frobenius vs bf16 full model | 0.0059 | — | — |

Comparacion del artefacto int4 nativo frente al padre bf16 y a GGUF Q4_K_M (mismo harness, n=300):

| Modelo | ppl | MMLU (n=300) |
|---|---|---|
| `OpenLLM-France/Luciole-1B-Instruct-1.1` (padre bf16) | 1.3547 | 0.323 |
| `Tonic/halo-full-luciole1b-i4` (int4 nativo) | 2.2590 | 0.237 |
| `OpenLLM-France/Luciole-1B-Instruct-1.1-GGUF` (Q4_K_M) | 1.4173 | 0.260 |

Ratio de perplexity del int4 nativo frente al padre: 1.668. La propia model card reconoce que la cuantizacion GGUF Q4_K_M de referencia supera al payload int4 generado en este harness, y que la materializacion completa en bf16 (`Tonic/halo-full-luciole1b`, ratio 0.848, MMLU +0.063) sigue siendo el artefacto mas fuerte de la pista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2.6-3 GB para los pesos (1.319M parametros x 2 bytes) mas overhead de activaciones y cache KV; el tamano del repositorio es de 2.6 GB.
- VRAM estimada para el artefacto int4 nativo (`-i4`): alrededor de 0.7-1 GB para los pesos (codigos int8 con 2 valores por byte + escalas por bloque de 64).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM puede ejecutar la version bf16; una RTX 3060/4060 (8-12 GB) es suficiente. Para el artefacto int4 nativo basta con 4 GB. GPUs de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., device_map="auto")` (documentado en la model card); el artefacto int4 nativo requiere un cargador personalizado (`QuantLinear` en `competition/daytona_eval_quant_compare.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (harness) | MMLU n=300 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Tonic/halo-full-luciole1b-i4-dq` (este) | 1.319M | no disponible | 2.6501 | 0.110 | no disponible | Hugging Face, transformers |
| `Tonic/halo-full-luciole1b-i4` (int4 nativo) | 1.319M | no disponible | 2.2590 | 0.237 | no disponible | Hugging Face, cargador nativo |
| `OpenLLM-France/Luciole-1B-Instruct-1.1` (padre bf16) | ~1.3B | no disponible | 1.3547 | 0.323 | no disponible | Hugging Face |
| `OpenLLM-France/Luciole-1B-Instruct-1.1-GGUF` (Q4_K_M) | ~1.3B | no disponible | 1.4173 | 0.260 | no disponible | Hugging Face, llama.cpp/GGUF |
| `Tonic/halo-full-luciole1b` (bf16 materializado) | 1.319M | no disponible | ratio 0.848 vs padre | +0.063 vs padre | no disponible | Hugging Face |

## Limitaciones y advertencias

- Degradacion de rendimiento significativa: la perplexity empeora un 84% frente al ancestro (ratio 1.843) y MMLU cae entre 0.010 y 0.032 puntos segun el tamano de muestra. No es un modelo recomendable para uso en produccion.
- El artefacto int4 nativo rinde peor que una cuantizacion GGUF Q4_K_M estandar en el mismo harness, segun reconoce la propia model card.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. El modelo deriva de `OpenLLM-France/Luciole-1B-Instruct-1.1`, cuya licencia deberia verificarse antes de cualquier uso.
- Idiomas soportados no documentados; el modelo base es de origen frances, pero no se confirma el alcance multilingue.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de 1.3B con pesos degradados, el riesgo es previsiblemente alto.
- Sesgos conocidos: no documentados en la model card.
- El modelo es una copia de evaluacion, no un release de produccion; su proposito es la comparacion experimental dentro de la competicion Halo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-full-luciole1b-i4-dq
- Artefacto int4 original: https://huggingface.co/Tonic/halo-full-luciole1b-i4
- Modelo bf16 materializado: https://huggingface.co/Tonic/halo-full-luciole1b
- Dataset de shards: https://huggingface.co/datasets/Tonic/halo-full-luciole1b
- Dataset de resultados de evaluacion: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Escritor F: https://huggingface.co/Tonic/halo-ws-f-sft-luciole1b
- Coleccion EuskaQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Codigo y explainer: https://github.com/Josephrp/halo-1/tree/submission
- Explicacion narrativa completa: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Espacio interactivo: https://huggingface.co/spaces/Tonic/halo-weightspace
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- GGUF de referencia: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1-GGUF
