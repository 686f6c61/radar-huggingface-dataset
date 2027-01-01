# oteam/boltzgen-adherence

## Resumen
BoltzGen (variante adherence, identificada como `oteam/boltzgen-adherence`) es un modelo de diseno de binders biomoleculares (proteinas y peptidos) mediante generacion conjunta de secuencia y estructura, con rediseno opcional de secuencia y evaluacion basada en refolding. La implementacion publicada en el Hub corresponde a OFoldX, una implementacion no oficial del trabajo BoltzGen: Toward Universal Binder Design (Stark et al.), cuyo repositorio oficial es `HannesStark/boltzgen`.

Arquitectonicamente es un modelo de difusion atomico completo con un tronco Pairformer reciclado (64 bloques Pairformer + 4 bloques MSA) que combina caracteristicas de atomos, tokens, MSA, plantillas, contactos, sitio de union y estructura secundaria antes de que un denoiser EDM genere secuencia y coordenadas atomicas de forma conjunta. El modelo cuenta con 482,2 millones de parametros y un tamano de representacion de 384/128.

Su relevancia actual radica en que aborda el diseno de binders con restricciones estructurales y soporta multiples protocolos (protein-anything, peptide-anything, protein-small_molecule, nanobody-anything, antibody-anything y protein-redesign), lo que lo convierte en una pieza versatil para pipelines computacionales de diseno de proteinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion atomica completa con tronco Pairformer (64 bloques Pairformer + 4 bloques MSA) y denoiser EDM (24 bloques token) |
| Parametros totales | 482.212.802 (~482,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de biologia estructural) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (libreria ofoldx) |

## Arquitectura y entrenamiento
BoltzGen es un modelo de difusion atomico completo para diseno de binders biomoleculares. Un Pairformer reciclado combina caracteristicas de atomos, tokens, MSA, plantillas, contactos, sitio de union y estructura secundaria antes de que un denoiser basado en EDM genere de forma conjunta la secuencia y las coordenadas atomicas. El modelo de esta ficha corresponde a la variante "adherence" (generador de estructuras adherence), con un tamano de representacion de 384/128, 64 bloques Pairformer mas 4 bloques MSA en el tronco y 24 bloques token en el denoiser/decoder. Se estiman 3,481 GFLOPs y 1,736 GMACs en una pasada directa para la arquitectura por defecto sobre la entrada sintetica pequena del ejemplo de API.

El entrenamiento se realiza con un objetivo de difusion EDM para el generador de estructura atomica completa y, por separado, se entrena un modelo de inverse folding condicionado a estructura. Los detalles completos de la mezcla de datos de entrenamiento no estan disponibles en la informacion proporcionada (el README se corta en la seccion "Training Data"). Un modelo de inverse folding independiente (BoltzIF o SolubleMPNN segun el protocolo) puede redisenar la secuencia sobre el backbone generado.

## Capacidades
- Generacion conjunta de secuencia y estructura atomica completa para proteinas y peptidos (diseno de binders).
- Protocolos disponibles: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Inverse folding opcional: SolubleMPNN por defecto, BoltzIF para `protein-small_molecule` (seleccionable con `inverse_fold_model`).
- Evaluacion basada en refolding con ranking y seleccion por diversidad de candidatos.
- Generacion de esqueletos (`design_backbones()`) sin evaluacion y rediseno de secuencia (`inverse_fold()`) como operaciones parciales.
- Soporte de RNA y DNA como contexto fijo, aunque no pueden ser segmentos generados.
- No es un modelo de lenguaje: no hay soporte documentado de tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Diseno de binders proteicos contra una diana: leer la estructura objetivo (CIF/PDB) y ejecutar el pipeline con `protocol="protein-anything"`, generando candidatos con puntuaciones de evaluacion y ranking para priorizar experimentos.
- Diseno de peptidos de union: usar `peptide-anything` para generar peptidos con restricciones sobre la estructura del receptor.
- Diseno de nanobodies y anticuerpos: emplear `nanobody-anything` o `antibody-anything` para proponer esqueletos y secuencias candidatas con evaluacion por refolding.
- Diseno de binders frente a moleculas pequenas: protocolo `protein-small_molecule` con rediseno mediante BoltzIF, util en pipelines de descubrimiento de farmacos.
- Rediseno de secuencia sobre un esqueleto existente: `protein-redesign` o `inverse_fold()` para optimizar solubilidad o propiedades de superficie manteniendo la estructura.
- Seleccion y filtrado computacional de candidatos: usar las puntuaciones y la seleccion por diversidad del pipeline completo (`design()`) antes de sintesis experimental.
- Integracion en flujos de biologia estructural computacional: combinar `design_backbones()` con predictores de estructura posteriores para evaluar candidatos generados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio pesa 3,9 GB y el modelo tiene ~482,2 M de parametros; los pesos en precision completa ocupan aproximadamente 2 GB, por lo que la inferencia en FP32/BF16 requiere del orden de 4-8 GB de VRAM (estimacion basada en el tamano de parametros; no confirmada en la informacion).
- No se dispone de GPU recomendadas especificadas por el autor; por tamano, el modelo cabe en GPUs de consumo como RTX 3090/4090 (24 GB), aunque no hay datos confirmados.
- Opciones de despliegue: la libreria `ofoldx` (instalable con `pip install ofoldx`); no se documentan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares
No hay datos comparativos publicados en la informacion disponible. Dentro del propio ecosistema BoltzGen existen las siguientes variantes:

| Variante | Representacion | Tronco | Bloques decoder | Parametros (M) |
|---|---|---|---|---|
| Diverse / Adherence (este modelo) | 384 / 128 | 64 Pairformer + 4 MSA | 24 token | 482,213 |
| Structure-trained small | 384 / 128 | 12 Miniformer + 3 MSA | 8 token | 136,886 |
| Inverse folding (BoltzIF) | 128 / 128 | 6 graph encoder, 30 vecinos | 3 graph decoder | 3,069 |

No se dispone de comparacion con modelos externos (por ejemplo, RFdiffusion o ProteinMPNN) en la informacion proporcionada.

## Limitaciones y advertencias
- Implementacion no oficial: el equipo de BoltzGen no escribio esta model card ni respalda oficialmente esta version; el repositorio oficial es `HannesStark/boltzgen`.
- Licencia AGPL-3.0: implica obligaciones de copyleft fuerte para uso en red y distribucion; revisar implicaciones para uso comercial.
- RNA y DNA solo pueden usarse como contexto fijo, no como segmentos generados.
- Cuando el inverse folding cambia la identidad de un residuo, las coordenadas de la nueva cadena lateral no estan disponibles hasta una prediccion de estructura posterior.
- Las puntuaciones de interfaz no describen una interfaz real en el caso de rediseno de cadena unica.
- El cribado utiliza los atomos presentes en cada estructura, lo que puede limitar la evaluacion segun la calidad de la entrada.
- Sesgos conocidos, riesgo de alucinacion estructural y limitaciones de idioma no disponibles/no aplicables.
- Solo 32 descargas y 0 likes en el Hub en la fecha de consulta; ecosistema joven y poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/oteam/boltzgen-adherence
- Variante diverse: https://huggingface.co/oteam/boltzgen-diverse
- Variante small: https://huggingface.co/oteam/boltzgen-structure-small
- Modelo de inverse folding: https://huggingface.co/oteam/boltzgen-inversefolding
- Codigo (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Paper: https://doi.org/10.1101/2025.11.20.689494
- Repositorio oficial: https://github.com/HannesStark/boltzgen
- Libreria: https://ofoldx.valtech.ai/
