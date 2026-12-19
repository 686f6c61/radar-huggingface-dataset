# Ravenqh/pixelpa

## Resumen

PixelPA es un conjunto de modelos surrogados basados en redes neuronales PyTorch para el diseño inverso y la evaluacion rapida de amplificadores de potencia (PA) de radiofrecuencia y redes de adaptacion microstrip pixeladas. Lo desarrolla el autor independiente Ravenqh (repositorio GitHub Raven49963/pixelpa) y su proposito es sustituir, en la fase de cribado, las simulaciones electromagneticas completas de ADS Momentum y el analisis armonico de balance armonico (HB), que son computacionalmente costosos, por inferencia neuronal sobre mascaras de cobre de 8x8 pixeles.

La version estable de inferencia es la V12, que puntua pares de redes de adaptacion de entrada y salida (IMN/OMN) de 8x8 para el transistor CG2H40010F a 29 dBm en seis frecuencias entre 2,20 y 2,70 GHz, combinando tres modelos pasivos C5 y cinco modelos activos PA v4. La rama mas reciente, V14.4.0, introduce tres reticulos LC aprendidos y correcciones puras e hibridas, y permite anadir 16 dimensiones microstrip ajustables. No es un modelo de lenguaje: es un surrogate de ingenieria RF, con arquitecturas compactas de aproximadamente 1,6 millones de parametros por miembro de ensamblado en la familia C4.

Su relevancia radica en el flujo de trabajo: el modelo genera candidatos y curvas predichas, y cada finalista se verifica despues con ADS. En la auditoria ciega publicada (Step 8), de 30 disenos convergidos en ADS, 18 cumplieron los objetivos, con un MAE de curva PAE_avs de 1,458 puntos porcentuales a 29 dBm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales PyTorch (ensamblados de modelos pasivos y nucleos activos); arquitectura concreta de capas no disponible |
| Parametros totales | 1.618.917 por miembro en la familia C4; no disponible para el resto de checkpoints |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo no linguistico) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (documentacion); el modelo opera sobre datos numericos RF, no texto |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

PixelPA se compone de dos familias de modelos que se combinan en el flujo de diseno. Los modelos pasivos predicen parametros S de redes de adaptacion microstrip a partir de mascaras de cobre de 8x8 pixeles; los modelos activos (nucleo activo de banda estrecha para el CG2H40010F y nucleo activo UWB para circuito de estabilizacion selectivo en frecuencia) modelan el comportamiento del transistor y del circuito completo. La familia C2, C3 y C4 son ensamblados de tres miembros; C4 emplea una arquitectura compacta de 1.618.917 parametros por miembro e inferencia por media compleja. Existen variantes arquitectonicamente diversas (TopoRing con caracteristicas de topologia, variantes racional y Cayley) para reducir la varianza del ensamblado. En V14 se sustituye el ensamblado pasivo C5 de V12 por tres reticulos LC aprendidos, se conservan las cinco redes activas PA v4 y se anaden correcciones puras e hibridas separadas.

El entrenamiento de los modelos pasivos se realizo sobre datos simulados con ADS Momentum para mascaras de cobre de 8x8 sobre sustrato nominal RO4350B de 20 mil (permitividad relativa 3,66), con pixeles de cobre de 1,80 mm, paso de 1,72 mm y una extension de parche de 13,84 mm sin alimentaciones. Se aplica aumento de datos consciente del puerto y se explotan las simetrias del layout. No se especifican en la informacion disponible el numero de muestras de entrenamiento, el numero de tokens (no aplica) ni si hubo tecnicas de ajuste por refuerzo; si se documenta calibracion explicita de perdidas en los ensamblados de banda estrecha y un proceso de aprendizaje activo para seleccionar candidatos, generar etiquetas independientes y reentrenar el ensamblado C4.

## Capacidades

- Prediccion de parametros S y curvas de eficiencia (PAE) de redes de adaptacion microstrip pixeladas de 8x8.
- Puntuacion de pares IMN/OMN para el transistor CG2H40010F a 29 dBm en seis frecuencias entre 2,20 y 2,70 GHz.
- Diseno inverso: busqueda de mascaras de cobre de entrada y salida a partir de un objetivo de eficiencia y potencia de salida.
- Modelado pasivo en banda ancha (0,5-4 GHz) y en banda estrecha con calibracion de perdidas.
- Modelado activo del PA con circuito de estabilizacion original y con circuito selectivo en frecuencia (UWB).
- V14.4.0: evaluacion de pares conectados 8x8 IMN/OMN y anadido de 16 dimensiones microstrip ajustables.
- Flujo de aprendizaje activo: seleccion de candidatos, generacion de etiquetas independientes y reentrenamiento del ensamblado.
- Exportacion de mascaras IMN/OMN y curvas predichas del sistema para verificacion externa en ADS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un surrogate numerico de dominio especifico.

## Casos de uso

- Cribado rapido de redes de adaptacion: dado un objetivo de eficiencia y potencia, el modelo puntua miles de pares de mascaras 8x8 en segundos y reduce el numero de candidatos que pasan a simulacion electromagnetica completa en ADS Momentum.
- Diseno inverso de PA de banda estrecha: a partir de un objetivo de PAE y potencia de salida a 29 dBm, el script `design_narrowband.py` genera mascaras IMN/OMN y curvas predichas que el ingeniero verifica con balance armonico.
- Optimizacion de banda ancha 0,5-4 GHz: el checkpoint `surrogate_v5_uwb_0p5_4g.pt` permite evaluar rapidamente redes de adaptacion hibridas antes de simulaciones UWB costosas.
- Aprendizaje activo en laboratorio de diseno: el flujo documentado selecciona candidatos prometedores, genera etiquetas independientes con simulador y reentrena el ensamblado C4 para mejorar la siguiente ronda de busqueda.
- Auditoria de falsos positivos: la guia V12 documenta el caso conocido de falsa aceptacion "Pair 12", util para calibrar reglas de aceptacion automatica frente a las que requieren balance armonico.
- Integracion en pipelines de diseno asistido: los checkpoints PyTorch y las mascaras exportadas en formato .npy y .s2p permiten encadenar el surrogate con herramientas de layout y simulacion existentes en un flujo de CI de diseno RF.
- Exploracion de topologias con dimensiones ajustables: en V14.4.0 se pueden anadir 16 dimensiones microstrip para refinar disenos ya conectados sin reiniciar la busqueda desde cero.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Auditoria ciega Step 8 (ADS) | 18 de 30 disenos cumplen objetivos | 30 disenos convergidos en ADS, 29 dBm, 2,2-2,7 GHz |
| Regla C4 de aceptacion automatica | 6 aceptados, 19 a HB, 5 rechazados | Todos los 6 aceptados automaticamente cumplieron objetivos en este lote |
| MAE de curva PAE_avs (C4) | 1,458 puntos porcentuales | 29 dBm, seis frecuencias 2,2-2,7 GHz |
| MAE de S11 en peor banda (V14.4 vs V14.3) | Reduccion de 0,371 a 0,166 dB | 56 holdouts de nucleos historicos, correccion hibrida |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.618.917 parametros por miembro en C4 y ensamblados de tres miembros, el peso en precision completa es del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con soporte PyTorch (incluidas RTX 3060 o superiores) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, con amplio margen; el tamano del repositorio (0,5 GB) incluye todos los checkpoints y figuras, no solo un modelo.
- Opciones de despliegue: inferencia directa con PyTorch mediante los scripts del repositorio (`pixels_momentum/surrogate/design_narrowband.py`, `predict_em.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El cuello de botella del flujo es la verificacion externa en ADS, no la inferencia neuronal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixelPA (C4/V12/V14) | Surrogate neuronal RF para PA microstrip | 1.618.917 por miembro (C4) | No aplica | Apache-2.0 | Hugging Face + GitHub |
| Simulacion ADS Momentum / HB | Simulador electromagnetico y de balance armonico | No aplica | No aplica | Comercial (externo) | Licencia Keysight |
| Surrogates EM genericos (p. ej. redes de parametros S) | Modelos de regresion EM | No disponible | No aplica | Variable | No disponible |

No se dispone de informacion sobre modelos comparables de codigo abierto con la misma especializacion (surrogate de PA microstrip pixelado); la alternativa practica es la simulacion electromagnetica completa, que PixelPA no sustituye sino que filtra. La comparativa con otros surrogates publicados queda como no disponible.

## Limitaciones y advertencias

- Todos los candidatos generados deben verificarse con ADS (Momentum y balance armonico); el modelo es un filtro de cribado, no un sustituto de la simulacion final.
- Se documenta al menos un falso positivo conocido en V12 (el caso "Pair 12"), por lo que las reglas de aceptacion automatica deben calibrarse con cautela.
- El dominio esta restringido a un transistor concreto (CG2H40010F), un sustrato nominal (RO4350B de 20 mil, permitividad 3,66), geometria de pixel fija (1,80 mm, paso 1,72 mm) y rangos de frecuencia y potencia especificos (29 dBm, 2,20-2,70 GHz en banda estrecha; 0,5-4 GHz en UWB). Fuera de ese dominio la validez no esta garantizada.
- Los modelos pasivos se entrenaron con datos simulados de ADS Momentum, no con mediciones de laboratorio; existe brecha de dominio frente a fabricacion real.
- Dependencias externas no incluidas en la licencia Apache-2.0: ADS, software puente, PDKs de dispositivo y fabricacion.
- La documentacion y las guias estan en ingles; no hay soporte multilingue ni interfaz conversacional.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y las versiones se suceden rapidamente (V12, V14.3, V14.4.0), por lo que la API y los checkpoints pueden cambiar entre revisiones; se recomienda fijar el commit del repositorio fuente.
- No se especifican sesgos ni riesgos de alucinacion en el sentido habitual de modelos de lenguaje; el riesgo equivalente es la prediccion erronea de parametros S o PAE, mitigada por la verificacion ADS obligatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ravenqh/pixelpa
- Pesos V14.4: https://huggingface.co/Ravenqh/pixelpa/tree/v14.4.0/weights/v14
- Documentacion V14: docs/V14.md (en el repositorio del modelo)
- Guia V12: docs/V12.md (en el repositorio del modelo)
- Galeria de figuras: https://huggingface.co/Ravenqh/pixelpa/blob/main/docs/GALLERY.md
- Resultados de la auditoria Step 8: https://huggingface.co/Ravenqh/pixelpa/blob/main/benchmarks/step8_final_ads_verify_summary.json
- Codigo fuente (rama V14.4.0): https://github.com/Raven49963/pixelpa/tree/v14.4.0
- Codigo fuente (release V12.0.0): https://github.com/Raven49963/pixelpa/tree/v12.0.0
- Codigo fuente (revision de inferencia fijada): https://github.com/Raven49963/pixelpa/tree/430e41229bc5d027fa1e17177fed9f6a1d9316bc
- Repositorio principal: https://github.com/Raven49963/pixelpa
