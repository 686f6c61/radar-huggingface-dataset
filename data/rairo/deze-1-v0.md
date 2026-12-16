# rairo/deze-1-v0

## Resumen

Deze-1 v0 es un modelo acústico-lenguaje abierto orientado a la monitorización de condición de maquinaria antigua, desarrollado por el usuario rairo (código en el repositorio `rapha18th/injini`). El modelo recibe entre 3 y 8 grabaciones sanas de una máquina y una grabación nueva, y produce una línea de afirmación estructurada (por ejemplo, `knock slow 6.2`) más una frase en inglés que describe qué ha cambiado. No es un detector de fallos: describe cambios acústicos respecto a una línea base.

Técnicamente es un modelo híbrido: un codificador de audio EfficientAT mn10 congelado, acompañado de flujos auxiliares de espectro fino, ritmo y sonoridad que generan 61 tokens de audio, alimenta un SmolLM2-135M-Instruct afinado (134.515.008 parámetros totales). El pipeline declarado es `audio-text-to-text` y el modelo está pensado para ejecutarse en CPU de portátil.

Su relevancia es metodológica más que de rendimiento: el autor publica un protocolo de evaluación sellado con siete puertas (G1-G7), controles (modelo sordo, sin lenguaje) y brazos de aprendizaje por refuerzo. Tres de las seis puertas selladas fallaron, y el propio autor lo declara explícitamente. Es un caso interesante de transparencia experimental en un modelo de investigación pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido: codificador de audio EfficientAT mn10 (congelado) + flujos de espectro fino, ritmo y sonoridad (61 tokens de audio) + LLM SmolLM2-135M-Instruct afinado |
| Parametros totales | 134.515.008 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `audio_maps.pt` |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, un "oído" formado por el codificador EfficientAT mn10 congelado, junto al cual corren un flujo de espectro fino, un flujo de ritmo y un flujo de sonoridad; los cuatro producen conjuntamente 61 tokens de audio. Por otro, un modelo de lenguaje SmolLM2-135M-Instruct afinado que recibe esos tokens y emite una línea de afirmación estructurada y una frase en inglés. La carga con `AutoModelForCausalLM` solo recupera la mitad lingüística: sin `audio_maps.pt` y `listen.py` el modelo no tiene oído.

El entrenamiento usa MIMII 2019 (CC BY-SA 4.0), grabaciones de fábrica de ventiladores, bombas, deslizadores y válvulas. Se usaron 8 unidades (ids 00 y 02 de cada tipo, a 6 dB y 0 dB); el id 04 se reservó para desarrollo y el id 06 quedó sellado. A los clips sanos se les añadieron cambios conocidos (tonos, golpes, desplazamientos de banda, nivel y velocidad), de modo que las etiquetas provienen de lo añadido. Cada clip se filtró y se le aplicó una curva tonal aleatoria tipo teléfono. El texto en inglés es plantillado, con ayuda de IA para la redacción. No hay grabaciones de campo ni audio en el repositorio. El autor también entrenó brazos de RL (uno con recompensa +1/-1 por afirmación y otro pagado en bits) y controles (modelo sordo y modelo sin lenguaje).

## Capacidades

- Comparación acústica entre una línea base sana (3 a 8 WAV de 10 segundos o más, a 16 kHz o superior) y una grabación nueva.
- Emisión de afirmaciones estructuradas sobre cambios: tono nuevo, golpe nuevo, banda más fuerte o más débil, nivel global más fuerte o más débil, máquina más rápida o más lenta.
- Generación de una frase en inglés que describe el cambio detectado.
- Salida con una puntuación de reparto ("share given to 'none'") para la apertura de la respuesta.
- Ejecución en CPU de portátil mediante `listen.py`.
- No soporta tool calling, ni agentes, ni visión, ni audio general fuera del dominio de sonido de máquina.
- No identifica causas ni piezas desgastadas: solo describe el sonido.

## Casos de uso

- Monitorización de condición en planta piloto: el modelo compara grabaciones diarias de una bomba o ventilador con su línea base sana y emite una afirmación textual del cambio acústico, útil como primera señal para un operario.
- Investigación reproducible en modelos acústico-lenguaje: el repositorio incluye controles (sordo, sin lenguaje), brazos de RL y resultados sellados, lo que permite replicar el protocolo de evaluación G1-G7.
- Docencia y prototipado de pipelines audio-texto: al ejecutarse en CPU con un LLM de 135M, sirve para enseñar cómo se conecta un codificador de audio congelado a un modelo de lenguaje pequeño.
- Generación de informes legibles por humanos en mantenimiento: la frase en inglés y la línea estructurada pueden volcarse a un registro de mantenimiento o a un panel de alertas.
- Evaluación de métodos de detección de anomalías: el autor reporta AUC de 0,75 en fallos reales de MIMII frente a 0,79 del codificador congelado como distancia a la línea base, lo que lo convierte en una referencia para comparar enfoques.
- Estudio de alineación con RL en tareas de percepción: los brazos `rl_arm_a` (recompensa +1/-1) y `rl_arm_b` (recompensa en bits) permiten analizar cómo cambia la tasa de falsas afirmaciones (40 frente a 59 en unidades de desarrollo).
- Análisis de robustez frente a ediciones: el modelo reacciona a un remuestreo inocuo de un clip sano (habla el 14 % de las veces con el umbral estricto), lo que lo hace útil como caso de estudio de sensibilidad a artefactos de preprocesado.

## Benchmarks y rendimiento

Resultados de la prueba sellada del 16 de diciembre de 2026, sobre cuatro unidades no vistas, con un generador de cambios distinto al de entrenamiento:

| Puerta | Criterio | Medido | Resultado |
|---|---|---|---|
| G1 Hears | F1 de afirmaciones supera al modelo sordo en 0,20; audio cambiado deja como máximo la mitad de F1 | F1 0,35 (0,33-0,36); sordo 0,00; audio intercambiado 0,02 | pasa |
| G2 Compares | La línea base sana de otra unidad baja F1 al menos 0,10 | F1 baja 0,09 (0,08-0,10) | falla |
| G3 Beats hand-written rules | 10 puntos más de recall en 3 de 4 unidades, con falsas alarmas ≤ 15 % | 22 % frente a 14 %; adelanta 10 puntos en 1 de 4 unidades; falsas alarmas 17 % | falla |
| G4 Carries information | Bits acústicos por encima de cero, y cero para el modelo sordo | 1,72 bits (1,65-1,80) de 3,58 posibles; sordo 0,00 | pasa |
| G5 Language earns its place | F1 supera al mismo oído sin lenguaje en más de 0,02 | 0,35 frente a 0,27 | pasa |
| G6 Price helps | Ponderar cada tipo de afirmación sube el recall | 22 % frente a 22 % | falla |
| G7 Paying in bits helps | RL pagado en bits reduce un 25 % las falsas afirmaciones a igual recall | 40 frente a 59, una ejecución de cada uno | pasa, solo unidades de desarrollo |

Los corchetes indican intervalos de confianza al 95 %. Un pase completo exigía G1 a G4; el modelo no lo obtiene. AUC en fallos reales de MIMII: 0,75 (el codificador congelado como distancia a la línea base alcanza 0,79).

## Requisitos de hardware

- VRAM estimada: el modelo pesa 134,5 M de parámetros; en fp32 ocupa aproximadamente 0,54 GB y en fp16 unos 0,27 GB, más el codificador EfficientAT mn10 y los mapas de audio.
- GPU recomendadas: no requiere GPU; el autor indica que se ejecuta en CPU de portátil. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada.
- Cabe en GPU consumer: sí, en cualquier GPU con 1 GB o más de memoria, y también en CPU.
- Opciones de despliegue: script propio `listen.py` del repositorio; `AutoModelForCausalLM` carga solo la parte lingüística, sin oído. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deze-1 v0 | 134,5 M (LLM) + EfficientAT mn10 congelado | No disponible | Audio-texto para sonido de máquina | CC BY-SA 4.0 | Hugging Face (`rairo/deze-1-v0`) |
| SmolLM2-135M-Instruct | 135 M | No disponible en la información proporcionada | LLM de texto general | No disponible en la información proporcionada | Hugging Face |
| EfficientAT mn10 | No disponible | No aplica | Clasificación de audio (codificador) | No disponible en la información proporcionada | GitHub de EfficientAT |

No se dispone de datos comparativos de rendimiento frente a otros modelos acústico-lenguaje en la información proporcionada.

## Limitaciones y advertencias

- El modelo se apoya demasiado en el sonido actual y usa poco el pasado sano de la máquina (fallo en G2).
- Habla con demasiada frecuencia: la respuesta cruda contiene una afirmación en el 31 % de los clips sanos de la prueba sellada; las puertas usan un umbral más estricto que requiere 99 clips sanos adicionales de la máquina.
- Es sensible a ediciones: con el umbral estricto, un remuestreo inocuo de un clip sano provoca respuesta el 14 % de las veces.
- No es un detector de fallos: AUC de 0,75 en fallos reales de MIMII, por debajo del 0,79 del codificador congelado.
- No nombra causas ni identifica piezas desgastadas; solo describe el sonido.
- Evidencia muy estrecha: cuatro unidades, un corpus (MIMII 2019), cuatro tipos de máquina; los cambios, la gramática y uno de los rivales fueron escritos por el autor.
- El inglés es plantillado y generado con ayuda de IA; el modelo solo soporta inglés.
- Licencia CC BY-SA 4.0: obliga a compartir derivados bajo la misma licencia y a atribuir; revisar implicaciones para uso comercial propietario.
- La carga con `AutoModelForCausalLM` no incluye el oído; es imprescindible `audio_maps.pt` y `listen.py`.
- En la fecha de la model card, los controles y los brazos de RL seguían subiéndose; el brazo `rl_arm_b` nunca se ejecutó en la prueba sellada.
- El modelo es de investigación y el propio autor advierte que "a menudo se equivoca".

## Enlaces

- Hugging Face: https://huggingface.co/rairo/deze-1-v0
- Repositorio de código: https://github.com/rapha18th/injini (carpeta `deze/`)
- EfficientAT (release v0.0.1): https://github.com/fschmid56/EfficientAT/releases/tag/v0.0.1
- MIMII 2019: https://zenodo.org/records/3384388
- Referencias arXiv citadas en los tags: arxiv:1909.09347, arxiv:2211.04772
