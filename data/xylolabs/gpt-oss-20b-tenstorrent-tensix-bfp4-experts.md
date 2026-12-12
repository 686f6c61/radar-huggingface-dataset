# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts

## Resumen

Esta ficha describe `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts`, una cuantizacion del modelo `openai/gpt-oss-20b` realizada por Xylolabs especificamente para aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una distribucion de pesos optimizada para ejecutar el gpt-oss-20b sobre hardware NPU de Tenstorrent mediante el stack tt-metal/ttnn, usando block floating point (BFP4 y BFP8) en lugar de los formatos habituales de GPU.

El modelo base gpt-oss-20b es un transformer de mezcla de expertos (MoE) desarrollado por OpenAI, con 21 mil millones de parametros totales y aproximadamente 3,6 mil millones activos por token, disenado para razonamiento, tareas agenticas y despliegue local. Esta variante concreta cuantiza los expertos enrutados a bfloat4_b y la atencion y la cabeza LM a bfloat8_b, empaquetando los pesos como tiles de Tensix.

La relevancia de esta ficha es acotada: el modelo solo es util si se dispone de hardware Tenstorrent y del runner adecuado. Para el resto de usuarios, la referencia practica sigue siendo el gpt-oss-20b original. El repositorio incluye dos carpetas empaquetadas (`bfp4-packed/` y `bfp8-packed/`), con tamanos de 13,246 GB y 22,802 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) del modelo base gpt-oss-20b, con pesos cuantizados en block floating point para Tensix |
| Parametros totales | 20.914.757.184 (aprox. 21B) |
| Parametros activos | Aproximadamente 3,6B (heredado del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para expertos enrutados; BFP8 (bfloat8_b) para atencion y cabeza LM; resto en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0, con politica de uso del modelo base (`USAGE_POLICY`) |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; descompresion a bf16 via `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer de mezcla de expertos con unos 21B parametros totales y unos 3,6B activos por token, entrenado por OpenAI y publicado bajo licencia Apache 2.0. Fue entrenado con el formato de respuesta harmony, y la model card advierte que solo debe usarse con dicho formato. La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento (GPTQ con block floating point) y empaqueta los pesos como tiles nativos de Tensix. Los expertos enrutados se cuantizan a bfloat4_b, mientras que la atencion y la cabeza LM se mantienen en bfloat8_b y el resto en bf16. La model card reporta una divergencia KL media respecto a BF16 de 0,0636 para BFP4 y 0,0488 para BFP8, medida sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia en coreano). Los pesos empaquetados conservan los valores del grid sin empaquetar salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base gpt-oss-20b.
- Modo de razonamiento configurable con distintos niveles de esfuerzo (low, medium, high) y acceso a la cadena de pensamiento completa.
- Soporte de tareas agenticas y uso de herramientas, segun el modelo base.
- Capacidades multilingues del modelo base (no detalladas en la informacion disponible).
- Inferencia optimizada para NPU Tenstorrent Tensix mediante el runner `tensix-runner`.
- Desempaquetado a bf16 para su uso con Transformers en otros entornos.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar gpt-oss-20b sobre NPU Wormhole o Blackhole usando la carpeta `bfp4-packed/` con `tensix-runner`, reduciendo el espacio de pesos a 13,246 GB.
- Investigacion en cuantizacion BFP: comparar la fidelidad de BFP4 frente a BFP8 mediante la divergencia KL reportada (0,0636 frente a 0,0488) en flujos de evaluacion propios.
- Prototipado en entornos con NPU dedicada: usar el modelo para generacion de texto y razonamiento en estaciones equipadas con aceleradores Tensix.
- Evaluacion de pipelines tt-metal/ttnn: integrar el modelo como carga de trabajo de referencia para validar versiones del stack (requiere `tensix-runner` e4361257 o posterior).
- Conversion y portabilidad: descomprimir las carpetas a bf16 con `tensix_bfp.packed` para reutilizar los pesos en Transformers u otros runners.
- Experimentacion con modelos abiertos Apache 2.0: aprovechar la licencia permisiva para pruebas internas y desarrollos comerciales sobre hardware Tenstorrent.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4-packed/`) | 13,246 | 0,0636 |
| Xylolabs BFP8 (`bfp8-packed/`) | 22,802 | 0,0488 |

La KL se calcula sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta variante cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole); no esta pensado para GPU convencional en su formato empaquetado.
- Espacio en disco: 13,246 GB para `bfp4-packed/` y 22,802 GB para `bfp8-packed/`; el repositorio completo ocupa 34,2 GB.
- Software: `tensix-runner` version e4361257 o posterior; para descomprimir, `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`.
- Uso en GPU: solo tras descomprimir a bf16 y cargar con Transformers; en ese caso se aplican los requisitos del modelo base de 21B parametros (no detallados en la informacion disponible).
- VRAM estimada, latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs gpt-oss-20b Tensix BFP4 | 20,9B (3,6B activos) | No disponible | Apache 2.0 | Hugging Face, solo hardware Tensix |
| openai/gpt-oss-20b (base) | 20,9B (3,6B activos) | No disponible | Apache 2.0 | Hugging Face, uso general |
| openai/gpt-oss-120b | 117B (5,1B activos) | No disponible | Apache 2.0 | Hugging Face, GPU de 80 GB |

La comparativa se limita al ecosistema gpt-oss porque la informacion disponible no incluye otros modelos comparables. La diferencia clave de esta variante es el formato de pesos y el hardware objetivo, no las capacidades del modelo.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos empaquetados solo se cargan en NPU Tenstorrent Tensix con `tensix-runner`; no son utilizables directamente en GPU.
- Perdida de fidelidad por cuantizacion: la variante BFP4 presenta una KL media de 0,0636 frente a BF16, superior a la de BFP8 (0,0488), lo que puede degradar la calidad en tareas sensibles.
- Requiere el formato harmony del modelo base; su uso fuera de ese formato produce resultados incorrectos segun la model card original.
- La evaluacion KL se limita a ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- No se han publicado benchmarks de tareas estandar (razonamiento, codigo, matematicas) para esta variante.
- Licencia Apache 2.0 con politica de uso del modelo base; conviene revisar `USAGE_POLICY` antes de un despliegue comercial.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta variante; se heredan los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Formato harmony: https://github.com/openai/harmony
- Model card (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Demo: https://gpt-oss.com
