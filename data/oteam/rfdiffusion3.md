# oteam/rfdiffusion3

## Resumen

RFdiffusion3 es un modelo de difusión todo-atomo para el diseño de novo de estructuras y secuencias biomoleculares, desarrollado originalmente por el grupo de David Baker y publicado en Science en 2026. La versión distribuida en `oteam/rfdiffusion3` es una implementación no oficial a cargo del proyecto OFoldX, que empaqueta el checkpoint `rfd3_latest.ckpt` (168,086 M de parámetros, unos 168 millones) en formato safetensors y lo integra en su librería `ofoldx`.

El modelo resuelve la generación conjunta de coordenadas atómicas y secuencias para proteínas, ARN, ADN, ligandos y sistemas mixtos, incluyendo andamiaje de motivos funcionales (motif scaffolding), guías no indexadas, simetría de grupo puntual, condicionamiento de enlaces covalentes y difusión parcial. Su relevancia actual radica en que amplía el diseño biomolecular más allá de las proteínas puras a sistemas multimoleculares, con un tamaño compacto que permite inferencia en GPU de consumo razonablemente capaces.

No es un modelo de lenguaje: no tiene ventana de contexto en tokens ni idiomas soportados, y su pipeline en Hugging Face es `other`. Esta ficha adapta las secciones estándar a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de difusión todo-atomo: feature initializer atómico y por tokens, Pairformer (2 bloques), denoiser Pairformer (2 bloques), Diffusion Transformer (18 bloques), encoder atómico (3 bloques) y decoder atómico (3 bloques) |
| Parametros totales | 168.086.138 (unos 168 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión estructural, no de lenguaje) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo biomolecular, no lingüistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (`rfd3_latest.ckpt` empaquetado), repo de 0,7 GB |

Detalles de la especificación del autor: dimensión single 384, pair 128, atom 128, atom pair 16, 200 niveles de ruido (EDM), 0,695 GFLOPs y 0,347 GMACs por forward en la entrada sintética pequeña por defecto.

## Arquitectura y entrenamiento

RFdiffusion3 combina un inicializador de características por átomo y por token con una red de difusión todo-atomo compacta. Emplea atención local con sesgo de pares dispersa (sparse pair-biased local attention), muestreo por difusión inversa al estilo EDM/AF3, controles de motivos y de difusión parcial, proyección de simetría y classifier-free guidance opcional. La arquitectura suma 2 bloques Pairformer, 2 bloques denoiser Pairformer, 18 bloques Diffusion Transformer y 3 bloques de encoder y decoder atómicos, con 168 M de parámetros totales.

El entrenamiento usa un marco de difusión EDM sobre átomos explícitos con pérdidas MSE ponderada en coordenadas y smooth lDDT. Los datos de entrenamiento incluyen estructuras del PDB depositadas hasta diciembre de 2024 (aproximadamente 6,95 millones de ejemplos), complementadas con destilación de AlphaFold2 en monómeros (7,60 M), destilación interdominio (585 k), destilación de complejos de ADN (38,3 k), interfaces proteína-ADN (27,1 k), estructuras de ADN libre (16,4 k) y estructuras de ARN predichas con RoseTTAFold3. Se entrenó en 16 NVIDIA H200 con AdamW (learning rate 1,8e-3, EMA 0,999) durante unos 7 días.

## Capacidades

- Diseño de estructura y secuencia todo-atomo para proteínas, ARN, ADN, ligandos, sistemas atomizados y mixtos.
- Andamiaje de motivos (motif scaffolding) y guías no indexadas (unindexed guideposts).
- Simetría de grupo puntual y proyección de simetría.
- Condicionamiento de enlaces covalentes.
- Codificación posicional para cadenas cíclicas.
- Difusión parcial (partial diffusion) y controles de placement de motivos y receptores.
- Guía opcional por classifier-free guidance.
- Parseo de cadenas contig (`from_contig_string`) y uso directo de `RfDiffusion3Placements`.

## Casos de uso

- Diseño de proteínas de novo con plegamiento especificado: se construye el prompt con la cadena deseada (`polymer_sequence`) y el pipeline devuelve candidatos; el tamaño de 168 M parámetros hace viable generar múltiples diseños por lote en una sola GPU.
- Andamiaje de motivos funcionales: a partir de una hélice o sitio catalítico se generan proteínas que lo presentan en la geometría adecuada, usando los controles de motivos y de difusión parcial del modelo.
- Diseño de complejos proteína-ADN o proteína-ARN: el soporte de sistemas mixtos y de condicionamiento de enlaces covalentes permite modelar interfaces nucleicas y colocaciones guiadas.
- Diseño con ligandos pequeños: el modelo trata ligandos y sistemas mixtos de forma todo-atomo, útil para generar bolsas y entornos de unión.
- Diseño simétrico de ensamblajes (por ejemplo, homo-oligómeros con simetría C3, D2): la proyección de grupo puntual garantiza consistencia entre subunidades.
- Exploración por difusión parcial: partir de una estructura existente y rediseñar regiones sin fijar la totalidad, útil para optimizar termoestabilidad o eliminar regiones problemáticas manteniendo el resto.
- Pipelines de búsqueda con docking o evaluación AlphaFold/RoseTTAFold3: el modelo se usa como generador upstream y el resultado se filtra con predictores de estructura para seleccionar candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La información del autor incluye únicamente estimaciones de coste computacional (0,695 GFLOPs y 0,347 GMACs por forward en una entrada sintética pequeña).

## Requisitos de hardware

- No se han publicado cotas de VRAM por cuantización; con 168 M de parámetros y 0,7 GB de pesos en fp32, el checkpoint cabe ampliamente en GPUs de 8 GB, y probablemente en GPUs de consumo de 4-6 GB, aunque esto no está confirmado por el autor.
- GPU recomendadas por el autor para entrenamiento: 16 NVIDIA H200. Para inferencia, el tamaño compacto lo hace razonablemente apto para RTX 4090, RTX 3090 o A100 sin particionar.
- Despliegue: la librería oficial en este repo es `ofoldx` (`pip install ofoldx`), que ofrece un pipeline `ofoldx.pipeline("design", model="oteam/rfdiffusion3")`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| RFdiffusion3 (`oteam/rfdiffusion3`) | 168 M | Todo-atomo (proteínas, ARN, ADN, ligandos, mixtos) | AGPL-3.0 | Hugging Face (implementación no oficial OFoldX) |
| RFdiffusion (original) | No disponible en la informacion | Principalmente proteínas y complejos proteicos | No disponible en la informacion | Repositorios originales del grupo Baker |
| AlphaFold3 | No disponible en la informacion | Predicción de estructuras, no diseño | No disponible en la informacion | No disponible como pesos abiertos en la informacion proporcionada |

La comparación con modelos de diseño de proteínas concretos no puede completarse con la información proporcionada; el modelo más directamente comparable es la versión oficial de RFdiffusion3 publicada por el equipo Baker en RosettaCommons/Foundry, que difiere de esta implementación en detalles de empaquetado y API, no en los pesos.

## Limitaciones y advertencias

- Modelo no oficial: el equipo Baker no escribió esta model card ni necesariamente valida esta implementación; la fuente de verdad es RosettaCommons/Foundry.
- Licencia AGPL-3.0: cualquier uso comercial o redistribución de servicios derivados debe cumplir las obligaciones copyleft del AGPL; evaluar con asesoría legal antes de llevar a producción.
- Es un modelo de difusión estructural, no un LLM: no tiene capacidades de razonamiento textual, chat, tool calling ni multilingüismo.
- Sesgos de datos: entrenado con estructuras del PDB hasta diciembre de 2024; sesgos de composición del PDB (proteínas solubles sobreexpresadas, sesgo de cristalización) afectarán a los diseños generados.
- Riesgo de diseños inválidos o no plegables: los candidatos deberían filtrarse con predictores de estructura y métricas de diseño; no se han publicado benchmarks de validación en esta ficha.
- Las cuantizaciones no están documentadas; no se garantiza comportamiento correcto fuera de fp32 sin validación propia.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: poca madurez de comunidad y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/rfdiffusion3
- Paper: https://doi.org/10.1126/science.aeh2982
- Repositorio oficial (RosettaCommons/Foundry): https://github.com/RosettaCommons/Foundry
- Código OFoldX del modelo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion3
- Proyecto OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Sitio OFoldX: https://ofoldx.valtech.ai/
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
