# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Ornith 1.5 35B A3B (desarrollado por ornith-ai) realizada por Xylolabs, especificamente empaquetada para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.660.610.688 parametros totales y aproximadamente 3B parametros activos por token (segun la nomenclatura A3B), disenado para generacion de texto en ingles y coreano.

El problema que resuelve esta version concreta es el despliegue eficiente del modelo base en hardware Tenstorrent, un ecosistema alternativo a las GPU convencionales. Xylolabs aplica cuantizacion de bloque en punto flotante (block floating point, BFP): los expertos enrutados se almacenan en bfloat4_b, mientras que la atencion, los expertos compartidos y la cabeza LM usan bfloat8_b; el resto de pesos permanece en bf16. Los pesos se guardan como tiles nativos de Tensix (TT-NN) en lugar de safetensors convencionales.

Es relevante porque ofrece una ruta de inferencia cuantizada a 4 bits para un MoE de 35B en NPU de Tenstorrent, con una divergencia media de KL de 0,058006 frente a BF16 medida sobre 8.188 posiciones en textos en ingles y coreano. Los pesos de vision y de prediccion multi-token (MTP) se omiten y el drafting especulativo esta deshabilitado, por lo que se trata de un artefacto estrictamente de decodificacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: expertos enrutados bfloat4_b; atencion, expertos compartidos y LM head bfloat8_b; resto bf16 |
| Idiomas soportados | en, ko |
| Licencia | MIT (componentes heredados de Qwen3.5 bajo Apache 2.0) |
| Formato de pesos | Tiles Tensix TT-NN empaquetados (tensix_pack.json, quant4.json); no safetensors estandar |
| Tamano del repo | 21,2 GB |
| Divergencia KL media vs BF16 | 0,058006 (8.188 posiciones, en/ko) |
| Requiere | tensix-runner e4361257 o posterior |
| Transformers (para unpack) | 5.23.0 con PyTorch |

## Arquitectura y entrenamiento

El modelo base Ornith 1.5 35B A3B es un transformer de mezcla de expertos con 34,66 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card de esta version cuantizada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base original, no incluida en la informacion disponible. La licencia indica que el modelo hereda componentes de Qwen3.5 (Apache 2.0, Copyright 2026 Alibaba Cloud), lo que sugiere una base arquitectonica derivada de esa familia.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion de Xylolabs (tensix-bfp-gptq), que convierte los pesos a formato de bloque en punto flotante y los empaqueta como tiles nativos de Tensix para ejecucion directa en NPU. La cuantizacion es selectiva por tipo de capa: los expertos enrutados, que dominan el volumen de parametros, se comprimen a 4 bits, mientras que las capas mas sensibles (atencion, expertos compartidos, cabeza de salida) se mantienen a 8 bits y el resto en bf16. El empaquetado elimina los pesos de vision y MTP y desactiva el drafting especulativo. La carpeta empaquetada conserva valores identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y respuesta a preguntas en modalidad de decodificacion de texto.
- Inferencia cuantizada a 4 bits sobre NPU Tenstorrent Tensix mediante tensix-runner.
- Desempaquetado a bf16 para uso con Transformers 5.23.0 y PyTorch.
- No incluye capacidades de vision (pesos omitidos en esta version).
- No incluye prediccion multi-token ni decodificacion especulativa (drafting deshabilitado).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un MoE de 35B en NPU Tensix usando tensix-runner, aprovechando el empaquetado nativo de tiles para evitar conversion en tiempo de ejecucion.
- Servicio de generacion de texto en ingles y coreano: el modelo cubre ambos idiomas y puede atender peticiones de completado y respuesta en esas lenguas.
- Evaluacion de cuantizacion BFP4: usar el artefacto como referencia para medir el impacto de la cuantizacion a 4 bits en calidad, con el dato de KL 0,058006 como linea base.
- Investigacion en aceleradores alternativos: comparar rendimiento y calidad frente a despliegues en GPU con el mismo modelo base, aislando el efecto del hardware.
- Prototipado de pipelines de decodificacion de texto en entornos con restricciones de memoria, dado el tamano empaquetado de 21,2 GB frente al modelo en bf16.
- Reproducibilidad y auditoria: el repositorio incluye BENCHMARKS.md y NOTICE con la herencia de licencias, util para validar el proceso de cuantizacion en entornos de investigacion.
- Fine-tuning posterior sobre bf16: desempaquetar con tensix_bfp.packed a un checkpoint bf16 y reutilizar el modelo en flujos estandar de Transformers.

## Benchmarks y rendimiento

La informacion disponible solo reporta la divergencia KL frente a BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,058006 |
| Cobertura de la medicion | 8.188 posiciones, textos en ingles y coreano |
| Tamano empaquetado | 21,242 GB |

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix; no esta pensado para GPU convencional en su formato empaquetado.
- Software: tensix-runner e4361257 o posterior para ejecucion directa; Transformers 5.23.0 y PyTorch para desempaquetar a bf16.
- VRAM/GPU: no disponible; el artefacto esta orientado a NPU, no a VRAM de GPU.
- Despliegue en GPU: solo tras desempaquetar a bf16 con tensix_bfp.packed; en ese caso el modelo ocupa aproximadamente el tamano de un checkpoint bf16 de 35B (no cuantificado).
- Opciones de despliegue: tensix-runner (nativo); Transformers tras desempaquetado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 (este) | 34,66B totales, ~3B activos | no disponible | BFP4/BFP8 selectiva | MIT | NPU Tenstorrent Tensix |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 34,66B totales, ~3B activos | no disponible | bf16 | MIT | GPU/CPU generico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: los pesos de vision y MTP se omiten; el modelo no procesa imagenes.
- Sin decodificacion especulativa: el drafting esta deshabilitado, lo que puede reducir el throughput frente a la version base con MTP.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- Divergencia de calidad por cuantizacion: KL media de 0,058006 frente a BF16 implica degradacion medible, mayor en tareas sensibles a precision.
- Formato propietario de facto: los pesos son tiles Tensix empaquetados, no safetensors estandar; requieren tensix-runner o desempaquetado previo.
- Dependencia de version: exige tensix-runner e4361257 o posterior; versiones anteriores no cargaran los pesos.
- Licencia: MIT para el modelo, pero los componentes heredados de Qwen3.5 mantienen Apache 2.0 y Copyright 2026 Alibaba Cloud; revisar NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de los modelos de lenguaje.
- Sesgos: no documentados en la informacion disponible.
- Contexto maximo: no disponible, lo que impide planificar cargas de contexto largo con precision.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Runner de inferencia (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
