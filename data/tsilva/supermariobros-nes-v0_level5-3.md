# tsilva/SuperMarioBros-Nes-v0_Level5-3

## Resumen

SuperMarioBros-Nes-v0_Level5-3 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) en el framework GradLab. No es un modelo de lenguaje: es un agente que juega al nivel 5-3 de Super Mario Bros. de NES partiendo siempre de la posición inicial canónica del nivel. Lo publica el usuario tsilva bajo el pipeline `reinforcement-learning` y la librería `gradlab`, con el objetivo de resolver un único nivel de forma fiable.

El interés del artefacto es acotado pero concreto: demuestra un pipeline de entrenamiento reproducible (semilla fija, receta ejecutada incluida en el bundle) con una tasa de éxito medida de forma independiente del 92,7% (278 de 300 episodios) sobre el checkpoint congelado. El resultado durante el entrenamiento es aún mejor en la ventana final: 95 de 100 episodios en los últimos 100 episodios de la tirada. El agente acumuló 28.688.384 transiciones de entorno y 612 despejes totales sobre 182.396 episodios.

La relevancia es fundamentalmente metodológica: sirve como referencia de receta PPO por nivel dentro de la colección GradLab para Super Mario Bros. NES, y como caso de estudio de evaluación independiente con acciones estocásticas en CPU. No hay información sobre arquitectura de red, número de parámetros ni contexto, porque el objeto publicado es una política comprimida (`model.zip`) con metadatos de checkpoint, no un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO en GradLab; no se detalla la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un agente de RL) |
| Tipos de cuantizacion | no disponible (pesos en `model.zip`, no hay GGUF ni safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (pesos de la política), `model.json` (metadatos de checkpoint), `recipe.yaml` (receta ejecutada) |
| Entorno | SuperMarioBros-Nes-v0, nivel 5-3, inicio canónico |
| Algoritmo | PPO (Proximal Policy Optimization) |
| Framework | GradLab |
| Checkpoint | `checkpoint-28688384-29200c0e3f06b081` |
| Run ID | `gradlab-fb5ba3813922285fb9796afa0cc4ecc4` |
| Semilla de entrenamiento | 12 |
| Transiciones de entorno | 28.688.384 |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de la red neuronal de la política: la model card solo indica que se entrenó "from scratch with PPO in GradLab" sobre `SuperMarioBros-Nes-v0`. No se especifican capas, tipo de extractor de características, tamaño de observación ni hiperparámetros de PPO. El bundle publicado incluye la receta ejecutada (`recipe.yaml`), que es el lugar donde deberían constar esos detalles, pero su contenido no se reproduce en la información proporcionada.

El entrenamiento se realizó en una única tirada con semilla 12, contabilizando 28.688.384 transiciones de entorno y 182.396 episodios, de los cuales 612 terminaron en despeje del nivel. La evaluación independiente se hizo con el checkpoint congelado, su entorno de evaluación de nivel 5-3 registrado y acciones estocásticas en CPU, con 100 episodios por semilla base (20000, 30000 y 40000). No se menciona uso de RLHF, DPO ni ninguna innovación de decodificación; es PPO estándar aplicado a un entorno de NES.

## Capacidades

- Jugar el nivel 5-3 de Super Mario Bros. NES desde el inicio canónico del nivel.
- Completar el nivel con alta fiabilidad: 92,7% de despejes en evaluación independiente (278/300) y 95/100 en los últimos 100 episodios de entrenamiento.
- Operar con acciones estocásticas durante la evaluación, lo que indica una política robusta y no una secuencia memorizada determinista.
- Reproducibilidad: la receta (`recipe.yaml`), los metadatos (`model.json`) y el checkpoint quedan archivados con identificadores de run y checkpoint.
- Ejecución local vía el comando `gradlab play` con una ROM propia.
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo, visión, audio ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Referencia de receta PPO por nivel: usar este checkpoint como línea base cualificada para comparar nuevas recetas de GradLab en el nivel 5-3, dado que existe una tasa de éxito medida de forma independiente (92,7%).
- Reproducción de experimentos: reejecutar la receta `recipe.yaml` con la semilla 12 y comparar las métricas de despeje con las publicadas (612/182.396 acumulados, 95/100 en la ventana final).
- Validación de pipelines de RL: emplear el bundle (`model.zip` + `model.json` + `recipe.yaml`) como caso de prueba de herramientas de carga, versionado y evaluación de políticas.
- Evaluación estocástica en CPU: servir como ejemplo de protocolo de evaluación con acciones estocásticas y múltiples semillas base (20000, 30000, 40000) para medir varianza entre particiones de 100 episodios.
- Docencia y divulgación: ilustrar un ciclo completo de PPO sobre un entorno de NES con métricas de entrenamiento y evaluación separadas.
- Investigación en generalización dentro de un nivel: analizar por qué la tasa de despeje varía entre semillas base (92, 90 y 96 sobre 100) pese a partir del mismo estado inicial.
- No es adecuado para tareas de texto, código, matemáticas, visión ni atención al cliente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Despejes en los últimos 100 episodios de entrenamiento | 95 / 100 |
| Despejes acumulados en entrenamiento | 612 / 182.396 |
| Transiciones de entorno | 28.688.384 |
| Despejes en evaluación independiente | 278 / 300 (92,7%) |
| Evaluación, semilla base 20000 | 92 / 100 |
| Evaluación, semilla base 30000 | 90 / 100 |
| Evaluación, semilla base 40000 | 96 / 100 |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ni son aplicables a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB y la evaluación independiente se ejecutó en CPU.
- GPU recomendadas: no se especifica ninguna; el autor documenta evaluación en CPU con acciones estocásticas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del bundle y la ejecución en CPU reportada, aunque no hay confirmación explícita ni cifras de VRAM.
- Opciones de despliegue: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level5-3' --rom-path /path/to/SuperMarioBros.nes`, previa instalación de GradLab y con una ROM de Super Mario Bros. NES propia y compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la colección con métricas comparables, ni políticas alternativas del mismo nivel o de niveles cercanos con las que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- Ámbito estrictamente limitado: solo el nivel 5-3 de Super Mario Bros. NES desde el inicio canónico; no se documenta comportamiento desde otros estados, niveles o variantes del entorno.
- Requiere una ROM propia y compatible de Super Mario Bros. NES; el modelo no incluye la ROM.
- Licencia no disponible: no hay autorización explícita para uso comercial ni para redistribución; conviene tratar el artefacto como no licenciado hasta confirmación del autor.
- Arquitectura, número de parámetros e hiperparámetros no documentados en la model card; la información relevante queda en `recipe.yaml` y `model.json`, no reproducidos aquí.
- Un único run y una única semilla de entrenamiento (12), lo que limita las conclusiones sobre estabilidad del método.
- La tasa de despeje varía entre semillas base de evaluación (90 a 96 sobre 100), de modo que el 92,7% agregado oculta una dispersión no despreciable.
- El archivo del run verificado en Hugging Face es privado; la reproducibilidad completa depende del acceso a ese archivo o de reejecutar la receta.
- Sin soporte de texto, código, tool calling ni agentes; no debe evaluarse con criterios de modelos de lenguaje.
- Riesgo de sobreajuste al estado inicial canónico: no hay datos sobre recuperación tras errores o estados no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level5-3
- Informe de entrenamiento (nivel 5-3): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level5-3--2026-11-16
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/07229049cd2fea5a0e59b3e193130dcd4fb746b4/gradlab-fb5ba3813922285fb9796afa0cc4ecc4.tar.zst
- Colección Mario en Hugging Face: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
