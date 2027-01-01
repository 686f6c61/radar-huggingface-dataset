# oteam/rfdiffusion-complex-fold-base

## Resumen
`oteam/rfdiffusion-complex-fold-base` es una implementación no oficial de RFdiffusion (versión *fold-conditioned*, complejos) publicada por el equipo OFoldX. Resuelve la generación de *backbones* proteicos condicionada por pliegue (*fold conditioning*) y por especificaciones de colocación para el diseño de complejos proteína-proteína y *binders*. Ahora mismo es relevante porque permite ejecutar en Python, mediante la librería `ofoldx`, un modelo de difusión SE(3)-equivariante originalmente publicado en *Nature* (Watson et al., 2023) sin depender del repositorio oficial en PyTorch de RosettaCommons.

El modelo es un denoiser tipo RoseTTAFold con 32 bloques principales, 4 bloques extra y 4 de refinamiento, con 59,893 M de parámetros (~60,9 M según metadatos del Hub), tamaño de MSA 256, *pair* 128 y 50 pasos de difusión en inferencia. El repositorio ocupa 0,5 GB y los pesos están en `safetensors`. Es un modelo de biología estructural: genera coordenadas de esqueleto (residuos `UNK`), no secuencias, por lo que requiere un modelo posterior como ProteinMPNN para asignar aminoácidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión SE(3)-equivariante sobre marcos de residuo con denoiser estilo RoseTTAFold (32 bloques principales, 4 extra, 4 de refinamiento) |
| Parametros totales | 59,893 M (especificación del autor); 60.895.089 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje); entrenado con estructuras de hasta 384 residuos; MSA de 256 y pares de 128 |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones para este checkpoint) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`) |

## Arquitectura y entrenamiento
RFdiffusion invierte un proceso de difusión sobre marcos de residuo proteicos. El *sampler* combina difusión gaussiana sobre traslaciones de Cα con difusión de rotaciones en IGSO(3), usando actualizaciones estructurales SE(3)-equivariantes. Las condiciones de entrada incluyen secuencia, MSA, pares, plantilla y *timestep*. La arquitectura corresponde a la variante *fold-conditioned*: 32 bloques principales + 4 extra + 4 de refinamiento, MSA de 256 y *pair* de 128; con el modelo pequeño sintético de la API del autor se reportan 0,849 GFLOPs y 0,421 GMACs por *forward*.

El modelo se inicializa desde pesos de predicción de estructura RoseTTAFold y se ajusta para diseño condicional de esqueleto. El entrenamiento del modelo base usa monómeros del PDB (hasta 384 residuos; 20 % incondicional y 80 % *motif scaffolding* contiguo). Las variantes ajustadas añaden motivos de sitio activo enzimático, complejos proteicos con condicionamiento por *hotspots* y condicionamiento por estructura secundaria DSSP y adyacencia de bloques. El proceso de *forward noising* añade ruido gaussiano a coordenadas Cα y movimiento browniano en SO(3) durante T = 200 pasos de entrenamiento, con *self-conditioning* estructural en el 50 % de los ejemplos. La descripción de la función objetivo queda truncada en la model card disponible.

## Capacidades
- Generación *de novo* de *backbones* proteicos condicionada por pliegue (*fold conditioning*) y por especificaciones de colocación (*placements*).
- Diseño de complejos proteína-proteína y de *binders* con condicionamiento por *hotspots*.
- Difusión condicional sobre marcos de residuo con simetría SE(3) e IGSO(3).
- Condicionamiento multimodal de entrada: secuencia, MSA, pares, plantilla y pasos de difusión.
- Generación de coordenadas de esqueleto con residuos `UNK`; requiere un modelo de diseño de secuencia (por ejemplo ProteinMPNN) para asignar aminoácidos.
- Diseño estructural condicionado por estructura secundaria DSSP y adyacencia de bloques (variante compleja con *fold*).
- No es un modelo de lenguaje: no hace *tool calling*, agentes, multimodalidad texto/imagen, ni generación textual.

## Casos de uso
- Diseño de *binders* contra una diana concreta: se especifica la colocación del *binder* sobre el epítopo y el modelo genera *backbones* compatibles; después se asigna secuencia con ProteinMPNN y se valida con AlphaFold-Multimer.
- Diseño de complejos proteína-proteína: condicionando por *hotspots* de interfaz se generan esqueletos de las cadenas del complejo con orientación y distancia compatibles.
- *Scaffolding* de motivos condicionado por pliegue: dado un pliegue objetivo (estructura secundaria DSSP y adyacencia de bloques), se generan *backbones* que lo realizan, útil para ingeniería de enzimas.
- Generación *de novo* de proteínas con topología específica: útil en pipelines de descubrimiento de proteínas artificiales con una topología determinada.
- Prototipado de bibliotecas de candidatos para diseño de proteínas: combinando el modelo con ProteinMPNN y un filtro de predicción de estructura para generar y cribar bibliotecas en un *loop* automatizado.
- Diseño de motivos de sitio activo en enzimas: aunque la variante específica es `active-site`, la versión *fold/complex* sirve para contextualizar el motivo en un pliegue y un complejo.
- Generación de esqueletos para *docking*/modelado didáctico: como fuente de estructuras plausibles para entornos docentes o de evaluación de pipelines.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card reporta solo métricas de coste del modelo (parámetros y FLOPs/MACs), no métricas de calidad de diseño (por ejemplo *designability*, RMSD o TASA).

## Requisitos de hardware
- VRAM estimada para inferencia: con 59,9 M de parámetros (≈240 MB en fp32, ≈120 MB en fp16), el peso en memoria es muy reducido; la VRAM real depende de la longitud de la proteína generada, del tamaño del MSA/pares y del *batch*, no documentados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de modelo, cualquier GPU con ≥4 GB debería poder ejecutarlo en fp16/fp32, pero no se ha publicado una recomendación oficial.
- Cabe en GPU de consumo: por el tamaño del modelo (≈60 M de parámetros) es probable que sí en tarjetas de consumo, aunque el coste dominante será el tamaño del MSA y la longitud del *backbone*; no hay mediciones publicadas.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`), que provee el *pipeline* de diseño y el modelo `ofoldx.models.rfdiffusion`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / longitud | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| oteam/rfdiffusion-complex-fold-base | 59,9 M | Hasta 384 residuos en entrenamiento | AGPL-3.0 | Hugging Face, librería `ofoldx` | Variante *fold-conditioned* de complejos, implementación no oficial |
| RosettaCommons/RFdiffusion (oficial) | no disponible | no disponible | no disponible en la información | GitHub oficial | Repositorio original en PyTorch |
| oteam/rfdiffusion-complex-base | 59,892 M (usado en base/complex) | Igual familia | AGPL-3.0 | Hugging Face | Complejos y *binders* sin *fold conditioning* |
| oteam/rfdiffusion-complex-beta | no disponible | Igual familia | AGPL-3.0 | Hugging Face | *Binders* con mayor diversidad topológica y ricos en lámina beta |

## Limitaciones y advertencias
- Es una implementación **no oficial**; la model card ha sido escrita por el equipo OFoldX y no por los autores originales de RFdiffusion.
- Genera esqueletos con residuos `UNK`: no produce secuencias; requiere ProteinMPNN u otro modelo de diseño de secuencia y una validación estructural posterior.
- Riesgo de esqueletos no plegables (*undesignable*): no hay métricas publicadas en la model card que cuantifiquen la tasa de éxito.
- Longitud de entrenamiento limitada a 384 residuos; generaciones por encima pueden ser menos fiables.
- Entrenado sobre estructuras del PDB: posibles sesgos hacia familias proteicas sobrerrepresentadas en la base de datos.
- Licencia AGPL-3.0: implica obligaciones de copyleft en servicios en red; revisar antes de uso comercial o en productos propietarios.
- No hay cuantizaciones documentadas ni soporte en *runtimes* de inferencia estándar (vLLM, Ollama), lo que restringe el despliegue a entornos Python con `ofoldx`.
- No se documentan idiomas ni capacidades lingüísticas porque el modelo no es de texto.

## Enlaces
- Hugging Face: https://huggingface.co/oteam/rfdiffusion-complex-fold-base
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion
- Repositorio oficial RFdiffusion: https://github.com/RosettaCommons/RFdiffusion
- Paper (Nature): https://doi.org/10.1038/s41586-023-06415-8
- Librería / proyecto OFoldX: https://ofoldx.valtech.ai/
- Variantes relacionadas:
  - https://huggingface.co/oteam/rfdiffusion-base
  - https://huggingface.co/oteam/rfdiffusion-base-epoch8
  - https://huggingface.co/oteam/rfdiffusion-complex-base
  - https://huggingface.co/oteam/rfdiffusion-complex-beta
  - https://huggingface.co/oteam/rfdiffusion-inpaint-seq
  - https://huggingface.co/oteam/rfdiffusion-inpaint-seq-fold
  - https://huggingface.co/oteam/rfdiffusion-active-site
