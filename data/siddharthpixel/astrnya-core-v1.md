# Siddharthpixel/astrnya-core-v1

## Resumen

Astrnya-Core-v1 es un prototipo de investigación de IA para videojuegos desarrollado por Siddharth Kadbhane (usuario de Hugging Face Siddharthpixel). Se trata de un modelo de generación de texto de 501,97 millones de parámetros, orientado específicamente a inteligencia de "sidecar" en tiempo real para motores de juego indie como Godot 4, Unity y Unreal Engine 5. Su propuesta diferencial es sustituir la atención clásica de los transformers por una arquitectura híbrida de espacio de estados (SSM) con dilatación causal y mezcla de expertos dispersa (MoE), bautizada como DMFT V2.1.

El objetivo declarado es resolver dos problemas típicos de los LLM genéricos en bucles de juego: el crecimiento no acotado de la caché KV (memoria $O(N)$ por tick) y la imprevisibilidad de las alucinaciones. Astrnya-Core-v1 ofrece una caché recurrente $O(1)$ y un campo receptivo causal exacto de 2047 tokens, con salidas restringidas a esquemas JSON estrictos para cuatro pilares: diálogo dinámico de PNJ, combate táctico de jefes, dirección de historia con ajuste dinámico de dificultad y generación procedural de misiones.

El modelo se publica bajo licencia MIT, con pesos en formato PyTorch, y está etiquetado únicamente para inglés. Es un proyecto de investigación con cero descargas en el momento de redactar esta ficha, sin benchmarks estándar publicados y con un "scorecard" propio de 10 escenarios internos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DMFT V2.1 Dilated Causal MoE-SSM (híbrido de espacio de estados con dilatación causal y MoE dispersa top-2) |
| Parámetros totales | 501.970.404 (~501,97 M) |
| Parámetros activos | no disponible (enrutamiento top-2 sobre expertos; no se detalla el reparto exacto) |
| Longitud de contexto | Campo receptivo causal exacto de 2047 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (tamaño del repositorio: 2,0 GB) |
| Dimensión de embedding | 896 |
| Dimensión oculta | 960 |
| Backbone SSM | 10 pisos concéntricos × 10 nodos |
| Tasas de dilatación | $d = 2^i$, es decir, [1, 2, 4, 8, ..., 512] |
| Motor de enrutamiento | Top-2 Sparse MoE Hub con pérdida auxiliar de balanceo de carga |
| Huella de inferencia | Caché recurrente $O(1)$ |

## Arquitectura y entrenamiento

La arquitectura DMFT V2.1 combina un backbone de espacio de estados (SSM) con dilatación causal exponencial a lo largo de 10 pisos concéntricos de 10 nodos cada uno, lo que produce un campo receptivo exacto de 2047 tokens sin matrices de atención. Sobre esa base se aplica un enrutador MoE disperso top-2 con pérdida auxiliar de balanceo de carga. El autor afirma una invarianza causal estricta ($\Delta_{\text{past}} = 0.00000000$), es decir, ausencia garantizada de fuga de información futura hacia el pasado, y una caché recurrente de tamaño constante durante la inferencia paso a paso.

No se dispone de información sobre el corpus de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la propia formulación SSM dilatada. El modelo se presenta explícitamente como un prototipo de investigación, no como un modelo entrenado a escala de producción.

## Capacidades

- Generación de texto en inglés con salidas restringidas a esquemas JSON estrictos.
- Diálogo de PNJ con persistencia de personalidad, etiquetas de estado emocional (por ejemplo, etiquetas EMOTE) y puntuación dinámica de confianza (etiquetas TRUST).
- Toma de decisiones tácticas en combate de jefes: seguimiento de rangos de enfrentamiento, tiempos de recarga y posturas del jugador, con reacciones como etiquetas ACTION.
- Dirección de historia con ajuste dinámico de dificultad (DDA) y gestión de ritmo mediante etiquetas de tensión (por ejemplo, TENSION).
- Generación procedural de misiones con jerarquías de objetivos y equilibrio de recompensas.
- Cumplimiento de esquemas mediante lista blanca de prefijos (prefix-trie whitelist), según el scorecard del autor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Diálogo de PNJ en tiempo real en Godot 4 o Unity: el modelo recibe el estado del mundo (oro del jugador, hora del día, confianza) y devuelve JSON con diálogo, emoción y actualización de estado; la caché $O(1)$ evita que la memoria crezca tick a tick en escenas con muchos PNJ.
- Combate de jefes con fases dinámicas: con el estado de HP, postura del jugador, distancia y recargas, el modelo emite acciones como parada y contraataque o cola de combos, integrándose en la máquina de estados del jefe.
- Dirección de historia y ajuste dinámico de dificultad: el modelo evalúa salud del jugador, muertes recientes y tensión objetivo para modular el ritmo de la zona, útil en juegos de acción con curva de dificultad adaptativa.
- Generación procedural de misiones: producción de misiones ramificadas multi-etapa con esquema JSON validable, adecuada para pipelines de contenido generativo en juegos indie con presupuesto de cómputo reducido.
- Prototipado rápido de sistemas de IA de juego: al ser un modelo de ~502 M de parámetros y licencia MIT, sirve como banco de pruebas para validar arquitecturas SSM-MoE frente a transformers en bucles de juego.
- Investigación académica sobre invarianza causal y caché recurrente: el autor publica métricas de fuga cero y un scorecard reproducible de 10 escenarios, útil como referencia metodológica.
- Sistemas de "sidecar" en motores con requisitos de memoria acotada: la huella recurrente constante permite desplegar el modelo junto al motor sin picos de VRAM por contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor presenta únicamente un scorecard propio de 10 escenarios internos:

| # | Escenario | Pilar | Lista blanca prefix-trie | Invarianza sin fuga | Sintaxis de salida | Resultado |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: |
| 1 | Eldoria Village Merchant | Diálogo de PNJ | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 2 | Ancient Forest Hermit | Diálogo de PNJ | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 3 | Cyberpunk Shadow Broker | Diálogo de PNJ | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 4 | Steampunk Inventor | Diálogo de PNJ | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 5 | Grim Dark Necromancer | Combate de jefe | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 6 | Tavern Brawl Companion | Diálogo de PNJ | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 7 | Dragon Phase-2 Transition | Combate de jefe | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 8 | Sci-Fi Derelict AI Director | Director de historia | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 9 | Royal Court Diplomat | Diálogo de PNJ | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |
| 10 | Arena Champion Dual Stance | Combate de jefe | Activa | $\Delta = 0.00000000$ | JSON válido | PASSED |

Estos resultados son autoevaluados por el autor y no equivalen a benchmarks de referencia independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 501,97 M de parámetros, en FP16 serían aproximadamente 1,0 GB de pesos, y en cuantización de 8 bits alrededor de 0,5 GB, pero no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabría en GPU de consumo (RTX 3060, RTX 4090), pero no hay datos publicados de despliegue.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, aunque no está verificado en la información disponible.
- Opciones de despliegue: no disponible; el repositorio usa PyTorch como librería y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astrnya-Core-v1 | ~502 M | 2047 tokens (campo receptivo) | SSM dilatado + MoE dispersa | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (SSM-MoE para IA de juego en motores indie) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y sin benchmarks independientes: el rendimiento real no está validado fuera del scorecard del autor.
- Solo inglés: no se documenta soporte multilingüe, lo que limita su uso en juegos localizados.
- Campo receptivo limitado a 2047 tokens: insuficiente para contextos largos o memoria de partida extensa.
- Riesgo de alucinación no cuantificado: el autor afirma disciplina de esquema, pero no hay métricas de fidelidad factual.
- Restricción de salida a JSON con lista blanca de prefijos: reduce la flexibilidad para usos fuera de los cuatro pilares previstos.
- Licencia MIT: permite uso comercial, pero conviene revisar si el autor impone condiciones adicionales en la model card.
- No se documentan cuantizaciones, formatos GGUF ni soporte en motores de inferencia estándar, lo que dificulta el despliegue en producción.
- Sin datos de entrenamiento, sesgos ni composición del dataset: no es posible evaluar sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Siddharthpixel/astrnya-core-v1
- Repositorio de PyTorch (referencia de la librería): https://pytorch.org/
- Licencia MIT: https://opensource.org/licenses/MIT
