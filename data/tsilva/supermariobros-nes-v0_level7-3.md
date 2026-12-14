# tsilva/SuperMarioBros-Nes-v0_Level7-3

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo entrenada para completar el nivel 7-3 de `SuperMarioBros-Nes-v0`, un entorno de emulación de NES. La desarrolla el autor independiente tsilva dentro de GradLab, un framework propio de entrenamiento de agentes, y el artefacto publicado es un bundle con la política serializada (`model.zip`), sus metadatos de checkpoint y la receta de entrenamiento ejecutada. No hay pesos de red neuronal en formato estándar de transformers ni tokenizador asociado.

El problema que resuelve es acotado y verificable: controlar de forma autónoma el personaje desde el inicio canónico del nivel 7-3 hasta la bandera, con acciones estocásticas. El autor reporta 285 de 300 episodios de evaluación independiente superados (95,0 %), lo que lo convierte en un caso de referencia para validar recetas de PPO combinadas con SIL (self-imitation learning) en entornos discretos de control.

Es relevante ahora por su función metodológica, no por sus capacidades generales: sirve como ejemplo reproducible de entrenamiento desde cero, con semilla fija, contabilidad de transiciones y evaluación congelada por semillas base. Quien busque un LLM o un modelo multimodal no lo encontrará aquí; quien busque un agente de RL de referencia para tareas de plataformas en NES sí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | política de red neuronal para RL (detalles de capas no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observaciones del entorno) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle de GradLab) con `model.json` y `recipe.yaml` |

## Arquitectura y entrenamiento

La política se entrena desde cero con PPO (proximal policy optimization) más SIL (self-imitation learning), según la model card. No se especifica en la información disponible el tipo de red (CNN, MLP o híbrida), el número de capas, el tamaño de las capas ocultas ni la forma exacta del espacio de observación y acción. El entorno es `SuperMarioBros-Nes-v0`, con inicio canónico del nivel 7-3 en cada episodio contado.

Los datos de entrenamiento son transiciones del propio entorno: 7.507.968 transiciones acumuladas en una única ejecución con semilla `1801`. El autor reporta 6.762 despejes acumulados sobre 22.296 episodios de entrenamiento, y 97 de 100 despejes en los últimos 100 episodios de entrenamiento. La evaluación independiente usa el checkpoint congelado, su entorno de evaluación registrado y acciones estocásticas en CPU, con 100 episodios por semilla base (`20000`, `30000`, `40000`), resultando 95/100 en cada una. El checkpoint publicado es `checkpoint-7507968-671e37782a474b52`, producido por la ejecución `gradlab-89611ca738ec99edc83c2d246c4b74fe`.

No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, currículo de niveles, recompensas conformadas) en la información proporcionada. La combinación PPO + SIL es la única innovación declarada.

## Capacidades

- Control de políticas en el entorno `SuperMarioBros-Nes-v0`, específicamente el nivel 7-3 desde el inicio canónico.
- Superación del nivel con alta tasa de éxito: 95,0 % en 300 episodios de evaluación independiente.
- Ejecución con acciones estocásticas, lo que implica robustez ante la aleatoriedad de la política en inferencia.
- Reproducibilidad mediante semilla de entrenamiento fija (`1801`) y semillas base de evaluación documentadas.
- Despliegue mediante el comando `gradlab play` con una ROM de NES proporcionada por el usuario.
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües, visión, audio ni modo de razonamiento. No es un modelo de lenguaje.

## Casos de uso

- Validación de recetas de RL: usar el bundle como referencia para comprobar que una instalación de GradLab reproduce los resultados reportados con la ROM correcta y la misma configuración de entorno.
- Línea base en investigación de PPO + SIL: comparar nuevas variantes de self-imitation learning contra una política con tasa de éxito medida y contabilidad de transiciones publicada.
- Docencia y demostraciones: mostrar un agente que completa un nivel concreto de NES desde cero, con métricas de entrenamiento y evaluación separadas y auditables.
- Pruebas de infraestructura de evaluación: emplear las tres semillas base (`20000`, `30000`, `40000`) para verificar pipelines de evaluación estocástica en CPU antes de escalar a otros entornos.
- Estudio de estabilidad de políticas: analizar la diferencia entre el 97/100 de los últimos episodios de entrenamiento y el 95,0 % de la evaluación independiente como indicador de sobreajuste moderado.
- Integración en colecciones de agentes por nivel: el autor mantiene una colección de políticas para distintos niveles de `SuperMarioBros-Nes-v0`, útil para construir un agente que encadene niveles o para comparar dificultad entre ellos.
- Reproducción de experimentos: el archivo de la ejecución verificada permite auditar la receta (`recipe.yaml`) y los metadatos del checkpoint sin reentrenar.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de la propia tarea, no benchmarks estándar de LLM.

| Métrica | Valor |
|---|---|
| Despejes en los últimos 100 episodios de entrenamiento | 97 / 100 |
| Despejes acumulados en entrenamiento | 6.762 / 22.296 |
| Transiciones de entorno | 7.507.968 |
| Evaluación independiente (300 episodios) | 285 / 300 (95,0 %) |
| Semilla base `20000` | 95 / 100 |
| Semilla base `30000` | 95 / 100 |
| Semilla base `40000` | 95 / 100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes, porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor indica evaluación en CPU con acciones estocásticas, lo que sugiere un modelo pequeño, pero no se publica el tamaño.
- GPU recomendadas: no disponibles; no se requiere GPU según la model card (evaluación en CPU).
- ¿Cabe en GPU de consumo? No hay datos de VRAM, pero la evaluación en CPU indica que sí es viable en hardware de consumo.
- Opciones de despliegue: GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-3' --rom-path /path/to/SuperMarioBros.nes`. No se documentan exportaciones a ONNX, TorchScript, llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: ROM de Super Mario Bros. de NES aportada por el usuario; el repositorio no la incluye.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level7-3 | Política PPO + SIL | SuperMarioBros-Nes-v0, nivel 7-3 | 95,0 % de despejes en 300 episodios | no disponible | Hugging Face, requiere ROM propia |
| Otras políticas de la colección GradLab SuperMarioBros-Nes-v0 | Políticas PPO + SIL por nivel | Mismo entorno, otros niveles | no disponible en esta ficha | no disponible | Hugging Face |
| Políticas de referencia de la literatura RL en NES (p. ej. enfoques con curiosidad intrínseca) | Políticas RL | Super Mario Bros. NES | no disponible | variable | Publicaciones y repos, no comparables directamente por diferencias de entorno y métricas |

No se dispone de comparaciones numéricas homogéneas con otras políticas en la información proporcionada; las diferencias de configuración de entorno, número de episodios y semillas impiden una comparación directa fiable.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada y evaluada únicamente para el nivel 7-3 desde el inicio canónico; no se garantiza su comportamiento en otros niveles, desde otros puntos de inicio ni con modificaciones del entorno.
- Dependencia de la ROM: el usuario debe aportar una ROM de Super Mario Bros. de NES compatible; sin ella el modelo no es ejecutable. La distribución de ROMs puede tener implicaciones legales según la jurisdicción.
- Licencia no disponible: no se especifican términos de uso comercial, redistribución ni modificación; trátese como no apto para producción comercial hasta aclararlo con el autor.
- Sin datos de arquitectura ni de tamaño: imposible estimar coste de inferencia, memoria o latencia a partir de la información publicada.
- Riesgo de sobreajuste moderado: la diferencia entre 97/100 en entrenamiento y 95,0 % en evaluación independiente es pequeña, pero existe; no se reportan intervalos de confianza.
- Evaluación limitada a tres semillas base y 100 episodios por semilla; no hay evaluación con acciones deterministas ni en condiciones de ruido del emulador.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero tampoco se documenta el comportamiento ante variaciones del emulador o de la versión de la ROM.
- El archivo de la ejecución verificada está alojado en un repositorio privado de Hugging Face, lo que limita la auditoría externa completa.
- No inventar cifras: cualquier dato no listado aquí debe considerarse no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level7-3
- Informe de entrenamiento (nivel 7-3, 2026-11-18): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level7-3--2026-11-18
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Archivo de la ejecución verificada (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/81d8ff2fdda550f3a300769213bb84146f6a628c/gradlab-89611ca738ec99edc83c2d246c4b74fe.tar.zst
- Colección GradLab SuperMarioBros-Nes-v0: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
