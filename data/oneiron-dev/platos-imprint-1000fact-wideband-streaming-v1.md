# oneiron-dev/platos-imprint-1000fact-wideband-streaming-v1

## Resumen

Plato's Imprint (wideband thousand-fact streaming imprint, v1) es un paquete de ediciones de pesos publicado por oneiron-dev dentro del proyecto Plato's Key. No es un modelo entrenado desde cero, sino un conjunto de actualizaciones de rango bajo calculadas en forma cerrada (sin fine-tuning por gradientes ni adaptadores) que transfieren mil hechos factuales desde un donante, `mistralai/Mistral-7B-v0.1`, a un receptor, `Qwen/Qwen2.5-7B`. El resultado se aplica sobre el receptor intacto mediante un loader que reconstruye cada actualizacion a partir de factores QR.

La relevancia tecnica esta en el metodo: edicion de modelos a escala de mil hechos simultaneos, con esquema de streaming por lotes, "background whitening" en capas intermedias, enrutamiento tardio y deshacer ciego en orden inverso. El repositorio solo distribuye las ediciones (1,3 GB), no los pesos base, que deben obtenerse por separado bajo sus propias licencias. La licencia del paquete es Apache 2.0.

Se trata de una publicacion de investigacion en interpretabilidad mecanica y edicion de modelos, con mediciones held-out de exactitud en parafrasis, preservacion de conocimiento no relacionado y capacidad de borrado quirurgico, no de un modelo listo para uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (edicion de pesos sobre Qwen/Qwen2.5-7B; donante Mistral-7B-v0.1) |
| Parametros totales | No disponible en la informacion (heredados del receptor Qwen2.5-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Factores QR y actualizaciones reconstruidas por `loader.py` (repo de 1,3 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: aplica "wideband weight imprinting" en forma cerrada sobre el receptor `Qwen/Qwen2.5-7B`, tomando como donante `mistralai/Mistral-7B-v0.1`. Las actualizaciones se calculan sin gradientes sobre los pesos y sin adaptadores (no hay LoRA ni similares), y se almacenan como factores QR que el loader recompone en tiempo de carga. El donante no es necesario en inferencia.

El metodo combina tres piezas: troncos de capas intermedias con "background whitening", enrutamiento tardio (late routing) y deshacer ciego en orden inverso (reverse-order blind unwinding). El esquema de streaming permite aplicar lotes secuenciales de ediciones manteniendo el estado acumulado mediante seguimiento de covarianza de fondo. El deshacer ciego usa las salidas previas a la escritura y las claves de edicion, no una copia de los pesos originales. No se documentan datos de entrenamiento (numero de tokens, composicion del dataset) ni etapas de RLHF o DPO, porque el proceso no es un entrenamiento supervisado clasico.

## Capacidades

- Edicion factual de pesos a escala de mil hechos simultaneos sobre Qwen2.5-7B.
- Streaming de ediciones por lotes secuenciales con retencion de lotes previos.
- Borrado quirurgico de ediciones concretas y deshacer ciego en orden inverso.
- Preservacion de conocimiento no relacionado con el receptor (medida en 0,920833 en r4).
- Especificidad por sujeto (vistas y no vistas) para evitar interferencia entre hechos.
- Reconstruccion determinista desde disco (diferencia maxima absoluta de pesos 0,0 tras recarga).
- No es un modelo conversacional ni soporta tool calling, agentes o vision segun la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanica: aplicar el paquete sobre Qwen2.5-7B para estudiar como se almacenan y recuperan hechos en capas intermedias, usando las metricas held-out como referencia reproducible.
- Auditoria de edicion de modelos: comparar la exactitud en parafrasis no vistas (0,588) frente a prompts canonicos (0,969) para evaluar la generalizacion de tecnicas de edicion sin gradientes.
- Borrado selectivo de conocimiento: usar el borrado quirurgico (indice de recuperacion de pesos 0,863158) para eliminar hechos concretos y medir el impacto en la retencion de parafrasis.
- Deshacer cambios en produccion experimental: aplicar el deshacer ciego en orden inverso (indice 0,957147) para revertir ediciones sin disponer de copia de los pesos originales.
- Evaluacion de streaming de ediciones: reproducir el ejemplo del cookbook con lotes secuenciales para medir la exactitud acumulada (0,637) frente a la linea base ingenua (0,4815).
- Plataforma de pruebas para metodos de edicion: servir como banco de comparacion frente a LoRA o fine-tuning completo en tareas de inyeccion factual a gran escala.
- Verificacion de integridad de despliegue: comprobar la reconstruccion determinista (diferencia 0,0 tras recarga) en pipelines de distribucion de pesos editados.

## Benchmarks y rendimiento

Resultados held-out de la ronda seleccionada r4 (fracciones, no porcentajes; una ronda sin repeticion):

| Check | Valor registrado |
|---|---:|
| Exactitud en parafrasis no vistas held-out | 0,588 |
| Exactitud en prompt canonico | 0,969 |
| Exactitud en parafrasis naturales no vistas | 0,614213 |
| Exactitud de preservacion de conocimiento no relacionado | 0,920833 |
| Exactitud de retencion de vecindad | 0,941176 |
| Especificidad mismo sujeto vistas | 0,76 |
| Especificidad mismo sujeto no vistas | 0,68 |
| Exactitud en parafrasis con donante barajado (nulo) | 0,145 |
| Indice de borrado ciego top-down | 0,96421 |
| Eliminacion de borrado parcial quirurgico | 0,863158 |
| Parafrasis retenidas tras borrado parcial quirurgico | 0,593333 |
| Exactitud acumulada de parafrasis en streaming | 0,637 |
| Exactitud de linea base ingenua en streaming | 0,4815 |
| Indice de deshacer ciego en orden inverso | 0,957147 |
| Diferencia maxima absoluta de pesos tras recarga desde disco | 0,0 |

Ronda sellada anterior:

| Ronda | Parafrasis | Preservacion | Indice de borrado top-down |
|---|---:|---:|---:|
| r3 | 0,588 | 0,920833 | 0,96421 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; depende del receptor Qwen2.5-7B y de la cuantizacion elegida, que tampoco se documenta.
- GPU recomendadas: no disponibles. El receptor es un modelo de 7B, por lo que en la practica requiere una GPU con VRAM suficiente para ese tamano, pero el paquete no especifica minimos.
- Compatibilidad con GPU de consumo: no confirmada; depende del receptor y de la cuantizacion aplicada, no del paquete de ediciones.
- Opciones de despliegue: el paquete se carga con `loader.py` sobre el receptor Qwen2.5-7B en formato transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el donante Mistral-7B-v0.1 no es necesario en inferencia; solo se requiere el receptor y el paquete de ediciones (1,3 GB).

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (paquetes de edicion de pesos a gran escala) ni datos de terceros para contrastar.

## Limitaciones y advertencias

- Escalar a mil ediciones simultaneas reduce la recuperacion en parafrasis y el margen de preservacion frente a paquetes mas pequenos.
- El streaming de actualizaciones exige seguimiento acumulado de covarianza de fondo.
- Las mediciones son pruebas de completado, no un benchmark conversacional.
- El donante puede contener errores; los hechos transferidos no estan garantizados como correctos.
- El deshacer ciego no certifica borrado de datos: usa salidas previas a la escritura y claves de edicion, no una copia de los pesos originales.
- El indice de borrado mide recuperacion de pesos relativa al tamano de la edicion, no la fraccion de hechos olvidados.
- Solo se distribuyen las ediciones; los modelos base deben obtenerse por separado bajo sus propias licencias.
- Licencia Apache 2.0 para el paquete, pero el uso del receptor Qwen2.5-7B y del donante queda sujeto a sus terminos respectivos.
- No se documentan idiomas soportados ni longitud de contexto; no se recomienda asumir capacidades conversacionales o multilingues no verificadas.
- Los datos de sesiones de investigacion del agente pueden licenciarse por separado (contacto: contact@oneiron.dev).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-1000fact-wideband-streaming-v1
- Modelo receptor: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo donante: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Cookbook (referenciado en la model card): COOKBOOK.md en el repositorio
- Loader (referenciado en la model card): loader.py en el repositorio
- Notebook de ejemplo: cookbook.ipynb en el repositorio
- Resultados legibles por maquina: results_summary.json en el repositorio
