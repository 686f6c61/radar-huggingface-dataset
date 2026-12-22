# tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-SecGym-v4-LoRA

## Resumen

Tenet-Inkling-2-Mini-14B-A3B-SecGym-v4-LoRA es un adaptador LoRA (PEFT) publicado por tenet-lab sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a generacion de parches de codigo de seguridad, razonamiento sobre vulnerabilidades y salidas concisas con etiquetas think. El adaptador se distribuye en formato safetensors (PEFT) y tambien como GGUF para su uso directo con llama.cpp, e incluye recetas de perfilado de VRAM ("Strata") para presupuestos de 16, 24, 32 y 64 GB.

El modelo base se identifica en el nombre del repositorio como una arquitectura MoE de 14B parametros totales con 3B activos (A3B), lo que lo situa en la categoria de modelos compactos de mezcla de expertos aptos para inferencia en GPU de consumo. El adaptador esta liberado bajo licencia Apache-2.0, lo que facilita su integracion en flujos comerciales y de auditoria de seguridad.

Su relevancia actual radica en que combina un ajuste especifico para tareas de AppSec (evaluado con el benchmark propio SecGym-Eval) con una huella de memoria reducida y despliegue air-gapped mediante llama.cpp, un nicho poco cubierto por adaptadores genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible para el adaptador; el nombre del repo indica 14B en el base (A3B) |
| Parametros activos | No disponible; el sufijo A3B del base sugiere ~3B activos |
| Longitud de contexto | No disponible en la model card; las recetas Strata configuran 4096, 8192, 16384 y 32768 tokens segun VRAM |
| Tipos de cuantizacion | GGUF (f16 para el adaptador; Q4_K_M citado para el base compacto); kv_cache q8_0 y f16 en las recetas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre `thinkingmachines/Inkling-2-Mini`, un modelo de lenguaje de arquitectura transformer con mezcla de expertos segun la nomenclatura del repositorio (14B-A3B). El adaptador se ha entrenado especificamente para tareas de seguridad de codigo (generacion de parches, razonamiento sobre vulnerabilidades) y para producir salidas breves con etiquetas think, segun se describe en la model card.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican hiperparametros del LoRA (rango, alpha, modulos objetivo). El autor publica dos documentos tecnicos asociados (paper v4 y systems report) con DOI de Zenodo que probablemente contienen estos detalles, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto orientada a codigo y tareas de seguridad (parches, analisis de vulnerabilidades).
- Razonamiento con modo conciso y etiquetas think (salidas "terse").
- Generacion de parches de codigo de seguridad, evaluada con las metricas SecGym pass@4 y vuln_pass@4.
- Compatibilidad con llama.cpp mediante adaptador GGUF y con PEFT/transformers.
- Despliegue air-gapped segun la documentacion del proyecto.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Revision automatica de pull requests en busca de vulnerabilidades: el adaptador puede integrarse en un pipeline de CI/CD para generar parches candidatos sobre diffs de codigo, aprovechando su ajuste especifico en tareas SecGym.
- Generacion de parches de seguridad en produccion: con las metricas reportadas (pass@4 del 87,5% y vuln_pass@4 del 83,3%), es adecuado como primer filtro antes de revision humana.
- Auditoria de codigo en entornos air-gapped: al ejecutarse con llama.cpp y pesos GGUF locales, permite analizar codigo sensible sin salida a internet.
- Asistente de triaje de vulnerabilidades: el modelo puede razonar sobre hallazgos de SAST y proponer mitigaciones concisas gracias a sus salidas terse.
- Despliegue en estaciones de trabajo con GPU de consumo: las recetas Strata para 16 y 24 GB permiten ejecutar el modelo con contexto de 4K-8K tokens en hardware modesto.
- Evaluacion comparativa de seguridad: el benchmark SecGym-Eval publicado por el autor permite medir regresiones al actualizar el adaptador o el modelo base.
- Generacion de informes tecnicos breves: el modo terse con etiquetas think reduce el consumo de tokens en respuestas de analisis.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| SecGym pass@4 | 87,5% |
| SecGym vuln_pass@4 | 83,3% |
| Paired-SAFE | 100,0% |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; las recetas Strata del autor cubren perfiles de 16, 24, 32 y 64 GB con el base compacto en Q4_K_M.
- GPU recomendadas: no especificadas; los perfiles de 16-24 GB son compatibles con GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) segun los presupuestos declarados.
- Cabe en GPU de consumo: si, segun los perfiles de 16 GB y 24 GB documentados.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), PEFT + transformers; el proyecto menciona tambien kernels CUDA y Metal propios.
- Latencia y throughput: no disponibles.
- Configuracion de ejemplo: `llama-server -m base-Q4_K_M.gguf --lora adaptador-f16.gguf -ngl 99 -c 16384`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros adaptadores LoRA de seguridad ni con modelos base equivalentes en la informacion proporcionada. La unica referencia interna es el modelo base `thinkingmachines/Inkling-2-Mini` y la variante compacta `Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF` del mismo autor, sin metricas comparativas publicadas.

## Limitaciones y advertencias

- El adaptador es especifico para tareas de seguridad de codigo; su rendimiento en dominios generales no esta documentado y puede degradarse respecto al base.
- No se han publicado evaluaciones de sesgos, alucinacion ni robustez fuera del benchmark SecGym-Eval del propio autor.
- Los idiomas soportados no estan declarados; no hay garantia de comportamiento en castellano.
- Las metricas SecGym y Paired-SAFE provienen del autor y no han sido verificadas de forma independiente.
- La longitud de contexto real del modelo base no esta confirmada; las recetas Strata configuran valores de 4K a 32K segun VRAM, no como limite del modelo.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar tambien la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no incluida en la informacion.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- El adaptador requiere emparejarse con el base correcto y con la variante GGUF compatible; mezclas incorrectas pueden producir salidas incoherentes.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-SecGym-v4-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base compacto GGUF: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
