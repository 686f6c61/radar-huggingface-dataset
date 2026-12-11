# speediedan/looped-lens-20261211-pen1

## Resumen

Looped-lens-20261211-pen1 es un artefacto de investigación publicado por el usuario speediedan en Hugging Face, no un modelo de lenguaje generativo al uso. Se trata de una "lente" (lens) ajustada por visita (per-visit) para el reto de interpretación Looped Lens, concretamente para la cuestión P2-Q67 del repositorio interpretune/looped-lens-dynamics. Su función es mapear estados ocultos intermedios de un modelo base hacia el espacio del vocabulario mediante una cabeza de lectura (`lm_head`) parametrizada, de modo que permita inspeccionar qué representaciones internas están alineadas con tokens concretos.

El artefacto implementa una ruta FiLM (feature-wise linear modulation) sobre los estados de cada visita de un modelo con arquitectura de bloques repetidos (looped). La lectura se compone de una transformación afín congelada (`A_v`, `b_v`, procedentes del mapa ident_U del issue #137) más una ruta aprendida que combina representaciones normalizadas de los bloques completados de la visita. El ajuste se realizó sobre 88.552 filas (84.122 de entrenamiento, 4.430 de retención) durante 4 épocas con semilla 139, optimizando NLL del token dorado más un término KL y una penalización sobre candidatos distractores.

Es relevante ahora porque forma parte de un esfuerzo abierto por caracterizar la dinámica interna de modelos con capas recurrentes o repetidas, un área de interpretabilidad mecanicista en crecimiento. El repositorio ocupa 0,6 GB y contiene pesos en bf16 (mapas A/b) y fp32 (tensores FiLM) para las 48 visitas del modelo analizado. No es un modelo para desplegar en producción, sino una herramienta de análisis para investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de lectura (readout lens) sobre un modelo base con bloques repetidos (looped); ruta FiLM + transformación afín congelada ident_U |
| Parametros totales | No disponible (el repo pesa 0,6 GB; el número de parámetros de la lente no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos almacenados en bf16 y fp32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos propios del ajuste: bf16 para A/b, fp32 para tensores FiLM; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La lente opera sobre las activaciones de un modelo base con arquitectura de bloques repetidos (looped). Para cada visita `v`, la lectura se define como `lm_head(norm(A_v h + b_v + U (g_v * (D x_v + d) + c_v)))`, donde `h` es el estado oculto de la visita, `x_v` concatena las representaciones RMS-normalizadas del estado actual y de los cuatro bloques completados (`s_1` a `s_4`), y `A_v, b_v` son los mapas ident_U congelados del issue #137. La ruta FiLM (`U`, `D`, `d`, `c_v`, `g_v`) es la parte aprendida y corresponde al estado de la época 4 conservado del ajuste del issue #172.

El entrenamiento usó las 88.552 filas del almacén de estados de los issues #125/#137 (84.122 de entrenamiento y 4.430 de retención), semilla 139 y 4 épocas. La función de pérdida combina la NLL del token dorado, cuatro veces la divergencia KL entre la lectura de ident_U y la lectura de la lente, y una penalización de candidatos del mismo tipo: logsumexp de los logits de la lente sobre los tokens de nombrado del dorado unidos a los de sus distractores, menos el logsumexp sobre los tokens del dorado solo. El estado conservado (resid_p1_e4) se seleccionó mediante el proxy pair_v2 sobre el split de selección, con un valor de 0,1926 y la cuota de compuerta registrada junto al ajuste.

## Capacidades

- Lectura interpretativa de estados ocultos: proyecta activaciones de cada visita al espacio del vocabulario para inspeccionar alineación con tokens.
- Ajuste por visita: proporciona una lente independiente para cada una de las 48 visitas del modelo analizado.
- Discriminación entre candidatos: la penalización de candidatos del mismo tipo entrena la lente para separar el token dorado de sus distractores.
- Compatibilidad con el runner del reto: sigue el formato block-lens del runner de looped-lens-dynamics.
- Perfilado en NDIF: empaquetado específicamente para profiling por visita en la infraestructura NDIF.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Interpretabilidad mecanicista de modelos looped: usar la lente para examinar qué tokens del vocabulario activa cada visita del modelo base y trazar cómo evoluciona la representación a lo largo de los bloques repetidos.
- Validación de hipótesis sobre rutas de bloques: comparar la lectura de la lente con la de ident_U para cuantificar cuánto añade la ruta FiLM sobre la transformación afín congelada.
- Análisis de la dinámica de visitas: con 48 lentes independientes, estudiar si distintas visitas codifican información semántica diferenciada o redundante.
- Reproducción de experimentos del reto P2-Q67: el artefacto permite reproducir el perfilado descrito en el issue #172 sobre NDIF con las mismas condiciones de entrenamiento.
- Investigación sobre penalizaciones de candidatos: el diseño de la pérdida (KL más penalización same-type) sirve como referencia metodológica para otros ajustes de lentes.
- Docencia y divulgación en interpretabilidad: usar un artefacto pequeño (0,6 GB) para ilustrar cómo se leen estados internos sin necesidad de infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el valor del proxy de selección pair_v2 (0,1926) para el estado conservado, que no es un benchmark estándar comparable con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,6 GB, por lo que la inferencia de la lente cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte bf16 y fp32; una RTX 3060 o superior es suficiente. Para el modelo base sobre el que se aplica la lente se requiere el hardware que ese modelo demande.
- Cabe en GPU consumer: sí, la lente por sí sola es trivial en memoria.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el artefacto está pensado para el runner del reto y el perfilado en NDIF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| looped-lens-20261211-pen1 | Lente de lectura sobre modelo looped | No disponible (repo 0,6 GB) | No disponible | No disponible | Hugging Face |
| Lentes de lectura tipo logit lens / tuned lens | Herramientas de interpretabilidad | Variable | No aplica | Habitualmente abierta | Repos de investigación |
| ident_U (issue #137) | Mapa afín congelado base de esta lente | No disponible | No aplica | No disponible | Referenciado en el issue |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal produciría resultados sin sentido.
- Dependencia del modelo base: la lente solo es válida para el modelo looped concreto sobre el que se ajustó; no es transferible a otros modelos.
- Licencia no especificada: al no indicarse licencia, no se puede asumir permiso para uso comercial ni redistribución.
- Idiomas no declarados: no hay información sobre cobertura lingüística de los tokens analizados.
- Riesgo de sobreajuste al split de selección: el estado se eligió por un proxy (pair_v2) sobre un split concreto, lo que puede no generalizar a otras configuraciones.
- Sin benchmarks estándar: no hay métricas comparables que permitan evaluar su calidad frente a otras lentes.
- Artefacto de investigación sin mantenimiento declarado: creado y actualizado el mismo día (2026-12-11), sin historial de versiones posterior.
- Uso previsto restringido a perfilado en NDIF y al reto looped-lens-dynamics; fuera de ese contexto su comportamiento no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-pen1
- Repositorio del reto (referenciado): interpretune/looped-lens-dynamics, issue #172 (P2-Q67)
- Issues de referencia del ajuste: #125, #137 (mapa ident_U)
- Infraestructura de perfilado: NDIF (no se proporciona URL directa)
