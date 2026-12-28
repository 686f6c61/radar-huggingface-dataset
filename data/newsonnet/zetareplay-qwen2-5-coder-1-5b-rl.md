# NewSonnet/ZetaReplay-Qwen2.5-Coder-1.5B-RL

## Resumen
ZetaReplay-Qwen2.5-Coder-1.5B-RL es un adaptador LoRA experimental publicado por NewSonnet sobre el modelo base Qwen/Qwen2.5-Coder-1.5B, orientado a la seleccion de bloques de tacticas en Lean 4 dentro de un entorno de replays finitos con acciones previamente verificadas. No es un demostrador automatico de teoremas ni un modelo de razonamiento matematico general: el modelo elige una opcion de un menu explicito de tacticas y recibe recompensa solo cuando Lean valida la finalizacion terminal.

El adaptador se entrena mediante REINFORCE con una linea base de recompensa movil sobre 40 episodios y semilla 42, con LoRA de rango 8 en proyecciones query y value. Con 1.089.536 parametros de adaptador almacenados en FP32, la evaluacion in-sample del autor pasa de 27/40 a 38/40 episodios de replay exitosos, y en una evaluacion held-out de 24 tareas mejora de 22/96 a 29/96 episodios. La relevancia actual es metodologica: ilustra aprendizaje de politica anclado a verificador en un espacio de acciones finito, con protocolo preregistrado y trazabilidad de cada transicion.

El repositorio contiene unicamente pesos de adaptador y configuracion PEFT, no el modelo base; el tamano declarado del repo es 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA PEFT sobre Qwen2.5-Coder-1.5B |
| Parametros totales | 1.089.536 parametros de adaptador LoRA (FP32); parametros del base no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 8 y alpha 16 aplicado a las modulos de proyeccion query y value de Qwen2.5-Coder-1.5B, revision df3ce67c0e24480f20468b6ef2894622d69eb73b, con el modelo base congelado en FP16. El entrenamiento utiliza REINFORCE con linea base movil de recompensa, coeficiente de entropia 0,01, AdamW con tasa de aprendizaje 5e-5 y recorte de gradiente en 1,0, durante 40 episodios con semilla 42. Se ejecuto en una NVIDIA Tesla T4 en aproximadamente 25 segundos para la fase combinada de entrenamiento y evaluacion, excluyendo carga y guardado del modelo.

El entorno de replays finito presenta un menu explicito de bloques de tacticas y la politica debe elegir uno; la recompensa es 1 solo en una finalizacion terminal verificada, y una continuacion no cubierta termina el replay sin recompensa. Todas las transiciones candidatas fueron comprobadas por Lean 4.37.0-rc1 con una tabla de verificador derivada de las declaraciones GridPaths de la formalizacion publica de la hipotesis de Riemann (edicion legible, copyright 2026 Anthropic, PBC; Apache-2.0). El stack de software es PEFT 0.18.0 y Transformers 4.57.3. No se ejecuto codigo generado por el modelo: la seleccion se restringe a opciones pre-verificadas.

## Capacidades
- Seleccion de la siguiente accion en un menu finito de bloques de tacticas Lean 4 mediante puntuacion de logits de las etiquetas disponibles.
- Replay de pruebas finitas con verificacion externa por Lean 4 sobre transiciones pre-validadas.
- Generacion de texto condicionada por prompt en ingles, en el formato de interfaz descrito por el autor.
- Politica grounded en verificador (verifier-grounded policy learning) restringida a un espacio de acciones discreto.
- No dispone de capacidades generales de razonamiento matematico, vision, audio ni tool calling segun la informacion disponible.
- No soporta agentes multi-paso generales ni demostracion autonoma de teoremas fuera del entorno finito.

## Casos de uso
- Investigacion en aprendizaje por refuerzo anclado a verificador: usar el adaptador como politica de seleccion en un entorno finito con transiciones precomprobadas por Lean, midiendo tasa de exito de replay en tareas controladas.
- Estudio de sensibilidad al orden de opciones: las cuatro rotaciones equilibradas del protocolo held-out permiten analizar como cambia la eleccion correcta al permutar etiquetas de un mismo conjunto de acciones.
- Evaluacion de transferencia de politica: emplear la particion held-out de 24 tareas disjuntas de entrenamiento para medir la degradacion de una politica en dominios logicos, conjuntos, listas y grupos.
- Baseline de comparacion para nuevas tecnicas de REINFORCE y LoRA: el repositorio documenta hiperparametros, semilla y verificador, lo que facilita reproducir el ajuste y comparar mejoras con controles como choose-first, shortest, longest y lexical-overlap.
- Filtrado asistido de candidatos en un entorno de seleccion restringida: puntuar logits de etiquetas candidatas para priorizar opciones antes de una verificacion externa por Lean.
- Docencia y analisis metodologico de evaluaciones controlled: el protocolo preregistrado y la tabla de verificador sirven para ilustrar como se disena una evaluacion con controles y rotaciones no independientes.
- Prototipado de interfaces de seleccion de tacticas: integrar el ejemplo de uso (puntuacion de logits y argmax sobre etiquetas) como plantilla para experimentos con menus de acciones.

## Benchmarks y rendimiento

| Evaluacion | Frozen base | RL adapter | Diferencia |
|---|---:|---:|---:|
| Replay in-sample (episodios exitosos) | 27/40 (67,5 %) | 38/40 (95,0 %) | +27,5 puntos porcentuales |
| Held-out replay episodes | 22/96 (22,9 %) | 29/96 (30,2 %) | +7,3 puntos porcentuales |
| Held-out correct state choices | 77/212 | 91/212 | +14 elecciones correctas |
| Tareas completadas en todas las rotaciones | 4/24 | 5/24 | +1 tarea |

Detalle por familia en held-out (episodios): logica 2→5/24, conjuntos 0→2/24, listas 19→21/24, grupos 1→1/24. Controles: choose-first 11/96, shortest 8/96, longest 10/96 y lexical-overlap 10/96; la expectativa analitica de eleccion uniforme aleatoria es 10,02/96. Los resultados in-sample y held-out fueron publicados por el autor el 25 de diciembre de 2026; no consta significancia estadistica.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base Qwen2.5-Coder-1.5B se cita en FP16 y el entrenamiento se ejecuto en una NVIDIA Tesla T4.
- GPU recomendadas: no disponible; la ejecucion documentada usa una NVIDIA Tesla T4 para entrenamiento y evaluacion.
- Cabe en consumer GPU: no disponible como dato explicito; una Tesla T4 es una GPU profesional de datacenter entry-level.
- Opciones de despliegue: PEFT 0.18.0 y Transformers 4.57.3 con el tokenizador sin cambios del modelo base fijado; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se reportan aproximadamente 25 segundos para la fase combinada de entrenamiento y evaluacion en T4, excluyendo carga y guardado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZetaReplay-Qwen2.5-Coder-1.5B-RL | 1.089.536 de adaptador LoRA | No disponible | 38/40 in-sample; 29/96 held-out (autor) | Apache-2.0 | HF (27 descargas, 0 likes) |
| Frozen Qwen2.5-Coder-1.5B (base) | No disponible en la informacion proporcionada | No disponible | 27/40 in-sample; 22/96 held-out (autor) | Apache-2.0 | HF |
| Algun otro modelo comparable en Lean 4 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria (adaptadores LoRA para seleccion de tacticas Lean 4 en replay finito).

## Limitaciones y advertencias
- Es un experimento preliminar de investigacion: no debe usarse como autoridad matematica ni como verificador de pruebas.
- Los resultados in-sample (38/40 frente a 27/40) y held-out (29/96 frente a 22/96) no establecen transferencia general de demostracion ni descubrimiento de teoremas nuevos.
- El bajo recuento de tareas completadas en todas las rotaciones (5/24 frente a 4/24) es una limitacion clave declarada por el autor.
- El modelo no genera libremente tacticas validadas: elige entre opciones pre-verificadas; no se ejecuto codigo generado por el modelo.
- El protocolo held-out usa cuatro rotaciones de la misma tarea como control de sensibilidad al orden, no como teoremas independientes.
- No se descarta solapamiento con el pretraining del modelo base en las tareas held-out.
- No se ha establecido significancia estadistica ni mejora en benchmarks externos de pruebas completas.
- Uso previsto: investigacion sobre aprendizaje de politica finita anclado a verificador y hermeneutica maquina aplicada; no uso como verificador de pruebas.
- El idioma soportado es ingles, con prompts e interfaz en ingles.
- Requiere el modelo base fijado y su tokenizador sin cambios; el repositorio solo contiene pesos de adaptador y configuracion PEFT.
- Licencia Apache-2.0, sin restricciones comerciales adicionales indicadas en la informacion proporcionada; el material derivado del verificador pertenece a Anthropic, PBC (Apache-2.0).

## Enlaces
- Hugging Face: https://huggingface.co/NewSonnet/ZetaReplay-Qwen2.5-Coder-1.5B-RL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Protocolo held-out y tabla de verificador: https://github.com/EF-Code/zeta-replay/tree/7e54cc90871ef4ddf63c4c9751e649352cccf6b8/experiments/heldout-replay
- Experimento ZetaReplay: https://github.com/EF-Code/zeta-replay/tree/research/colab-finite-replay
- Implementacion de entrenamiento: https://github.com/EF-Code/zeta-replay/blob/research/colab-finite-replay/rl_env/colab_policy.py
- Formalizacion de la hipotesis de Riemann (declaraciones GridPaths): https://github.com/leanprover-community/riemann-hypothesis/blob/d2b019fd1a88c07003e3c33d0c2e890bf5d7190e/src/New/Determinant/AuxiliaryForms/GridPaths.lean
