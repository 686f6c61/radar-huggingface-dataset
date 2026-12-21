# rairo/deze-1-v0

## Resumen

Deze-1 v0 es un modelo de lenguaje acústico de código abierto orientado a la monitorización de condición de maquinaria antigua. Desarrollado por el usuario rairo, combina un codificador de audio congelado (EfficientAT mn10) con un modelo de lenguaje pequeño (SmolLM2-135M-Instruct afinado) para comparar grabaciones saludables de una máquina con una grabación nueva y describir verbalmente qué ha cambiado (un tono nuevo, un golpeteo, una banda más fuerte o más débil, cambios de nivel o de velocidad).

El modelo tiene 134,5 millones de parámetros totales, una ventana de contexto no especificada en la documentación y un pipeline `audio-text-to-text`. Su relevancia radica en que explora una tarea poco común: la descripción en lenguaje natural de anomalías acústicas en entornos industriales, con una evaluación sellada y controles experimentales explícitos (modelo sordo, modelo sin lenguaje, brazos de refuerzo). No obstante, el propio autor advierte que es un modelo de investigación pequeño, que falla tres de sus seis puertas de evaluación y que no debe confundirse con un detector de fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje acústico: EfficientAT mn10 congelado (codificador de audio) + SmolLM2-135M-Instruct afinado (lenguaje) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `audio_maps.pt` para el módulo de audio |

## Arquitectura y entrenamiento

El modelo se compone de dos mitades. La parte auditiva es EfficientAT mn10 congelado, acompañado de un espectro fino, un flujo de ritmo y un flujo de sonoridad que en conjunto producen 61 tokens de audio. La parte lingüística es SmolLM2-135M-Instruct afinado, que recibe esos tokens de audio y genera una línea de afirmación corta (por ejemplo, `knock slow 6.2`) seguida de una frase en inglés sencillo.

El entrenamiento utiliza MIMII 2019 (grabaciones de fábrica de ventiladores, bombas, deslizadores y válvulas, licencia CC BY-SA 4.0). Se usaron 8 unidades (ids 00 y 02 de cada tipo, a 6 dB y 0 dB); el id 04 se reservó para desarrollo y el id 06 para la prueba sellada. Sobre los clips saludables se añadieron cambios conocidos (tonos, golpeteos, desplazamientos de banda, nivel y velocidad) que generan las etiquetas. Cada clip se filtró y se le aplicó una curva tonal aleatoria tipo teléfono. El texto en inglés es plantillado, con ayuda de IA para la redacción. No hay grabaciones de campo ni audio en el repositorio.

El repositorio incluye controles experimentales: `blind/` (el mismo modelo con la audición puesta a cero), `nolang/nolang.pt` (las mismas orejas sin modelo de lenguaje) y dos brazos de aprendizaje por refuerzo (`rl_arm_a/` con recompensa +1/-1 por afirmación y `rl_arm_b/` con recompensa en bits).

## Capacidades

- Generación de texto en inglés a partir de audio: produce una línea de afirmación estructurada y una frase descriptiva.
- Comparación acústica entre una línea base de grabaciones saludables (3 a 8 archivos WAV de 10 segundos o más, a 16 kHz o superior) y una grabación nueva.
- Tipos de afirmación soportados: tono nuevo, golpeteo nuevo, banda más fuerte o más débil, nivel global más fuerte o más débil, velocidad más rápida o más lenta.
- Flujos de audio internos: espectro fino, ritmo y sonoridad, empaquetados en 61 tokens de audio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio generativo ni multilingüismo (solo inglés).
- Ejecución en CPU de portátil mediante el script `listen.py`.

## Casos de uso

- Monitorización de condición en maquinaria antigua: el modelo compara grabaciones saludables de una bomba o ventilador con una grabación nueva y emite una descripción breve del cambio acústico, útil como primera capa de inspección en plantas con equipos sin telemetría digital.
- Triaje de mantenimiento preventivo: un técnico graba la máquina con un móvil y el modelo señala si el nivel global o una banda concreta ha cambiado, orientando la inspección física antes de un fallo mayor.
- Investigación en modelos de lenguaje acústico: el repositorio incluye controles (`blind`, `nolang`) y brazos de RL que permiten estudiar cuánta información aporta la parte auditiva frente a la lingüística en tareas de descripción de anomalías.
- Docencia y reproducción de experimentos: el código `listen.py` y el script de entrenamiento permiten reproducir el pipeline completo en un portátil, incluyendo la verificación SHA-256 de los pesos y del codificador mn10.
- Generación de informes legibles por humanos: la salida en frase inglesa sencilla puede integrarse en un panel o registro de mantenimiento donde se prefiera texto natural a métricas numéricas.
- Evaluación de técnicas de RL con recompensas estructuradas: los brazos `rl_arm_a` y `rl_arm_b` sirven como banco de pruebas para comparar recompensas por afirmación frente a recompensas en bits en un dominio acústico pequeño.
- Prototipado de asistentes de diagnóstico acústico: como base para experimentos que añadan un clasificador de causa o un detector de fallos aguas abajo, dado que el modelo describe el sonido pero no identifica la pieza averiada.

## Benchmarks y rendimiento

Prueba sellada ejecutada el 16 de diciembre de 2026 sobre cuatro unidades no vistas (tipos de máquina conocidos) con un generador de cambios no usado en entrenamiento:

| Puerta | Criterio | Medido | Resultado |
|---|---|---|---|
| G1 Hears | F1 de afirmación supera al modelo sordo en 0,20 y el audio cambiado deja como máximo la mitad de F1 | F1 0,35 (0,33-0,36); sordo 0,00; audio intercambiado 0,02 | pasa |
| G2 Compares | La línea base saludable de otra unidad baja F1 al menos 0,10 | F1 baja 0,09 (0,08-0,10) | falla |
| G3 Beats hand-written rules | 10 puntos más de recall en 3 de 4 unidades, con falsas alarmas ≤ 15% | 22% frente a 14%; por delante en 1 de 4 unidades; falsas alarmas 17% | falla |
| G4 Carries information | Bits acústicos > 0 y ninguno para el modelo sordo | 1,72 bits (1,65-1,80) de 3,58 posibles; sordo 0,00 | pasa |
| G5 Language earns its place | F1 supera a las mismas orejas sin lenguaje en más de 0,02 | 0,35 frente a 0,27 | pasa |
| G6 Price helps | Valorar cada tipo de afirmación aumenta el recall | 22% frente a 22% | falla |
| G7 Paying in bits helps | RL pagado en bits reduce un 25% las afirmaciones falsas a igual recall | 40 falsas frente a 59, una ejecución de cada | pasa, solo unidades de desarrollo |

Los corchetes indican intervalos de confianza al 95%. Un aprobado completo requería G1 a G4; el modelo no lo obtiene. En fallos reales de MIMII, el AUC es 0,75, mientras que el codificador congelado solo, como distancia a la línea base, alcanza 0,79.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 134,5 millones de parámetros en safetensors, la inferencia en fp32 ronda los 0,5 GB de pesos, y el tamaño del repositorio es de 2,2 GB (incluye controles y resultados).
- GPU recomendadas: no se especifican; el autor indica que funciona en la CPU de un portátil.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere acelerador dedicado.
- Opciones de despliegue: script propio `listen.py` (descarga los pesos y el codificador mn10, verifica SHA-256); `AutoModelForCausalLM` carga solo la mitad lingüística y no tiene oído sin `audio_maps.pt` y `listen.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deze-1 v0 | 134,5 M | no disponible | audio-text-to-text (descripción de cambios acústicos) | cc-by-sa-4.0 | Hugging Face (`rairo/deze-1-v0`) |
| SmolLM2-135M-Instruct | 135 M | no disponible | texto a texto | no disponible | Hugging Face (modelo base) |
| EfficientAT mn10 | no disponible | no disponible | clasificación de audio | no disponible | GitHub de EfficientAT |

No se han identificado en la información disponible otros modelos de lenguaje acústico comparables en la misma categoría.

## Limitaciones y advertencias

- Se apoya demasiado en el sonido actual y usa poco el pasado saludable de la propia máquina (fallo de la puerta G2).
- Habla con demasiada frecuencia: la respuesta en bruto emitió una afirmación en el 31% de los clips saludables de la prueba sellada; necesitaría 99 clips saludables más de la máquina.
- Reacciona a ediciones: un reescalado inocuo de un clip saludable, no visto en entrenamiento, provocó que hablara el 14% de las veces.
- No es un detector de fallos: AUC de 0,75 en fallos reales de MIMII, por debajo del 0,79 del codificador congelado como distancia a la línea base.
- No identifica causas: describe el sonido, pero no puede decir qué pieza está desgastada.
- Evidencia estrecha: cuatro unidades, un corpus, cuatro tipos de máquina; los cambios, la gramática y uno de los rivales fueron escritos por los autores; los sonidos añadidos son más limpios que los fallos reales.
- Solo habla inglés.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir igual; los datos MIMII 2019 también son CC BY-SA 4.0.
- El modelo es de investigación y el propio autor advierte que "a menudo se equivoca".

## Enlaces

- Hugging Face: https://huggingface.co/rairo/deze-1-v0
- Código: https://github.com/rapha18th/injini (carpeta `deze/`)
- Dataset MIMII 2019: https://zenodo.org/records/3384388
- EfficientAT (release v0.0.1): https://github.com/fschmid56/EfficientAT/releases/tag/v0.0.1
- Artículos referenciados en las etiquetas: arXiv:1909.09347 y arXiv:2211.04772
