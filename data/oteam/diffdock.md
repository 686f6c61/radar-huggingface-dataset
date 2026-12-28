# oteam/diffdock

## Resumen
DiffDock-L es un modelo de acoplamiento molecular (docking) a ciegas entre proteína y ligando de pequeño tamaño, basado en difusión equivariante. Lo publica en Hugging Face el equipo OFoldX (oteam) como implementación no oficial del modelo descrito por Corso, Stärk, Jing, Deng y colaboradores en los artículos DiffDock (ICLR 2023) y DiffDock-L (ICLR 2024). Resuelve el problema de predecir la pose de unión de un ligando en un receptor proteico sin conocer de antemano el bolsillo activo.

La arquitectura combina dos módulos: un módulo de puntuación (score) SE(3)-equivariante que aplica difusión inversa sobre traslación, rotación de cuerpo rígido y ángulos de torsión del ligando, y un módulo de confianza all-atom que clasifica y ordena las poses muestreadas según su RMSD del ligando. El repositorio empaqueta 684,45 millones de parámetros totales (de los cuales el score ronda los 30 millones, según la model card) en formato safetensors, con un tamaño de repositorio de 2,7 GB.

Es relevante ahora porque ofrece una implementación ejecutable dentro del ecosistema OFoldX de un método de referencia en docking basado en aprendizaje profundo, con licencia AGPL-3.0 y soporte directo mediante la librería `ofoldx`. No es un modelo de lenguaje: su pipeline es `other` y está orientado a aplicaciones de biología estructural y descubrimiento de fármacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos equivariante SE(3) con difusión (score coarse-grained + confianza all-atom) |
| Parametros totales | 684.451.588 (metadatos del Hub); la model card indica 34,996 M para el desglose por variante DiffDock-L |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia con ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: 11 + 3 capas en el módulo de score, 5 capas en el módulo de confianza, 20 pasos de inferencia (19 efectivos), 10 muestras por defecto, 1,379 GFLOPs y 0,686 GMACs en una pasada directa según la API de ejemplo.

## Arquitectura y entrenamiento
El módulo de puntuación es una red neuronal de grafos SE(3)-equivariante de grano grueso sobre residuos del receptor y átomos pesados del ligando; predice puntuaciones de traslación, rotación y torsión dentro de un proceso de difusión inversa. El módulo de confianza es una red de grafos equivariante all-atom que clasifica poses candidatas según RMSD del ligando y las ordena. El conjunto de pesos del repositorio integra además el componente ESM-2 t33/650M para generar embeddings del receptor (o acepta embeddings precomputados mediante `lm_embeddings`).

DiffDock se entrenó con complejos proteína-ligando de PDBBind con partición temporal: unos 17.000 complejos de 2018 o anteriores para entrenamiento y validación, y 363 complejos de 2019 para prueba. DiffDock-L amplía PDBBind con 20.012 poses de ligando unidas a 14.214 unidades biológicas de Binding MOAD liberadas antes de 2019, más ejemplos sintéticos inspirados en van der Mer generados a partir de estructuras de entrenamiento de ProteinMPNN. El módulo de score se entrena por denoising score matching sobre traslación, rotación y ángulos de torsión; el módulo de confianza con entropía cruzada sobre etiquetas binarias RMSD < 2 Å. DiffDock-L escala el score a aproximadamente 30 millones de parámetros e introduce confidence bootstrapping con 60 iteraciones que alternan despliegues de difusión inversa con actualizaciones SGD.

## Capacidades
- Acoplamiento (docking) a ciegas de ligandos de pequeño tamaño en receptores proteicos.
- Predicción de traslación, rotación y ángulos de torsión flexibles del ligando.
- Muestreo de múltiples poses candidatas (10 por defecto) y ordenación por confianza.
- Clasificación de poses por RMSD del ligando (correcta si < 2 Å).
- Generación automática de embeddings del receptor con ESM-2 t33/650M o uso de embeddings precomputados.
- Integración con el pipeline `fold` de la librería `ofoldx` y selección de la mejor pose con `result.best_by("confidence")`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades lingüísticas.

## Casos de uso
- Cribado virtual en descubrimiento de fármacos: dada una diana proteica y una librería de ligandos, ejecutar `ofoldx.pipeline("fold", model="oteam/diffdock")` sobre cada complejo y priorizar por la puntuación de confianza de la mejor pose.
- Predicción de poses de unión en entornos sin estructura del complejo: el modelo no requiere conocer el bolsillo activo (blind docking), lo que permite generar hipótesis de unión iniciales en proteínas con estructura apo.
- Análisis de modo de unión en estudios de SAR: muestrear 10 poses por ligando y comparar geometrías entre análogos para identificar interacciones recurrentes.
- Re-docking y validación de protocolos: usar `num_samples` y `seed` fijos para reproducir poses y evaluar la concordancia con poses cristalográficas conocidas (criterio RMSD < 2 Å).
- Integración en pipelines de biología computacional con estructura PDB/mmCIF: leer complejos con `ofoldx.io.read_structure("complex.cif")` y encadenar el docking con el resto del flujo OFoldX.
- Exploración de generalización a nuevas dianas: DiffDock-L se entrenó con aumentación (Binding MOAD y ejemplos sintéticos) orientada a mejorar la generalización a bolsillos no vistos, lo que lo hace adecuado para dianas poco representadas en PDBBind.
- Generación de candidatos para priorización posterior: ordenar poses con el módulo de confianza y pasar las de mayor puntuación a simulaciones de dinámica molecular o a evaluación energética más costosa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card reporta únicamente estimaciones computacionales del modelo (34,996 M de parámetros para DiffDock-L, 1,379 GFLOPs y 0,686 GMACs por pasada directa en la entrada sintética de ejemplo, 20 pasos de inferencia y 10 muestras), sin métricas de éxito de docking ni comparativas cuantitativas con otros métodos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Con 684,45 M de parámetros totales en safetensors y 2,7 GB de repositorio, la huella en memoria ronda varios GB en precisión de 32 bits, pero no se especifica el requisito real.
- GPU recomendadas: no disponible. El modelo no declara requisitos de GPU ni versiones de CUDA.
- Compatibilidad con GPU de consumo: no disponible; no hay datos publicados sobre si cabe en tarjetas tipo RTX 4090 o inferiores.
- Opciones de despliegue: inferencia vía librería `ofoldx` (instalación con `pip install ofoldx`) y pipeline `fold`. vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. Solo se conoce el coste por pasada directa (1,379 GFLOPs, 0,686 GMACs) y que por defecto se ejecutan 20 pasos de difusión (19 efectivos) con 10 muestras.

## Comparativa con modelos similares
No se dispone de metas comparativas en la información proporcionada. Puede compararse conceptualmente con DiffDock original (gcorso/DiffDock), del que DiffDock-L es sucesor, y con otros métodos de docking molecular como AutoDock Vina o Glide, pero no hay datos de rendimiento ni de contexto en el material disponible para construir una tabla comparativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/diffdock (DiffDock-L) | 684,45 M totales (34,996 M en el desglose de la model card) | No aplica | No disponible | AGPL-3.0 | Hugging Face + ofoldx |
| DiffDock original | No disponible | No aplica | No disponible | No disponible | Repositorio gcorso/DiffDock |
| Otros métodos de docking | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Implementación no oficial: el equipo autor de DiffDock-L no ha escrito esta model card; la mantiene el equipo OFoldX, por lo que pueden existir diferencias respecto al código original de gcorso/DiffDock.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y redistribución; debe revisarse antes de usarla en productos comerciales cerrados.
- Dependencia obligatoria de la librería `ofoldx`; no hay formatos alternativos de despliegue declarados.
- Entrada restringida a complejos proteína-ligando de pequeño tamaño; no es aplicable a docking proteína-proteína, ácidos nucleicos ni a ligandos fuera del dominio de entrenamiento (PDBBind/Binding MOAD).
- Riesgo de generalización limitada a dianas y quimiotipos poco representados en los datos de entrenamiento (PDBind ≤ 2018 y Binding MOAD < 2019).
- La confianza se calibra sobre la etiqueta RMSD < 2 Å; poses con RMSD mayor pueden ser químicamente plausibles pero quedar penalizadas.
- No hay información sobre sesgos, idiomas ni cuantizaciones porque el modelo no es lingüístico ni dispone de esas variantes.
- Formatos de entrada: la estructura debe leerse con `read_structure` a partir de ficheros tipo CIF; no se documentan otras vías.
- No se publican métricas de rendimiento ni requisitos de hardware, lo que dificulta planificar despliegues en producción sin una evaluación propia.

## Enlaces
- Hugging Face: https://huggingface.co/oteam/diffdock
- Paper DiffDock: https://arxiv.org/abs/2210.01776
- Paper DiffDock-L: https://arxiv.org/abs/2402.18396
- Repositorio original DiffDock: https://github.com/gcorso/DiffDock
- Código OFoldX (modelo diffdock): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/diffdock
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Librería ofoldx: https://ofoldx.valtech.ai/
