# ZuhalSicim/tunnel-taught-qwen3.5-designer

## Resumen

`tunnel-taught-qwen3.5-designer` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario ZuhalSicim dentro del proyecto Tunnel-Taught. Su propósito es específico y poco habitual: generar el contorno (outline) de un carenado aerodinámico alrededor de uno o varios cargos circulares, de modo que un túnel de viento 2D basado en lattice Boltzmann mida la resistencia aerodinámica resultante. El modelo no se entrena con textos genéricos, sino con recompensas verificables procedentes de esa simulación física.

El repositorio contiene dos adaptadores: uno de ajuste supervisado (SFT) sobre las mejores geometrías encontradas por un optimizador CMA-ES en las tareas de entrenamiento, y otro de GRPO entrenado encima del anterior usando la resistencia medida por el juez de práctica como única recompensa. El modelo base tiene 4.000 millones de parámetros y el adaptador ocupa aproximadamente 0,5 GB en el repositorio.

Su relevancia radica en dos factores. Primero, demuestra un flujo de trabajo de IA para ciencia con recompensas verificables: el entorno físico actúa como profesor y como evaluador. Segundo, lo hace sin contaminación: ninguna de las 64 tareas de entrenamiento contiene el cargo del examen (un círculo aislado en el origen) a ningún número de Reynolds, lo que permite medir la generalización real a una geometría nunca vista. En el examen (Reynolds 100, arrastre del cargo desnudo 1,509) el adaptador SFT alcanza una mediana de 1,127 y el reforzado 1,119, frente a 2,021 del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptadores LoRA; rango 32, alpha 64, dropout 0 en todas las capas lineales |
| Parametros totales | 4.000 millones en el modelo base; tamano del adaptador no disponible (repo de 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser adaptadores PEFT en safetensors, la cuantizacion depende del modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA en dos carpetas: `sft-adapter` y `grpo-adapter`) |

## Arquitectura y entrenamiento

El modelo es un ajuste por LoRA de Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), usando únicamente la parte de texto mediante `AutoModelForCausalLM`. Los adaptadores tienen rango 32, alpha 64 y dropout 0 aplicados a todas las capas lineales. El flujo de entrenamiento tiene dos etapas sobre una única NVIDIA T4 en Kaggle, sin bfloat16: pesos en float16 y adaptadores en float32 bajo precisión mixta automática. Para caber en 15 GB se usa una respuesta por pasada hacia delante, recomputación de activaciones y generación en grupos de 8 respuestas.

La etapa supervisada duró 2 épocas (63 minutos con su medición) y se entrenó sobre las mejores formas que un optimizador CMA-ES encontró en las tareas de entrenamiento, con 16 lecciones por paso. La etapa de GRPO partió del modelo con el adaptador SFT fusionado, usó el arrastre del juez de práctica como única recompensa y se detuvo por límite de tiempo tras 57 pasos (8,8 horas); cada paso agrupa 64 respuestas (8 prompts × 8 respuestas). El entorno de simulación emplea un solver lattice Boltzmann 2D, y el proyecto incluye también un solver 3D D3Q19 en float64 con paredes curvas de Bouzidi implementado con NVIDIA Warp (autodiferenciación), que pasa el benchmark estacionario Schäfer-Turek 3D-1Z con arrastre medio de 6,243 y sustentación media de 0,00951.

## Capacidades

- Generación de texto orientada a la escritura de contornos (outlines) geométricos para carenados aerodinámicos alrededor de cargos circulares.
- Diseño con uno o varios cargos por tarea: el entrenamiento cubrió tareas de dos y tres cargos.
- Razonamiento de ingeniería dentro del bucle de evaluación: las respuestas se leen como contornos y se validan por un juez de simulación.
- Optimización guiada por recompensa verificable (GRPO) con la resistencia aerodinámica como señal.
- Capacidades generales heredadas del modelo base Qwen3.5-4B en generación de texto; la model card no detalla tool calling, agentes ni modo de razonamiento para este modelo concreto.
- Soporte multilingüe limitado al inglés según la metadata del repositorio.
- No se documentan capacidades de visión, audio, matemáticas generales ni código más allá de lo que aporte el modelo base, no disponible en la información proporcionada.

## Casos de uso

- **Optimización de carenados en aerodinámica de vehículos**: el modelo propone contornos alrededor de uno o varios cargos circulares y el túnel lattice Boltzmann mide la resistencia; sirve como generador inicial de candidatos en un bucle de diseño iterativo.
- **Investigación en IA para ciencia con recompensas verificables**: el modelo es una reproducción reproducible de un pipeline SFT + GRPO donde la recompensa proviene de una simulación física, útil para estudiar generalización y contaminación de tareas.
- **Evaluación de generalización a geometrías no vistas**: al excluir el cargo del examen de las 64 tareas de entrenamiento, el adaptador sirve como referencia para medir si un modelo pequeño generaliza a configuraciones nuevas.
- **Comparación de estudiantes por tamaño bajo el mismo profesor**: el proyecto compara Qwen3.5-4B con LFM3-1.7B entrenados con las mismas tareas y metodología; útil para estudiar escalado en tareas de diseño con recompensa física.
- **Prototipado en hardware de consumo**: el entrenamiento completo cabe en una NVIDIA T4 de Kaggle y la inferencia puede ejecutarse sobre el modelo base de 4B, lo que permite experimentar en GPUs modestas.
- **Auditoría de seguridad de agentes de diseño**: el proyecto incluye auditorías Break-In (0/17 inyecciones de prompt resistidas frente a 12/17 del agente sin defensa, y 21/21 ataques de API bloqueados), relevantes para desplegar agentes de diseño en entornos con herramientas externas.
- **Diseño de canales y conductos**: el mismo esquema de cargos circulares y carenado es aplicable a obstáculos dentro de flujos confinados, con el solver 2D o el 3D incluido en el proyecto.

## Benchmarks y rendimiento

Examen: círculo único en el origen, Reynolds 100, arrastre del cargo desnudo 1,509, 10 intentos por etapa en Kaggle T4 puntuados por el juez oficial (juez 2). Clasificación sobre 38 diseñadores puntuados.

| Etapa | Puesto de 38 | Intentos puntuados | Mejor | Mediana | Peor | Arrastre eliminado (mediana) |
|---|---|---|---|---|---|---|
| Sin ajustar | 36 | 5 de 10 | 1,509 | 2,021 | 3,839 | -34 % |
| Supervisado (SFT) | 10 | 10 de 10 | 1,109 | 1,127 | 1,160 | 25 % |
| Reforzado (GRPO) | 8 | 10 de 10 | 1,115 | 1,119 | 1,132 | 26 % |

Otras referencias del mismo tablero de 42 diseñadores (38 puntuados):

| Modelo | Resultado en el examen |
|---|---|
| LFM3-1.7B (mismo entrenamiento, sin cargo del examen) | mediana 1,118 en ambas etapas (puestos 7 y 6) |
| Primer estudiante con el cargo del examen en tareas | 1,117 supervisado, 1,103 reforzado (puesto 1) |
| Claude Fable | 1,105 |
| Gemini 4 Neon | 1,105 |
| GPT-6.2 Astra | 1,117 |
| Búsqueda aleatoria ciega | 1,237 |
| LFM3-1.7B sin ajustar | 1,523 |

Resultados adicionales publicados: en 63 de 100 parejas de intentos (supervisado frente a reforzado), el reforzado obtiene menor arrastre. La prueba pre-registrada de reward hacking con una política libre de 64 vértices entrenada solo con el juez de práctica no mostró hacking (puntuación de juego de -0,23 a +0,04 puntos en el paso 100). Tareas de entrenamiento reservadas: no se dispone de la tabla completa en la información proporcionada. Solver 3D: 401 MLUPS en una AMD RX 6950 XT vía ZLUDA; el caso inestable 3D-2Z sigue abierto (arrastre pico 3,390 y 287 MLUPS). CMA-ES oficial alcanza 1,097 frente a 1,098 de la búsqueda prolongada, dentro de la dispersión de rejilla de 0,013.

## Requisitos de hardware

- VRAM para inferencia: el adaptador se carga sobre Qwen3.5-4B; con pesos en float16 se estima del orden de 8-10 GB considerando pesos y caché, aunque la model card no publica cifras.
- GPU de entrenamiento citadas: una NVIDIA T4 de Kaggle (16 GB) fue suficiente para SFT y GRPO con recomputación de activaciones y generación por grupos de 8.
- GPU de consumo: con cuantización del modelo base (GGUF de 4 bits) cabría en GPUs de 8-12 GB, aunque la cuantización del adaptador no está documentada; no disponible como dato verificado.
- Opciones de despliegue: biblioteca `peft` sobre Transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio. El primer estudiante de la serie se ejecutó en 1,2 minutos por intento por 5,82 USD de cómputo alquilado (LFM3-1.7B).
- Latencia y throughput: no disponibles para este modelo en la información proporcionada; la etapa GRPO se detuvo por límite de 8,8 horas tras 57 pasos en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en el examen (mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunnel-taught-qwen3.5-designer (SFT/GRPO) | 4B + LoRA | no disponible | 1,127 / 1,119 | Apache 2.0 | Hugging Face |
| tunnel-taught-lfm3-fair-designer | 1,7B + LoRA | no disponible | 1,118 / 1,118 | no disponible | Hugging Face |
| Primer estudiante (LFM3 con cargo del examen) | 1,7B + LoRA | no disponible | 1,117 / 1,103 | no disponible | Hugging Face |
| Qwen3.5-4B sin ajustar | 4B | no disponible | 2,021 | Apache 2.0 | Hugging Face |

El modelo más grande no supera al de 1,7B en este examen; la diferencia principal respecto al primer estudiante es la ausencia del cargo de examen en las tareas de entrenamiento, lo que hace que su resultado sea una medida más limpia de generalización.

## Limitaciones y advertencias

- El alcance es muy estrecho: está entrenado para escribir contornos de carenado alrededor de cargos circulares en 2D, no para diseño aerodinámico general.
- El examen resulta de un solo caso (círculo en el origen a Reynolds 100) con 10 intentos por etapa; la muestra es reducida.
- Solo inglés según la metadata; no se documenta soporte multilingüe.
- El adaptador GRPO depende del SFT: debe aplicarse sobre el modelo con `sft-adapter` fusionado, según indica la model card.
- La etapa GRPO se detuvo por tiempo tras 57 pasos, mientras que el primer estudiante completó 202 pasos en una tarjeta más rápida; el efecto de este recorte no está cuantificado.
- Riesgo de alucinación geométrica: en el modelo sin ajustar, dos intentos agotaron la memoria de la tarjeta escribiendo y tres contornos fueron rechazados por el juez; el ajuste reduce pero no necesariamente elimina los contornos inválidos.
- Autodiferenciación de NVIDIA Warp: el descenso de gradiente choca con un muro de ruido de 4-5x por ejecución cerca del mínimo, lo que limita la precisión de la búsqueda por gradiente.
- Dependencia de un juez simulado: los resultados dependen del solver lattice Boltzmann y del juez de práctica; la prueba de reward hacking no detectó gaming, pero se limita a una política de 64 vértices.
- Licencia Apache 2.0 permite uso comercial; deben respetarse además los términos del modelo base Qwen/Qwen3.5-4B.
- Cualquier uso en producción fuera del dominio de contornos 2D con cargos circulares no está validado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ZuhalSicim/tunnel-taught-qwen3.5-designer)
- [Modelo base Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Primer estudiante: tunnel-taught-lfm3-designer](https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer)
- [Variante fair: tunnel-taught-lfm3-fair-designer](https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-fair-designer)
- [Túnel de viento WebGPU interactivo y tablero](https://zuhalsicimkaradavut.com/tunnel-taught/)
- [Código, datos y PDF del artículo (GitHub)](https://github.com/zuhalsicim/tunnel-taught)
- [Archivo Zenodo](https://doi.org/10.5281/zenodo.24893080)
- [Artículo arXiv:2612.35076](https://arxiv.org/abs/2612.35076)
