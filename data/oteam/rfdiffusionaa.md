# oteam/rfdiffusionaa

## Resumen

RFdiffusion All-Atom es un modelo de difusion preentrenado para el diseno de novo de proteinas y complejos biomoleculares con todos los atomos. Lo desarrolla el equipo de David Baker (Rohith Krishna, Jue Wang, Woody Ahern y colaboradores) en la Universidad de Washington, y esta ficha corresponde a la publicacion no oficial del equipo OFoldX en el Hub.

El modelo resuelve el problem de disenar estructuras proteicas condicionadas a motivos, ligandos pequenos, metales y modificaciones covalentes, generando simultaneamente coordenadas atomicas y secuencia. Se construye sobre el tronco de RoseTTAFold All-Atom (tres pistas: MSA latente, MSA extra y pares) y anade un objetivo de difusion DDPM sobre coordenadas atratomicas y torsion.

Es relevante ahora porque habilita diseno de proteinas "todo-atomo" para aplicaciones de biologia sintetica y descubrimiento de farmacos, un paso mas alla de los modelos de solo backbone como RFdiffusion original. El checkpoint publicado tiene 82.951.557 parametros y un esquema de 32 bloques principales mas 4 de extra y 4 de refinamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoseTTAFold All-Atom (tronco de tres pistas) con difusion DDPM todo-atomo |
| Parametros totales | 82.951.557 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de recorte de entrenamiento: 256 residuos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tamano del repositorio: 0.3 GB) |

Detalle arquitectonico adicional del modelo card: 4 bloques extra, 32 bloques principales, 4 bloques de refinamiento, MSA width 256, extra-MSA width 64, pair width 192, template width 64 y 36 atom slots. FLOPs estimados en un forward: 0.457 G; MACs: 0.226 G (sobre el input sintetico pequeno del ejemplo).

## Arquitectura y entrenamiento

RFdiffusion All-Atom combina un tronco RoseTTAFold All-Atom de tres pistas (representaciones MSA latente, MSA extra y pares) con una pista SE(3) de estructura y torsion por token y un objetivo de difusion sobre todos los atomos. Predice coordenadas atomicas y secuencias para complejos proteina-ligando bajo condicionamiento de motivos y ligandos, con soporte de `motif_mask`, `inpaint_sequence` e `inpaint_structure`.

El modelo se ajusta fino desde los pesos de RoseTTAFold All-Atom (RFAA), preentrenados sobre complejos proteina-biomolecula del PDB (corte 30 de abril de 2020) y moleculas pequenas de Cambridge Structural Database. Para la fase de difusion se uso un 50% de monomeros proteicos del PDB y un 50% de complejos proteina-molecula pequena, eliminando ligandos no resueltos y cadenas de mas de 384 residuos; un 20% de ejemplos fueron incondicionales y un 80% condicionados por motivo. El entrenamiento empleo la perdida DDPM de RFdiffusion (`T = 200`, escalado de coordenadas `0.25`, self-conditioning en el 50% de ejemplos) con `LFrame + w2D L2D`, durante 10 epocas de 25.600 ejemplos, crop de 256, pseudo-batch de 48 y tasa de aprendizaje `5e-4`.

## Capacidades

- Generacion de coordenadas atomicas y secuencia para proteinas y complejos proteina-molecula pequena.
- Diseno de novo condicionado por motivos estructurales (`motif_mask`).
- Condicionamiento por ligandos pequenos, metales y modificaciones covalentes.
- Inpainting de secuencia (`inpaint_sequence`) y de estructura (`inpaint_structure`).
- Generacion de multiples candidatos por ejecucion (`num_candidates`) con control de semilla.
- Puntuacion estructural de los candidatos (por ejemplo `mean_plddt` en las salidas del pipeline).
- No soporta tool calling, agentes, capacidades conversacionales ni multimodalidad de texto: es un modelo generativo especializado en biologia estructural.

## Casos de uso

- Diseno de novo de proteinas con motivo estructural fijo: fijando el motivo mediante `motif_mask` se pueden generar esqueletos que preservan un sitio activo o una interfaz conocida, util para reingenieria de enzimas.
- Diseno de uniones proteina-ligando: el condicionamiento por molecula pequena permite proponer bolsillos y cadenas que envuelvan un ligando concreto, aplicable al descubrimiento de sensores y receptores.
- Ingenieria de sitios de union a metales: el entrenamiento con metales y modificaciones covalentas permite disenar centros coordinantes de zinc u otros cationes en andamios proteicos.
- Generacion de proteinas con potencial aplicacion terapeutica (binders o mimeticos): la generacion conjunta de secuencia y estructura acelera la seleccion de candidatos antes de validacion experimental.
- Diseno de proteinas para biologia sintetica: creacion de andamios nuevos para vias metabolicas artificiales o enzimas con cofactor definido.
- Exploracion de quimica inorganica dentro de proteinas: disenar entornos proteicos para catalizar reacciones no naturales apoyandose en la representacion todo-atomo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no reporta metricas como MMLU, HumanEval o similares (no aplicables a este dominio); si cita estimaciones de FLOPs (0.457 G) y MACs (0.226 G) para un forward sobre un input sintetico pequeno, y la salida del pipeline incluye `mean_plddt` por diseno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint pesa unos 0.3 GB en el repositorio, lo que indica que los pesos caben ampliamente en GPUs de consumo, aunque el coste real depende de la difusion (T=200 pasos) y de las especificaciones del pipeline.
- GPU recomendadas: no disponible en la documentacion. Por el tamano (82.95 M de parametros) deberia ejecutarse en GPUs con al menos 8-16 GB (RTX 3080/4090), aunque no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: muy probablemente si (checkpoint de ~0.3 GB), pero sin confirmacion oficial de VRAM pico.
- Opciones de despliegue: la libreria oficial de inferencia es `ofoldx` (`pip install ofoldx`), que expone el pipeline `ofoldx.pipeline("design", model="oteam/rfdiffusionaa")`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion estructural).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/recorte | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RFdiffusion All-Atom (OFoldX, este checkpoint) | 82.95 M | Recorte de 256 residuos en entrenamiento | Difusion todo-atomo con RFAA | AGPL-3.0 (empaquetado OFoldX) | HF: oteam/rfdiffusionaa |
| RFdiffusion (original) | no disponible | no disponible | Difusion de backbone proteico | Licencia original de RosettaCommons (consultar) | GitHub RosettaCommons/RFdiffusion |
| RoseTTAFold All-Atom (RFAA) | no disponible | no disponible | Prediccion de estructura todo-atomo | Licencia de RosettaCommons | GitHub RosettaCommons/RFdiffusion |

Diferencias clave: este checkpoint se distingue de RFdiffusion original por trabajar a nivel todo-atomo y aceptar ligandos, metales y modificaciones covalentes; frente a RFAA (que predice estructura), RFdiffusion All-Atom genera disenos novos. No hay datos de comparativas de rendimiento publicados para tabular.

## Limitaciones y advertencias

- Implementacion no oficial: el model card indica explicitamente que el equipo de RFdiffusion All-Atom no escribio la ficha y que esta version es un empaquetado de OFoldX (`ofoldx`).
- Tamano de carga limitado: el entrenamiento elimino cadenas de mas de 384 residuos, por lo que disenos muy grandes quedan fuera del regimen entrenado.
- Ligandos no resueltos fueron eliminados del set de entrenamiento, lo que puede limitar la generalizacion a ciertas interacciones debiles o mal resueltas.
- Riesgo de alucinacion estructural: como todo modelo generativo de estructuras, los disenos generados requieren validacion experimental (por ejemplo, prediccion con AF2/RFAA y ensayos de laboratorio).
- Licencia AGPL-3.0 para los artefactos OFoldX: uso comercial restringido por copyleft de red; la licencia de los pesos originales de RFdiffusion sigue la politica de RosettaCommons, que debe verificarse a parte.
- Depende de la libreria `ofoldx` y su ecosistema (`ofoldx.pipeline`, `ofoldx.data.molecular`), no de librerias comunes de inferencia de LLM.
- El modelo no es conversacional ni multilingue: no debe evaluarse con criterios de texto.
- Descargas y validacion de la comunidad: 0 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rfdiffusionaa
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusionaa
- Documentacion OFoldX: https://ofoldx.valtech.ai/
- Paper: https://www.science.org/doi/10.1126/science.adl2528 (doi:10.1126/science.adl2528)
- Repositorio oficial RFdiffusion All-Atom: https://github.com/RosettaCommons/RFdiffusion
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
