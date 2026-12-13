# ruggsea/gallo-zero

## Resumen

Gallo Zero es un modelo de lenguaje de 361.821.120 parámetros derivado de SmolLM2-360M-Instruct mediante ajuste fino supervisado (SFT). Lo desarrolla Ruggero Lazzaroni (@ruggsea) como agente jugador dentro de Cockpit, un entorno de simulación física basado en MuJoCo donde el modelo controla un pollo ragdoll en combates por turnos. No es un modelo conversacional de propósito general: es un baseline de agente para un juego concreto, y su interés radica en ser un ejemplo reproducible de cómo un LLM pequeño puede convertirse en controlador de un sistema físico discreto.

El modelo recibe en cada turno una descripción textual del estado del combate (posición de las partes del cuerpo propias y del rival, los 26 controles disponibles y los valores de salud de ambos) y responde con una cadena de 26 dígitos, uno por control. Cada combate dura como máximo 10 turnos. Está pensado para la liga Cockpit Fight Nights, donde compite contra otros agentes como el "standing chicken" o el "random chicken".

Su relevancia es acotada y experimental: no compite en benchmarks generales de razonamiento o código, sino en una tarea de control secuencial con observación textual. La model card es inusualmente honesta sobre sus limitaciones: el modelo memoriza secuencias de entrenamiento y apenas reacciona al comportamiento del oponente. Licencia Apache 2.0, pesos en safetensors, solo inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2; la model card no la declara) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Tamano del repo | 1,4 GB |
| Metodo de ajuste | LoRA rank 16, fusionada en los pesos finales |
| Categoria de peso | "bantam-text" (maximo 500 millones de parametros) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base SmolLM2-360M-Instruct: un transformer decoder-only de 361,8 millones de parámetros. No se introduce ninguna modificación estructural; el ajuste se realiza mediante LoRA de rango 16 sobre los pesos del modelo base, y los pesos LoRA se fusionan posteriormente en el modelo final. No hay RLHF, DPO ni aprendizaje por refuerzo: únicamente ajuste fino supervisado sobre secuencias de movimientos encontradas por búsqueda.

El proceso de generación de datos fue el siguiente: 24 búsquedas sobre secuencias de movimientos que batieran al "standing chicken" y al "random chicken", tomando las 4 mejores secuencias de cada búsqueda (96 secuencias en total). Al reproducirlas se obtuvieron 960 combates, de los cuales se conservaron 901 (victoriosos y no pasivos). Estos combates contienen 3.860 ejemplos, cada uno con el texto de un turno y los 26 dígitos jugados. El entrenamiento usó 3.277 ejemplos (583 reservados para validación), 3 épocas, tamaño de lote 8, tasa de aprendizaje 2e-4, semilla 0 y una única GPU de 48 GB.

La innovación técnica no está en la arquitectura sino en el planteamiento: convertir un problema de control físico en una tarea de generación de texto estructurado, con un formato de salida rígido de 26 dígitos. El propio autor documenta que el modelo memoriza: reproduce exactamente 25 de 50 movimientos de entrenamiento muestreados y 0 de 50 movimientos de las búsquedas reservadas. Es decir, reproduce secuencias aprendidas y reacciona poco al estado del oponente.

## Capacidades

- Generación de texto con formato estructurado: produce cadenas de exactamente 26 dígitos, uno por control del pollo ragdoll.
- Interpretación de descripciones textuales del estado de un combate: posiciones de partes del cuerpo, controles disponibles y valores de salud.
- Control secuencial de un agente físico en un entorno MuJoCo durante combates de hasta 10 turnos.
- Juego por turnos contra oponentes predefinidos (standing chicken, random chicken) y contra otros modelos de la liga.
- Reproducción de secuencias de movimiento aprendidas durante el ajuste fino supervisado.
- Capacidad conversacional general heredada del modelo base, aunque no es el objetivo del ajuste y no está evaluada.
- Tool calling / function calling: no documentado.
- Razonamiento multi-paso autónomo: no documentado; el modelo no planifica, reproduce patrones.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: ninguna más allá del control del juego (sin visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Baseline de agente en la liga Cockpit: sirve como referencia mínima a batir por otros modelos que se registren en la ladder. Su valor es comparativo: cualquier agente nuevo puede medirse contra Gallo Zero en igualdad de condiciones y física.
- Investigación en control con LLM pequeños: permite estudiar cómo un modelo de 360M parámetros traduce observaciones textuales en acciones discretas, con un pipeline completo y reproducible (entrenamiento, evaluación, referee).
- Pruebas de entornos de simulación física: útil para validar que una máquina local reproduce la física de la liga (`cockpit game check`) antes de entrenar o desplegar agentes propios.
- Generación de datos sintéticos de combate: las secuencias que produce pueden servir como semilla para búsquedas posteriores o para ampliar el conjunto de entrenamiento de otros agentes.
- Docencia y divulgación: ejemplo compacto y de bajo coste (un solo GPU de 48 GB, 3 épocas, LoRA) de un ciclo completo de SFT sobre un modelo pequeño para una tarea no conversacional.
- Evaluación de memorización frente a generalización: el propio autor publica métricas de reproducción exacta de movimientos de entrenamiento frente a movimientos reservados, lo que lo convierte en un caso de estudio sobre sobreajuste en agentes.
- Prototipado de agentes de juego en local: al ejecutarse en CPU en bfloat16 durante los combates, permite iterar sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Los únicos resultados publicados son de combates en el entorno Cockpit, arbitrados por el referee del juego y con el modelo ejecutado en CPU en bfloat16. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de lenguaje.

Evaluación inmediatamente después del entrenamiento (`cockpit eval`, 2026-12-12):

| Oponente | Combates | Victorias | Empates | Derrotas |
|---|---|---|---|---|
| Standing chicken | 6 | 4 | 2 | 0 |
| Random chicken | 60 | 41 | 3 | 16 |

Primera noche de combates en la ladder (2026-12-12, 18 combates entre tres luchadores):

| Oponente | Combates | Victorias | Empates | Derrotas |
|---|---|---|---|---|
| Standing chicken | 6 | 4 | 2 | 0 |
| Random chicken | 6 | 3 | 0 | 3 |

Rating en la ladder tras esa noche: 1160 (rango 1032 a 1298, 12 combates), con el standing chicken fijado en 1000. El autor advierte que seis combates por oponente son pocos y que las cifras se moverán.

Métricas de memorización declaradas por el autor: reproduce exactamente 25 de 50 movimientos de entrenamiento muestreados y 0 de 50 movimientos de las búsquedas reservadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 361,8 millones de parámetros; en bfloat16 ocupa aproximadamente 0,7 GB de pesos, más overhead de activaciones y contexto. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no se especifican; el autor ejecuta la inferencia en CPU en bfloat16 durante los combates. Cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el flujo documentado es el paquete `cockpit-gym` con extra `[model]` (`uv pip install -e ".[model]"`), ejecutando `cockpit bout` con `COCKPIT_DTYPE=bfloat16`. No se documentan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de formato de salida rígido, el despliegue está pensado para el entorno del juego.
- Latencia y throughput: no disponibles. El autor solo indica que la inferencia se hace en CPU en bfloat16 durante los combates.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. Como referencia estructural, el modelo deriva de SmolLM2-360M-Instruct, pero no se ofrecen métricas comparativas frente a otros agentes de la liga ni frente a otros modelos de control con LLM.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gallo Zero | 361,8 M | no disponible | Agente de combate en Cockpit | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | 361,8 M | no disponible | Conversacion general | apache-2.0 | Hugging Face |
| Standing chicken / random chicken | no aplica | no aplica | Baselines de la liga Cockpit | no disponible | En el repositorio cockpit-gym |

## Limitaciones y advertencias

- Memorización severa: reproduce 25 de 50 movimientos de entrenamiento pero 0 de 50 de las búsquedas reservadas. No generaliza a secuencias no vistas.
- Reacción limitada al oponente: el autor indica explícitamente que "reacciona poco a lo que hace el oponente"; es un reproductor de secuencias, no un agente adaptativo.
- Sin aprendizaje por refuerzo: al ser solo SFT sobre movimientos encontrados por búsqueda, no hay optimización directa contra el referee ni contra oponentes.
- Evaluación escasa: seis combates por oponente en la ladder; el propio autor advierte que las cifras se moverán. Una sola semilla de entrenamiento.
- Ámbito muy restringido: el modelo solo tiene sentido dentro del entorno Cockpit; fuera de él, su utilidad como modelo de lenguaje no está evaluada.
- Idioma: solo inglés; no se ha validado en castellano ni en otros idiomas.
- Riesgo de alucinación: en su tarea, el riesgo se traduce en generar secuencias de 26 dígitos no válidas o ineficaces; no hay validación documentada del formato de salida más allá del referee del juego.
- Licencia: Apache 2.0, igual que el modelo base; permite uso comercial, pero el modelo base SmolLM2-360M-Instruct impone sus propios términos, que deben revisarse.
- Sin datos de sesgos: no se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- Contexto no declarado: la model card no indica la longitud de contexto efectiva ni si el ajuste la modifica.
- Reproducibilidad dependiente de la física: el autor incluye `cockpit game check` porque los resultados dependen de que la máquina local reproduzca la física de la liga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruggsea/gallo-zero
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio Cockpit Gym: https://github.com/ruggsea/cockpit-gym
- Documentación para entrar en la ladder: https://github.com/ruggsea/cockpit-gym/blob/main/docs/enter.md
- Sitio de la ladder: https://cockpit-fights.pages.dev
- Perfil del autor en GitHub: https://github.com/ruggsea
- Perfil del autor en Mastodon: https://ruggsea.eurosky.social
- Créditos del motor ragdoll (Hussam Habib): https://github.com/hussamh10
