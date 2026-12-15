# nickzltk/barlo

## Resumen

Barlo es una familia de modelos de aprendizaje por refuerzo (reinforcement learning) entrenados para jugar a Balatro, el roguelike de construcción de mazos desarrollado por LocalThunk. El proyecto lo mantiene el usuario de Hugging Face nickzltk y publica pesos de una política transformer que opera sobre la observación del estado del juego, sin búsqueda y sin información oculta, evaluada sobre un simulador en Rust bit-exacto.

Todos los checkpoints comparten una única arquitectura: un entity transformer con d_model=384, 8 capas, 12 cabezas de atención y 16,41 millones de parámetros, con embeddings de mazo y de stake, una cabeza escalar de valor y una política factorizada de 152 acciones con un selector de cartas aprendido. El repositorio distribuye tres variantes (Barlo Green, Barlo Blue y Barlo General) con resultados publicados en la stake Gold, y el código y los scripts de evaluación viven en un repositorio de GitHub separado.

El interés actual del proyecto reside en que es un ejemplo compacto y reproducible de política transformer para un juego de cartas con estado parcialmente observable y decisiones de largo horizonte, con métricas de rendimiento publicadas con intervalos de confianza de Wilson y evaluadas sobre semillas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Entity transformer sobre la observación del estado del juego (d_model=384, 8 capas, 12 cabezas) con cabeza escalar de valor y política factorizada de 152 acciones |
| Parametros totales | 16,41 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en `model.pt` de PyTorch) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural; opera sobre observaciones estructuradas del juego) |
| Licencia | GPL-3.0 (código propio); pesos derivados de AnteZero, licencia MIT |
| Formato de pesos | `model.pt` (PyTorch, cargable con `torch.load(path, weights_only=True)`, devuelve un diccionario con `model` y `config`) |

## Arquitectura y entrenamiento

Barlo emplea un entity transformer que procesa la observación del estado de Balatro como un conjunto de entidades (cartas, comodines, jokers, consumibles, etc.) más embeddings de mazo y de stake. Sobre esa representación se añade una cabeza escalar de valor y una política factorizada de 152 acciones con un selector de cartas aprendido. El modelo se entrena mediante aprendizaje por refuerzo, aunque la model card no detalla el algoritmo concreto (PPO, SAC, etc.), el número de tokens o pasos de entrenamiento ni la composición del dataset.

Los checkpoints publicados son políticas de juego greedy (sin búsqueda y sin información oculta) evaluadas sobre el simulador en Rust bit-exacto de AnteZero, con corte en la victoria en ante 8 (`endless_ante=8`). Barlo General y Barlo Blue distribuyen un checkpoint generalista exportado de AnteZero Run95; Barlo Green es un fine-tune sobre la stake Gold del mazo Green de ese mismo checkpoint. La model card menciona un fine-tune promedio de `u600`–`u1000` para Barlo Green, sin más detalle sobre la configuración de entrenamiento.

## Capacidades

- Juego autónomo de Balatro en modo greedy, sin búsqueda en árbol ni información oculta.
- Política sobre 152 acciones factorizadas con selector de cartas aprendido.
- Generalización a 15 mazos distintos en la variante Barlo General.
- Evaluación sobre semillas no vistas con métricas de intervalo de confianza de Wilson.
- Especialización por mazo y stake: Barlo Green optimizado para Green/Gold, Barlo Blue para Blue/Gold.
- No procesa lenguaje natural ni tiene capacidades de visión, audio o tool calling.

## Casos de uso

- Investigación en aprendizaje por refuerzo para juegos de cartas: Barlo sirve como referencia reproducible de política transformer compacta (16,41 M de parámetros) con métricas publicadas y simulador bit-exacto, útil para comparar algoritmos de RL en un entorno de estado parcialmente observable.
- Evaluación de agentes en Balatro: los checkpoints permiten reproducir resultados sobre semillas concretas (por ejemplo, la semilla 32000000) mediante el comando `barlo play`, lo que facilita la comparación entre políticas.
- Estudio de generalización entre mazos: Barlo General cubre los 15 mazos del juego, lo que permite analizar el rendimiento diferencial por mazo (Blue 54 % frente a Black 10 % en la stake Gold) y estudiar por qué ciertos mazos son más difíciles para la política.
- Fine-tuning específico por mazo: el proyecto demuestra el flujo de especialización (Barlo Green es un fine-tune de Barlo General sobre Green/Gold), replicable para otros mazos con el código del repositorio.
- Benchmarking de simuladores: al evaluarse sobre el simulador Rust bit-exacto de AnteZero, los resultados de Barlo pueden usarse para validar la fidelidad de otros simuladores de Balatro.
- Docencia y divulgación de RL: el tamaño reducido del modelo y la disponibilidad de pesos, configuración y métricas lo hacen adecuado para explicar políticas transformer en juegos con decisiones de largo horizonte.

## Benchmarks y rendimiento

| Modelo | Mazo | Stake | Resultado | Panel |
|---|---|---|---|---|
| Barlo Green | Green | Gold | 36,2 % (181/500) | Panel canónico 32M/500 |
| Barlo Green | Green | Gold | 37,1 % (2965/8000), IC 95 % Wilson 36,0–38,1 % | 8.000 semillas nuevas no vistas |
| Barlo Blue | Blue | Gold | 51,0 % (765/1500), IC 95 % 48,5–53,5 % | Semillas nuevas no vistas 2B/500 + 3B/1000 |
| Barlo General | Todos (15 mazos) | Gold | ~32 % de media | Panel de 8.010 partidas |

Desglose de Barlo General por mazo en stake Gold (panel de 8.010 partidas): Blue 54 %, Yellow 48 %, Zodiac 40 %, Ghost 38 %, Checkered 35 %, Magic 32 %, Painted 32 %, Red 31 %, Green 31 %, Abandoned 31 %, Anaglyph 30 %, Nebula 26 %, Erratic 26 %, Plasma 16 %, Black 10 %.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que el modelo tiene 16,41 M de parámetros (del orden de decenas de MB en precisión completa y menos aún en cuantización, aunque no se publican cifras oficiales).
- GPU recomendadas: cualquier GPU con soporte PyTorch es suficiente; no se requieren aceleradores de datacenter (A100, H100) ni se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: el flujo oficial es la CLI `barlo` del repositorio de GitHub (`pip install git+https://github.com/nickzltk/barlo.git`), que carga los pesos con `torch.load(..., weights_only=True)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La evaluación se realiza sobre el simulador Rust bit-exacto de AnteZero, pero no se publican cifras de latencia por partida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barlo (Green/Blue/General) | 16,41 M | No disponible | 36,2–51,0 % en Gold según mazo | GPL-3.0 (código) / MIT (base AnteZero) | Hugging Face y GitHub |
| AnteZero Run95 | No disponible | No disponible | Base de Barlo General y Blue | MIT | GitHub de AnteZero |
| Otros agentes para Balatro | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible otros modelos comparables de aprendizaje por refuerzo para Balatro con pesos publicados y métricas reproducibles.

## Limitaciones y advertencias

- Política greedy: los checkpoints publicados no realizan búsqueda ni usan información oculta, por lo que su rendimiento está acotado por esa restricción.
- Gran variabilidad entre mazos: en Barlo General, el rendimiento oscila entre el 54 % (Blue) y el 10 % (Black) en stake Gold, lo que indica una generalización desigual.
- Sin capacidades de lenguaje natural: el modelo no procesa texto ni idiomas; no es aplicable a tareas de NLP.
- Licencia GPL-3.0 para el código propio: implica obligaciones de copyleft si se integra en productos derivados; los pesos derivan de AnteZero (MIT), pero la model card declara `license: other` con `license_name: gpl-3.0`.
- Dependencia de un simulador externo: el paquete `antezero_sim` no está en PyPI y debe compilarse desde un commit fijado del repositorio de AnteZero mediante `scripts/setup_antezero_master.sh`, lo que añade fricción al despliegue.
- Sin afiliación con los autores del juego: el proyecto no está afiliado ni respaldado por LocalThunk ni Playstack y no incluye recursos del juego.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero la política puede tomar decisiones subóptimas sin señal de incertidumbre.
- Sesgos conocidos: no se documentan sesgos específicos más allá del rendimiento diferencial por mazo.

## Enlaces

- Hugging Face: https://huggingface.co/nickzltk/barlo
- Repositorio de código, evaluación y documentación: https://github.com/nickzltk/barlo
- Simulador AnteZero (base, MIT): https://github.com/namecallfilter/antezero
- Commit fijado de AnteZero: `4475dadcdebca50653143f1a6d8185f82c69ddc3`
