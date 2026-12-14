# tbd-lab/cof-maze-checkpoints

## Resumen

COF-maze checkpoints es un repositorio de pesos de entrenamiento (checkpoints) publicado por el usuario tbd-lab en Hugging Face. No se trata de un modelo con una model card convencional, sino de un contenedor de estados intermedios de entrenamiento de un modelo de generacion de video condicionado por imagen (image-to-video, i2v) basado en Wan2.1-T2V-1.3B, adaptado a una tarea de navegacion en laberintos mediante un esquema autorregresivo causal (causal AR).

El contenido del repositorio se organiza por ejecuciones de entrenamiento (`<run>`), y dentro de cada una por hitos de pasos (`checkpoint_model_XXXXXX`), con dos ficheros por checkpoint: `model.pt` con los pesos del generador y `trainer.pt` con el estado del optimizador, del cargador de datos y del generador de numeros aleatorios, lo que permite reanudar el entrenamiento de forma exacta. Solo se suben hitos cada 2000 pasos, y los checkpoints semilla provenientes de otras ejecuciones no se duplican.

El repositorio tiene un tamano de 1039,7 GB, lo que refleja la acumulacion de multiples checkpoints completos (pesos y estado del entrenador) de un modelo de aproximadamente 1300 millones de parametros. La relevancia es acotada: es material de investigacion reproducible para quien quiera inspeccionar o continuar experimentos de "causal forcing" sobre generacion de video, no un modelo listo para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (Wan2.1-T2V-1.3B) adaptado a generacion autorregresiva causal (i2v) |
| Parametros totales | aproximadamente 1300 millones (heredados de Wan2.1-T2V-1.3B; no confirmado de forma explicita en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `model.pt`, sin variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch), ficheros `model.pt` y `trainer.pt` |

## Arquitectura y entrenamiento

El modelo base es Wan2.1-T2V-1.3B, un transformer de difusion para generacion de video texto-a-video de aproximadamente 1300 millones de parametros. Sobre esa base, el autor aplica un esquema de generacion autorregresiva causal ("causal AR") en modalidad image-to-video (i2v), es decir, condicionada por una imagen inicial, y entrena la tarea concreta de navegacion en laberintos (COF-maze). El sufijo "causal forcing" del nombre de las ejecuciones sugiere una variante de entrenamiento con forzado causal, aunque la model card no detalla la formulacion matematica ni los hiperparametros.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste por preferencias. Los checkpoints se organizan por ejecuciones con nombres como `maze_ar_scratch_i2v_var4_cut1_preloop_r2only`, y la configuracion exacta se remite a los ficheros `causal-forcing-changes/configs/` u `ops/train/configs/` del repositorio COF-maze, y a las cargas de trabajo en `ops/workstation/jobs/`. Cada checkpoint incluye estado completo del optimizador, del cargador de datos y del RNG, lo que indica un diseno orientado a la reanudacion exacta de entrenamientos largos.

## Capacidades

- Generacion de video condicionada por imagen (i2v) sobre el backbone Wan2.1-T2V-1.3B.
- Generacion autorregresiva causal de secuencias de video, orientada a la tarea de navegacion en laberintos.
- Reanudacion exacta de entrenamiento gracias a los ficheros `trainer.pt` (optimizador, datos y RNG).
- Inspeccion de hitos intermedios de entrenamiento cada 2000 pasos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.
- Capacidades multilingues: no disponibles, al no ser un modelo de texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar `model.pt` y `trainer.pt` de un hito concreto para reanudar el entrenamiento exactamente donde se dejo, gracias al estado completo del optimizador y del RNG.
- Estudio de "causal forcing" en generacion de video: comparar hitos de 2000 pasos de una misma ejecucion para analizar la evolucion del aprendizaje autorregresivo.
- Analisis de la adaptacion de Wan2.1-T2V-1.3B a tareas de control: examinar como un modelo texto-a-video se reorienta a navegacion en laberintos condicionada por imagen.
- Evaluacion de estabilidad de entrenamiento: los checkpoints intermedios permiten medir perdidas y calidad de generacion a lo largo de las ejecuciones.
- Punto de partida para fine-tuning sobre otras tareas de video: reutilizar los pesos del generador como inicializacion en experimentos propios.
- Auditoria de reproducibilidad: verificar que las ejecuciones registradas en el repositorio COF-maze coinciden con los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de aproximadamente 1300 millones de parametros en precision FP16 se situaria en torno a 3-4 GB solo para pesos, mas el coste de las activaciones y del decodificador de video, que puede elevar el consumo notablemente.
- Almacenamiento: el repositorio completo ocupa 1039,7 GB; conviene descargar solo los ficheros de un checkpoint concreto mediante `huggingface-cli download` con patrones de ruta.
- GPU recomendadas: no disponibles; por tamano del modelo, una GPU consumer con 16-24 GB de VRAM (RTX 4090, RTX 3090) podria bastar para inferencia, aunque no se confirma.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser pesos PyTorch (`.pt`) de un modelo de difusion de video, el despliegue requeriria el codigo del repositorio COF-maze.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COF-maze checkpoints (tbd-lab) | aprox. 1300 M | no disponible | i2v autorregresivo, navegacion en laberintos | no disponible | Hugging Face, 0 descargas |
| Wan2.1-T2V-1.3B | aprox. 1300 M | no disponible | texto-a-video | no disponible en esta ficha | modelo base publico de referencia |
| Alternativas de video open source | no disponible | no disponible | generacion de video | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para produccion: son checkpoints de entrenamiento intermedios de una tarea de investigacion muy especifica (navegacion en laberintos).
- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribucion; hay que verificar la licencia del modelo base Wan2.1-T2V-1.3B y la del repositorio COF-maze antes de cualquier uso.
- Sesgos: no documentados; al derivar de un modelo de video entrenado con datos no especificados, pueden heredarse sesgos de ese corpus.
- Riesgo de alucinacion visual: no evaluado en la informacion disponible.
- Idiomas: no aplica como modelo de texto; no se documentan capacidades linguisticas.
- Tamano del repositorio: 1039,7 GB dificultan la descarga completa; se recomienda descargar selectivamente.
- Dependencia de codigo externo: la configuracion y el uso requieren el repositorio COF-maze, cuyas rutas se mencionan pero no se enlazan en la model card.
- Sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tbd-lab/cof-maze-checkpoints
- Repositorio COF-maze (referenciado en la model card, sin URL directa): rutas `causal-forcing-changes/configs/`, `ops/train/configs/` y `ops/workstation/jobs/`
- Modelo base Wan2.1-T2V-1.3B: no disponible en la informacion proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles
