# ysyms/HyperDou

## Resumen

HyperDou-Net v0.5-preview es un modelo neuronal puro para el juego de cartas DouDizhu (Fight the Landlord, o "lucha contra el terrateniente"), desarrollado por el usuario ysyms y publicado en Hugging Face bajo licencia MIT. Se trata de una red de 11,6 millones de parametros (22,2 MB en BF16) entrenada mediante aprendizaje por refuerzo con self-play puro durante 1.376 millones de micro-pasos, dentro de la fase denominada Stage 2A. El modelo cubre un espacio unificado de 134 acciones que incluye juego puro, subasta 0/1/2/3 y doblado (doubling).

La propuesta central del modelo es la inferencia sin busqueda en tiempo de test (zero test-time search): predice la accion directamente con latencias de 1 a 3 ms por movimiento en GPU y de 8 a 15 ms en CPU, a partir de un unico checkpoint de 22,2 MB. Ademas, incorpora una garantia verificable de "cero filtracion" (Gate 00): las KV-caches temporales estan estrictamente aisladas por asiento (stream_id = ep_id * 4 + seat), de modo que permutar las cartas ocultas de los rivales o las cartas del fondo produce una diferencia maxima de logits de exactamente 0.00000000, comprobable con un script incluido.

Es relevante ahora porque se publica como adelanto (preview) para que la comunidad pueda reproducir y hacer benchmarks independientes, mientras las fases Stage 2B y HyperDou-Max (busqueda guiada por creencias, solucionador exacto de finales y Auction-CFR+) siguen en entrenamiento para la version v1.0. El modelo se posiciona como una alternativa ligera y desplegable en hardware modesto frente a sistemas de referencia como DouZero, PerfectDou o AlphaDou.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal transformer para decision secuencial en DouDizhu (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 11,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (gestionada mediante KV-cache temporal por asiento) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo especifico de juego, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | .pt (PyTorch), checkpoint hyperdou_net_v0.5_it10500_bf16.pt |

## Arquitectura y entrenamiento

HyperDou-Net es una red neuronal pura (sin arbol de busqueda ni solucionador en tiempo de inferencia) que opera sobre una maquina de estados finitos de 134 acciones, unificando el juego puro, la subasta 0/1/2/3 y el doblado. La model card menciona el uso de un transformer y de KV-caches temporales aisladas por asiento para garantizar que la informacion oculta de otros jugadores no influya en las predicciones. Los detalles de numero de capas, dimensiones de embedding y mecanismo de atencion no estan disponibles en la informacion proporcionada.

El entrenamiento se divide en dos fases. La Stage 1 (offline cold-start) consistio en 120.000 partidas de clonacion de comportamiento filtrada por valor (CF-MTD), usando motores de codigo abierto (FPDou, PerfectDou, AlphaDou) y trayectorias internas de referencia. La Stage 2A (RL online, iteraciones 1 a 10.500, 1.376 millones de micro-pasos) se realizo con self-play puro al 100 por cien, empleando el algoritmo denominado VRPO junto con los optimizadores Muon y EMAgnet. Durante esta fase no se usaron bots externos; FPDou, PerfectDou, DouZero-ADP y AlphaDou actuaron unicamente como evaluadores ciegos en test. La innovacion tecnica destacable es la garantia de cero filtracion verificable bit a bit (Gate 00), que aisla estrictamente las caches por asiento.

## Capacidades

- Juego de DouDizhu completo: seleccion de acciones sobre un espacio unificado de 134 acciones que cubre juego puro, subasta 0/1/2/3 y doblado.
- Inferencia sin busqueda: prediccion directa de la accion en menos de 1 a 3 ms por movimiento en GPU y 8 a 15 ms en CPU.
- Integracion con arbitros de terceros: API minima en Python (HyperDouNetPlayer) con metodos reset, act y sync_external_action para sincronizar acciones externas.
- Garantia de cero filtracion verificable: script verify_zero_leak.py que comprueba Max |logits diff| == 0.00000000 bajo permutacion de cartas ocultas y del fondo.
- Juego en equipo: evaluado en modos de 2 asientos (duplicado) y 3 asientos (subasta y juego, y granjero en solitario con companero ajeno).
- Codificacion de cartas documentada: 3..14 (3..A), 17 (2), 20 (joker pequeno), 30 (joker grande).
- No dispone de capacidades de generacion de texto, codigo, vision, audio ni tool calling; es un modelo especifico de juego.

## Casos de uso

- Benchmarking academico de agentes de DouDizhu: el modelo sirve como referencia neuronal pura sin busqueda para comparar contra DouZero, PerfectDou, FPDou y AlphaDou bajo condiciones de cero filtracion verificable.
- Investigacion en self-play y RL: la divulgacion de las fases de entrenamiento (VRPO, Muon, EMAgnet) y del cold-start permite reproducir y estudiar el efecto del self-play puro en un dominio de informacion imperfecta.
- Desarrollo de bots ligeros para entornos de juego: el checkpoint de 22,2 MB y la inferencia en CPU de 8 a 15 ms por movimiento permiten desplegar un agente en servidores modestos o incluso en dispositivos con recursos limitados.
- Validacion de fugas de informacion: el script verify_zero_leak.py puede usarse como test de integridad en pipelines de investigacion que necesiten garantizar que el modelo no accede a informacion oculta.
- Integracion en arbitros y plataformas de terceros: la API HyperDouNetPlayer permite conectar el modelo a cualquier arbitro compatible mediante reset, act y sync_external_action.
- Estudio de subastas y doblado: al cubrir 0/1/2/3 y doubling en un unico espacio de acciones, el modelo es util para investigar estrategias de puja y doblado en DouDizhu.
- Educacion y divulgacion: como ejemplo compacto de RL con self-play y verificacion de cero filtracion, puede emplearse en cursos o talleres sobre aprendizaje por refuerzo.

## Benchmarks y rendimiento

Resultados publicados en la model card para v0.5-preview (red neuronal pura, cero busqueda), con cero filtracion (Gate 00A-00E == 0.00000000) y puntuacion zero-sum:

| Track | Oponente | Partidas | Tasa de victoria | Net zero-sum / partida | ADP por asiento | Notas |
|---|---|---|---|---|---|---|
| 2 asientos duplicado | FPDou (Botzone n.º 1) | 200 (100 repartos) | 52,5 % | +0,150 ± 0,262 | +0,100 | LL 44,0 % / FM 61,0 % |
| 2 asientos duplicado | PerfectDou (NetEase) | 200 (100 repartos) | 54,5 % | +0,500 ± 0,393 | +0,333 | Significativo (+2,5 sigma); LL 46,0 % (+0,14) |
| 2 asientos duplicado | DouZero-ADP (Kuaishou) | 200 (100 repartos) | 58,0 % | +0,470 ± 0,313 | +0,313 | Significativo (+3,0 sigma); FM 69,0 % |
| 3 asientos subasta + juego | AlphaDou-RLBid (RuBP17) | 300 (100 x 3) | no disponible | +0,223 ± 0,521 | +0,223 | +67,0 puntos netos totales; arbitro oficial AlphaDou con spring |
| 3 asientos subasta + juego | AlphaDou-SLBid | 300 (100 x 3) | no disponible | +0,213 ± 0,534 | +0,213 | +64,0 puntos netos totales; arbitro oficial AlphaDou con spring |
| 3 asientos granjero en solitario | FPDou (companero ajeno) | 120 (40 x 3) | no disponible | +0,200 ± 0,238 | +0,200 | Solo D/U 60,0 % |
| 3 asientos granjero en solitario | PerfectDou (companero ajeno) | 120 (40 x 3) | no disponible | +0,417 ± 0,468 | +0,417 | Solo D/U 62,5 %, LL 45,0 % (+0,30) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint BF16 ocupa 22,2 MB, por lo que la huella de memoria es minima (no se publica una cifra exacta de VRAM).
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica latencias en GPU (< 1-3 ms/movimiento) y en CPU (8-15 ms/movimiento).
- Cabe en cualquier GPU de consumo: el tamano del checkpoint (22,2 MB) lo permite en tarjetas de gama baja e incluso en CPU.
- Opciones de despliegue: PyTorch con la API Python incluida (HyperDouNetPlayer); requiere Python 3.9+, PyTorch, Rust (cargo + maturin) para compilar el motor de reglas doudizhu_rs. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo de juego).
- Latencia y throughput: menos de 1-3 ms por movimiento en GPU y 8-15 ms en CPU, segun la model card.

## Comparativa con modelos similares

| Modelo | Desarrollador | Parametros | Busqueda en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperDou-Net v0.5-preview | ysyms | 11,6 M | No (zero search) | MIT | Hugging Face (checkpoint BF16) |
| DouZero-ADP | Kuaishou | no disponible | No disponible | no disponible | no disponible |
| PerfectDou | NetEase | no disponible | No disponible | no disponible | no disponible |
| FPDou | Botzone n.º 1 | no disponible | No disponible | no disponible | no disponible |
| AlphaDou | comunidad | no disponible | No disponible | no disponible | no disponible |

Los oponentes anteriores se usan como referencia de rendimiento en los benchmarks de la model card; los datos de parametros, contexto y licencia de esos modelos no estan disponibles en la informacion proporcionada. En los enfrentamientos directos, HyperDou-Net v0.5-preview obtiene tasas de victoria del 52,5 % frente a FPDou, 54,5 % frente a PerfectDou y 58,0 % frente a DouZero-ADP en modo duplicado de 2 asientos.

## Limitaciones y advertencias

- Version preview: se trata de un adelanto (v0.5-preview) de la Stage 2A; la Stage 2B y HyperDou-Max (v1.0) siguen en entrenamiento, por lo que el rendimiento final puede diferir.
- Dominio restringido: solo juega a DouDizhu; no tiene capacidades de lenguaje, codigo, vision ni tool calling.
- Sin datos de sesgos: no se han publicado analisis de sesgos ni de alucinacion (no aplicables en el sentido linguistico, pero no disponibles para el dominio de juego).
- Dependencia de compilacion: el uso requiere Rust (cargo + maturin) para compilar doudizhu_rs, lo que anade complejidad al despliegue.
- Resultados con incertidumbre: varias metricas incluyen intervalos amplios (por ejemplo, +0,223 ± 0,521 en AlphaDou-RLBid), por lo que algunas diferencias pueden no ser concluyentes.
- Idiomas: no disponible; el modelo no procesa texto.
- Licencia MIT: permite uso comercial y academico, pero la model card la presenta para investigacion academica y de codigo abierto; conviene revisar el fichero LICENSE del repositorio.
- Caveat de produccion: al ser un modelo de juego con cero busqueda, su fuerza esta acotada por la red; para maxima calidad se anuncia HyperDou-Max con busqueda, aun no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ysyms/HyperDou
- Repositorio GitHub: https://github.com/ysyms/HyperDou
- Checkpoint: hyperdou_net_v0.5_it10500_bf16.pt (SHA256: 4ee4cd7cab2d382655bd39b0e81250b92a63b108df199d04dbc8b382939813bd)
- Script de verificacion de cero filtracion: scripts/verify_zero_leak.py (en el repositorio)
- Script de demo y latencia: scripts/demo_eval.py (en el repositorio)
- Licencia: fichero LICENSE del repositorio (MIT)
- Papers, blogs y demos adicionales: no disponible
