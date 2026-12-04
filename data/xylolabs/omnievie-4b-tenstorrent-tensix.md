# Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix

## Resumen

OmniEVIE-4B-Tenstorrent-Tensix es una distribucion cuantizada del modelo tencent/OmniEVIE-4B (commit `5a23e3fe`), publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix mediante el stack TT-Metal y TT-NN. No se trata de un modelo nuevo, sino de pesos ajustados para que las matrices lineales cuantizadas caigan de forma bit-exacta sobre la rejilla de block-floating-point de TT-NN (`bfloat4_b` y `bfloat8_b`), de modo que el hardware pueda empaquetarlas sin una segunda cuantizacion que degradaria la precision.

El paquete incluye dos variantes: `bfp4/` (capas MLP y expertos en `bfloat4_b`, atencion en `bfloat8_b`, normas y embeddings en `bf16`), con un tamano empaquetado de 3,933 GB, y `bfp8/` (capas lineales del decodificador en `bfloat8_b`, normas y embeddings en `bf16`), con 5,065 GB. El repo completo ocupa 16,8 GB e incluye ambos conjuntos de safetensors en BF16 con los valores ya alineados a la rejilla.

La relevancia es fundamentalmente de despliegue: permite servir un modelo de 4B parametros en hardware Tenstorrent con perdida de calidad controlada y medida (KL medio frente a BF16 de 0,365745 para `bfp4` y 0,008634 para `bfp8`). La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de tencent/OmniEVIE-4B); pesos cuantizados para TT-NN |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point 4 bits), `bfloat8_b` (block-floating-point 8 bits), `bf16` para normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices cuantizadas a la rejilla BFP de TT-NN) |

## Arquitectura y entrenamiento

El modelo base OmniEVIE-4B, desarrollado por Tencent, es un transformer de 4B parametros. Esta distribucion no reentrena el modelo: aplica una calibracion post-entrenamiento con GPTQ basada en Hessian OBS y descenso por coordenadas (coordinate descent), segun indica la model card. El objetivo es que los pesos cuantizados coincidan exactamente con los valores representables por `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, evitando la perdida adicional que introduciria un reempaquetado en el dispositivo.

La variante `bfp4/` cuantiza a 4 bits las capas MLP y de expertos, manteniendo la atencion en 8 bits; la variante `bfp8/` cuantiza a 8 bits todas las capas lineales del decodificador. En ambos casos las normas y los embeddings permanecen en BF16. La model card no detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y respuesta conversacional heredados del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Ejecucion en hardware Tenstorrent Tensix mediante TT-NN con pesos prealineados a la rejilla BFP.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` con TT-NN para servir el modelo en hardware Tensix sin cuantizacion adicional en el dispositivo, aprovechando que los pesos ya estan en la rejilla `bfloat8_b`.
- Inferencia de bajo consumo en edge o servidores con Tarjetas Tenstorrent: la variante `bfp4/` reduce el peso empaquetado a 3,933 GB, adecuada para entornos con memoria limitada donde se tolera una mayor degradacion (KL 0,365745).
- Evaluacion de calidad de cuantizacion: comparar `bfp4/` y `bfp8/` frente a BF16 usando las metricas KL y Top-1 publicadas para decidir el compromiso tamano/calidad en produccion.
- Integracion en pipelines de `transformers`: cargar los safetensors directamente con la libreria estandar para validar el modelo en GPU antes de portarlo a TT-NN.
- Prototipado de asistentes conversacionales: usar el modelo como base para chat multi-turno en entornos de investigacion con licencia Apache 2.0.
- Reproducibilidad de recetas de cuantizacion: servir como referencia para aplicar el flujo Hessian OBS + coordinate descent de `tensix-bfp-gptq` a otros modelos.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp4/` | MLP/expertos `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 3,933 | 0,365745 | 2,73% |
| `bfp8/` | Lineales del decodificador `bfloat8_b`, normas/embeddings `bf16` | 5,065 | 0,008634 | 70,67% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso empaquetado es de 3,933 GB (`bfp4/`) y 5,065 GB (`bfp8/`), a lo que hay que sumar activaciones y cache KV.
- Hardware objetivo: aceleradores Tenstorrent Tensix con soporte TT-Metal y TT-NN.
- GPU consumer: no confirmado; los pesos estan pensados para TT-NN, aunque pueden cargarse con `transformers` en BF16, lo que requeriria aproximadamente 8 GB en FP16/BF16 para un modelo de 4B.
- Opciones de despliegue: TT-NN (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`), `transformers`, y las herramientas `tensix-bfp-gptq` y `tensix-runner` de Xylolabs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B-Tenstorrent-Tensix (`bfp8/`) | 4B | no disponible | BFP8 + BF16 | Apache 2.0 | Hugging Face |
| OmniEVIE-4B-Tenstorrent-Tensix (`bfp4/`) | 4B | no disponible | BFP4/BFP8 + BF16 | Apache 2.0 | Hugging Face |
| tencent/OmniEVIE-4B (base) | 4B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La variante `bfp4/` presenta una degradacion notable: KL medio de 0,365745 y Top-1 del 2,73%, lo que la hace inadecuada para tareas que requieran alta fidelidad.
- La variante `bfp8/` conserva mejor la calidad (KL 0,008634, Top-1 70,67%), pero sigue sin ser identica al BF16 original.
- Los pesos estan disenados para TT-NN; usarlos fuera de ese stack puede requerir conversion y anadir perdida.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas en esta distribucion.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las herramientas de Xylolabs.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
