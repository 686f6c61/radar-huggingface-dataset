# ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch

## Resumen

Nemotron-3.5-Lightning-30B-A3B-DeepResearch es un modelo de investigacion profunda (deep research) desarrollado por Scale AI mediante post-entrenamiento sobre el checkpoint base NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 de NVIDIA. El modelo esta disenado para responder preguntas complejas de forma iterativa: busca en la web, lee paginas y ejecuta codigo Python antes de emitir una respuesta final, todo dentro de un bucle de agente con llamadas a herramientas.

Arquitectura hibrida Mamba-Transformer con mezcla de expertos (MoE): 30.000 millones de parametros totales y aproximadamente 3.000 millones activos, con una ventana de contexto de 131.072 tokens. El post-entrenamiento combino fine-tuning supervisado sobre trayectorias multi-turno de deep research, una interpolacion lineal de pesos con el modelo base (0,7 fine-tuned / 0,3 base) y refuerzo por aprendizaje (RL) en el entorno NeMo Gym.

Es relevante porque demuestra que un modelo MoE de ~3B parametros activos puede alcanzar resultados competitivos en tareas de investigacion con herramientas (HLE 37,2, GAIA 80,6, BrowseComp 46,4, DeepSearchQA 76,0) manteniendo un coste de inferencia bajo y una licencia abierta (OpenMDW-1.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-Transformer con mezcla de expertos (MoE) |
| Parametros totales | 31.577.940.288 (~30B) |
| Parametros activos | ~3B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, con arquitectura hibrida Mamba-Transformer y mezcla de expertos. El post-entrenamiento se estructuro en tres fases: (1) fine-tuning supervisado sobre trayectorias multi-turno de deep research que incluyen reseteos de contexto, durante 156 pasos; (2) fusion de pesos mediante interpolacion lineal entre los pesos fine-tuned y los del modelo base (0,7 y 0,3 respectivamente); y (3) aprendizaje por refuerzo con NeMo RL en el entorno NeMo Gym de deep research, con 30 pasos sobre 800 prompts de razonamiento, lookup y preguntas multi-hop, un modelo juez que califica la respuesta final, learning rate 5e-6, contexto de 131.072 tokens, hasta 400 turnos y sin reseteo de contexto durante el entrenamiento.

Una innovacion destacable es que el modelo aprende a operar en un bucle de herramientas con tres funciones: `search` (busqueda web), `visit` (lectura de paginas) y `python_interpreter`. La cabeza de prediccion multi-token (MTP) del modelo base no fue entrenada y no esta incluida en este checkpoint (`num_nextn_predict_layers` es 0), por lo que no debe usarse decodificacion especulativa MTP. El modelo viene con reglas de gestion de errores de herramientas aprendidas durante el RL (reintento de busquedas fallidas, proteccion contra llamadas duplicadas).

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a investigacion profunda.
- Uso de herramientas (tool calling) con tres funciones integradas: busqueda web, lectura de paginas y ejecucion de Python.
- Operacion en bucles de agente de hasta 400 turnos con reseteo de contexto cuando la historia excede el limite.
- Razonamiento multi-hop y sintesis de informacion procedente de multiples fuentes web.
- Ejecucion de codigo Python como herramienta para calculos y manipulacion de datos.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- Muestreo recomendado: temperatura 1.0, top_p 0.95, hasta 32.768 tokens de salida por turno.
- No dispone de vision, audio ni modo thinking explicito mas alla del razonamiento por turnos.

## Casos de uso

- Investigacion automatizada de mercado: el modelo puede lanzar busquedas web, visitar paginas de competidores y sintetizar un informe con citas, aprovechando la ventana de 131.072 tokens para mantener el contexto de multiples fuentes.
- Asistentes de analisis tecnico con ejecucion de codigo: el modelo combina busqueda web con `python_interpreter` para descargar datos, calcular metricas y presentar resultados verificables en un unico bucle de agente.
- Verificacion de hechos (fact-checking) en redaccion: el modelo busca fuentes primarias, lee paginas y contrasta afirmaciones antes de emitir una conclusion, con reglas aprendidas para reintentar busquedas fallidas.
- Generacion de informes de soporte tecnico: dado un problema, el modelo consulta documentacion publica, lee paginas de foros o manuales y produce una respuesta fundamentada con pasos reproducibles.
- Pipelines de analisis competitivo en CI/CD: integrado via vLLM en un servicio interno, el modelo puede ejecutarse de forma programatica para generar resumenes diarios de novedades del sector.
- Agente de investigacion academica: el modelo puede rastrear articulos, leer paginas y sintetizar respuestas multi-hop sobre un tema, util para revisiones rapidas de literatura.
- Automatizacion de tareas de due diligence: combinando busqueda web y Python, el modelo puede recopilar datos financieros publicos, calcular ratios y redactar un borrador estructurado.

## Benchmarks y rendimiento

| Modelo | HLE | GAIA | BrowseComp | DeepSearchQA |
|---|---|---|---|---|
| Nemotron 3.5 Lightning (base) | 25,8 | 65,7 | 37,0* | 69,1 |
| After SFT and merge | 32,5 | 72,5 | 38,8 | 73,0 |
| Nemotron-3.5-Lightning-30B-A3B-DeepResearch (after RL) | 37,2 | 80,6 | 46,4 | 76,0 |

Precision para HLE, GAIA y BrowseComp; Mean-F1 para DeepSearchQA. Cada puntuacion es la media de 3 ejecuciones (avg@3) sobre el conjunto completo: HLE text-only (2.158), GAIA text-only validation (103), BrowseComp (1.266) y DeepSearchQA (900). La puntuacion de BrowseComp del modelo base (*) es el numero publicado por NVIDIA. La fila de este modelo usa las reglas de gestion de errores de herramientas de su entrenamiento RL (reintento de busquedas fallidas, proteccion contra llamadas duplicadas); las filas base y SFT se ejecutaron sin ellas.

Configuracion de evaluacion: bucle NeMo Gym deep-research con tres herramientas, contexto de 131.072 tokens, hasta 32.768 tokens de salida por turno y 400 turnos; reseteo de contexto al superar 97.280 tokens (HLE, GAIA, DeepSearchQA) o 50.000 (BrowseComp); hasta 3 intentos por ejecucion sin respuesta; temperatura 1.0, top_p 0.95; jueces o3-mini (HLE, BrowseComp), gpt-4.1 (GAIA) y gemini-2.5-flash (DeepSearchQA Mean-F1); blocklist de sitios que publican respuestas de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa 63,2 GB en el repositorio; con 30B parametros totales, la inferencia en BF16 requiere aproximadamente 60-64 GB de VRAM. No se han publicado datos de cuantizacion para este checkpoint.
- GPU recomendadas: el autor probo el despliegue con vLLM 0.27.1 en 2 GPU H100 (driver NVIDIA 580, CUDA 13.0), con `--tensor-parallel-size 2` y `--max-model-len 131072`.
- Cabe en consumer GPU: no en configuracion BF16 completa; se requeriria cuantizacion (no disponible en la informacion proporcionada) para GPUs de 24-48 GB.
- Opciones de despliegue: vLLM 0.27.1 (probado por el autor); llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que el modelo esta pensado para bucles de agente de hasta 400 turnos con 32.768 tokens de salida por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HLE | GAIA | BrowseComp | DeepSearchQA | Licencia |
|---|---|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-DeepResearch | 30B totales / ~3B activos | 131.072 | 37,2 | 80,6 | 46,4 | 76,0 | OpenMDW-1.1 |
| Nemotron 3.5 Lightning (base) | 30B totales / ~3B activos | 131.072 | 25,8 | 65,7 | 37,0 | 69,1 | OpenMDW-1.1 |
| After SFT and merge (checkpoint intermedio) | 30B totales / ~3B activos | 131.072 | 32,5 | 72,5 | 38,8 | 73,0 | OpenMDW-1.1 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo opera en bucle de herramientas y puede emitir respuestas sin fundamentar correctamente las fuentes; la evaluacion usa blocklist de sitios con respuestas de benchmarks, lo que sugiere riesgo de contaminacion en datos de entrenamiento.
- Limitaciones de contexto: la ventana es de 131.072 tokens, pero el bucle de agente requiere reseteo de contexto cuando la historia crece (limite de 97.280 tokens en HLE, GAIA y DeepSearchQA; 50.000 en BrowseComp), lo que puede perder informacion previa.
- Limitaciones de idioma: solo ingles declarado; no se garantiza rendimiento en castellano u otros idiomas.
- Restricciones de licencia: OpenMDW-1.1 (license: other); es necesario revisar los terminos del archivo LICENSE antes de uso comercial.
- Caveat importante: la cabeza MTP del modelo base no fue entrenada (`num_nextn_predict_layers` es 0); no usar decodificacion especulativa MTP.
- Caveat de evaluacion: la model card de NVIDIA lista datos derivados de las preguntas HLE de Scale en el entrenamiento del modelo base; las puntuaciones HLE deben leerse con esta advertencia.
- Caveat de reproducibilidad: `examples/agent.py` es un ejemplo con el formato de prompt del RL, no el codigo de evaluacion, y no reproduce las puntuaciones publicadas.
- Caveat de jueces: los jueces originales (o3-mini, gpt-4.1, gemini-2.5-flash) han sido retirados o redirigidos; el codigo de evaluacion usa jueces de reemplazo con los mismos prompts, con diferencias de hasta 1 punto en HLE, GAIA y DeepSearchQA y 1,7 puntos en BrowseComp.
- Caveat de despliegue: es necesario fijar las versiones de CUDA 13.0 y flashinfer-jit-cache para evitar fallos de arranque en vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Paper: https://labs.scale.com/papers/post-training-nemotron-for-deep-research
- Codigo de evaluacion: https://github.com/scaleapi/nemotron-post-training-deep-research
- Ejemplo de agente: examples/agent.py (en el repositorio de Hugging Face)
