# oteam/protenix-constraint

## Resumen

Protenix-constraint es una variante del modelo Protenix v0.5, un predictor de estructura biomolecular de todos los atomos (proteinas, acidos nucleicos, moleculas pequenas y sus complejos) desarrollado originalmente por el equipo ByteDance AML AI4Science Team. Esta implementacion no oficial es mantenida por el equipo OFoldX y publicada en Hugging Face bajo el identificador `oteam/protenix-constraint`.

La caracteristica diferencial de esta variante es la condicionacion por restricciones (constraint conditioning), que permite incorporar evidencia estructural adicional (restricciones experimentales, contactos conocidos, distancias) durante la prediccion. Comparte la arquitectura base de Protenix v0.5: 48 bloques Pairformer, 4 etapas de MSA, tamano single de 384 y pair de 128, con 10 pasadas de trunk, lo que resulta en 368,39 millones de parametros (368.369 M segun la tabla de variantes).

Esta basada en el trabajo de reproduccion de AlphaFold3 (Protenix) y su relevancia actual radica en ofrecer una implementacion abierta de prediccion estructural de biomoleculas con soporte para restricciones externas, algo relevante en flujos de validacion experimental y diseno de moleculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer-based all-atom biomolecular structure predictor (trunk con 48 bloques Pairformer, 4 etapas MSA, EDM coordinate diffusion, cabezas distogram y confidence) |
| Parametros totales | 368.369 M (metadatos del Hub: 368.390.195) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (tamano del repo: 1,5 GB) |

## Arquitectura y entrenamiento

Protenix-constraint emplea una arquitectura Pairformer de prediccion de estructura de todos los atomos. Combina embeddings de atomos y tokens con un trunk Pairformer con reciclado condicionado por MSA, difusion coordinada EDM (EDM coordinate diffusion) y cabezas de distogram y confianza. La variante de restricciones corrige la arquitectura base v0.5 anadiendo condicionacion por restricciones estructurales. Sus dimensiones internas son 384 (single size) y 128 (pair size), con 48 bloques Pairformer, 4 etapas de MSA y 10 pasadas de trunk.

La model card no detalla los datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF/DPO), por lo que estos datos no estan disponibles. El modelo es una implementacion no oficial de Protenix descrito en el articulo de ByteDance AML AI4Science Team; el equipo original no redacto esta model card. Protenix-v1 y Protenix-v2, y las variantes v1.0, tambien soportan plantillas estructurales alineadas, mientras que las variantes condicionadas por estructura y por restricciones aportan evidencia estructural adicional. No se dispone de informacion sobre cuantizacion, datos de entrenamiento ni innovaciones adicionales especificas de esta variante.

## Capacidades

- Prediccion de estructura atomica de proteinas, acidos nucleicos (RNA, DNA), moleculas pequenas y sus complejos.
- Condicionacion por restricciones (constraint conditioning) para incorporar evidencia estructural adicional en la prediccion.
- Prediccion de distogramas y estimacion de confianza mediante cabezas dedicadas.
- Modelado de complejos biomoleculares de multiples componentes.
- Salida de estructura en formato de todos los atomos.
- No se documentan capacidades de lenguaje natural, codigo, tool calling ni agentes, propias de modelos de lenguaje; la model card no dispone de datos sobre idiomas.

## Casos de uso

- Validacion de restricciones experimentales: el modelo puede incorporar restricciones derivadas de experimentos (por ejemplo, contactos o distancias) para refinar la prediccion de la estructura de una proteina y contrastar hipotesis estructurales.
- Prediccion de complejos multifuncionales proteina-proteina: el modelo predice estructuras de complejos de todos los atomos, util para estudiar interacciones con evidencia estructural parcial como restricciones.
- Modelado de complejos proteina-ADN/RNA: permite predecir estructuras de acidos nucleicos y sus complejos, con la ventaja de poder condicionar la prediccion con restricciones conocidas.
- Diseno de moleculas pequenas en contexto de complejo: la prediccion de todos los atomos permite incorporar ligandos y moleculas pequenas junto a proteinas, util para cribado estructural.
- Analisis de mutantes con contacto conocido: si se conoce un contacto estructural que debe conservarse, la condicionacion por restricciones permite generar estructuras coherentes con esa evidencia.
- Integracion en pipelines de investigacion estructural: mediante la libreria `ofoldx` el modelo puede ejecutarse en flujos automaticos de prediccion y comparacion de estructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card indica la libreria `ofoldx` (codigo en `ofoldx.models.protenix`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, por lo que no estan disponibles para este modelo.
- Latencia y throughput: no disponibles. La especificacion de arquitectura reporta 2,615 GFLOPs y 1,304 GMACs para un forward simple de la variante base v0.5, medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`; para la variante constraint figuran como no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/dimensiones | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| oteam/protenix-constraint (v0.5) | 368,37 M | 48 bloques Pairformer, single 384, pair 128 | Pairformer + EDM diffusion con constraint conditioning | agpl-3.0 | Variante con restricciones |
| oteam/protenix (v1.0 base) | 368,579 M | 48 bloques, single 384, pair 128 | Pairformer + EDM diffusion | agpl-3.0 | Predictor base v1.0 |
| oteam/protenix-base (v0.5) | 368,153 M | 48 bloques, single 384, pair 128 | Pairformer + EDM diffusion | agpl-3.0 | Base v0.5 sin restricciones |
| oteam/protenix-mini | 134,132 M | 16 bloques, single 384, pair 128 | Pairformer + EDM diffusion compacto | agpl-3.0 | Version mini v0.5 |
| oteam/protenix-mini-tmpl | 134,242 M | 16 bloques, single 384, pair 128 | Pairformer + EDM diffusion con estructura condicionada | agpl-3.0 | Variante con condicionamiento estructural |
| AlphaFold3 (propietario) | no disponible | no disponible | no disponible | no disponible | Referencia original de la reproduccion |

Datos extraidos de la model card y de la informacion disponible. No se dispone de resultados de rendimiento cuantitativos para la comparativa.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica que es una implementacion no oficial de Protenix; el equipo que publico el modelo original no redacto la model card.
- Licencia AGPL-3.0: implica obligaciones de copyleft en caso de distribucion o uso en servicio de red; evaluar implicaciones antes de uso comercial.
- La model card no proporciona datos de entrenamiento, composicion del dataset ni metricas (benchmarks), por lo que el rendimiento real de esta variante no esta documentado.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion ni limitaciones de idioma (no aplica o no disponible en la informacion).
- La variante Protenix v2 requiere pesos propietarios que no se redistribuyen; esta advertencia es relevante si se planea migrar de la variante v0.5 constraint a v2.
- Para uso en produccion, la ausencia de resultados publicados de benchmarks y de requisitos de hardware documentados obliga a realizar una validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/protenix-constraint
- Codigo (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio oficial Protenix: https://github.com/bytedance/Protenix
- Paper Protenix: https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini (arXiv:2507.11839): https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
