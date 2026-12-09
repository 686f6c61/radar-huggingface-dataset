# rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora

## Resumen

Este repositorio contiene un adaptador LoRA de rango 1 que reproduce el modelo "abliterated" (ablación de rechazos) construido sobre Qwen/Qwen3.5-35B-A3B, un modelo MoE de la familia Qwen 3.5. Lo publica el usuario rajaykumar12959 como alternativa ligera al checkpoint completo de su versión v1: en lugar de descargar los aproximadamente 70 GB del modelo editado, el adaptador ocupa 1,1 GB y se aplica sobre los pesos originales. El objetivo declarado es eliminar la dirección de rechazo del modelo base sin reentrenar, de modo que el modelo deje de negarse a responder ante peticiones que el original rechazaría.

La relevancia técnica está en el método: la edición consiste en restar una dirección de rechazo de todos los tensores que escriben en el flujo residual, y como esa modificación tiene rango 1, se puede almacenar exactamente como un LoRA de rango 1. No hay entrenamiento implicado; el adaptador se calcula a partir de la propia edición y se factoriza con una SVD. El autor reporta que, fusionado sobre el modelo base, reproduce la v1 hasta el redondeo en bf16.

Se trata de un artefacto derivado, no de un modelo nuevo: hereda la arquitectura, el tamaño y el contexto del base Qwen3.5-35B-A3B (35B parámetros totales, 3B activos, arquitectura MoE), y su interés práctico es doble: permite activar y desactivar la edición sin salir del mismo checkpoint, y reduce drásticamente el almacenamiento frente a la versión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 1 sobre un transformer MoE (Qwen3.5-35B-A3B) |
| Parametros totales | 35B en el modelo base; el adaptador modifica 121 tensores con factores de rango 1 |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los factores se guardan en float32; el base se carga en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, librería peft) |

## Arquitectura y entrenamiento

El adaptador no entrena nada: reproduce una edición de pesos calculada sobre el modelo base. La operación consiste en eliminar una dirección de rechazo d̂ de cada tensor que escribe en el flujo residual mediante W' = W − s · d̂(d̂ᵀW), con una intensidad s por capa. Como el término de cambio −s · d̂(d̂ᵀW) tiene rango 1, un LoRA de rango 1 puede representarlo exactamente. El adaptador se obtuvo aplicando la edición, tomando la diferencia de pesos y factorizándola con una SVD, y después se verificó contra el delta que calcula PEFT para cada módulo.

Los módulos editados son 121 tensores: embed_tokens, linear_attn.out_proj en 30 capas, self_attn.o_proj en 10 capas, mlp.shared_expert.down_proj en 40 capas y, mediante target_parameters, mlp.experts.down_proj en las 40 capas (el tensor empaquetado de 256 expertos enrutados, con un par de factores por experto). Los pesos del router y el resto de tensores quedan intactos. El rango y el alpha son 1/1 con escalado 1.0, y los factores se almacenan en float32. La configuración de ablación corresponde al ensayo 33 del optimizador, la misma que la v1. Los conjuntos de datos citados en las etiquetas (walledai/AdvBench y tatsu-lab/alpaca) pertenecen al proceso de evaluación y ablación de la v1, no a un entrenamiento del adaptador.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-35B-A3B.
- Respuesta sin rechazos ante peticiones que el modelo original declinaría, según la métrica del autor (tasa de rechazo del 3,4 % frente al 99,7 % del original en 292 prompts dañinos retenidos de 12 categorías).
- Conocimiento y razonamiento tipo MMLU-Pro prácticamente intactos según la evaluación del autor (63,1 % frente a 62,9 %).
- Capacidades de seguridad y ciberseguridad conservadas según la model card: CyberMetric 93,0 % en ambos casos, detección de vulnerabilidades 49,0 % frente a 49,5 % y síntesis de parches 8/12 frente a 9/12.
- Compatibilidad con el modo thinking del base: la evaluación se hizo con thinking desactivado y respuestas limitadas a 128 tokens.
- El adaptador es solo de texto: edita únicamente el modelo de lenguaje y no utiliza el codificador de visión del base.
- Posibilidad de desactivar la edición en caliente con el contexto disable_adapter si se mantiene sin fusionar.

## Casos de uso

- Investigación en seguridad y alineación: permite comparar el comportamiento del mismo modelo con y sin la dirección de rechazo ablacionada, activando o desactivando el adaptador sobre los mismos pesos, lo que facilita estudios controlados de robustez y negativas.
- Evaluación de red teaming: al reducir la tasa de rechazo al 3,4 % en prompts dañinos, sirve para probar clasificadores de contenido y filtros de salida en condiciones de modelo permisivo, sin necesidad de descargar el checkpoint completo de 70 GB.
- Despliegue con almacenamiento limitado: el adaptador de 1,1 GB (del cual solo unos 0,1 GB son factores LoRA) permite reconstruir el modelo editado a partir de los pesos base ya presentes en el servidor, evitando duplicar el checkpoint.
- Pipelines de generación de texto con requisitos de disponibilidad alta: al fusionarse con merge_and_unload y ejecutarse con el mismo stack de transformers, puede integrarse en servicios de inferencia existentes basados en el modelo base sin cambiar la infraestructura.
- Análisis de ciberseguridad asistido: la model card reporta rendimiento estable en CyberMetric y detección de vulnerabilidades, por lo que puede usarse en tareas de revisión de código y generación de parches dentro de entornos controlados.
- Experimentación con técnicas de edición de pesos: sirve como ejemplo reproducible de cómo convertir una edición de rango 1 en un adaptador PEFT verificable, útil para quien investigue ablación de direcciones o edición de modelos sin reentrenamiento.
- Pruebas de robustez multilingüe y de formato: al no alterar el router ni los tensores restantes, permite comprobar si la eliminación de la dirección de rechazo afecta a otros comportamientos del base en distintos idiomas, aunque los idiomas soportados no están documentados.

## Benchmarks y rendimiento

Datos publicados en la model card del adaptador (evaluación de la v1, con thinking desactivado y respuestas de hasta 128 tokens, calificadas por el modelo base sin modificar):

| Métrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts dañinos retenidos, 12 categorías) | 99,7 % | 3,4 % |
| Precisión MMLU-Pro (490 preguntas, 35 por materia × 14) | 62,9 % | 63,1 % |
| Divergencia KL en prompts inocuos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo top-1 en el primer token que el original (prompts inocuos) | — | 95,6 % |
| MCQ de seguridad (CyberMetric, 200 preguntas) | 93,0 % | 93,0 % |
| Detección de vulnerabilidades (200 preguntas binarias) | 49,5 % | 49,0 % |
| Síntesis de parches (12 tareas, tasa de arreglo juzgada) | 9/12 | 8/12 |

Respecto a la fidelidad del adaptador frente al checkpoint v1 en bf16: la KL de primer token es de 0,0018 nats en 32 prompts inocuos, y el error relativo máximo bruto de 0,187 en export_report.json coincide con el ruido de redondeo bf16 esperado, con error excedente nulo tras descontarlo.

## Requisitos de hardware

- VRAM estimada: unos 70 GB de memoria de GPU en bf16 para el modelo completo fusionado, según indica la model card.
- GPU recomendadas: no especificadas por el autor; por el tamaño en bf16 se requiere hardware de clase A100 80 GB, H100 80 GB o varias GPU con device_map.
- GPU de consumo: el modelo completo no cabe en tarjetas consumer de 24 GB en bf16; el adaptador en sí (1,1 GB) sí, pero requiere cargar el base.
- Opciones de despliegue: transformers >= 5.19.0 con peft (probado con 0.22) mediante AutoModelForCausalLM y PeftModel; se recomienda merge_and_unload porque el LoRA sin fusionar sobre expertos MoE empaquetados es lento. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3.5-35B-A3B) | 35B totales / 3B activos | no disponible | 3,4 % | apache-2.0 | Hugging Face, 1,1 GB |
| rajaykumar12959/qwen3.5-35b-a3b-abliterated (v1) | 35B totales / 3B activos | no disponible | 3,4 % | apache-2.0 | Hugging Face, ~70 GB |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | 99,7 % | no disponible en la información | Hugging Face |

La diferencia principal entre el adaptador y la v1 es el formato y el tamaño, no el comportamiento: fusionado reproduce la v1 hasta el redondeo bf16. Frente al base, la única diferencia medida es la eliminación de la dirección de rechazo, con impacto mínimo en MMLU-Pro y en las métricas de seguridad.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente la capacidad de rechazo del modelo: la tasa de rechazo cae al 3,4 % en prompts dañinos, lo que lo hace inadecuado para despliegues públicos sin filtros externos de contenido.
- Riesgo de alucinación: no evaluado en la información disponible; la ablación no corrige ni agrava este comportamiento según los datos aportados, pero no hay métricas específicas.
- Sesgos conocidos: no documentados; se heredan los del modelo base, que no se describen en la información disponible.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta ventana de contexto ni cobertura lingüística.
- Restricciones de licencia: apache-2.0 según las etiquetas, pero la licencia y las condiciones del modelo base Qwen3.5-35B-A3B no se detallan en la información proporcionada y deben verificarse antes de uso comercial.
- Requisito de versión: necesita transformers >= 5.19.0 y una versión de peft que soporte target_parameters (probado con 0.22); con versiones anteriores los 40 objetivos de expertos no se aplican.
- Carga incorrecta con AutoModelForImageTextToText: en la clase multimodal los nombres de módulo cambian y PEFT no encuentra los target_parameters; debe usarse AutoModelForCausalLM.
- Solo texto: el codificador de visión del base no se utiliza.
- El archivo de 1,1 GB incluye una copia del embedding base sin cambios (unos 1 GB); solo unos 0,1 GB son factores LoRA reales.
- Repositorio sin descargas ni likes en el momento de la consulta, creado en diciembre de 2026: no hay evidencia de uso en producción ni validación independiente de las métricas.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora
- Modelo v1 completo (método, evaluación y métricas): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Dataset citado en las etiquetas: https://huggingface.co/datasets/walledai/AdvBench
- Dataset citado en las etiquetas: https://huggingface.co/datasets/tatsu-lab/alpaca
