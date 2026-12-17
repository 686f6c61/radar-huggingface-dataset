# oteam/boltzgen-structure-small

## Resumen

BoltzGen es un modelo de difusión atomística para el diseño de binders biomoleculares (proteinas y peptidos) mediante generación conjunta de secuencia y estructura. La implementación original corre a cargo de Hannes Stark y colaboradores (MIT), mientras que esta variante `oteam/boltzgen-structure-small` es una reimplementación no oficial publicada por el equipo OFoldX dentro de la librería `ofoldx`. El modelo combina un trunk Pairformer con un denoiser EDM que produce simultáneamente coordenadas atómicas y secuencia, más un modelo de inverse folding opcional para rediseñar la secuencia sobre el backbone generado.

La variante "small" reduce el trunk a 12 Miniformer y 3 bloques MSA, con 8 bloques de token en el denoiser, lo que da un total de 136,9 millones de parámetros (frente a los 482,2 M de las variantes Diverse y Adherence). Está entrenado sobre estructuras experimentales del PDB y estructuras predichas de AlphaFold DB y Boltz-1, incluyendo sistemas proteína-ligando, ARN y proteína-ADN. Es relevante ahora porque el diseño computacional de binders proteicos está pasando de pipelines especializados a modelos universales guiados por restricciones, y esta variante pequeña permite ejecutar el pipeline completo en hardware más modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión atomística con trunk Pairformer (12 Miniformer + 3 bloques MSA) y denoiser EDM (8 bloques de token) |
| Parametros totales | 136.885.760 (136,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estructural, no de lenguaje; opera sobre representaciones de estructura con tamaño de representación 384/128) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`) |

## Arquitectura y entrenamiento

BoltzGen es un modelo de difusión de todos los átomos para diseño de binders biomoleculares. Un trunk Pairformer reciclado combina características de átomos, tokens, MSA, plantillas, contactos, sitio de unión y estructura secundaria; a continuación, un denoiser EDM genera de forma conjunta la secuencia y las coordenadas atómicas. El modelo de inverse folding (BoltzIF, 3,069 M de parámetros, con 6 bloques de encoder de grafo y 3 de decoder, 30 vecinos) puede rediseñar la secuencia sobre el backbone generado. La variante small usa representación 384/128, 12 Miniformer y 3 bloques MSA en el trunk, y 8 bloques de token en el denoiser.

El entrenamiento de la generación de coordenadas usa denoising EDM sobre estructuras recortadas con regiones de diseño muestreadas e información de condicionamiento; el inverse folding se entrena con un objetivo separado de secuencia condicionada por estructura. Los datos provienen del Protein Data Bank, AlphaFold DB y Boltz-1, incluyendo sistemas proteína-ligando, ARN y proteína-ADN. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación conjunta de secuencia y estructura de binders proteicos y peptídicos mediante protocolos predefinidos.
- Protocolos disponibles: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Inverse folding opcional: por defecto SolubleMPNN, o BoltzIF para `protein-small_molecule`; también se puede desactivar (`inverse_fold_model=None`) para conservar la secuencia y coordenadas generadas.
- Evaluación basada en refolding y ranking de candidatos, con selección por diversidad.
- Uso de ARN y ADN como contexto fijo (no como segmentos generables).
- Operaciones parciales: `design_backbones()` para generación conjunta sin evaluación e `inverse_fold()` para rediseño de secuencia sin evaluación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Diseño de binders proteicos contra una diana: se carga la estructura de la diana en formato CIF y se ejecuta el pipeline con `protocol="protein-anything"`, generando candidatos con puntuaciones de evaluación y ranking para seleccionar los mejores.
- Diseño de péptidos bioactivos: el protocolo `peptide-anything` permite generar péptidos con longitud controlada (`total_len`) y número de candidatos configurable, útil en descubrimiento temprano de fármacos peptídicos.
- Diseño de nanobodies y anticuerpos: los protocolos `nanobody-anything` y `antibody-anything` generan candidatos específicos para estas arquitecturas, aprovechando el condicionamiento por sitio de unión.
- Diseño de binders contra moléculas pequeñas: el protocolo `protein-small_molecule` usa BoltzIF por defecto como inverse folder, adecuado para dianas con ligando no proteico.
- Rediseño de secuencia sobre backbones existentes: `inverse_fold()` permite optimizar la secuencia de una estructura dada sin regenerar el backbone, útil para humanización o mejora de solubilidad.
- Cribado in silico de candidatos: el pipeline completo (`design()`) devuelve candidatos evaluados y ordenados, lo que permite priorizar experimentalmente un subconjunto reducido antes de síntesis.
- Flujos parciales en pipelines propios: `design_backbones()` permite integrar la generación en pipelines personalizados sin la etapa de evaluación, por ejemplo para acoplar evaluadores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 136,9 M de parámetros y pesos en safetensors, el modelo es pequeño en términos de parámetros, pero el coste real depende del pipeline de difusión y del refolding asociado.
- GPU recomendadas: no disponible; por tamaño de parámetros, cabe en GPUs consumer, aunque no se documentan requisitos oficiales.
- Cabe en consumer GPU: previsiblemente sí por tamaño de pesos, pero no confirmado en la documentación disponible.
- Opciones de despliegue: librería `ofoldx` (instalable vía `pip install ofoldx`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boltzgen-structure-small (este) | 136,9 M | No aplica | No disponible | AGPL-3.0 | Hugging Face (oteam) |
| boltzgen-diverse | 482,2 M | No aplica | No disponible | AGPL-3.0 | Hugging Face (oteam) |
| boltzgen-adherence | 482,2 M | No aplica | No disponible | AGPL-3.0 | Hugging Face (oteam) |
| BoltzGen oficial (HannesStark) | No disponible | No aplica | No disponible | No disponible | GitHub (HannesStark/boltzgen) |

Las variantes Diverse y Adherence comparten arquitectura de trunk (64 Pairformer + 4 bloques MSA, 24 bloques de token) y tienen 482,2 M de parámetros, frente a los 136,9 M de la variante small. No se dispone de datos comparativos de rendimiento entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de BoltzGen no escribió esta ficha y que se trata de una implementación no oficial de OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y redistribución; revisar compatibilidad antes de uso comercial.
- ARN y ADN solo pueden usarse como contexto fijo, no como segmentos generables.
- Cuando el inverse folding cambia la identidad de un residuo, las nuevas coordenadas de cadena lateral no están disponibles hasta una predicción estructural posterior.
- En rediseño de cadena única, las puntuaciones de interfaz no describen una interfaz real.
- Las operaciones parciales (`design_backbones()`, `inverse_fold()`) devuelven candidatos en orden de generación y no incluyen análisis ni ranking; solo `design()` proporciona evaluación completa.
- Riesgo de alucinación estructural: como modelo generativo de estructuras, los candidatos requieren validación experimental; no se documentan tasas de éxito.
- No se documentan sesgos conocidos ni limitaciones de idioma (no aplica).
- El cribado usa los átomos presentes en cada estructura, lo que puede limitar la evaluación en estructuras incompletas.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/boltzgen-structure-small
- Variante diverse: https://huggingface.co/oteam/boltzgen-diverse
- Variante adherence: https://huggingface.co/oteam/boltzgen-adherence
- Inverse folding (BoltzIF): https://huggingface.co/oteam/boltzgen-inversefolding
- Paper: https://doi.org/10.1101/2025.11.20.689494
- Repositorio oficial: https://github.com/HannesStark/boltzgen
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Librería OFoldX: https://ofoldx.valtech.ai/
- Protein Data Bank: https://www.rcsb.org/
- AlphaFold DB: https://alphafold.ebi.ac.uk/
