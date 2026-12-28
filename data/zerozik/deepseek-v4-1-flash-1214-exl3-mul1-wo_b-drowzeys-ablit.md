# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit es una cuantizacion EXL3 derivada de DeepSeek-V4.1-Flash-1214, un modelo de mezcla de expertos (MoE) multimodal. La publica el usuario zerozik sobre el checkpoint EXL3 de 2.9 bits por peso (2.9bpw) de Mia-AiLab, y aplica modificaciones de abliteracion utilizando claves de drowzeys. El pipeline declarado es image-text-to-text, por lo que acepta entrada de texto e imagen.

El modelo esta empaquetado para exllamav3 y optimizado para hardware DGX Spark, con el sufijo tensorfold, de modo que su uso previsto es inferencia local en dispositivos de una sola unidad con memoria unificada. Con el checkpoint EXL3 de 2.9bpw como base, el repo ocupa aproximadamente 0,7 GB.

Es relevante ahora porque combina una ventana de contexto de un modelo de nivel frontera con una cuantizacion agresiva de bits y variantes abliteradas; sin embargo, la ficha solo puede documentar los metadatos disponibles. Varios datos tecnicos clave, como el numero de parametros totales, el contexto exacto o los benchmarks, no estan publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), cuantizacion EXL3; detalles de arquitectura no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 2.9 bits por peso (2.9bpw) |
| Idiomas soportados | etiquetas: en, zh, ru; capacidades reales no detalladas |
| Licencia | mit |
| Formato de pesos | EXL3 para la libreria exllamav3 (tensorfold) |

## Arquitectura y entrenamiento

El modelo base declarado es Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw, un checkpoint EXL3 de 2.9bpw. Las etiquetas confirman que la arquitectura es MoE y multimodal, con soporte de pipelines de image-text-to-text. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO.

Esta variante concreta aplica abliteracion mediante claves de drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo y consta como tensorfold, orientado a DGX Spark. El repo incluye un dataset de benchmarks propio: zerozik/dsv41-1214-dgx-spark-benchmarks.

## Capacidades

- Generacion de texto en formato multimodal image-text-to-text
- Procesamiento de entradas que combinan imagen y texto
- Razonamiento textual y codigo, segun el modelo DeepSeek base (no verificado en detalle en la fuente)
- Uso previsto en entornos locales con exllamav3 y hardware DGX Spark
- Idiomas declarados en etiquetas: ingles, chino y ruso
- Variante abliterada: modifica el comportamiento de rechazo del modelo base

## Casos de uso

- Asistente local multimodal en DGX Spark: el modelo cabe en un unico dispositivo con el formato EXL3 de 2.9bpw y el empaquetado tensorfold, lo que permite ejecutar tareas de imagen y texto sin depender de la nube.
- Atencion al cliente con entrada visual: al aceptar imagenes junto con texto, puede gestionar consultas en las que el usuario envia capturas o fotografias.
- Analisis de documentacion e imagenes tecnicas: el modelo puede describir o razonar sobre figuras, diagramas y texto escaneado, siempre que la ventana de contexto (no disponible) sea suficiente.
- Investigacion en seguridad del alineamiento: la variante abliterada sirve para estudiar como cambia el comportamiento al eliminar mecanismos de rechazo.
- Procesamiento de contenido en ingles, chino y ruso: util para entornos multilingues en esos tres idiomas declarados.
- Prototipado offline en pipelines de exllamav3: el formato nativo del checkpoint permite integrarlo en despliegues de inferencia locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el dataset zerozik/dsv41-1214-dgx-spark-benchmarks, pero no se incluyen cifras en la ficha.

## Requisitos de hardware

- Repo de 0,7 GB; el peso real en VRAM depende de los parametros totales del modelo base y de la cuantizacion de 2.9bpw, datos no disponibles.
- Hardware objetivo declarado: DGX Spark (memoria unificada) con tensorfold.
- Inferencia nativa para exllamav3; no se confirman otros motores como llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit | no disponible | no disponible | EXL3 2.9bpw | MIT | gated |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | no disponible | no disponible | EXL3 2.9bpw | no disponible | base |
| DeepSeek-V4.1-Flash (modelo original) | no disponible | no disponible | sin cuantizar | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion puede degradar el cumplimiento de salvaguardas del modelo base.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Los idiomas reales del modelo no estan verificados; solo hay etiquetas.
- Acceso restringido: el repo exige aceptar condiciones en Hugging Face.
- Contexto y limites de longitud no disponibles; no apto para planificacion de despliegue sin validar.
- Licencia MIT declarada por el publicador, pero el modelo base tiene sus propios terminos no confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit
- Modelo base: Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw (referenciado en metadatos)
- Claves de abliteracion: drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo (referenciado en metadatos)
- Dataset de benchmarks: zerozik/dsv41-1214-dgx-spark-benchmarks
