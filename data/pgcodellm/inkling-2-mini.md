# PGCodeLLM/inkling-2-mini

## Resumen

Inkling-2-mini es un checkpoint derivado de `thinkingmachines/Inkling-2-Mini`, publicado por el usuario PGCodeLLM bajo licencia Apache 2.0. El repositorio, de 1,5 GB, contiene lo que la model card describe como un adaptador LoRA de un experimento de RL (reinforcement learning) en el paso 20, entrenado con la herramienta Tinker, y que segun el autor ha sido reubicado en un archivo compartido de experimentos de sobreajuste (`PGCodeLLM/overfitting-rl`).

La relevancia de este repositorio es limitada: no se trata de un modelo base nuevo ni de un lanzamiento oficial, sino de un artefacto de experimentacion. La model card indica explicitamente que los pesos y la configuracion del adaptador se verificaron como identicos antes de la reubicacion, por lo que el contenido de este repo es esencialmente un puntero al checkpoint movido.

No se dispone de informacion publicada sobre arquitectura, numero de parametros, longitud de contexto, idiomas soportados ni resultados de evaluacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 1,5 GB; la model card menciona un adaptador LoRA, pero no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini` (tipo de transformer, atencion, capas, dimensiones, etc.). Lo unico documentado es que este repositorio corresponde a un adaptador LoRA obtenido en un experimento de RL en el paso 20, gestionado mediante la herramienta Tinker, y que forma parte de un archivo de experimentos de sobreajuste del autor.

La model card no detalla el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas.

## Capacidades

- No se documentan capacidades especificas en la informacion disponible.
- Al tratarse de un adaptador LoRA sobre un modelo base no descrito, no es posible confirmar generacion de texto, razonamiento, codigo, matematicas, vision ni capacidades multilingues.
- No hay informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se mencionan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Reproduccion de experimentos de RL: el repositorio sirve para localizar el adaptador LoRA del paso 20 del experimento Tinker, util si se quiere replicar o auditar el entrenamiento.
- Analisis de sobreajuste: al formar parte de un archivo de experimentos de sobreajuste, puede emplearse como material de estudio para comparar curvas de entrenamiento o comportamiento del adaptador en distintos pasos.
- Referencia de configuracion de LoRA: la configuracion del adaptador (verificada como identica tras la reubicacion) puede servir como plantilla para otros experimentos con Tinker.
- Auditoria de artefactos: util para verificar la integridad de pesos y configuracion antes y despues de mover un checkpoint entre repositorios.
- Integracion en pipelines de evaluacion interna: si el equipo dispone del modelo base `thinkingmachines/Inkling-2-Mini`, el adaptador puede cargarse para pruebas controladas de regresion.
- Documentacion de trazabilidad: el repositorio actua como registro del movimiento del checkpoint, relevante para mantener la reproducibilidad de experimentos.

No se recomienda su uso en produccion ni en aplicaciones de cara al usuario final, dado que no hay documentacion sobre capacidades, rendimiento ni limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base, no documentado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 1,5 GB, lo que sugiere que el adaptador y los ficheros asociados ocupan ese espacio, pero no permite inferir los requisitos del modelo base.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base `thinkingmachines/Inkling-2-Mini` ni sobre alternativas comparables en la misma categoria, por lo que no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo, sino un adaptador LoRA de un experimento de RL; requiere el modelo base `thinkingmachines/Inkling-2-Mini` para funcionar.
- La model card indica que el checkpoint ha sido movido a `PGCodeLLM/overfitting-rl`; este repositorio actua como puntero y podria quedar obsoleto.
- El contexto del experimento es un archivo de sobreajuste, lo que sugiere que el adaptador puede presentar comportamientos degradados o sobreajustados.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero al no documentarse el modelo base ni sus terminos, conviene verificar la licencia de `thinkingmachines/Inkling-2-Mini` antes de cualquier uso en produccion.
- No apto para produccion sin evaluacion previa: no existen benchmarks, documentacion de capacidades ni garantias de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PGCodeLLM/inkling-2-mini
- Archivo de experimentos de sobreajuste (checkpoint movido): https://huggingface.co/PGCodeLLM/overfitting-rl/tree/main/inkling-2-mini/tinker/step20
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
