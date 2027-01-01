# oteam/protenix-base

## Resumen

Protenix-base (oteam/protenix-base) es una implementación no oficial del modelo Protenix v0.5, un predictor de estructura biomolecular «all-atom» desarrollado originalmente por el equipo ByteDance AML AI4Science Team. Lo publica el equipo OFoldX en Hugging Face bajo el identificador oteam/protenix-base y está pensado para predecir la estructura tridimensional de proteínas, ácidos nucleicos (ADN y ARN), moléculas pequeñas y sus complejos.

El modelo emplea una arquitectura Pairformer con 48 bloques, 4 etapas de MSA, tamaño de representación single de 384 y pair de 128, con 10 pasadas de trunk y difusión de coordenadas EDM. Cuenta con 368.174.515 parámetros (unos 368 M) según los metadatos del Hub y ocupa 1,5 GB en el repositorio. Su relevancia radica en ser una reproducción abierta de las capacidades de AlphaFold3 para predicción de complejos biomoleculares, con variantes derivadas más ligeras (mini, tiny) y con condicionamiento estructural.

La información disponible no incluye longitud de contexto, idiomas soportados ni resultados de benchmarks publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con trunk MSA-conditioned, difusion de coordenadas EDM y cabezas de distograma y confianza |
| Parametros totales | 368.174.515 (segun metadatos del Hub; la model card indica 368.153 M para Base v0.5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors |
| Biblioteca | ofoldx |
| Pipeline | other |
| Tamano del repositorio | 1,5 GB |
| Blocques Pairformer | 48 |
| Etapas MSA | 4 |
| Single Size | 384 |
| Pair Size | 128 |
| Trunk Passes | 10 |
| FLOPs (forward simple) | 2,615 G |
| MACs (forward simple) | 1,304 G |

## Arquitectura y entrenamiento

Protenix-base combina embeddings de átomos y tokens con un trunk Pairformer condicionado por MSA y con reciclado (recycled), seguido de un módulo de difusión de coordenadas EDM y cabezas de distograma y confianza. La variante base v0.5 consta de 48 bloques Pairformer, 4 etapas de MSA, representaciones single de dimensión 384 y pair de 128, y 10 pasadas de trunk. Las estimaciones de FLOPs (2,615 G) y MACs (1,304 G) corresponden a un forward simple sobre una entrada sintética pequeña, medida con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

La model card indica que tanto los checkpoints v1.0 como Protenix-v2 soportan plantillas estructurales alineadas, y que existen variantes con condicionamiento estructural y con restricciones (constraint) para incorporar evidencia estructural adicional. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Predicción de estructura «all-atom» de proteínas, ácidos nucleicos (ADN y ARN), moléculas pequeñas y complejos entre ellos.
- Modelado de complejos biomoleculares multi-componente.
- Soporte de plantillas estructurales alineadas en v1.0 y Protenix-v2.
- Variantes con condicionamiento estructural y con restricciones (constraint) para incorporar evidencia adicional.
- Estimación de confianza mediante cabezas de confianza y distograma.
- Difusión de coordenadas EDM para generación de estructuras.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo: es un modelo especializado en estructura biomolecular, no un LLM.

## Casos de uso

- Predicción de estructura de proteínas individuales: el modelo genera coordenadas atómicas de la proteína a partir de su secuencia, adecuado para estudios estructurales previos a experimentación.
- Modelado de complejos proteína-ligando: al soportar moléculas pequeñas, permite predecir la posesión de ligandos en bolsillos de unión, relevante en descubrimiento de fármacos.
- Predicción de interacciones proteína-ADN y proteína-ARN: útil para analizar sitios de unión a ácidos nucleicos en regulación génica.
- Análisis de complejos multi-cadena: la arquitectura condicionada por MSA y el trunk Pairformer permiten modelar interacciones entre varias cadenas, útil en biología estructural de complejos.
- Integración de evidencia estructural previa: las variantes con condicionamiento estructural y con restricciones permiten incorporar plantillas o restricciones conocidas para refinar predicciones.
- Uso como referencia en pipelines de investigación de reproducción de AlphaFold3: al ser una implementación abierta (no oficial), sirve para validar y comparar métodos de predicción estructural en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de métricas (por ejemplo, lDDT, RMSD, MMLU o HumanEval, que además no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (1,5 GB) y los 368 M de parámetros sugieren que el checkpoint en safetensors ocupa ese orden de magnitud, pero no se documenta el pico de VRAM de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende de los requisitos de memoria y del tiempo de ejecución del pipeline de difusión.
- Opciones de despliegue: la model card hace referencia a la biblioteca `ofoldx` (repositorio OFoldX en GitHub); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se reportan estimaciones de FLOPs (2,615 G) y MACs (1,304 G) para un forward sobre una entrada sintética pequeña.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/protenix-base | 368,17 M | no disponible | agpl-3.0 | Hugging Face (oteam) |
| oteam/protenix (v1.0) | 368,58 M | no disponible | agpl-3.0 | Hugging Face (oteam) |
| oteam/protenix-mini | 134,13 M | no disponible | agpl-3.0 | Hugging Face (oteam) |
| oteam/protenix-tiny | 109,57 M | no disponible | agpl-3.0 | Hugging Face (oteam) |
| Protenix-v2 | 464,56 M | no disponible | propietaria (no open source) | Requiere pesos del titular |

Los modelos comparables de otras familias (por ejemplo, reproducciones de AlphaFold3 de terceros) no están documentados en la información disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: implica obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de derivados; conviene revisar las condiciones antes de integrarlo en productos.
- Es una implementación no oficial: la model card advierte explícitamente de que el equipo que publicó Protenix no escribió esta model card, sino el equipo OFoldX.
- Protenix-v2 no está liberado bajo licencia open source: sus pesos son propietarios y confidenciales del titular de derechos; el proyecto OFoldX no los aloja ni redistribuye.
- Riesgo de alucinación estructural: como modelo generativo por difusión de coordenadas, las predicciones pueden no corresponder a estructuras biológicamente válidas; no se documentan métricas de validación en la información disponible.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Longitud de contexto y límites de tamaño de entrada: no disponibles.
- Datos de entrenamiento (tokens, composición, RLHF/DPO): no disponibles, lo que dificulta evaluar sesgos y cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/protenix-base
- Codigo (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio oficial (ByteDance): https://github.com/bytedance/Protenix
- Paper Protenix: https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
- Variantes: https://huggingface.co/oteam/protenix, https://huggingface.co/oteam/protenix-20250630, https://huggingface.co/oteam/protenix-v0.5, https://huggingface.co/oteam/protenix-constraint, https://huggingface.co/oteam/protenix-mini, https://huggingface.co/oteam/protenix-tiny, https://huggingface.co/oteam/protenix-mini-esm, https://huggingface.co/oteam/protenix-mini-ism, https://huggingface.co/oteam/protenix-mini-tmpl
