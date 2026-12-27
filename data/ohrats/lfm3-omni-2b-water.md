# OhRats/LFM3-Omni-2B-Water

## Resumen

OhRats/LFM3-Omni-2B-Water es un paquete de cuantizaciones del modelo LiquidAI/LFM3-Omni-2B, publicado por el usuario OhRats el 21 de diciembre de 2026 y actualizado el 26 de diciembre del mismo ano. No es un modelo entrenado desde cero, sino una familia de pesos comprimidos en cuatro niveles de precision de bits por parametro (4.0b, 5.0b, 6.0b y 8.0b) generados mediante la herramienta Water, un formato de cuantizacion propio distribuido por el mismo autor.

El hito tecnico relevante es que, segun la model card, los cuatro paquetes reducen el peso de los ficheros a un rango de 1,69 GiB a 2,43 GiB, manteniendo alta fidelidad respecto al modelo original: entre el 87,1 % y el 97,7 % de coincidencia en la prediccion del siguiente token (top-1) sobre 2.046 tokens de WikiText-2. Ademas, el proceso incluye los embeddings de tokens y la cabeza de salida en el empaquetado, y aplica error feedback con las activaciones del propio modelo, una combinacion que suele permitir precisiones agresivas sin degradar tanto la calidad.

El repositorio ocupa 16,1 GB, lo que indica que contiene los cuatro paquetes y artefactos asociados, aunque la suma de los cuantizados documentados esta por debajo de 8 GiB. La ficha llama la atencion sobre la falta de licencia declarada y de idiomas especificados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-Omni-2B; paquete cuantizado para runtime Water) |
| Parametros totales | 2B (segun el nomeclatura del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4.0b, 5.0b, 6.0b y 8.0b bits por parametro en formato Water (trellis2d) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Water (libreria `water`, runtime propio para GPU NVIDIA) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B ni sobre su proceso de entrenamiento (tokens usados, composicion del dataset, si hubo RLHF, DPO o similares). La model card se limita a describir el proceso de cuantizacion.

Lo que si esta documentado es la tecnica de cuantizacion: el autor genera una transformacion tipo trellis2d con empaquetado de los embeddings y de la cabeza de salida, y cada uno de los cuatro paquetes incorpora error feedback obtenido a partir de las activaciones del propio modelo. La tabla de calidad reporta top-1 contra el original (proporcion de tokens siguientes predichos coincidentes) y KL (distancia entre distribuciones de prediccion, menor es mejor). Las metricas se midieron sobre 2.046 tokens de WikiText-2: 87,1 % / KL 0,061 para el paquete 4.0b, 92,5 % / 0,022 para el 5.0b, 94,5 % / 0,011 para el 6.0b y 97,7 % / 0,002 para el 8.0b.

## Capacidades

- Generacion de texto y prediccion de siguiente token preservando la distribucion del modelo base en distintos niveles de cuantizacion.
- Ejecucion sobre GPU NVIDIA mediante el runtime Water (segun la model card).
- Despliegue en cuatro puntos de equilibrio entre tamano y fidelidad: 1,69 GiB (4.0b), 1,86 GiB (5.0b), 2,03 GiB (6.0b) y 2,43 GiB (8.0b).
- No hay informacion publica en esta model card sobre tool calling, capacidades de agente, vision, audio u otras modalidades, pese a que el identificador del modelo base incluye "Omni".

## Casos de uso

- Despliegue en GPUs con poca VRAM disponible: el paquete 4.0b ocupa 1,69 GiB y conserva un 87,1 % de coincidencia top-1 con el original, adecuado cuando el espacio o la memoria son la restriccion principal.
- Evaluacion comparativa de cuantizaciones: la tabla de top-1 y KL sobre WikiText-2 permite elegir entre los cuatro niveles en funcion del margen aceptable de degradacion antes de integrar en produccion.
- Servicio de generacion de texto en entornos donde el runtime Water sea compatible (GPU NVIDIA), usando `water start lfm3-omni-2b:4.0b` como arranque directo.
- Integracion en pipelines de verificacion de calidad de cuantizacion: replicar las metricas top-1 y KL con las propias trazas de activaciones para validar que la fidelidad medida en WikiText-2 se mantiene en el dominio propio.
- Investigacion sobre cuantizacion agresiva: el paquete incluye embeddings y cabeza de salida empaquetados y error feedback, lo que resulta relevante para estudiar el efecto de estos componentes en la perdida de calidad.
- Uso como referencia en benchmarks internos de inferencia: comparar latencia y peso real en disco entre niveles 4.0b/5.0b/6.0b/8.0b para fijar el punto de operacion.

## Benchmarks y rendimiento

Las unicas metricas publicadas por el autor son las de fidelidad respecto al modelo original, medidas sobre 2.046 tokens de WikiText-2:

| Paquete | Tamano en disco | Top-1 | KL |
|---|---:|---:|---:|
| 4.0b | 1,69 GiB | 87,1 % | 0,061 |
| 5.0b | 1,86 GiB | 92,5 % | 0,022 |
| 6.0b | 2,03 GiB | 94,5 % | 0,011 |
| 8.0b | 2,43 GiB | 97,7 % | 0,002 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita; el tamano en disco de los paquetes oscila entre 1,69 GiB (4.0b) y 2,43 GiB (8.0b), a los que hay que sumar el estado de ejecucion (KV cache, activaciones y overhead del runtime).
- GPU recomendadas: la model card solo indica que Water funciona en GPU NVIDIA, sin listar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Water (libreria `water`), instalado mediante `curl -fsSL https://water.ohrats.party/install.sh | sh` y arrancado con `water start lfm3-omni-2b:4.0b`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OhRats/LFM3-Omni-2B-Water (4.0b-8.0b) | 2B (cuantizado) | No disponible | Top-1 87,1 %-97,7 % vs. base | No disponible | Repo Hugging Face (16,1 GB) |
| LiquidAI/LFM3-Omni-2B | 2B | No disponible | Original de referencia | No disponible | Repo base declarado |
| Otras cuantizaciones de LFM3-Omni-2B | 2B | No disponible | No disponible | No disponible | No disponible |

No hay informacion publicada en la informacion proporcionada para comparar con alternativas concretas de otros formatos (GGUF, AWQ, GPTQ) del mismo modelo base.

## Limitaciones y advertencias

- La licencia no esta declarada en el Hub: para uso comercial es imprescindible consultar primero la licencia del modelo base (LiquidAI/LFM3-Omni-2B).
- Las metricas de fidelidad (top-1 y KL) se han medido unicamente sobre 2.046 tokens de WikiText-2; no hay evidencia publicada de comportamiento en dominios largos, codigo, matematicas o conversaciones multi-turno.
- El paquete 4.0b pierde mas de un 12 % de coincidencia en el siguiente token respecto al original, lo que puede traducirse en degradaciones acumulativas en generaciones largas.
- El runtime Water es propietario del autor y solo soporta GPU NVIDIA; no hay via de despliegue documentada en CPU ni en otras plataformas.
- No se han publicado datos de sesgos, alucinacion, idiomas ni longitud de contexto, al no venir heredados en la model card.
- El repositorio de 16,1 GB incluye artefactos adicionales no descritos; el integrador debe comprobar que los paquetes no esten parcialmente descargados antes de fijar el despliegue.
- El modelo base es de reciente creacion (diciembre de 2026) y el paquete apenas ha sido actualizado, por lo que el ecosistema de herramientas y usuarios que lo validen es muy reducido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OhRats/LFM3-Omni-2B-Water
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Runtime Water: https://github.com/OhRats-Technologies/water
- Instalador de Water: https://water.ohrats.party/install.sh
