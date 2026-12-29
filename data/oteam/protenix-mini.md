# oteam/protenix-mini

## Resumen

Protenix-mini es una implementación no oficial, publicada por el equipo OFoldX, del modelo Protenix de predicción de estructura biomolecular en modo all-atom. Predice la estructura tridimensional de proteínas, ácidos nucleicos (ARN y ADN), ligandos de molécula pequeña y sus complejos, siguiendo el paradigma de AlphaFold3. La variante mini reduce el tamaño de la base v0.5 de 368 M a 134 M de parámetros activando 16 bloques Pairformer en lugar de 48, con una única etapa de MSA y 4 pasadas de tronco.

El modelo resulta relevante porque permite ejecutar predicción de estructura all-atom en hardware mucho más modesto que la versión completa: el repositorio ocupa 0,5 GB y los pesos son abiertos bajo licencia AGPL-3.0. Se apoya en el paper Protenix-Mini (arXiv 2507.11839), que propone una arquitectura compacta con difusión de pocos pasos y codificador de lenguaje proteico conmutable.

No es un modelo de lenguaje: es un modelo de dominio biológico con librería propia (`ofoldx`) y pipeline `other`, sin capacidades multilingües, de generación de texto ni de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer (embeddings de átomo y token, tronco Pairformer condicionado por MSA con reciclado, difusión de coordenadas EDM, cabezas de distograma y confianza) |
| Parametros totales | 134.132 M (134.153.331 según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de estructura; no maneja texto con ventana de contexto) |
| Tipos de cuantizacion | no disponible (safetensors; sin cuantizaciones GGUF/INT8 publicadas para esta variante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`) |

Datos adicionales de arquitectura: 16 bloques Pairformer, 1 etapa de MSA, tamaño single 384, tamaño pair 128 y 4 pasadas de tronco (trunk passes).

## Arquitectura y entrenamiento

Protenix-mini combina embeddings de átomos y de tokens con un tronco Pairformer condicionado por MSA y con reciclado, un módulo de difusión de coordenadas EDM y cabezas de distograma y de confianza. La variante mini conserva los tamaños de representación single (384) y pair (128) de la base v0.5, pero reduce el número de bloques Pairformer de 48 a 16, la etapa de MSA de 4 a 1 y las pasadas de tronco de 10 a 4. Esto explica la reducción de parámetros de 368,153 M a 134,132 M y el menor coste de inferencia.

El modelo sigue el paradigma de AlphaFold3 para predicción estructural, con soporte opcional de plantillas estructurales alineadas en las variantes v1.0 y Protenix-v2 (no en esta mini v0.5). El entrenamiento se documenta de forma agregada en la familia Protenix; la model card de esta variante no detalla el número de tokens, la composición exacta del dataset ni fases de RLHF o DPO. La información de entrenamiento detallada remite a la sección Training Details del paper y al repositorio oficial.

## Capacidades

- Predicción de estructura 3D all-atom de proteínas, ARN, ADN, moléculas pequeñas y complejos de estos.
- Predicción de complejos multiméricos y de interacciones proteína-ligando.
- Salida de distograma y métricas de confianza junto con las coordenadas.
- Difusión de coordenadas EDM para generar la conformación final.
- Capacidad de condicionamiento estructural en la variante `protenix-mini-tmpl`, no en la versión mini base.
- Capacidad de condicionamiento por restricciones o por codificador de lenguaje proteico en variantes relacionadas (`protenix-constraint`, `protenix-mini-esm`, `protenix-mini-ism`).
- No dispone de generation de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes, ventana de contexto lingüística ni multilingüismo.

## Casos de uso

- Cribado rápido de estructura de proteínas: con 134 M de parámetros y 0,5 GB de pesos, Protenix-mini sirve para filtrar candidatos en pipelines de descubrimiento de fármacos antes de lanzar predicciones con la versión base.
- Análisis de complejos proteína-ligando en entornos con GPU de gama media: predice el modo de unión de moléculas pequeñas sin requerir el modelo de 368 M ni pesos adicionales.
- Predicción conjunta de interacciones proteína-ARN o proteína-ADN en estudios de reconocimiento de ácidos nucleicos.
- Prototipado en investigación académica: el formato safetensors y la librería `ofoldx` permiten integrar el modelo en scripts propios de análisis estructural sin una infraestructura de gran escala.
- Validación preliminar de modelos diseñados: generación de estructuras de referencia para contrastar con secuencias o modelos obtenidos de pipelines de diseño.
- Docencia y pruebas de concepto sobre predicción all-atom: el coste reducido hace viable demostrar el pipeline completo de AlphaFold3 en una estación de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente estimaciones de coste compute para la arquitectura mini y la base: la base v0.5 registra 2,615 G FLOPs y 1,304 G MACs en una pasada forward sobre la entrada sintética pequeña del ejemplo de la API; para la mini v0.5 no se reportan FLOPs ni MACs en la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Por tamaño de pesos (0,5 GB en el hub, 134 M parámetros), la VRAM de inferencia será del orden de pocos GB, aunque la huella real depende de la longitud de la cadena y de la memoria de activaciones del tronco Pairformer y del módulo de difusión.
- GPU recomendadas: no especificadas por el autor. Modelos con >= 16 GB (RTX 4090, A10, L4) son el rango razonable para cadenas de tamaño moderado; para cadenas muy largas se recomienda A100 o H100 por el escalado cuadrático de las representaciones pair.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8-12 GB o superiores para cadenas cortas, dado el tamaño de los pesos; no confirmado formalmente.
- Opciones de despliegue: librería `ofoldx` (biblioteca de Python del proyecto OFoldX). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Bloques Pairformer | Etapas MSA | contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oteam/protenix-mini (v0.5) | 134 M | 16 | 1 | no disponible | AGPL-3.0 | Hugging Face |
| oteam/protenix (base v0.5) | 368 M | 48 | 4 | no disponible | AGPL-3.0 | Hugging Face |
| oteam/protenix-tiny (v0.5) | 109 M | 8 | 1 | no disponible | AGPL-3.0 | Hugging Face |
| oteam/protenix-mini-tmpl (v0.5) | 134 M | 16 | 1 | no disponible | AGPL-3.0 | Hugging Face |
| oteam/protenix-mini-esm (v0.5) | 2.968 M | 16 | 1 | no disponible | AGPL-3.0 | Hugging Face |
| oteam/protenix-v2 | 464 M | 48 | 4 | no disponible | No abierta (pesos propietarios) | Requiere conversión local |

La comparativa de rendimiento frente a AlphaFold3 u otros predictores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card la describe como una reproducción no oficial de Protenix; el equipo de ByteDance no escribió la model card, por lo que puede no reflejar exactamente el comportamiento del modelo oficial.
- Exactitud no validada aquí: no hay tablas de benchmarks en la información disponible, de modo que no es posible verificar la precisión real frente a la base v0.5, Protenix-v1 ni AlphaFold3.
- Arquitectura reducida: 16 bloques Pairformer, una etapa de MSA y solo 4 pasadas de tronco implican menos expresividad que la base v0.5 (48 bloques, 4 etapas, 10 pasadas); los autores no cuantifican la caída esperada en la información disponible.
- Sin condicionamiento estructural por defecto: la mini base no incluye plantillas estructurales alineadas; para eso existe la variante `protenix-mini-tmpl`.
- Sesgos: pueden heredarse sesgos de las bases de datos estructurales de entrenamiento (PDB), con sesgo hacia familias mejor representadas; no se documentan análisis de sesgo.
- Riesgo de alucinación estructural: como en todo modelo de corpus natural, puede producir predicciones con baja confianza; conviene revisar las cabezas de confianza antes de usar estructuras en decisiones críticas.
- Licencia AGPL-3.0: impone obligaciones de distribución de código derivado para uso en red; si se integra en un servicio, habrá que cumplir las cláusulas de la AGPL.
- Idiomas y texto: no aplica; sin embargo, si se usa como componente en una pipeline que también incluya modelos de lenguaje, la licencia del modelo de lenguaje debe revisarse aparte.
- Repositorio reciente: creado el 28 de diciembre de 2026 con 0 descargas y 0 likes; sin señales de adopción pública ni mantenimiento verificado.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/protenix-mini
- Repositorio de código (ofoldx.models.protenix): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio oficial Protenix (ByteDance): https://github.com/bytedance/Protenix
- Paper Protenix (preprint): https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
- Variante base: https://huggingface.co/oteam/protenix
- Variante v1.0 con data cutoff posterior: https://huggingface.co/oteam/protenix-20250630
- Variante v0.5 base: https://huggingface.co/oteam/protenix-v0.5
- Variante con restricciones: https://huggingface.co/oteam/protenix-constraint
- Variante tiny: https://huggingface.co/oteam/protenix-tiny
- Variante con ESM2 congelado: https://huggingface.co/oteam/protenix-mini-esm
- Variante con ISM congelado: https://huggingface.co/oteam/protenix-mini-ism
- Variante con condicionamiento estructural: https://huggingface.co/oteam/protenix-mini-tmpl
