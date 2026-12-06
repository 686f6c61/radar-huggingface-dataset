# RafiulHaiderbro/laya-vision-ncp-scale-probe

## Resumen

LAYA-Vision NCP Scale Probe es un checkpoint de fine-tuning completo derivado de laya-vision-base, cuyo backbone es SmolVLM-256M-Instruct con la torre de visión congelada. Lo publica RafiulHaiderbro como parte del estudio LAYA (capstone CS 668 de Pace University) sobre detección de manipulación multimodal. El modelo se ha entrenado sobre NewsCLIPpings, un conjunto de pares imagen-texto donde la tarea consiste en determinar si una imagen ha sido emparejada con una noticia que no le corresponde.

El checkpoint corresponde al brazo "full / soft_ce" con 4.900 pasos y semilla 0, y entrena 114.728.323 de los 201.161.350 parámetros totales. Su función dentro del estudio es doble: actúa como juez de la primera pasada del loop test (una re-evaluación posterior reprodujo su veredicto con 0 discrepancias de etiqueta y 0 de veredicto) y sirve como punto de partida registrado y verificado por hash para el brazo R2 del diseño de corrección de ranking.

Es relevante ahora no por su rendimiento, sino por su valor de reproducibilidad: el autor declara explícitamente que las lecturas de ranking sobre NewsCLIPpings se mantuvieron cerca del azar (AUC de choice-score entre 0,47 y 0,54). Se trata, por tanto, de un artefacto de diagnóstico y trazabilidad experimental, no de un modelo orientado a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone SmolVLM-256M-Instruct con torre de vision congelada) |
| Parametros totales | 201.161.350 |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables | 114.728.323 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,8 GB |
| SHA-256 de model.safetensors | 7f2566dcff5d02f0766e54ea3c9ba8e19e3e9bf87c3e6e295700e34c8e8c130f |

## Arquitectura y entrenamiento

El modelo parte de SmolVLM-256M-Instruct, una arquitectura transformer multimodal de pequeno tamano que combina un codificador visual con un modelo de lenguaje. En este fine-tune la torre de vision permanece congelada y solo se actualizan los parametros del componente de lenguaje y las proyecciones asociadas, lo que explica que de los 201M totales se entrenen 114,7M. El entrenamiento se realizo en modo full fine-tune con funcion de perdida soft cross-entropy durante 4.900 pasos con semilla 0.

Los datos de entrenamiento proceden de NewsCLIPpings: 20.080 registros (dos por item) sobre un corte de escala de 10.040 items, particionado de forma agrupada por imagen (group-aware) y excluyendo los items de sonda. No se documentan en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La innovacion metodologica del trabajo no reside en la arquitectura, sino en el diseno experimental: checkpoint con hash registrado, juez de loop test y brazo de ablacion para el diseno de correccion de ranking.

## Capacidades

- Generacion de texto y procesamiento de entrada multimodal imagen-texto, heredadas del backbone SmolVLM-256M-Instruct.
- Clasificacion de pares imagen-texto para la tarea de deteccion de emparejamiento incongruente (out-of-context image-text matching).
- Puntuacion de opciones multiples mediante choice-score, usada en el estudio para calcular AUC de ranking.
- Actuacion como juez de evaluacion en el loop test del estudio, con veredictos reproducibles.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision especializada o audio: no disponible mas alla de la entrada visual del backbone.

## Casos de uso

- Reproduccion de experimentos: cargar el checkpoint con el hash indicado para replicar exactamente el brazo full / soft_ce del estudio LAYA y verificar los resultados publicados.
- Punto de partida para el brazo R2: el autor lo registra como inicio verificado para el diseno de correccion de ranking, de modo que otros equipos pueden continuar el fine-tuning desde este estado.
- Auditoria de pipelines de evaluacion: usar el modelo como juez de primera pasada en tareas de verificacion imagen-texto y comprobar la estabilidad de sus veredictos con re-evaluaciones.
- Investigacion sobre deteccion de desinformacion visual: analizar por que una familia de modelos de 201M se queda cerca del azar en NewsCLIPpings y que sesgos de emparejamiento aparecen.
- Docencia y formacion: ejemplo completo y trazable de fine-tuning multimodal con particionado group-aware y control de semillas en un curso de machine learning.
- Estudio de ablaciones de congelacion de capas: comparar el rendimiento de este fine-tune con torre visual congelada frente a variantes con descongelacion parcial.
- Base para prototipos de bajo coste: con 0,8 GB de pesos, cabe en entornos con recursos limitados para experimentar con clasificacion imagen-texto, asumiendo su baja precision en ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento declarado por el autor es la lectura de ranking sobre NewsCLIPpings:

| Metrica | Valor |
|---|---|
| AUC de choice-score en NewsCLIPpings (rango de lecturas) | 0,47 a 0,54 (cerca del azar) |
| Discrepancias de etiqueta en re-evaluacion del loop test | 0 |
| Discrepancias de veredicto en re-evaluacion del loop test | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5 GB para los pesos, mas overhead de activaciones y del codificador visual; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,25 GB de pesos; en 4 bits, alrededor de 0,15 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o evaluacion masiva, A100 o H100 aportan throughput pero no son necesarias.
- Cabe en GPU consumer: si, practicamente en todas las GPU con soporte de PyTorch y al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con safetensors como via principal; llama.cpp u Ollama requeririan conversion a GGUF no publicada; vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAYA-Vision NCP Scale Probe | 201M (114,7M entrenables) | no disponible | Deteccion imagen-texto incongruente (NewsCLIPpings) | no disponible | Hugging Face |
| SmolVLM-256M-Instruct | 256M | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |
| LAYA-Vision fullft MMFakeBench | no disponible | no disponible | Deteccion de manipulacion multimodal (MMFakeBench) | no disponible | Hugging Face (RafiulHaiderbro/laya-vision-fullft-mmfakebench) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; el autor solo indica que el checkpoint de MMFakeBench es el ganador del estudio, mientras que este checkpoint se queda cerca del azar en ranking sobre NewsCLIPpings.

## Limitaciones y advertencias

- Rendimiento near-chance: el propio autor advierte que las lecturas de ranking se mantienen entre AUC 0,47 y 0,54, por lo que no debe usarse como clasificador fiable de incongruencia imagen-texto.
- No es un modelo de proposito general: es un checkpoint de diagnostico y reproducibilidad, no un asistente multimodal listo para produccion.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Idiomas no documentados: se desconoce la cobertura linguistica real del fine-tune.
- Sesgos: al entrenarse sobre NewsCLIPpings, puede heredar sesgos de ese corpus (fuentes periodisticas, distribucion de imagenes y pares concretos); no se documentan analisis de sesgo.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de este tamano, agravado por la falta de evaluacion especifica.
- Contexto maximo no documentado: no se puede planificar el uso con entradas largas sin verificar experimentalmente el limite.
- Reproducibilidad condicionada: los resultados solo son verificables si se usa exactamente el checkpoint con el hash indicado y la misma configuracion de evaluacion.
- Sin versiones cuantizadas ni pipelines de despliegue publicados, lo que limita su integracion en stacks de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RafiulHaiderbro/laya-vision-ncp-scale-probe
- Checkpoint ganador del estudio en MMFakeBench: https://huggingface.co/RafiulHaiderbro/laya-vision-fullft-mmfakebench
- Paper, blog o repositorio del estudio LAYA: no disponible en la informacion proporcionada
- Demo: no disponible
