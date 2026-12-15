# zzongyoo/qwen35-4b-metro-kg-74-schema

## Resumen

`zzongyoo/qwen35-4b-metro-kg-74-schema` es un adaptador LoRA de extraccion de grafos de conocimiento (KG) entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario zzongyoo y su proposito concreto es leer un esquema y un documento y devolver en JSON las entidades, relaciones y eventos extraidos, ajustandose al esquema proporcionado en lugar de a un esquema fijo memorizado.

El dominio de entrenamiento es el metro de Seul: informacion de transbordos por linea de salida y especificaciones de instalacion de ascensores, extraida de 395 documentos oficiales. La variante "schema" se entrena con el mismo corpus presentado bajo tres esquemas distintos (centrado en relaciones, centrado en eventos y con relaciones parcialmente excluidas) para reducir la tendencia del primer adaptador a responder solo con el esquema visto en entrenamiento.

Es relevante como caso practico de extraccion estructurada con modelos pequenos (base de 4B) y como ejemplo de evaluacion rigurosa de robustez frente a cambios de esquema, con metricas de triple F1 y conteo de salidas fuera de esquema. La licencia es Apache 2.0 y el adaptador se distribuye tambien en formato GGUF para despliegue con llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; rank 16, alpha 32, all-linear |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B no detalla parametros en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 (usado en evaluacion publica dev) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena con BF16 LoRA y SFT desde el modelo original Qwen/Qwen3.5-4B (no desde el primer adaptador). Configuracion: rank 16, alpha 32, todas las capas lineales, learning rate 1e-4, 2 epocas, longitud maxima 3072, batch 2 con acumulacion de gradiente 8. El entrenamiento se ejecuto en una NVIDIA RTX PRO 4500 de 32 GB durante 89,1 minutos, con un pico de 14,1 GB de memoria. El checkpoint seleccionado es el paso 97 (epoca 1), con perdida de validacion 0,01644 frente a 0,01647 en el paso 194.

Los datos provienen de `zzongyoo/metro-kg-extraction-74-v2`: 395 documentos de fuentes oficiales del metro de Seul, divididos por estacion en train 272, validation 40 y test 83. Al corpus se anadieron 480 filas de guias de politica y datos comunes de cine coreano, mas 816 filas generadas transformando los 272 documentos de train en tres esquemas distintos. Total: train 1.545 filas, validation 63, test 83. Las respuestas se generaron por codigo a partir de tablas originales; solo 30 filas fueron revisadas manualmente y las filas transformadas no se revisaron. Se corrigieron tres documentos de train a los que les faltaba el piso subterraneo / M en la respuesta original.

## Capacidades

- Extraccion de entidades, relaciones y eventos en JSON a partir de un esquema y un documento proporcionados en el prompt.
- Adaptacion al esquema indicado en la entrada: en la evaluacion con esquemas variados produjo 0 salidas fuera de esquema, frente a 118 del primer adaptador.
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Dominio especializado en transporte urbano coreano: transbordos por linea de salida y especificaciones de ascensores.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Construccion de grafos de conocimiento sobre normativa de transporte: el modelo convierte documentos oficiales de estaciones en tripletas JSON listas para cargar en una base de datos de grafos, gracias al ajuste sobre 395 documentos del metro de Seul.
- Extraccion con esquemas variables en pipelines ETL: al aceptar el esquema en el prompt y mantener 0 salidas fuera de esquema en la evaluacion con 120 filas de esquema variado, permite reutilizar el mismo adaptador cuando cambia el modelo de datos destino.
- Normalizacion de tablas de especificaciones tecnicas: las respuestas se generaron por codigo desde tablas originales, por lo que el adaptador reproduce fielmente campos como dimensiones de ascensores y plantas.
- Clasificacion y enriquecimiento de guias de politica: el entrenamiento incluye 480 filas de guias de politica y datos comunes, lo que permite extraer relaciones de documentos normativos no estrictamente ferroviarios.
- Prototipado en local con llama-server: el adaptador se distribuye en GGUF Q8_0 y se lanza con `llama-server -hf zzongyoo/qwen35-4b-metro-kg-74-schema:Q8_0 --port 8090`, adecuado para entornos sin GPU de gran memoria.
- Evaluacion comparativa de robustez a esquemas: sirve como referencia metodologica para medir triple F1 y salidas fuera de esquema al cambiar el esquema de extraccion.
- Extraccion de eventos y relaciones en dominios con esquema reducido: la variante con relaciones parcialmente excluidas cubre escenarios donde solo interesa un subconjunto de las relaciones.

## Benchmarks y rendimiento

Evaluados con el `scorers.py` oficial del autor:

| Metodo | Triple F1 validation propio | Triple F1 test propio | F1 validation con esquema variado (120 filas) | Puntuacion de ranking dev publico |
|---|---:|---:|---:|---:|
| Qwen original | 0,828 | no medido | no medido | no medido |
| SFT, primer adaptador | 1,000 | 1,000 | 0,816 | 0,224 |
| SFT, este adaptador | 1,000 | 0,999 | 1,000 | 0,223 |

En el conjunto dev publico (129 documentos, GGUF Q8_0): triple F1 0,350 (frente a 0,390 del primer adaptador), tasa de respuesta a preguntas CQ 5/52 (frente a 3/52) y puntuacion de ranking 0,223. En el conjunto dev publico de informes anuales, las salidas fuera de esquema fueron 1,88 por documento, mas que el primer adaptador.

## Requisitos de hardware

- El adaptador se entreno con un pico de 14,1 GB en una NVIDIA RTX PRO 4500 de 32 GB; no se publica VRAM de inferencia.
- El modelo base es Qwen3.5-4B; el tamano del repositorio es de 4,6 GB, dato que no debe usarse para inferir VRAM.
- Despliegue documentado: llama-server con cuantizacion GGUF Q8_0.
- No se publican latencias ni throughput.
- No se indica compatibilidad con vLLM, TGI u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Triple F1 test propio | Esquema variado F1 | Licencia |
|---|---|---|---|---|---|
| zzongyoo/qwen35-4b-metro-kg-74-schema | LoRA sobre Qwen3.5-4B | no disponible | 0,999 | 1,000 | Apache 2.0 |
| zzongyoo/qwen35-4b-metro-kg-74 (primer adaptador) | LoRA sobre Qwen3.5-4B | no disponible | 1,000 | 0,816 | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre) | no disponible | no medido | no medido | no disponible |

No se dispone de otros modelos comparables de extraccion de KG en coreano en la informacion proporcionada.

## Limitaciones y advertencias

- En documentos de forma distinta a la del dominio (informes anuales del conjunto dev publico), las salidas fuera de esquema suben a 1,88 por documento y la tasa de respuesta a preguntas multi-salto baja.
- La evaluacion con esquema variado se construyo sobre los mismos 40 documentos de validation, por lo que no garantiza rendimiento ante esquemas completamente nuevos.
- El conjunto de test propio de 83 documentos ya se uso en la evaluacion del primer adaptador: es una medicion repetida.
- Las filas transformadas de esquema se generaron por codigo sin revision humana; solo 30 filas tienen revision manual.
- El modelo solo cubre coreano; no hay soporte documentado de otros idiomas.
- No puede determinar el estado operativo en tiempo real de instalaciones ni rutas de transbordo sin escalones a partir de su salida.
- Riesgo de alucinacion no cuantificado; no se publican sesgos conocidos.
- Uso comercial permitido por Apache 2.0, pero el dominio de entrenamiento es muy especifico y la generalizacion fuera de el es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/zzongyoo/qwen35-4b-metro-kg-74-schema
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/zzongyoo/metro-kg-extraction-74-v2
- Primer adaptador: https://huggingface.co/zzongyoo/qwen35-4b-metro-kg-74
