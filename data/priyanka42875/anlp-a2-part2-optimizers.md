# priyanka42875/anlp-a2-part2-optimizers

## Resumen

`priyanka42875/anlp-a2-part2-optimizers` no es un modelo de lenguaje publicado para uso general, sino una coleccion de checkpoints de entrenamiento procedentes de la asignatura ANLP (Assignment 2, Part 2), centrada en la comparacion de optimizadores. El repositorio contiene ocho ejecuciones independientes, cada una con su checkpoint final en formato PyTorch (`torch.load`), que incluyen un `model_state_dict` y su `config` asociada.

El objetivo del autor es documentar y comparar el comportamiento de distintos optimizadores (AdamW, MARS, Lion y Muon) sobre una misma arquitectura base, ademas de un barrido de hiperparametros de tipo bonus sobre la tasa de aprendizaje de Lion y el parametro gamma de MARS. Por tanto, su interes es academico y experimental: sirve como material reproducible de un ejercicio docente, no como artefacto listo para produccion.

No se dispone de informacion sobre la arquitectura subyacente, el tamano del modelo, el dataset de entrenamiento ni las capacidades resultantes. El repositorio ocupa 0,5 GB en total, lo que sugiere modelos de escala pequena, coherentes con un entorno de practicas. Cualquier evaluacion de rendimiento o uso practico queda fuera del alcance de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.pt`, cargables con `torch.load`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: solo indica que cada subcarpeta contiene el checkpoint final de una ejecucion, serializado como un diccionario con las claves `model_state_dict` y `config`. No se especifican numero de capas, dimensiones ocultas, tipo de transformer ni tokenizador.

En cuanto al entrenamiento, la unica informacion disponible es la identidad de los optimizadores empleados en cada ejecucion: AdamW, MARS, Lion y Muon, mas dos variantes de Lion con tasas de aprendizaje 3e-5 y 3e-4, y dos variantes de MARS con gamma 0,1 y 0,3. No se detalla el numero de tokens, la composicion del dataset, si hubo ajuste fino supervisado, RLHF o DPO, ni innovaciones tecnicas adicionales.

## Capacidades

- No se documenta ninguna capacidad funcional del modelo (generacion de texto, razonamiento, codigo, matematicas o vision).
- No hay informacion sobre soporte de tool calling ni function calling.
- No hay informacion sobre uso como agente o razonamiento multi-paso.
- No se declaran capacidades multilingues.
- El unico proposito documentado es servir como evidencia experimental de la comparacion entre optimizadores.

## Casos de uso

- Reproduccion academica de experimentos: cargar cada `final.pt` con `torch.load` y comparar curvas de perdida o metricas de validacion entre optimizadores bajo una misma configuracion.
- Estudio comparativo de optimizadores: analizar el efecto de AdamW frente a MARS, Lion y Muon en un mismo problema, usando los checkpoints como punto final de cada ejecucion.
- Barrido de hiperparametros: emplear las variantes `part2_lion_lr3e-5` y `part2_lion_lr3e-4` para estudiar la sensibilidad de Lion a la tasa de aprendizaje.
- Analisis de sensibilidad a gamma en MARS: comparar `part2_mars_gamma0.1` y `part2_mars_gamma0.3` frente a la ejecucion base de MARS.
- Material docente: usar los checkpoints como ejemplo practico en un curso de aprendizaje profundo sobre seleccion de optimizadores.
- Punto de partida para ajuste fino experimental: reanudar el entrenamiento desde un checkpoint concreto para probar variantes, siempre que se conozca la arquitectura y el tokenizador originales (no documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,5 GB) sugiere que el conjunto completo de checkpoints cabe en memoria de una GPU de consumo, pero no se detalla el tamano de cada checkpoint individual.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio, aunque no confirmada.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, ya que no se trata de un modelo de lenguaje empaquetado para inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se trata de un modelo de lenguaje comparable con alternativas de la misma categoria, sino de un conjunto de checkpoints de un ejercicio academico. No se conocen modelos equivalentes publicados con el mismo proposito y la misma informacion accesible.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre arquitectura, tokenizador y datos de entrenamiento, lo que impide reutilizar los checkpoints de forma fiable.
- Licencia no especificada: no hay autorizacion explicita para uso comercial ni para redistribucion.
- Riesgo de alucinacion y sesgos: no evaluables, al no conocerse el modelo ni sus datos.
- Sin garantias de calidad: son checkpoints de una practica de asignatura, no artefactos validados para produccion.
- Formato no estandar: los pesos estan en `.pt` con `model_state_dict` y `config`, y requieren el codigo de definicion del modelo para cargarse; no hay conversion a safetensors, GGUF ni integracion con frameworks de inferencia.
- Sin informacion sobre idiomas soportados ni limites de contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/priyanka42875/anlp-a2-part2-optimizers
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
