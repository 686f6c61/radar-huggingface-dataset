# zoecitron/OpenWAM-ARX-Mingda-5Task-Sim2Real-Eval-r186

## Resumen

OpenWAM-ARX-Mingda-5Task-Sim2Real-Eval-r186 es un adaptador LoRA publicado por el usuario zoecitron sobre el modelo fundacional OpenWAM-Alpha-Pretrain-Foundation-Model, un world-action model orientado a robotica. Su proposito es servir como punto de evaluacion de transferencia sim2real y real2sim para el brazo robotico ARX-X5 en una configuracion concreta de cinco tareas sobre un entorno o plataforma identificada como Mingda. El repositorio forma parte del ecosistema OpenWAM y se distribuye bajo la libreria `openwam`, con peso total de 0.2 GB, coherente con un adaptador de bajo rango y no con un modelo completo.

El modelo no es un LLM conversacional: se enmarca en la categoria de world-action models, que predicen dinamica de entorno y acciones de control para politicas roboticas. La relevancia de esta publicacion es que documenta un checkpoint de evaluacion concreto (la iteracion r186) entrenado con flow-GRPO y ajustado para transferencia entre simulacion y realidad, lo cual permite reproducir experimentos de sim2real en el brazo ARX-X5 sin reentrenar desde el modelo base.

Al tratarse de un adaptador, sus especificaciones de arquitectura, contexto y cuantizacion dependen integramente del modelo base sobre el que se aplica. La informacion disponible no detalla esos parametros para el adaptador en si, por lo que se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre OpenWAM-Alpha-Pretrain-Foundation-Model (world-action model; arquitectura interna del base no disponible) |
| Parametros totales | No disponible (el repo ocupa 0.2 GB, consistente con un adaptador LoRA; el conteo de parametros del adaptador no se indica) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible en la informacion proporcionada (libreria `openwam`, tag de adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, tal y como indican las etiquetas `lora` y `base_model:adapter:OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model`, montado sobre el modelo fundacional OpenWAM-Alpha-Pretrain-Foundation-Model. El encuadre es de world-action model: un modelo que, ademas de representar el estado del entorno, produce acciones motoras para un robot fisico. La parametrizacion concreta del base (tamano, capas, atencion, contexto) no esta disponible en la ficha del repositorio y debe consultarse en el repositorio del modelo base.

En cuanto al entrenamiento, las etiquetas y el nombre del checkpoint indican el uso de flow-GRPO (una variante de optimizacion de politica por gradiente con flujos) y un proceso de evaluacion sim2real y real2sim sobre el brazo ARX-X5 con cinco tareas en la configuracion Mingda. La iteracion r186 sugiere un entrenamiento por refuerzo de al menos 186 pasos o rondas, aunque no se detalla el numero de episodios, la composicion del dataset ni la mezcla de datos simulados y reales. No se reporta informacion sobre datos de preentrenamiento, numero de tokens ni uso de RLHF o DPO para el ajuste de alineamiento.

## Capacidades

- Control y prediccion de acciones para el brazo robotico ARX-X5 en tareas de manipulacion.
- Evaluacion de transferencia sim2real y real2sim en una configuracion de cinco tareas (Mingda).
- Generacion de acciones condicionada a observaciones del entorno, propia de los world-action models.
- Capacidad de ajuste fino ligero mediante LoRA sobre el modelo fundacional OpenWAM-Alpha.
- Soporte de idiomas chino e ingles segun las etiquetas del repositorio (relevante para instrucciones o anotaciones, no necesariamente para generacion de texto libre).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision de proposito general ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Evaluacion de politicas sim2real para el brazo ARX-X5: cargar el adaptador sobre el modelo base y ejecutar las cinco tareas Mingda en entorno real para medir la brecha de rendimiento frente a simulacion.
- Real2sim como generacion de datos: usar las trayectorias reales recogidas con el brazo para alimentar el modelo y reproducir demonstraciones en simulador, ampliando el dataset de entrenamiento sin coste de hardware.
- Ajuste fino de politicas sobre la base OpenWAM-Alpha: el adaptador sirve como plantilla de LoRA (0.2 GB) para reentrenar con nuevas tareas o distinta configuracion de brazo partiendo de un checkpoint ya entrenado con flow-GRPO.
- Comparacion de checkpoints de evaluacion: la iteracion r186 permite contrastar con otras rondas del mismo proceso de refuerzo para estudiar la evolucion de la tasa de exito en transferencia.
- Integracion en pipelines de robotica con la libreria openwam: el modelo se carga mediante la libreria nativa del ecosistema, lo que facilita incorporarlo a scripts de evaluacion automatizada en laboratorio.
- Investigacion academica en world-action models: publicacion reproducible de un adaptador concreto con licencia Apache-2.0 que permite a terceros replicar experimentos de sim2real sobre el brazo ARX-X5 y reproducir resultados de flow-GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El nombre del repositorio indica que se trata de un checkpoint de evaluacion, pero la ficha no incluye tasas de exito, metricas de error de posicion ni comparaciones numericas con otros checkpoints.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el adaptador; depende del modelo base OpenWAM-Alpha sobre el que se monta y del entorno de simulacion. El adaptador en si ocupa 0.2 GB en disco.
- GPU recomendadas: no disponibles. Al tratarse de un modelo de robotica con inferencia tipicamente de baja latencia en bucle de control, se suelen emplear GPUs de gama media o alta en laboratorio (por ejemplo, series RTX o A/H), pero la ficha no confirma modelos concretos.
- Cabe en GPU consumer: no confirmado. La viabilidad depende del tamano del modelo base, no del adaptador.
- Opciones de despliegue: libreria `openwam` (indicada en el campo `Libreria`); no se documentan servidores como vLLM, llama.cpp, Ollama o TGI, que en general no estan orientados a world-action models roboticos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWAM-ARX-Mingda-5Task-Sim2Real-Eval-r186 (este) | Adaptador LoRA; base no disponible | No disponible | No disponible | Apache-2.0 | Gated en Hugging Face |
| OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model (base) | No disponible | No disponible | No disponible | No disponible en esta ficha | Repositorio referenciado como base |
| Otros world-action models (VLA tipo RT-2, OpenVLA, pi0) | No disponibles en la informacion proporcionada | No disponibles | No disponibles | No disponibles | No verificados en esta ficha |

No se dispone de datos numericos de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El acceso al repositorio es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- El artefacto es un adaptador LoRA y no funciona de forma autonoma: requiere cargar el modelo base OpenWAM-Alpha-Pretrain-Foundation-Model con la libreria openwam.
- El adaptador esta especializado en un brazo concreto (ARX-X5), una configuracion concreta (Mingda) y cinco tareas; su transferencia a otros brazos, entornos o tareas no esta documentada.
- Existe riesgo de sobreajuste al dominio simulado de evaluacion; al estar entrenado con flow-GRPO sobre un conjunto acotado de tareas, no hay evidencia publicada de generalizacion fuera de ese ambito.
- Los sesgos conocidos no estan documentados en la ficha del repositorio, pero cualquier politica entrenada con datos de un entorno fisico concreto hereda las sesgos de distribucion de ese entorno (iluminacion, materiales, posiciones de objetos).
- La licencia Apache-2.0 permite uso comercial, pero deberan verificarse las condiciones de acceso del modelo base y de los datasets empleados en el ajuste.
- El repositorio no publica documentacion de evaluacion, curva de aprendizaje ni criterios de seleccion del checkpoint r186, lo que limita la reproducibilidad.
- El idioma de anotaciones e instrucciones se limita a chino e ingles; no hay soporte documentado para castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zoecitron/OpenWAM-ARX-Mingda-5Task-Sim2Real-Eval-r186
- Modelo base referenciado: https://huggingface.co/OpenWAM/OpenWAM-Alpha-Pretrain-Foundation-Model
- No se han encontrado en la busqueda web otros enlaces a papers, blogs, repositorios de codigo o demos del adaptador concreto.
