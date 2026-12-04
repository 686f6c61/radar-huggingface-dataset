# t4lus-sec/mpcl-ds41-adapters

## Resumen

MPCL Adapters es un conjunto de adaptadores de aprendizaje continuo publicados por t4lus-sec (Jacob J.W. Kim) para el modelo base DeepSeek-V4.1-Flash-1017, un MoE cuantizado de clase 750B (748,5B segun la model card). No se trata de un modelo autonomo, sino de pesos auxiliares que se acoplan a un motor de inferencia propio (`ds41d-s0ma`) para anadir memoria dispersa post-hoc y calibracion de comportamiento. El paquete incluye seis adaptadores: tres de memoria product-key (PKM) en distintas capas y profundidades, dos LoRA de atencion y un LoRA de calibracion conductual.

El trabajo se enmarca en el preprint "Post-Hoc Sparse Memory Retrofitting and Layered Behavioral Adaptation on a 750B-Class Quantized MoE LLM" (Kim, 2026, DOI 10.5281/zenodo.24640130). La propuesta tecnica consiste en inyectar memoria asociativa dispersa en capas intermedias (19 y 22) de un transformer MoE ya cuantizado, sin reentrenar el modelo base, y en aplicar LoRA de rango 16 sobre las capas 23 a 39 para ajustar atencion y habitos de respuesta.

Es relevante para investigadores que trabajen en retrofitting de memoria externa sobre modelos de gran escala, en aprendizaje continuo con huella de almacenamiento reducida (el repo completo ocupa 0,9 GB) y en tecnicas de adaptacion sobre pesos cuantizados EXL3. La licencia es MIT, aunque los pesos de personalidad (`s0ma`) se han omitido deliberadamente del release publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre transformer MoE cuantizado EXL3 (modelo base DeepSeek-V4.1-Flash-1017) |
| Parametros totales | No disponible para los adaptadores; modelo base de 748,5B segun la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en EXL3 (segun la model card); adaptadores en safetensors |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con SHA256SUMS.txt para verificacion) |

Desglose de adaptadores incluidos:

| Adaptador | Capa / tipo | Tamano | Slots o rango |
|---|---|---:|---|
| adapter-cuda13-v2-pkm-b1 | Capa 22, PKM dispersa | 202 MB | 7.857 slots |
| adapter-cuda13-v2-pkm-b1b2 | Capa 22, PKM con `--grow-memory` | 327 MB | 14.230 slots |
| adapter-cuda13-v2-pkm-l19-b1 | Capa 19, PKM (ablacion) | 216 MB | 8.570 slots |
| adapter-cuda13-v2-lora-b1 | Capas 23-39, LoRA de atencion | 50 MB | rank 16 |
| adapter-cuda13-v2-lora-b1b2 | Capas 23-39, LoRA con `--continue-lora` | 50 MB | rank 16 |
| adapter-lora-habit-v1 | Capas 23-39, LoRA de calibracion conductual | 50 MB | rank 16 |

## Arquitectura y entrenamiento

Los adaptadores se construyen sobre un modelo base DeepSeek-V4.1-Flash-1017 ya cuantizado en formato EXL3 y de escala 748,5B, presumiblemente con arquitectura MoE aunque el numero de expertos y parametros activos no se detalla en la informacion disponible. La innovacion principal es el retrofitting post-hoc de memoria product-key (PKM) en capas 19 y 22: en lugar de ampliar el contexto o reentrenar el modelo, se insertan memorias asociativas dispersas con un numero fijo de slots (7.857, 8.570 o 14.230 segun la variante) que actuan como almacenamiento clave-valor entrenable. La variante `--grow-memory` permite duplicar aproximadamente la capacidad de slots (de 7.857 a 14.230) continuando el entrenamiento.

En paralelo, se aplican LoRA de rango 16 sobre la atencion de las capas 23 a 39 (17 capas), con dos propositos: ajuste funcional (`adapter-cuda13-v2-lora-b1` y su continuacion `b1b2`) y calibracion de comportamiento (`adapter-lora-habit-v1`). El entrenamiento se realizo con CUDA 13 y el pipeline se denomina `CUDA13-CL`. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la informacion detallada se remite al repositorio `t4lus-sec/mpcl`. Los adaptadores estan pensados para cargarse exclusivamente en el motor `ds41d-s0ma`, que expone la variable de entorno `DS41_MEMORY_ADAPTER`.

## Capacidades

- Inyeccion de memoria asociativa dispersa sobre un LLM de gran escala sin reentrenar el modelo base.
- Ajuste de atencion en capas 23-39 mediante LoRA de rango 16.
- Calibracion conductual (estilo, habitos de respuesta) mediante el adaptador `lora-habit-v1`.
- Crecimiento controlado de memoria (`--grow-memory`) y continuacion de LoRA (`--continue-lora`) para iteraciones de aprendizaje continuo.
- Integracion con motor de inferencia CUDA/C++ propio (`ds41d-s0ma`).
- Verificacion de integridad de pesos mediante SHA-256.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Investigacion en memoria externa para LLM: cargar `adapter-cuda13-v2-pkm-b1` sobre DeepSeek-V4.1-Flash en el motor `ds41d-s0ma` para estudiar como la PKM de capa 22 modula la recuperacion de informacion en un MoE de 748,5B sin reentrenar el modelo.
- Experimentos de ablacion por capa: comparar `adapter-cuda13-v2-pkm-b1` (capa 22) con `adapter-cuda13-v2-pkm-l19-b1` (capa 19) para determinar en que profundidad la memoria product-key aporta mas ganancia en tareas de recall.
- Escalado de memoria: usar `adapter-cuda13-v2-pkm-b1b2` con 14.230 slots para evaluar la curva de rendimiento frente a capacidad de memoria, partiendo de la variante de 7.857 slots.
- Ajuste de comportamiento sin reentrenar el base: aplicar `adapter-lora-habit-v1` para alinear el estilo de respuesta en un despliegue de investigacion, manteniendo el modelo base intacto y con solo 50 MB adicionales.
- Aprendizaje continuo por fases: emplear `--continue-lora` para encadenar `adapter-cuda13-v2-lora-b1` y `b1b2` en un pipeline de adaptacion incremental sobre el mismo modelo cuantizado.
- Reproducibilidad de resultados: descargar el paquete completo (0,9 GB) y verificar con `sha256sum -c SHA256SUMS.txt` antes de reproducir los benchmarks publicados en `t4lus-sec/mpcl`.
- Despliegue en infraestructura propia: integrar los adaptadores en el motor CUDA/C++ `ds41d-s0ma` para servir el modelo base cuantizado con memoria retrofiteada en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `t4lus-sec/mpcl` (repositorio de GitHub) para los resultados verificados y los manifiestos de evaluacion.

## Requisitos de hardware

- Los adaptadores en si ocupan entre 50 MB y 327 MB, pero requieren cargar el modelo base DeepSeek-V4.1-Flash-1017 (748,5B, cuantizado EXL3), cuyo peso en VRAM no se especifica en la informacion disponible.
- GPU recomendadas: no disponible. Por el tamano del base, es previsible que requiera multiples aceleradores de clase A100/H100, pero no se confirma en la documentacion.
- Viabilidad en GPU de consumo: no disponible. El modelo base de 748,5B cuantizado excede con toda probabilidad la VRAM de una RTX 4090, aunque no se aporta la cifra exacta.
- Opciones de despliegue: exclusivamente el motor `ds41d-s0ma` (CUDA/C++, repositorio `t4lus-sec/ds41d-s0ma`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MPCL Adapters (este) | Adaptadores sobre base 748,5B | No disponible | MIT | safetensors | Requiere motor `ds41d-s0ma`; memoria PKM post-hoc |
| DeepSeek-V4.1-Flash-1017 (base) | 748,5B (MoE, EXL3) | No disponible | No disponible | EXL3 | Modelo base sobre el que se aplican los adaptadores |
| LoRA estandar (generico) | Depende del base | Depende del base | Segun autor | safetensors | No incorpora memoria PKM ni calibracion conductual por capas |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas; la informacion disponible no incluye benchmarks propios ni de terceros.

## Limitaciones y advertencias

- Los adaptadores no son un modelo autonomo: requieren el base DeepSeek-V4.1-Flash-1017 y el motor `ds41d-s0ma`; no funcionan con vLLM, llama.cpp ni otras runtimes convencionales.
- Los pesos de personalidad (`s0ma`) se han omitido del release publico, por lo que no es posible reproducir el comportamiento completo descrito en el preprint solo con este repositorio.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Cobertura idiomatica no declarada; se desconoce el comportamiento en castellano.
- El modelo base esta cuantizado en EXL3, lo que puede introducir perdidas de precision respecto al modelo original en tareas sensibles.
- La licencia MIT cubre los adaptadores, pero el uso del modelo base puede estar sujeto a condiciones adicionales no especificadas aqui.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.
- La fecha de creacion (2026-11-29) y el DOI de Zenodo deben contrastarse antes de citar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/t4lus-sec/mpcl-ds41-adapters
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24640130
- Repositorio de entrenamiento y benchmarks: https://github.com/t4lus-sec/mpcl
- Motor de inferencia CUDA/C++: https://github.com/t4lus-sec/ds41d-s0ma
