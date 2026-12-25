# NewSonnet/ZetaReplay-Qwen2.5-Coder-1.5B-RL

## Resumen

ZetaReplay-Qwen2.5-Coder-1.5B-RL es un adaptador LoRA experimental publicado por NewSonnet sobre el modelo base Qwen/Qwen2.5-Coder-1.5B (1.500 millones de parametros, transformer decoder-only de Qwen). El adaptador se ha entrenado con aprendizaje por refuerzo (REINFORCE con linea base movil) para una tarea muy concreta: la seleccion de bloques de tacticas en Lean 4 dentro de un repertorio finito de opciones preverificadas, lo que el autor denomina "finite-action Lean 4 proof replay".

El problema que aborda es la seleccion de la siguiente tactica en una demostracion asistida por Lean, formulada como una eleccion entre etiquetas discretas (A, B, ...) en lugar de generacion libre de codigo. En la evaluacion del autor, el adaptador pasa de 27/40 episodios de replay exitosos con el modelo congelado (67,5 %) a 38/40 (95,0 %), una mejora absoluta de 27,5 puntos porcentuales. Es relevante como ejemplo de politica entrenada con recompensa verificada por un comprobador formal (Lean 4.37.0-rc1), no como modelo matematico de proposito general.

El adaptador ocupa 1.089.536 parametros en FP32 (rango LoRA 8, alpha 16) y el repositorio solo contiene pesos de adaptador y configuracion PEFT, no pesos completos. El autor advierte explicitamente de que los resultados son in-sample y de que no se ha demostrado transferencia a familias de teoremas no vistas ni descubrimiento de pruebas nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B) con adaptador LoRA sobre proyecciones query y value |
| Parametros totales | 1.500 millones en el modelo base; 1.089.536 en el adaptador LoRA (FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se almacena en FP32 y el base se uso en FP16 en el entrenamiento |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); el repositorio no contiene pesos completos |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA, rango 8, alpha 16, 1.089.536 parametros en FP32) montado sobre Qwen/Qwen2.5-Coder-1.5B en la revision `df3ce67c0e24480f20468b6ef2894622d69eb73b`. El entrenamiento usa REINFORCE con linea base de recompensa movil, coeficiente de entropia 0,01, AdamW con tasa de aprendizaje 5e-5 y recorte de gradiente en 1,0, durante 40 episodios con semilla 42. Se ejecuto en una NVIDIA Tesla T4 con el modelo base congelado en FP16, en aproximadamente 25 segundos para la fase combinada de evaluacion y entrenamiento (sin contar carga y guardado). El software utilizado fue PEFT 0.18.0 y Transformers 4.57.3.

La recompensa solo es 1 cuando se completa un episodio terminal verificado por Lean; una continuacion no cubierta termina el replay finito sin recompensa. El conjunto de verificacion se deriva de la tabla del verificador Lean 4.37.0-rc1, construida a partir de las declaraciones GridPaths de la formalizacion publica de la hipotesis de Riemann del proyecto leanprover-community. La tarea consiste en elegir, entre un menu de opciones explicitamente presentado, la tactica que avanza el objetivo; todas las transiciones candidatas (168 en 42 estados de prueba) se comprobaron en Lean de antemano. La innovacion tecnica es el uso de recompensa verificada por un comprobador formal con un espacio de acciones finito, lo que permite puntuar logits de etiquetas en lugar de evaluar generacion libre.

## Capacidades

- Seleccion de tacticas de Lean 4 en un menu cerrado de opciones (politica de eleccion por etiqueta).
- Puntuacion de logits de la siguiente etiqueta disponible para escoger la tactica mas probable.
- Razonamiento asistido en el contexto de replay finito de demostraciones, con recompensa ligada a verificacion formal.
- Generacion de texto como cualquier modelo base Qwen2.5-Coder de 1.5B, aunque no es esta la capacidad entrenada.
- Soporte de tool calling: no disponible (no entrenado ni documentado para ello).
- Soporte de agentes y razonamiento multi-paso general: no disponible como capacidad entrenada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modulo de "thinking" no disponible; no hay vision ni audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con recompensa verificada: usar el adaptador como politica de referencia para comparar REINFORCE con linea base movil frente a heuristicas simples de menu en tareas de Lean 4 de espacio finito.
- Replay controlado de demostraciones: en un entorno de evaluacion que expone un menu de tacticas preverificadas, el adaptador elige la siguiente tactica que avanza el estado de prueba, con verificacion independiente posterior en Lean.
- Generacion de datos sinteticos de seleccion de tacticas: registrar las decisiones del adaptador sobre estados de prueba verificados para construir conjuntos de transiciones etiquetadas para entrenar modelos mayores de demostracion.
- Estudio de "Applied Machine Hermeneutics": como banco de pruebas para analizar como una politica de 1.089.536 parametros cambia su distribucion de eleccion tras optimizar recompensa verificada.
- Benchmark reducido de comprobadores formales: usar las 168 transiciones candidatas en 42 estados como ejercicio reproducible para validar pipelines de integracion de Lean con Transformers y PEFT.
- Docencia e investigacion en verificacion formal: mostrar en un curso o seminario la diferencia entre generacion libre de codigo Lean y seleccion entre opciones preverificadas, con una tasa observada de 95,0 % frente a 67,5 % del base congelado.
- Prueba de interfaz de agente Teorema-como-servicio: integrar el adaptador en un bucle donde el orquestador presenta menus de tacticas y el adaptador solo puntua etiquetas, devolviendo la decision a Lean para su comprobacion final.

## Benchmarks y rendimiento

| Politica | Episodios de replay exitosos | Tasa |
|---|---:|---:|
| Qwen2.5-Coder-1.5B congelado | 27/40 | 67,5 % |
| Qwen2.5-Coder-1.5B con adaptador RL | 38/40 | 95,0 % |

Mejora absoluta: 27,5 puntos porcentuales. La evaluacion repite 20 tareas de la familia de entrenamiento con dos ejecuciones de orden de opciones con semillas fijas; las 168 transiciones candidatas en 42 estados de prueba se comprobaron en Lean de antemano. Durante el entrenamiento el modelo completo 19 de los 40 episodios muestreados. El autor indica que son resultados in-sample y que no se ha establecido transferencia a familias de teoremas no vistas, descubrimiento de pruebas nuevas, mejora en razonamiento matematico general ni significacion estadistica. No se ejecuto codigo generado: el modelo escogio entre opciones preverificadas. No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en FP16 para el modelo base de 1.500 millones de parametros, mas el adaptador LoRA en FP32 (unos 4,4 MB). Con cuantizacion de 4 bits del base, el consumo baja a aproximadamente 1,5-2 GB; el adaptador no se cuantiza en el repositorio.
- GPU recomendadas: NVIDIA Tesla T4 (usada por el autor en entrenamiento y evaluacion), cualquier GPU con al menos 4 GB de VRAM para FP16; A100 o H100 para lotes grandes o entrenamiento adicional.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3050, RTX 4060, RTX 3060, RTX 4090) usando FP16 o cuantizacion de 4/8 bits del base.
- Opciones de despliegue: Transformers con PEFT (procedimiento documentado con `PeftModel.from_pretrained`), y cualquier runtime compatible con Qwen2.5-Coder y adaptadores PEFT; llama.cpp, Ollama, vLLM o TGI soportan el modelo base, pero la integracion de este adaptador concreto no esta documentada en la informacion disponible.
- Latencia y throughput estimados: no disponible; el autor solo reporta aproximadamente 25 segundos para la fase combinada de entrenamiento y evaluacion en una Tesla T4, lo que sugiere baja latencia por paso en una GPU de gama de centros de datos ligera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea de replay Lean | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| ZetaReplay-Qwen2.5-Coder-1.5B-RL | 1.500 M base + 1,09 M LoRA | no disponible | 95,0 % (38/40), in-sample | Apache 2.0 | Hugging Face, adaptador PEFT |
| Qwen2.5-Coder-1.5B (congelado) | 1.500 M | no disponible | 67,5 % (27/40), in-sample | Apache 2.0 | Hugging Face |
| Otros adaptadores de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros modelos de demostracion automatica de teoremas (por ejemplo, basados en Lean) en la informacion proporcionada; las unicas cifras confrontables son las del base congelado frente al adaptador en la misma evaluacion in-sample del autor.

## Limitaciones y advertencias

- Resultados estrictamente in-sample: la evaluacion usa tareas de la familia de entrenamiento y dos ordenes de opciones con semillas fijas; no hay transferencia demostrada a familias de teoremas nuevas.
- No es un modelo de razonamiento matematico general ni un demostrador autonomo: solo selecciona tacticas de un menu presentado.
- No escribe pruebas libremente: el autor indica que debe puntuarse el logit de etiquetas disponibles en vez de tratar la generacion libre como demostracion verificada.
- No se ejecuto codigo muestreado: las 168 transiciones candidatas se comprobaron en Lean de antemano, por lo que no hay evidencia de capacidad para generar o validar codigo Lean nuevo.
- Sin significacion estadistica establecida para la mejora de 27,5 puntos porcentuales.
- Solo ingles declarado como idioma.
- Licencia Apache 2.0, compatible con uso comercial en principio, pero el modelo base Qwen2.5-Coder debe respetar su propia licencia y el uso previsto declarado por el autor es investigacion.
- Riesgo de sobreajuste a la tabla de verificacion concreta (derivada de GridPaths de la formalizacion de la hipotesis de Riemann) y a los menus de opciones muestreados.
- Advertencia del autor: no debe usarse como autoridad matematica ni como verificador de demostraciones.
- El repositorio solo contiene adaptador y configuracion PEFT; requiere descargar el base en la revision fijada y no incluye el tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/NewSonnet/ZetaReplay-Qwen2.5-Coder-1.5B-RL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Experimento ZetaReplay (rama de investigacion): https://github.com/EF-Code/zeta-replay/tree/research/colab-finite-replay
- Implementacion de entrenamiento: https://github.com/EF-Code/zeta-replay/blob/research/colab-finite-replay/rl_env/colab_policy.py
- Declaraciones GridPaths de la formalizacion de la hipotesis de Riemann usadas para la tabla del verificador: https://github.com/leanprover-community/riemann-hypothesis/blob/d2b019fd1a88c07003e3c33d0c2e890bf5d7190e/src/New/Determinant/AuxiliaryForms/GridPaths.lean
