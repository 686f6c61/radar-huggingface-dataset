# ysyms/HyperDou

## Resumen

HyperDou es una suite de IA para el juego de cartas DouDizhu (Fight the Landlord) desarrollada por el usuario ysyms y publicada en Hugging Face bajo licencia MIT. Se construye alrededor de HyperDou-Net, una red Field-Temporal Transformer (FTT-L6) de 11,6 millones de parámetros (22,2 MB en BF16) que opera sobre una máquina de estados finitos unificada de 134 acciones, cubriendo juego puro, subastas 0/1/2/3 (con spring y anti-spring) y doblado.

La suite se distribuye en dos niveles que suman 55,2 MB de pesos: HyperDou-Net (red neuronal pura, sin búsqueda, 3,82 ms por jugada en CPU y 6,63 ms en GPU) y HyperDou-Max (que añade la red de creencias Yomi-FTT de 13,3 MB, una red de valor V_ψ de 19,7 MB y un solver exacto de finales escrito en Rust). El modelo destaca por su demostración de cero fuga de información (Gate 00 == 0.00000000) mediante cachés KV temporales aisladas por asiento y semillas RQMC deterministas por observación, auditada sobre 610 puntos de decisión en 20 partidas completas.

Es relevante porque ofrece una alternativa abierta y reproducible a sistemas propietarios de juego imperfecto, con resultados de benchmark significativos frente a DouZero (ICML'21), PerfectDou (NeurIPS'22), FPDou y AlphaDou en semillas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Field-Temporal Transformer (FTT-L6) sobre FSM unificada de 134 acciones |
| Parametros totales | 11,6 M (HyperDou-Net); la suite completa incluye Yomi-FTT (13,3 MB) y V_ψ/V_open (19,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (cachés KV temporales por asiento, longitud no especificada) |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (el modelo opera sobre representaciones del juego, no texto natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), BF16 |

## Arquitectura y entrenamiento

HyperDou-Net emplea una arquitectura Field-Temporal Transformer de 6 capas (FTT-L6) que procesa el estado del juego mediante una máquina de estados finitos unificada de 134 acciones. Esta FSM cubre de forma conjunta el juego puro, las subastas 0/1/2/3 con reglas de spring y anti-spring, y el doblado, lo que permite un único modelo para todo el ciclo de una partida. El entrenamiento se realizó mediante refuerzo (reinforcement learning) con 2,44 mil millones de micro-pasos, alcanzando la iteración 18600 en la versión v1.0.

El sistema garantiza ausencia de fuga de información mediante cachés KV temporales físicamente aisladas por asiento (stream_id = ep_id * 4 + seat) y semillas RQMC deterministas por observación. La variante HyperDou-Max añade una red de creencias de cartas Yomi-FTT con autoregresión inversa, una red de valor de 4 cabezas V_ψ con cota inferior epistémica Wasserstein-1 (91,80 % de precisión en datos no vistos) y un solver exacto de finales en Rust con hasta 24 cartas y conciencia de multiplicadores. Los granjeros conservan un plano cooperativo 2p-SPARTA con anulación forzada de victoria hasta 16 cartas.

## Capacidades

- Juego puro de DouDizhu con política neuronal sin búsqueda (HyperDou-Net) o con búsqueda de finales exacta (HyperDou-Max).
- Subastas 0/1/2/3 con reglas de spring y anti-spring.
- Doblado (doubling) integrado en la misma FSM de 134 acciones.
- Razonamiento en juegos de información imperfecta mediante red de creencias de cartas (Yomi-FTT).
- Cooperación entre granjeros mediante plano 2p-SPARTA y anulación forzada de victoria.
- Evaluación de valor de estado con V_ψ y V_ψ^open (4 cabezas, cota inferior epistémica Wasserstein-1).
- Garantía determinista de cero fuga de información (Gate 00 == 0.00000000).
- No dispone de capacidades de texto, visión, audio ni tool calling: es un modelo específico de juego.

## Casos de uso

- Investigación en juegos de información imperfecta: servir como línea base reproducible y abierta para comparar algoritmos de RL en DouDizhu, con referee oficial (FPDou/DouZero GameEnv y AlphaDou GameEnv) y métricas ADP y WP.
- Desarrollo de agentes de juego en producción: HyperDou-Net ofrece 3,82 ms por jugada en CPU (Ryzen 7 9800X3D) y 6,63 ms en GPU (RTX 4080S), lo que permite servir partidas en tiempo real en un servidor modesto sin búsqueda.
- Bots para plataformas de juegos de cartas: la FSM unificada de 134 acciones cubre subasta, doblado y juego, por lo que un único modelo puede gestionar una partida completa de principio a fin.
- Análisis de finales y tutoría: HyperDou-Max incorpora un solver exacto en Rust para finales de hasta 24 cartas, útil para explicar jugadas óptimas o detectar errores en partidas grabadas.
- Evaluación de sistemas rivales: la suite incluye scripts y referees para medir ADP y WP frente a DouZero, PerfectDou, FPDou y AlphaDou en semillas no vistas, lo que facilita auditorías de terceros.
- Investigación sobre fuga de información: el mecanismo de cachés KV aisladas por asiento y las semillas RQMC deterministas sirven como referencia metodológica para otros entornos con información oculta.
- Simulación de subastas y doblado: los modelos de subasta con spring/anti-spring permiten estudiar estrategias de puja en torneos o entrenar agentes auxiliares.

## Benchmarks y rendimiento

Resultados de HyperDou-Net v1.0 en semilla no vista (seed=202612), con cero fuga de información (Gate 00 == 0.00000000):

| Track | Rival | Partidas | WP | Net/Game (IC 95 %) | ADP | Significancia |
|---|---|---|---|---|---|---|
| 2-Seat Duplicate | FPDou-ADP | 2.000 (1.000d) | 54,2 % | +0,268 ± 0,088 | +0,179 | +6,0σ |
| 2-Seat Duplicate | FPDou-WP | 1.000 (500d) | 51,3 % | +0,484 ± 0,145 | +0,323 | +6,5σ |
| 2-Seat Duplicate | PerfectDou | 2.000 (1.000d) | 54,1 % | +0,345 ± 0,100 | +0,230 | +6,8σ |
| 2-Seat Duplicate | DouZero-ADP | 2.000 (1.000d) | 57,7 % | +0,400 ± 0,087 | +0,267 | +9,0σ |
| 2-Seat Duplicate | DouZero-WP | 1.000 (500d) | 53,4 % | +0,476 ± 0,129 | +0,317 | +7,2σ |
| 2-Seat Duplicate | AlphaDou-best | 500 (250d) | 51,2 % | +0,160 ± 0,164 | +0,107 | Positivo |
| 3-Seat Solo-Farmer | FPDou | 300 (100×3) | — | +0,113 ± 0,158 | +0,113 | LL 49,0 % / Solo FM 56,0 % |
| 3-Seat Solo-Farmer | PerfectDou | 300 (100×3) | — | +0,240 ± 0,193 | +0,240 | +2,4σ (Solo FM 63,5 %) |
| 3-Seat Bidding+Play | AlphaDou-RLBid | 600 (200×3) | — | +0,573 ± 0,375 (+344 pts) | +0,573 | +3,0σ (con spring) |
| 3-Seat Bidding+Play | AlphaDou-SLBid | 600 (200×3) | — | +0,510 ± 0,379 (+306 pts) | +0,510 | +2,6σ (con spring) |

HyperDou-Max v1.0 frente a AlphaDou-RLBid: +438,0 pts (+0,730 por partida, +3,8σ), y +94 pts sobre HyperDou-Net en las mismas manos. Frente a PerfectDou: 55,2 % de victorias y +0,387 (+4,0σ). Latencia de HyperDou-Max: aproximadamente 38 ms por jugada de media en GPU.

## Requisitos de hardware

- VRAM estimada: los pesos de HyperDou-Net ocupan 22,19 MB en BF16; la suite completa suma 55,2 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta 6,63 ms por jugada en una RTX 4080S con batch=1 en modo eager; cualquier GPU con al menos unos pocos GB de VRAM es suficiente. No se han publicado mediciones en A100 o H100.
- CPU: 3,82 ms por jugada en un Ryzen 7 9800X3D, por lo que también es viable en CPU sin GPU.
- Despliegue: pesos en formato PyTorch (.pt); el solver de finales de HyperDou-Max está escrito en Rust. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: HyperDou-Net 3,82 ms/jugada en CPU y 6,63 ms/jugada en GPU; HyperDou-Max aproximadamente 38 ms/jugada de media en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a HyperDou-Net | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperDou-Net v1.0 | 11,6 M | No disponible | — | MIT | Hugging Face (ysyms/HyperDou) |
| DouZero (Kuaishou, ICML'21) | No disponible | No disponible | Pierde: WP 57,7 % para HyperDou, +0,400 Net/Game | No disponible | Código y pesos públicos |
| PerfectDou (NetEase, NeurIPS'22) | No disponible | No disponible | Pierde: WP 54,1 % para HyperDou, +0,345 Net/Game | No disponible | Código y pesos públicos |
| FPDou (UAlberta, Botzone #1) | No disponible | No disponible | Pierde: WP 54,2 % para HyperDou, +0,268 Net/Game | No disponible | Público |
| AlphaDou (RLBid / SLBid) | No disponible | No disponible | Pierde en subasta: +0,573 y +0,510 Net/Game para HyperDou | No disponible | Público |

## Limitaciones y advertencias

- Modelo específico de DouDizhu: no es un modelo de lenguaje ni de propósito general; no procesa texto, visión ni audio.
- En juego duplicado sin subasta con landlord fijo, la tasa de victoria natural del landlord en equilibrio está en torno al 42-45 %, por lo que comparar solo WP puede inducir a error; el autor recomienda usar Net/Game y WP emparejado.
- HyperDou-Net no realiza búsqueda; HyperDou-Max añade búsqueda de finales con coste de latencia (aproximadamente 38 ms/jugada frente a 6,63 ms).
- Los resultados de benchmark se han publicado únicamente en la semilla 202612 y con los referees oficiales de cada rival; no hay validación independiente documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual de modelos de lenguaje, al no ser un modelo generativo de texto.
- La licencia MIT permite uso comercial sin restricciones, pero no se detallan garantías ni soporte.
- No se especifican requisitos de idioma ni de contexto aplicables a este dominio.

## Enlaces

- Hugging Face: https://huggingface.co/ysyms/HyperDou
- Model card y pesos: https://huggingface.co/ysyms/HyperDou (archivos `hyperdou_net_v1.0_bf16.pt`, `yomi_ftt_v1.0.pt`, `search_value_v1.0.pt`, `hyperdou_net_v0.5_it10500_bf16.pt`)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
