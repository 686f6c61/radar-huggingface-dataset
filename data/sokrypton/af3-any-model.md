# sokrypton/af3-any-model

## Resumen

`sokrypton/af3-any-model` es un repositorio de pesos derivados que reúne en un único paquete siete modelos con arquitectura AlphaFold 3 (más AlphaFold 2, Helico, RFD4-Proteina y ESM3 Small Open como utilidades auxiliares), convertidos desde sus checkpoints originales en PyTorch al formato de parámetros JAX/Haiku de AlphaFold 3. El objetivo es permitir que un mismo código base ejecute todos ellos a partir del mismo JSON de entrada, evitando la fragmentación de frameworks entre los distintos proyectos de predicción de estructura de proteínas.

Lo publica el usuario `sokrypton` (conocido en la comunidad por herramientas de plegamiento como ColabFold) y el código asociado vive en la rama `af3-any-model` del repositorio `sokrypton/alphafold3`. No es un modelo entrenado por el autor: son obras derivadas que conservan la licencia y la autoría original de cada checkpoint (Apache-2.0, MIT, BSD-3-Clause, CC BY 4.0 y una licencia comunitaria específica para OpenDDE-v2).

El repositorio ocupa 131,2 GB y no incluye los parámetros propios de AlphaFold 3, que Google DeepMind distribuye únicamente bajo solicitud directa. Su relevancia actual radica en que ofrece una vía homogénea para comparar y desplegar varios predictores de estructura proteica de última generación bajo una única interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia AlphaFold 3 (JAX/Haiku), con variantes AlphaFold 2, Helico (Protenix v1 sin alineamientos) y RFD4-Proteina; ESM3 Small Open como extractor de embeddings |
| Parametros totales | No disponible (no se publica el recuento por modelo; el repo completo ocupa 131,2 GB) |
| Parametros activos | No disponible (no son modelos MoE) |
| Longitud de contexto | No disponible (no aplica: entrada basada en secuencia, MSA y/o mapa de contactos, no en tokens de texto) |
| Tipos de cuantizacion | Pesos en float32 y bf16 según publicación; ESM3 dispone además de variante int8 (`lm/esm3.int8.bin.zst`, cuatro proyecciones por bloque en int8) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | `see-per-model-licences`: Apache-2.0 (OpenFold3, IntelliFold-v2, OpenDDE, Protenix-v2, chai-1, Helico), MIT (Boltz-2, ESM3 Small Open), BSD-3-Clause (RoseTTAFold3, RFD4-Proteina), CC BY 4.0 (AlphaFold 2), licencia comunitaria OpenDDE-v2 |
| Formato de pesos | `.bin.zst` (parámetros comprimidos con zstd) acompañados de `.shapes.json` (árbol de parámetros y registro del conversor) |

## Arquitectura y entrenamiento

Los siete modelos principales comparten la arquitectura AlphaFold 3: un módulo de entrada que construye representaciones de pares de residuos y de tokens individuales a partir de secuencia, MSA y, cuando aplica, ligandos, iones y ácidos nucleicos, seguido de un trunk de atención con actualizaciones iterativas de pares y tokens, y un módulo de difusión que genera coordenadas atómicas. Cada checkpoint fue entrenado por sus autores originales (AlQuraishi Lab, IntelligenAI, Aureka Research, Wohlwend et al., ByteDance, Institute for Protein Design y Chai Discovery); este repositorio no aporta entrenamiento nuevo, sino una conversión de framework.

La conversión no es mecánica: los alfabetos de residuos difieren entre codebases y también las convenciones de filas y columnas de las proyecciones de pares, y un error en cualquiera de las dos produce fallos silenciosos. Los detalles de cada port están documentados en `OF3_AF3_PORTING_NOTES.md` y `docs/ported_models.md`. Cada blob incluye un manifiesto de formas que permite cargar los parámetros sin invocar `jax.eval_shape` y que enumera explícitamente cualquier parámetro no cubierto por la conversión; según el autor, las siete conversiones cubren todos los parámetros que exige el grafo.

Dos variantes requieren atención especial. `helico` es Protenix v1 entrenado sin alineamientos y condicionado por un mapa de contactos por par de tokens (desconocido, sin contacto o contacto), por lo que debe plegarse con mapa de contactos y no con MSA. `chai-1` necesita además `std_conformers.npz` y embeddings de tokens ESM2, que constituyen la mayor parte de su flujo de características; sin ellos el modelo se comporta de forma distinta. `protenix2` se convirtió desde un espejo comunitario del lanzamiento de ByteDance porque el CDN oficial no era accesible, verificando el SHA256 contra la copia del CDN mientras esta aún resolvía.

## Capacidades

- Predicción de estructura tridimensional de proteínas a partir de una secuencia, con salida de coordenadas atómicas y métricas de confianza (pLDDT).
- Modelado de complejos multiméricos: AlphaFold 2 multimer v3, OpenFold3, Protenix-v2, Boltz-2, chai-1 y RoseTTAFold3 soportan ensamblajes de varias cadenas.
- Plegamiento condicionado por mapa de contactos en Helico, sin necesidad de MSA.
- Modelado de interacciones con ligandos, iones y ácidos nucleicos en las variantes con arquitectura AlphaFold 3 completa.
- Generación de embeddings por residuo a partir de secuencia y coordenadas opcionales mediante ESM3 Small Open (`lm/esm3.*`), consumible por `colabfold-cuda` a través de `cf-plm`.
- Diseño de proteínas con RFD4-Proteina (`rfd4p/rfd4p.*`), que no se ejecuta desde esta librería sino que se lee desde `colabfold-cuda`.
- Ejecución unificada: un mismo JSON de entrada y el parámetro `--model` seleccionan cualquiera de los siete modelos AlphaFold 3.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe: no es un modelo de lenguaje.

## Casos de uso

- Validación cruzada de predicciones estructurales: ejecutar los siete modelos sobre la misma secuencia y comparar CA-RMSD y pLDDT permite estimar la incertidumbre del ensemble sin cambiar de pipeline ni de formato de entrada.
- Plegamiento de proteínas de novo en investigación académica: con una sola secuencia y `--norun_data_pipeline`, modelos como Boltz-2 o Protenix-v2 alcanzan resoluciones sub-ångström en proteínas pequeñas (0,52 Å y 0,67 Å de CA-RMSD en 6MRR), adecuadas para priorizar candidatos antes de cristalografía.
- Modelado de complejos proteína-ligando en descubrimiento de fármacos: las variantes con arquitectura AlphaFold 3 completa procesan ligandos e iones en el mismo JSON de entrada, lo que permite cribar interacciones antes de pasar a dinámica molecular.
- Predicción de estructuras multiméricas: AlphaFold 2 multimer v3 y las variantes AlphaFold 3 permiten modelar interfaces de complejos, útil para estudiar sitios de unión y efectos de mutaciones en interfaz.
- Plegamiento en entornos sin MSA: Helico, al condicionarse por mapa de contactos en lugar de alineamientos, es adecuado para genomas poco anotados o secuencias huérfanas donde construir un MSA fiable es costoso.
- Extracción de características para modelos downstream: ESM3 Small Open en formato int8 genera embeddings por residuo que alimentan clasificadores de función, predicción de variantes o modelos de anotación.
- Diseño de proteínas con RFD4-Proteina: aunque no se ejecuta desde esta librería, los pesos reempaquetados permiten usar `colabfold-cuda` para generar candidatos de diseño estructural.
- Reproducibilidad de publicaciones: al fijar conversor y fecha en cada `.shapes.json`, se puede auditar qué versión exacta de pesos produjo un resultado.

## Benchmarks y rendimiento

Prueba de cordura publicada por el autor: plegamiento de 6MRR (proteína diseñada de novo de 68 residuos) desde una única secuencia, con 3 reciclados y 1 muestra, evaluado contra la estructura cristalográfica.

| Modelo | CA-RMSD | pLDDT |
|---|---|---|
| boltz2 | 0,52 Å | 96,8 |
| protenix2 | 0,67 Å | 84,8 |
| rosettafold3 | 0,99 Å | 81,5 |
| opendde | 1,59 Å | 92,0 |
| intellifold2 | 1,63 Å | 85,5 |
| openfold3 | 1,74 Å | 78,6 |
| chai1 | 1,75 Å | 84,5 |
| AlphaFold 3 (referencia) | 0,61 Å | no disponible |

No se han publicado resultados de benchmarks adicionales (CASP, CAMEO, métricas sobre PDB) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 131,2 GB, pero cada modelo se descarga por separado en el primer uso, por lo que el requisito real depende del checkpoint seleccionado y del tamaño de la estructura a plegar.
- GPU recomendadas: no se especifican en la información disponible. Por la naturaleza JAX/Haiku de AlphaFold 3 y el tamaño de los checkpoints, el rango esperable es de GPU de datacenter (A100, H100) para los modelos completos; no hay confirmación en la documentación proporcionada.
- Cabe en GPU de consumo: no disponible. No se indica si alguna de las variantes (por ejemplo ESM3 Small Open en int8) cabe en RTX 4090 o similares.
- Opciones de despliegue: el repositorio está pensado para ejecutarse con `run_alphafold.py` del proyecto `sokrypton/alphafold3` (rama `af3-any-model`), con descarga automática de pesos en el primer uso. ESM3 y RFD4-Proteina se leen desde `colabfold-cuda` (`cf-plm` y el lector correspondiente). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Licencia | Disponibilidad | CA-RMSD en 6MRR | pLDDT en 6MRR |
|---|---|---|---|---|---|
| Boltz-2 (incluido aquí) | AlphaFold 3 | MIT | Pesos abiertos | 0,52 Å | 96,8 |
| Protenix-v2 (incluido aquí) | AlphaFold 3 | Apache-2.0 | Pesos abiertos | 0,67 Å | 84,8 |
| OpenFold3 (incluido aquí) | AlphaFold 3 | Apache-2.0 | Pesos abiertos | 1,74 Å | 78,6 |
| AlphaFold 3 (Google DeepMind) | AlphaFold 3 | Solicitud directa | Pesos no redistribuibles | 0,61 Å | no disponible |
| AlphaFold 2 (Google DeepMind) | AlphaFold 2 | CC BY 4.0 | Pesos abiertos | no disponible | no disponible |

La comparativa relevante no es frente a modelos de lenguaje, sino frente a los propios proyectos originales: este repositorio no mejora las métricas de ninguno de ellos, sino que unifica el formato de carga. La ventaja diferencial es operativa (una sola base de código y un solo JSON de entrada para siete predictores), no de precisión.

## Limitaciones y advertencias

- No incluye los parámetros de AlphaFold 3: Google DeepMind exige solicitarlos directamente y el usuario debe apuntar `--model_dir` a su propia copia.
- Licencias heterogéneas: cada modelo conserva la suya. OpenDDE-v2 usa una licencia comunitaria que exige notificación previa a Aureka Research para ofrecer el modelo como servicio a terceros; es imprescindible revisar `opendde/LICENSE-OpenDDE-v2.md` y `opendde/NOTICE-opendde_v2.md` antes de un uso comercial.
- Son obras derivadas: la conversión de framework no altera la autoría ni los términos originales; cualquier uso debe citar a los autores del modelo correspondiente.
- Riesgo de fallo silencioso en la conversión: los alfabetos de residuos y las convenciones de ejes de las proyecciones de pares difieren entre codebases, y un desajuste no produce error explícito. El manifiesto `.shapes.json` mitiga el problema, pero no lo elimina.
- `chai-1` depende de embeddings ESM2 (`--esm_embeddings`) y de `std_conformers.npz`; sin ellos el comportamiento del modelo cambia.
- `helico` no acepta MSA: debe plegarse con un mapa de contactos por par de tokens.
- `protenix2` se convirtió desde un espejo comunitario, no desde el CDN oficial de ByteDance; el SHA256 se verificó contra el CDN mientras este resolvía, pero la procedencia no es la fuente primaria.
- `rfd4p` y `lm/esm3` no se ejecutan desde esta librería, sino desde `colabfold-cuda`; no deben considerarse funcionales dentro de `run_alphafold.py`.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No hay información sobre sesgos, cobertura de idiomas ni alucinación porque el modelo no procesa texto; los riesgos son de precisión estructural y de generalización a dianas fuera de la distribución de entrenamiento de cada checkpoint original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sokrypton/af3-any-model
- Código (rama `af3-any-model`): https://github.com/sokrypton/alphafold3/tree/af3-any-model
- OpenFold3: https://github.com/aqlaboratory/openfold3
- IntelliFold-v2: https://huggingface.co/intelligenAI/intellifold
- OpenDDE: https://huggingface.co/aurekaresearch/OpenDDE
- Boltz-2: https://github.com/jwohlwend/boltz
- Protenix-v2: https://github.com/bytedance/Protenix
- RoseTTAFold3: https://files.ipd.uw.edu/pub/rf3/
- chai-1: https://github.com/chaidiscovery/chai-lab
- Helico: https://github.com/Open-Athena/helico
- AlphaFold 2: https://github.com/google-deepmind/alphafold
- RFD4-Proteina: https://huggingface.co/nvidia/RFD4-Proteina
- ESM3 Small Open: https://huggingface.co/biohub/esm3-sm-open-v1
