# yyuncong/amber-civet-6447

## Resumen

Amber-civet-6447 es un checkpoint intermedio de un modelo del mundo (world model) para robótica de un solo brazo, desarrollado por el usuario yyuncong. El modelo predice la dinámica futura (forward dynamics) de escenas manipulativas a partir de tres cámaras simultáneas: dos cámaras en tercera persona y una cámara montada en la muñeca del robot, todas concatenadas en una única tira de imagen. El checkpoint corresponde a la iteración 8000 de un entrenamiento planificado de 20320 iteraciones, lo que lo sitúa aproximadamente en el 39 % del run.

La innovación principal es el uso de recuperación en contexto (in-context retrieval): en lugar de depender únicamente de los pesos, el modelo rellena sus ranuras de contexto con fragmentos extraídos de una biblioteca de grabaciones. Un selector de contexto aprendido ("selector v2") decide qué fragmentos resultan más útiles para la consulta actual, mediante un clasificador lineal sobre 15 características por fragmento que se reajusta periódicamente durante el entrenamiento del generador.

El modelo se inicializa a partir de un modelo de recuperación de tres cámaras entrenado previamente y se entrena con una mezcla de ventanas reales de DROID y ventanas simuladas, complementadas con RLBench y DROID sin etiquetar. El repositorio ocupa 30,4 GB y los pesos se distribuyen en formato de checkpoint DCP convertido a bf16. La licencia es OpenMDW-1.1, la misma que emplea NVIDIA Cosmos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo generativo con recuperación en contexto y selector de contexto aprendido (detalles internos del generador no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | K fragmentos con K uniforme en 1..8 (hasta 8 fragmentos de contexto por consulta) |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible (modelo orientado a visión y acciones robóticas) |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | Checkpoint DCP del trainer convertido a bf16; `router.npz` y `config.pkl` en la raíz del repo |
| Tamano del repositorio | 30,4 GB |
| Entrada | Tres cámaras: dos en tercera persona y una en la muñeca, concatenadas en una tira |
| Acciones | Poses de efector final realizadas (realized end-effector pose actions) |
| Hardware de entrenamiento | 4 nodos x 8 GPU H100 |

## Arquitectura y entrenamiento

El modelo es un modelo del mundo de dinámica directa para manipulación robótica de un solo brazo con entrada multivista. Recibe tres flujos de cámara (dos terceras personas y una muñeca) aplanados en una sola tira y predice la evolución de la escena condicionada por las poses del efector final. La arquitectura interna del generador no se detalla en la model card; lo que sí se especifica es el mecanismo de contexto: la consulta se acompaña de K fragmentos recuperados de una biblioteca de grabaciones, donde K se muestrea uniformemente entre 1 y 8. El fragmento de la propia grabación de la consulta, inmediatamente anterior al ancla, siempre está incluido, y los K-1 restantes los elige el selector.

El selector v2 es un clasificador lineal sobre 15 características por fragmento: 7 similitudes con la consulta (4 de acción, pose, imagen y muñeca), indicador de pertenencia a la propia grabación y log-gap respecto al ancla, pertenencia a reglas, rango de regla negado, rango en el pool, y relaciones de hermano, sesión y tarea. Se reajusta durante el entrenamiento del generador: 8 de cada 508 iteraciones son iteraciones de etiquetado que miden la pérdida del generador con 8 fragmentos candidatos y subconjuntos aleatorios de ellos, y un ajuste logístico por pares ponderado por valor produce la siguiente versión del selector.

Los datos de entrenamiento combinan ventanas reales de DROID y ventanas simuladas con proporciones fijas x0,8, más RLBench y DROID sin etiquetar al 0,10 cada uno. El modelo se inicializa solo con pesos a partir de un modelo de recuperación de tres cámaras en la actualización 20000. El entrenamiento se ejecutó en 4 nodos de 8 H100. La pérdida de entrenamiento (`train@2/loss`, media sobre las 500 iteraciones previas a cada marca, excluyendo iteraciones de etiquetado) descendió de 0,0767 en la iteración 1000 a 0,0740 en la 8000, una mejora modesta que sugiere convergencia lenta.

## Capacidades

- Predicción de dinámica directa: genera la evolución futura de escenas de manipulación robótica condicionada por acciones de pose del efector final.
- Entrada multivista: procesa simultáneamente dos cámaras en tercera persona y una cámara de muñeca.
- Recuperación en contexto: selecciona fragmentos relevantes de una biblioteca de grabaciones para condicionar cada predicción.
- Selector de contexto aprendido: el scorer lineal elige qué fragmentos aportar según similitud de acción, pose, imagen y muñeca, relaciones de sesión y tarea.
- Generalización entre dominios: entrenado con datos reales (DROID) y simulados (RLBench, ventanas simuladas), lo que permite evaluar en ambos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, texto ni audio.

## Casos de uso

- Planificación de manipulación robótica: el modelo puede usarse para predecir las consecuencias visuales de una secuencia de poses del efector final antes de ejecutarla, permitiendo descartar trayectorias que produzcan estados indeseados.
- Evaluación de políticas en simulación: dado que se entrena con ventanas simuladas y se evalúa en libero_pro2, puede servir como modelo del mundo para estimar el rendimiento de políticas antes de desplegarlas en hardware real.
- Aumento de datos para entrenamiento de políticas: las predicciones del modelo pueden generar rollouts sintéticos de escenas manipulativas que complementen los datos reales de DROID.
- Recuperación de demostraciones relevantes: el selector v2 y la biblioteca de fragmentos permiten identificar grabaciones previas similares a una situación actual, útil para sistemas de imitación basados en recuperación.
- Predicción de oclusión y visibilidad de la muñeca: la cámara de muñeca permite modelar el estado de la pinza y del objeto manipulado, útil para tareas de agarre fino.
- Investigación en modelos del mundo: el checkpoint intermedio y el código de selector permiten estudiar cómo evoluciona la calidad de la recuperación en contexto a lo largo del entrenamiento.
- Validación de infraestructura de entrenamiento: al ser un checkpoint de la iteración 8000 de 20320, sirve para reproducir curvas de pérdida y comparar configuraciones de selección de contexto.

## Benchmarks y rendimiento

Evaluación held-out en este checkpoint con K = 8, consultas solo de ancla y selector reejecutado en cada ronda. PSNR expresado como tercera persona principal / segunda tercera persona / muñeca:

| Conjunto | Consultas | PSNR |
|---|---|---|
| anchorz (real) | 200 | 28,68 / 31,09 / 21,07 |
| libero_pro2 (sim) | 585 | 32,86 / 33,01 / 25,91 |

Pérdida de entrenamiento (`train@2/loss`, media sobre 500 iteraciones previas, excluyendo etiquetado):

| Iteración | 1000 | 2000 | 4000 | 8000 |
|---|---|---|---|---|
| Pérdida | 0,0767 | 0,0761 | 0,0747 | 0,0740 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 30,4 GB en bf16, por lo que la inferencia completa requiere al menos esa cantidad de memoria más overhead, lo que descarta GPU de consumo de gama media.
- GPU recomendadas: H100 (usadas en entrenamiento); para inferencia en bf16 se necesita una GPU con 40-80 GB de VRAM, como A100 80 GB o H100.
- Cabe en GPU de consumo: improbable con los pesos completos en bf16; no se documentan cuantizaciones GGUF ni versiones reducidas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato es un checkpoint DCP del trainer, por lo que requiere el código de entrenamiento original para cargarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la familia de modelos del mundo para robótica con recuperación en contexto, pero no se aportan referencias a alternativas de la misma categoría ni datos de comparación.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| amber-civet-6447 | no disponible | K hasta 8 fragmentos | OpenMDW-1.1 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la iteración 8000 de 20320, por lo que no representa el modelo final y su rendimiento puede mejorar sustancialmente con el entrenamiento completo.
- Pérdida de entrenamiento casi plana entre las iteraciones 1000 y 8000 (0,0767 a 0,0740), lo que sugiere convergencia lenta o posibles problemas de optimización.
- PSNR de muñeca notablemente inferior al de las cámaras en tercera persona (21,07 frente a 28,68/31,09 en datos reales), lo que indica menor fidelidad en la vista de la pinza.
- Dependencia de la biblioteca de grabaciones: el rendimiento en contexto depende de la calidad y cobertura de la biblioteca de fragmentos; sin `router.npz` el modelo no se evalúa como fue entrenado, ya que `config.pkl` solo reconstruye el selector versión 0.
- Dominio restringido: solo manipulación de un brazo con tres cámaras y acciones de pose del efector final; no es un modelo de propósito general.
- Idiomas: no se documenta soporte de texto ni multilingüe.
- Licencia OpenMDW-1.1: es necesario revisar los términos del enlace de licencia (NVIDIA Cosmos) antes de uso comercial; la model card la marca como "other".
- Sin cuantizaciones publicadas ni herramientas de despliegue estándar, lo que dificulta su uso en producción fuera del entorno de entrenamiento original.
- Riesgo de alucinación visual: como modelo generativo, puede producir predicciones plausibles pero incorrectas de la evolución de la escena, especialmente en configuraciones no vistas.
- Sin datos de sesgos, evaluación de seguridad ni limitaciones de contexto más allá del mecanismo de recuperación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyuncong/amber-civet-6447
- Licencia OpenMDW-1.1 (NVIDIA Cosmos): https://github.com/NVIDIA/Cosmos/blob/main/LICENSE
