# queelius/rpsdg-qwen35-4b-calculus

## Resumen

RPSDG Qwen3.5-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Alexander Richard Towell (queelius) y publicado bajo licencia Apache 2.0. Su proposito es especializar el modelo en integracion simbolica mediante un procedimiento de auto-mejora sin profesor ni aprendizaje por refuerzo: se generan trazas de razonamiento verificadas con SymPy a partir de testigos compactos de arboles de diferenciacion (RPSDG), y luego se eliminan esos testigos antes del ajuste supervisado.

El adaptador se entrena sobre 700 trazas verificadas y modifica todas las proyecciones lineales del transformer (atencion lineal, atencion completa y MLP) con un rango LoRA de 32. Es un ejemplo de destilacion de razonamiento auto-generado en un dominio formal, y resulta relevante porque demuestra mejoras sustanciales en tareas de calculo simbolico con un coste de entrenamiento muy bajo (88 pasos de optimizador, 2 epocas).

El modelo hereda la arquitectura y el tamano del base Qwen3.5-4B (4 mil millones de parametros), pero el repositorio solo contiene los pesos del adaptador (0,3 GB), no el modelo completo. No se dispone de informacion sobre la longitud de contexto nativa del base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B (atencion lineal + atencion completa + MLP) |
| Parametros totales | 4B (modelo base); adaptador LoRA r=32, alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer de 4B parametros con capas de atencion lineal y atencion completa. El LoRA tiene rango 32, alpha 64 y dropout 0,05, y se inyecta en todas las proyecciones lineales, de atencion y MLP. El entrenamiento se realiza en modo no-thinking, con dos epocas, tamano de batch efectivo 16, LR coseno de 1,5e-4, semilla 42 y perdida solo sobre tokens del asistente, totalizando 88 pasos de optimizador.

El procedimiento RPSDG (Reverse-Process Self-Distillation Generation) parte de testigos compactos de unos 100 tokens que describen arboles de diferenciacion. El modelo base genera trazas de integracion auto-narradas que se verifican con SymPy; solo las correctas se conservan. Antes del SFT se eliminan los testigos, de modo que el adaptador aprende a razonar sin acceso al atajo. Se trata de auto-mejora sin profesor externo y sin RL, con 700 ejemplos verificados.

## Capacidades

- Integracion simbolica: resolucion de integrales indefinidas y definidas con razonamiento paso a paso verificado.
- Razonamiento matematico formal: derivacion y manipulacion algebraica asociada al calculo.
- Generacion de trazas de razonamiento auto-narradas en modo no-thinking.
- Especializacion en un dominio acotado (calculo simbolico), no un modelo de proposito general.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingue especifico.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Asistente de calculo simbolico en entornos educativos: el adaptador resuelve integrales mostrando el proceso, util para generar soluciones explicadas en plataformas de aprendizaje.
- Verificacion automatica de ejercicios: integrado en un pipeline que compara la salida del modelo con SymPy para validar respuestas de estudiantes.
- Generacion de datasets de razonamiento matematico: produce trazas paso a paso que pueden filtrarse y reutilizarse para entrenar otros modelos.
- Preprocesado en sistemas de algebra computacional: el modelo propone una forma cerrada que luego se confirma con un CAS, reduciendo busquedas.
- Investigacion en auto-mejora: sirve como referencia reproducible del metodo RPSDG para experimentos de destilacion sin profesor.
- Prototipado de tutores de matematicas: con contexto suficiente del base, puede mantener dialogos multi-turno sobre un problema de integracion concreto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto `eval_clean_300` (niveles T3/T4/T5), OOD real (142 problemas) y OOD compuesto (37 problemas):

| Modelo | Train N | eval_clean_300 | OOD real | OOD comp | Tokens medios OOD |
|---|---:|---:|---:|---:|---:|
| 4B Base | 0 | 41,0% (73/30/20%) | 78,2% (111) | 64,9% | 980,6 |
| self_forward_k1 | 649 | 43,3% (73/37/20%) | 78,2% (111) | 64,9% | 992,6 |
| self_forward_k3 | 822 | 45,0% (74/36/25%) | 80,3% (114) | 67,6% | 972,0 |
| star_rationalize_k1 | 776 | 49,0% (77/47/23%) | 75,4% (107) | 64,9% | 942,2 |
| matched700_star | 700 | 48,3% (77/44/24%) | 80,3% (114) | 75,7% | 933,2 |
| matched700_rpsdg (este) | 700 | 63,7% (92/68/31%) | 87,3% (124) | 78,4% | 762,8 |

Pruebas de McNemar pareadas: frente a `matched700_star` en `eval_clean_300`, +57/-11 (p = 1,28e-8); frente al 4B base, +74/-6 (p = 5,40e-16) y +17/-4 en OOD real (p = 0,0072). El adaptador reduce ademas el numero de tokens generados en OOD (762,8 frente a 980,6 del base).

## Requisitos de hardware

- El adaptador pesa 0,3 GB; requiere cargar el modelo base Qwen3.5-4B en BF16 (aproximadamente 8 GB de VRAM) o en cuantizacion de 4 bits (aproximadamente 2,5-3 GB).
- GPU recomendadas: A100 o H100 para lotes grandes; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia individual.
- Cabe en GPU de consumo con cuantizacion de 4 u 8 bits; en BF16 requiere al menos 8-10 GB de VRAM.
- Despliegue: PEFT con transformers, vLLM con soporte LoRA, TGI con adaptadores; llama.cpp/Ollama solo si se fusionan los pesos y se convierten a GGUF.
- Latencia y throughput: no disponibles; la model card reporta una reduccion del 22% en tokens generados en OOD respecto al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | eval_clean_300 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| matched700_rpsdg (este) | 4B + LoRA | no disponible | 63,7% | Apache 2.0 | Hugging Face |
| matched700_star | 4B + LoRA | no disponible | 48,3% | no disponible | no disponible |
| Qwen3.5-4B base | 4B | no disponible | 41,0% | no disponible | Hugging Face |
| self_forward_k3 | 4B + LoRA | no disponible | 45,0% | no disponible | no disponible |

Las alternativas comparadas son variantes del mismo estudio sobre el mismo base, por lo que la comparacion es directa y controlada.

## Limitaciones y advertencias

- Especializado exclusivamente en integracion simbolica; su rendimiento en tareas generales puede degradarse respecto al base.
- Riesgo de alucinacion en pasos intermedios; se recomienda validar con SymPy u otro CAS en produccion.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio.
- El repositorio solo contiene el adaptador; es obligatorio descargar el modelo base por separado y respetar su licencia.
- Entrenado en modo no-thinking; el comportamiento en modo thinking no esta documentado.
- Conjunto de entrenamiento pequeno (700 ejemplos) y una sola semilla; la robustez fuera de la distribucion evaluada no esta garantizada.
- Sin descargas ni likes en el momento de la consulta; no hay validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/queelius/rpsdg-qwen35-4b-calculus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/queelius/rpsdg-calculus
- Paper (DOI): https://doi.org/10.5281/zenodo.24990069
- ORCID del autor: https://orcid.org/0000-0001-6443-9897
