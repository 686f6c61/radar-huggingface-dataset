# Saucee/beryl-bio-lab

## Resumen

Beryl Bio Lab es un repositorio de cuaderno de laboratorio (research notebook) más que un modelo listo para producción: recoge el programa de biología de modelos pequeños de Saucee, que cubre la cadena ADN → expresión → efecto de proteína → ficha celular. El componente modelizado es un regresor de efecto de proteína construido sobre ESM-2-650M (`facebook/esm2_t33_650M_UR50D`) con LoRA r16 α32 en todas las capas lineales más una cabeza de regresión, entrenado sobre el conjunto TAPE GFP del benchmark FLIP (54.025 variantes únicas).

El resultado principal es una correlación de Spearman en test de 0,6736 (validación 0,7869), por debajo de la puerta preregistrada de 0,70, con un baseline de regresión ridge sobre pooled medio congelado de 0,6115 y otro de 11 características fisicoquímicas/estructurales de 0,4785. También documenta un experimento negativo: SKILL-BIT MASK (Arm A) obtiene 0,6663 frente a 0,6736 del LoRA simple, con puerta de 0,7236 no alcanzada. El repositorio (0,1 GB) incluye datos, código, notas de estructura de GFP (1EMA), documentación de diseño SM01–SM24 y artefactos de visualización celular.

Es relevante como ejemplo metodológico de investigación reproducible con recursos mínimos (una RTX 3090 alquilada de 24 GB y un portátil con CPU): puertas preregistradas, etiquetado explícito de afirmaciones (`[M]` medido, `[R]` reportado, `[E]` estimación, `[P]` planificado) y conservación de resultados negativos. No es un modelo desplegable ni un checkpoint público: los pesos del modelo L3 viven en el repo privado `Saucee/beryl-gfp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2-650M (transformer de proteínas) con adaptadores LoRA r16 α32 en capas lineales + cabeza de regresión |
| Parametros totales | 650M en el backbone ESM-2; parametros LoRA y cabeza no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencias de proteína del dataset TAPE GFP, longitud máxima no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | beryl-research-notebook (license: other), enlace en la model card |
| Formato de pesos | No disponible (los pesos L3 están en repo privado `Saucee/beryl-gfp`; el repo público contiene datos JSONL/parquet/npy y scripts) |

## Arquitectura y entrenamiento

El componente modelizado es un ajuste fino de ESM-2-650M (`facebook/esm2_t33_650M_UR50D`) mediante LoRA con rango 16, α 32 en todas las capas lineales, más una cabeza de regresión para predecir log-fluorescencia a partir de la secuencia. El entrenamiento se hizo sobre TAPE GFP (54.025 secuencias únicas: 21.446 de entrenamiento, 5.362 de validación, 27.217 de test) procedente del benchmark FLIP, con scripts `bio_l3_lora.py` y `bio_l3_lora2.py`. No se documentan tokens de entrenamiento en el sentido de LLM (son secuencias de aminoácidos), ni fases de RLHF/DPO; es un ajuste supervisado de regresión.

La innovación destacable es negativa y metodológica: SKILL-BIT MASK (OI14) propone aprender una máscara binaria por unidad sobre neuronas FFN y cabezas de atención de ESM-2 durante el ajuste fino. El Arm A ejecutó 8.046 pasos en 1,73 GPU-h, aceptó 35 de 156 actualizaciones de máscara y terminó con densidad 0,560, obteniendo 0,6663 en test frente a 0,6736 del LoRA simple, con puerta de 0,7236 no superada, por lo que se declara nulo. El programa completo incluye documentos de diseño SM01–SM24 (especificación, novedad, teoría, presupuesto, potencia estadística, controles, riesgos, falsificación).

## Capacidades

- Predicción de efecto de variantes de proteína (regresión de log-fluorescencia en GFP) a partir de secuencia.
- Extracción de representaciones de proteínas con ESM-2-650M congelado (baseline ridge con pooled medio, Spearman 0,6115).
- Inferencia por variante mediante `bio_l3_predict.py` y comparación con modelos ESM-2 de terceros (`COMPARISON_other_esm2_models.md`).
- Análisis estructural de GFP sobre PDB 1EMA (bolsillo del cromóforo) con scripts y figuras.
- Generación de descripciones y fichas celulares (`bio_card_demo.py`, `CELL_CARD_FORMAT.md`) y renderizado celular a escala (`cell_depiction_v2.py`).
- No soporta tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Filtrado inicial de variantes en proyectos de ingeniería de proteínas: el regresor asigna una puntuación de fluorescencia esperada a cada secuencia candidata, útil para priorizar lotes antes de ensayos húmedos, aunque con la cautela de que no alcanza la puerta de 0,70.
- Reproducción de experimentos de regresión sobre TAPE GFP: el repo incluye datos preparados y scripts de entrenamiento, lo que permite validar los números en una GPU de 24 GB.
- Estudio metodológico de adaptadores LoRA en modelos de proteínas: la comparación LoRA frente a SKILL-BIT MASK y frente a baselines ridge ofrece un punto de partida para evaluar técnicas de enmascaramiento.
- Diseño de experimentos preregistrados: los documentos SM01–SM24 sirven como plantilla de especificación, potencia estadística y controles para proyectos de investigación pequeños.
- Análisis estructural de GFP y del cromóforo: las notas sobre 1EMA y las figuras apoyan la interpretación de mutaciones en el bolsillo del cromóforo.
- Comunicación científica y docencia: las fichas celulares y la representación de células a escala son material didáctico reproducible sobre biología celular y densidad macromolecular.

## Benchmarks y rendimiento

| Modelo / baseline | Conjunto | Métrica (Spearman test) | Nota |
|---|---|---|---|
| Beryl L3 (ESM-2-650M LoRA r16 + cabeza) | TAPE GFP | 0,6736 | Puerta 0,70 no alcanzada; validación 0,7869; v1 0,6168 |
| SKILL-BIT MASK Arm A | TAPE GFP | 0,6663 | Puerta 0,7236 no alcanzada; nulo |
| Ridge sobre pooled medio congelado | TAPE GFP | 0,6115 | Baseline |
| Ridge con 11 características fisicoquímicas/estructurales | TAPE GFP | 0,4785 | Baseline |

## Requisitos de hardware

- GPU para entrenamiento documentada: una RTX 3090 de 24 GB alquilada (el Arm A consumió 1,73 GPU-h en 8.046 pasos).
- CPU de referencia: portátil i7-7820HQ (4C/8T, AVX2, 16 GB RAM, Windows) para scripts auxiliares y baselines.
- VRAM para inferencia: no disponible de forma explícita; un backbone de 650M en precisión completa o bfloat16 cabe en GPUs de consumo de 12-24 GB, pero no se publican medidas.
- Opciones de despliegue: no se indican (no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI; el entrenamiento usa torch 2.15.0+cpu, transformers 4.x y peft).
- Latencia y throughput: no disponibles.
- Los pesos L3 están en `Saucee/beryl-gfp`, repositorio privado, por lo que no hay checkpoint público descargable para inferencia directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beryl L3 (este repo) | 650M (ESM-2 base) | No disponible | Spearman test 0,6736 en TAPE GFP | beryl-research-notebook (other) | Pesos no publicos (repo privado beryl-gfp) |
| ESM-2-650M original (Meta) | 650M | No disponible | Referencia base; no se dan cifras de GFP en la informacion | MIT (según repo facebook/esm2_t33_650M_UR50D) | Publico |
| Otros modelos ESM-2 comparados en COMPARISON_other_esm2_models.md | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo L3 no supera la puerta preregistrada de 0,70 en Spearman test (0,6736), por lo que no debe presentarse como un predictor fiable de fluorescencia en producción.
- El experimento SKILL-BIT MASK resultó nulo y no se ofrece como técnica validada.
- La parte L2 (generador de expresión condicional por tipo celular) no está construida: la consulta a CELLxGENE Census quedó bloqueada y solo hay una porción de metadatos.
- La identificación del repo como modelo es engañosa: es un cuaderno de investigación con datos, scripts y notas; los pesos están en un repositorio privado.
- Licencia personalizada "beryl-research-notebook": no se especifican términos de uso comercial ni de redistribución más allá del enlace a la model card; hay que consultarla antes de cualquier uso derivado.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de sobreinterpretación de métricas: las cifras proceden de un único split y de un presupuesto de cómputo mínimo, sin réplicas independientes documentadas.
- No hay datos de idioma, cuantización ni requisitos de VRAM publicados.
- Los resultados de la model card están etiquetados con convenciones propias (`[M]`, `[R]`, `[E]`, `[P]`) y muchos elementos figuran como planificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saucee/beryl-bio-lab
- Repo L3 privado: https://huggingface.co/Saucee/beryl-gfp
- Repo LoopDNA: https://huggingface.co/Saucee/loopdna-kernel-lab
- Archivo de investigación: https://huggingface.co/Saucee/research-archive
- Backbone ESM-2-650M: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Dataset TAPE GFP (FLIP benchmark): no disponible como enlace en la información proporcionada
- Licencia (enlace declarado en la model card): https://huggingface.co/Saucee/beryl-bio-lab
