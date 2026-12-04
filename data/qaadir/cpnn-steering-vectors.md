# Qaadir/CPNN-steering-vectors

## Resumen

CPNN-steering-vectors es un repositorio de vectores de direccion (steering vectors) para interpretabilidad mecanistica y control de activaciones sobre Leela Chess Zero T82, una red neuronal de ajedrez basada en transformer. Lo desarrolla el autor independiente Qaadir en el contexto del hackathon de reproducibilidad NeurIPS 2026 y esta vinculado al articulo "The Algorithm Is Not the Behavior: Learned Priors Override Look-Ahead in a Chess-Playing Neural Network" (arXiv:2508.21380). El repositorio no contiene un modelo generativo de lenguaje, sino un conjunto de 49.152 parametros FP32 que codifican 64 vectores de concepto de seguridad ajedrecistica (4 conceptos x 16 cortes del flujo residual).

El problema que resuelve es el de la intervencion controlada sobre un modelo de ajedrez congelado: en lugar de reentrenar Leela Chess Zero, se aplica una suma aditiva sobre el flujo residual post-LayerNorm en una capa concreta, modulada por un coeficiente alfa y la norma media L2 de activaciones. La intervencion de referencia (concepto "threats_opponent_ph", capa 13, alfa = -0,5) amortigua el habito de cautela tardia frente a amenazas del rival y eleva la tasa de resolucion de puzles del 88,56% al 92,38% en la particion de validacion cruzada de 200 divisiones.

Es relevante ahora por su enfoque de reproducibilidad estricta: calculo en FP32 IEEE-754 con `allow_tf32=False`, formato safetensors sin pickle, checksums SHA-256 y trazabilidad criptografica del modelo base. El repositorio es pequeno (0,0 GB) y esta bajo licencia MIT, aunque depende de pesos upstream GPLv3 que no se redistribuyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de direccion sobre transformer de Leela Chess Zero T82 (15 capas encoder, d_model = 768) |
| Parametros totales | 49.152 (64 vectores x 768 dimensiones, FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre tableros de ajedrez) |
| Tipos de cuantizacion | No disponible (distribucion en FP32 estricto, `allow_tf32=False`) |
| Idiomas soportados | No disponible (dominio ajedrez, no linguístico) |
| Licencia | MIT (los pesos base de Leela Chess Zero son GPLv3 y no se redistribuyen) |
| Formato de pesos | safetensors FP32, JSON de configuracion, TXT de checksums SHA-256 |

## Arquitectura y entrenamiento

El repositorio no entrena una red neuronal propia: deriva vectores de direccion a partir de las activaciones internas de Leela Chess Zero T82 (`lc0-original.onnx`, 361,1 MiB, SHA-256 `acedf20645a10d648a78244c78c52dbc88df523cdaa309177d72112c9e099c90`). La red base es un transformer con 15 capas encoder y dimension de modelo 768. La intervencion se formula como `h'_l = h_l + (alfa · media_norma_L2(h_l)) · v_hat_{c,l}`, donde `v_hat` es el vector de concepto normalizado a norma unitaria y `media_norma_L2` procede de tablas calculadas sobre 100 y 10.000 muestras.

Los 64 vectores cubren 4 conceptos de seguridad (threats_opponent_ph, threats_mine_ph, king_safety_mine_ph, king_safety_opponent_ph) cruzados con 16 cortes del flujo residual (input y capas 0 a 14). Se generaron ademas 50 vectores de control aleatorios de norma unitaria con semilla 42 para comparacion estadistica. El calculo se ejecuto en 8 GPU NVIDIA L40S sobre Modal, con 15,771 horas-GPU y un coste medido de 35,77 USD. No se menciona RLHF ni DPO; el proceso es de extraccion de direcciones en espacio de activaciones, no de ajuste de pesos.

## Capacidades

- Control de activaciones en inferencia sobre Leela Chess Zero T82 sin modificar ningun peso del modelo base.
- Aplicacion de intervenciones aditivas en 16 cortes del flujo residual con coeficiente alfa ajustable.
- Proporciona 4 conceptos de seguridad ajedrecistica: amenazas del rival, amenazas propias, seguridad del rey propio y seguridad del rey rival.
- Incluye 50 vectores de control aleatorios emparejados por norma para validacion estadistica de efectos.
- Tablas de normas medias L2 por capa para dos protocolos de muestreo (n=100 y n=10.000).
- Configuracion legible por maquina (`steering_config.json`) con procedencia del modelo base, mapa de hooks ONNX y formula de intervencion.
- Checksums SHA-256 para verificacion criptografica de todos los archivos.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto: es un artefacto de interpretabilidad, no un modelo de proposito general.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: permite aislar la contribucion de una direccion concreta (por ejemplo, cautela frente a amenazas del rival) en la decision de un transformer de ajedrez, comparando con 50 controles aleatorios para descartar efectos espurios.
- Reproduccion de resultados academicos: el repositorio incluye configuracion, normas y checksums que permiten replicar exactamente las cifras del articulo arXiv:2508.21380 en hardware equivalente.
- Analisis de sesgos de comportamiento en motores de ajedrez: al amortiguar el habito de cautela tardia (alfa = -0,5 en capa 13), se estudia como un prior aprendido domina sobre la busqueda de miras, un fenomeno relevante para entender redes de ajedrez.
- Auditoria de seguridad de modelos de ajedrez: los conceptos de seguridad del rey y amenazas permiten construir pruebas de robustez frente a posiciones tacticas que el motor no resuelve por defecto.
- Docencia en mecanistica de transformers: el caso es un ejemplo concreto y reproducible de como una intervencion lineal en el flujo residual altera el comportamiento de una red entrenada, con metricas de validacion cruzada.
- Desarrollo de tecnicas de steering en dominios no linguisticos: sirve como referencia metodologica para aplicar activation steering a modelos de refuerzo o de juego, extrapolando la formula y el protocolo de controles emparejados.
- Benchmarking de tecnicas de interpretabilidad: las cifras publicadas (88,56% base, 92,38% con steering, 71,39-71,69% en puzles olvidados) permiten comparar nuevas tecnicas de steering frente a una linea base documentada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente en esta ficha):

| Metrica | Valor |
|---|---|
| Tasa de resolucion base sin steering (10k puzles, %) | 88,56 |
| Capa 13, threats (rival), particion retenida 200 MCCV (%) | 92,38 |
| Media de 50 controles aleatorios emparejados, capa 13 (%) | 88,96 |
| Recuperacion en 8.595 puzles olvidados (norma n=100, %) | 71,39 |
| Recuperacion en 8.595 puzles olvidados (norma n=10.000, %) | 71,69 |

El autor reporta ademas una ventaja de +3,42 puntos porcentuales sobre los controles aleatorios, con z = 5,84 y p = 0,0196, ganando las 200 divisiones de validacion cruzada. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los vectores: despreciable (49.152 parametros FP32, aproximadamente 192 KiB); el coste real lo determina el modelo base Leela Chess Zero T82 (361,1 MiB en ONNX).
- GPU recomendadas: el calculo de referencia se ejecuto en 8 x NVIDIA L40S; para inferencia basta una GPU con suficiente memoria para el ONNX base (una RTX 4090 o superior es holgada).
- Cabe en GPU de consumo: si, cualquier GPU con al menos 2-4 GB de VRAM puede alojar el modelo base y los vectores.
- Opciones de despliegue: inferencia via PyTorch con el paquete `leela_interp` (`Lc0sight`, `LeelaBoard`) y ONNX Runtime para el modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Advertencia de dispositivo: el autor indica no usar Apple MPS por aparicion de NaN en ONNX; usar CUDA o CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CPNN-steering-vectors (este) | 49.152 (vectores) | No aplica | 92,38% en puzles tacticos con steering | MIT | Hugging Face |
| Leela Chess Zero T82 (base) | No disponible | No aplica | 88,56% en puzles tacticos sin steering | GPLv3 | Upstream / Figshare |
| Stockfish (motor clasico) | No aplica (busqueda alfa-beta) | No aplica | No disponible en la informacion | GPLv3 | Upstream |

No se dispone de otros repositorios de steering vectors para ajedrez en la informacion proporcionada; la comparativa con alternativas de la misma categoria (interpretabilidad mecanistica en ajedrez) no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no genera texto, codigo ni respuestas; es un conjunto de vectores de intervencion.
- Depende del modelo base Leela Chess Zero T82, que no se redistribuye por licencia GPLv3; el usuario debe descargarlo por separado desde el mirror de Figshare indicado.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Las cifras de recuperacion en puzles olvidados (71,39-71,69%) implican que aproximadamente un 28% de los casos no se recuperan con la intervencion de referencia.
- El efecto del steering puede depender de la capa y del coeficiente alfa; el valor recomendado (-0,5 en capa 13) es especifico para el concepto "threats_opponent_ph" y no se garantiza su transferencia a otros conceptos o modelos.
- Riesgo de NaN en Apple MPS segun el autor; restringe el despliegue a CUDA o CPU.
- No se documentan sesgos eticos ni de comportamiento mas alla de los conceptos de seguridad ajedrecistica definidos.
- Uso comercial: la licencia MIT cubre los vectores y la configuracion, pero el uso del modelo base queda sujeto a GPLv3, lo que puede condicionar productos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Qaadir/CPNN-steering-vectors
- Dataset de artefactos: https://huggingface.co/datasets/Qaadir/CPNN-repro-artifacts
- Demo interactiva (Space): https://huggingface.co/spaces/Qaadir/CPNN
- Repositorio GitHub: https://github.com/AbQaadir/CPNN
- Articulo: https://arxiv.org/abs/2508.21380
- Mirror del modelo base (Figshare): https://ndownloader.figshare.com/files/71086722
