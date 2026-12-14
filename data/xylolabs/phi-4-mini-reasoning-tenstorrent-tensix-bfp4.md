# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-mini-reasoning, desarrollada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tensix de Tenstorrent. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos del modelo base de Microsoft a un formato de coma flotante por bloques (block floating point, BFP) empaquetado en tiles Tensix, pensado para ejecutarse con el stack tt-metal/ttnn y el runner propio del autor.

El modelo base Phi-4-mini-reasoning es un transformer denso de la familia Phi-4 de Microsoft, especializado en razonamiento de varios pasos y en generar cadenas de pensamiento antes de responder. Esta version cuantizada conserva la licencia MIT del modelo original y se distribuye unicamente en ingles, con pesos almacenados como bytes de tile Tensix en lugar de safetensors convencionales.

La relevancia de esta ficha radica en que ejemplifica un caso de cuantizacion hardware-especifica: no es un GGUF ni un AWQ generico, sino un artefacto atado a un backend concreto (tensix-runner e4361257 o posterior). Su interes es practico para quienes despliegan modelos en hardware Tenstorrent, y su utilidad fuera de ese ecosistema es limitada, ya que requiere desempaquetado previo para usarse con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: microsoft/Phi-4-mini-reasoning) |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; empaquetado en tiles Tensix |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | tensix_pack.json y quant4.json (bytes de tile TT-NN); desempaquetable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini de Microsoft, disenado para razonamiento con cadenas de pensamiento. Xylolabs no reentrena el modelo: aplica una cuantizacion de coma flotante por bloques sobre los pesos originales, asignando bfloat4_b a las capas MLP y bfloat8_b a las capas de atencion, manteniendo el resto en bf16. El resultado se empaqueta como tiles Tensix, el formato nativo de los aceleradores de Tenstorrent, de modo que el modelo se carga directamente en el hardware sin conversion en tiempo de ejecucion.

La model card reporta una divergencia media de KL respecto a BF16 de 1,162884, calculada sobre 16.192 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Esta metrica cuantifica cuanto se desvia la distribucion de salida del modelo cuantizado respecto al original en bf16; un valor de esa magnitud indica una degradacion apreciable que conviene validar en la tarea concreta antes de usar el modelo en produccion. No se detalla el proceso de calibracion, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento de varios pasos (el modelo base genera cadenas de pensamiento antes de la respuesta final).
- Razonamiento matematico y logico, heredado de la especializacion del modelo base Phi-4-mini-reasoning.
- Generacion de codigo, dentro de las capacidades del modelo base.
- Inferencia sobre aceleradores Tensix de Tenstorrent mediante tensix-runner.
- Desempaquetado a un checkpoint bf16 compatible con Transformers para su uso fuera de hardware Tenstorrent.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4-packed con tensix-runner para servir un modelo de razonamiento directamente sobre NPUs Tensix, sin GPU convencional.
- Razonamiento asistido en entornos con restricciones de memoria: la cuantizacion BFP4 reduce el peso del modelo respecto a bf16, lo que permite ejecutarlo en configuraciones de memoria mas ajustadas dentro del ecosistema Tensix.
- Evaluacion de cuantizacion: usar la metrica de KL reportada y el desempaquetado a bf16 para comparar la calidad del modelo cuantizado frente al original en tareas concretas antes de adoptarlo.
- Prototipado de pipelines de razonamiento: generar cadenas de pensamiento para tareas de matematicas o logica en ingles, aprovechando la especializacion del modelo base.
- Investigacion sobre formatos block floating point: servir como referencia practica de cuantizacion bfloat4_b/bfloat8_b aplicada a un transformer de razonamiento.
- Integracion en toolchains de Tenstorrent: usar tt-metal, ttnn o tt-forge para incorporar el modelo en flujos de compilacion y despliegue propios del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la divergencia de KL frente a BF16:

| Metrica | Valor |
|---|---|
| KL media a BF16 (BFP4) | 1,162884 |
| Cobertura de la metrica | 16.192 posiciones (WikiText-2 test y Wikipedia en coreano) |
| Tamano empaquetado | 4,689 GB |

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent; el modelo no esta pensado para GPU convencional en su formato empaquetado.
- VRAM estimada: no disponible; el modelo se ejecuta sobre memoria del acelerador Tensix, no sobre VRAM de GPU.
- GPU recomendadas: no aplica para el formato empaquetado; para la version desempaquetada en bf16 se requiere hardware compatible con Transformers, con requisitos no especificados.
- Cabe en GPU de consumo: no disponible para el formato empaquetado; depende del hardware Tensix disponible.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato empaquetado; Transformers tras desempaquetar a bf16 con tensix_bfp.packed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | Tiles Tensix BFP4 | MIT | Hugging Face (136 descargas) |
| microsoft/Phi-4-mini-reasoning | no disponible | no disponible | safetensors (bf16) | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-mini-reasoning (GGUF, AWQ) | no disponible | no disponible | GGUF / otros | MIT (heredada) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La diferencia principal frente al modelo original es el formato de pesos y el backend de ejecucion, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- La divergencia de KL de 1,162884 frente a BF16 indica una degradacion medible de la distribucion de salida; conviene validar la calidad en la tarea objetivo.
- El modelo solo soporta ingles; el coreano aparece unicamente en el conjunto de evaluacion de la metrica de KL, no como idioma soportado.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no cargaran los pesos.
- El formato empaquetado esta atado al hardware Tensix de Tenstorrent; fuera de ese ecosistema es necesario desempaquetar a bf16.
- La carpeta desempaquetada (bfp4/) fue eliminada el 2026-12-12; solo queda la version empaquetada, lo que obliga a desempaquetar para usar Transformers.
- Riesgo de alucinacion inherente a los modelos de razonamiento y generacion de texto; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT, igual que el modelo base, lo que permite uso comercial; no obstante, el aviso NOTICE del autor debe conservarse.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano del modelo a partir de los 4,7 GB del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, dentro del repositorio del modelo)
