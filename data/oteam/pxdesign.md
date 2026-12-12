# oteam/pxdesign

## Resumen

PXDesign es un modelo de difusión atomística para la generación de novo de esqueletos proteicos (backbones) condicionada por diana, desarrollado originalmente por el Protenix Team de ByteDance (Milong Ren et al.) y publicado en bioRxiv en 2025. El repositorio `oteam/pxdesign` es una implementación no oficial distribuida por el equipo OFoldX dentro de su librería `ofoldx`, empaquetada como pesos `safetensors` listos para usar con el pipeline de diseño de binders.

El modelo resuelve el problema del diseño computacional de proteínas de unión (binders) contra una diana terapéutica: genera esqueletos tridimensionales, asigna secuencias con ProteinMPNN y evalúa los complejos con AlphaFold 2 (flujo Preview) o con Protenix base/mini (flujo Extended). Frente a métodos anteriores de diseño de proteínas, PXDesign se presenta como un pipeline modular y rápido que integra generación, plegamiento y ranking en un único flujo reproducible.

La arquitectura es un denoiser de difusión sobre coordenadas atómicas completo (all-atom) con 139,024 millones de parámetros en su variante PXDesign-d, tamaños de embedding single/pair de 384/128 y 16 bloques de denoising. Es relevante ahora porque el diseño de binders proteicos es una de las aplicaciones de mayor impacto en biología computacional (fármacos, diagnóstico, biotecnología) y porque este paquete permite ejecutar el flujo completo desde Python con la librería `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión atomístico (all-atom) condicionado por diana para generación de backbones proteicos; denoiser de coordenadas con objetivo EDM |
| Parametros totales | 139,024 M (139.024 millones) para PXDesign-d |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre estructuras y spans de residuos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Otras especificaciones de arquitectura recogidas en la model card:

| Parametro | Valor |
|---|---|
| Single Size | 384 |
| Pair Size | 128 |
| Token Denoiser Blocks | 16 |
| Atom Encoder Blocks | 4 |
| Atom Decoder Blocks | 4 |
| Tipo de modelo | Target-conditioned all-atom protein backbone diffusion model |
| Libreria | ofoldx |
| Tamano del repo | 2.9 GB |

## Arquitectura y entrenamiento

PXDesign-d es un modelo de difusión sobre coordenadas atómicas completas que aprende la generación de esqueletos proteicos mediante un objetivo de denoising de coordenadas EDM (EDM coordinate-denoising objective). La red combina un codificador de átomos (4 bloques), un denoiser de tokens (16 bloques) y un decodificador de átomos (4 bloques), con representaciones de par y single de 384 y 128 dimensiones respectivamente. El modelo es condicionado por la estructura de la diana, de modo que genera backbones de binder compatibles con la interfaz especificada mediante `from_binder`, que define el número de residuos del binder y los spans de componentes de la diana.

El entrenamiento se realizó sobre estructuras del PDB hasta el 1 de mayo de 2021, junto con estructuras predichas de AlphaFold DB y MGnify. El procedimiento es en dos etapas: primero se enfatizan estructuras monoméricas y después complejos condicionados por diana. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a este tipo de modelo). El flujo completo de diseño no se limita al modelo de difusión: asigna secuencias con ProteinMPNN, evalúa el complejo y el binder no unido con AlphaFold 2, y en modo Extended añade evaluación y cribado con Protenix base o Protenix mini condicionado por estructura, siguiendo la composición de PXDesignBench.

## Capacidades

- Generación de novo de esqueletos proteicos (backbones) con condicionamiento por diana.
- Diseño de binders proteicos con control del número de residuos y de los spans de la diana mediante `from_binder`.
- Asignación automática de secuencia a cada backbone generado mediante ProteinMPNN.
- Evaluación del complejo y del binder no unido con AlphaFold 2 en el flujo Preview.
- Evaluación ampliada con Protenix base o Protenix mini condicionado por estructura en el flujo Extended, con cribado y ranking de candidatos.
- Generación de backbones sin asignación de secuencia ni evaluación mediante `PxDesignBackbonePipeline`.
- Soporte de evidencia MSA de diana completa en el flujo Extended (lectura de ficheros `.a3m`).
- Control de reproducibilidad mediante semilla (`seed`) en el pipeline.
- Producción por defecto de 100 backbones en Preview y 500 backbones en Extended.
- No soporta tool calling, agentes, razonamiento multi-paso genérico ni capacidades multilingües: es un modelo específico de biología estructural.

## Casos de uso

- Diseño de binders terapéuticos contra una diana de interés: el pipeline genera 100 backbones en Preview, asigna secuencias con ProteinMPNN y evalúa con AlphaFold 2, permitiendo obtener candidatos rankeados en una sola llamada desde Python.
- Cribado rápido de interfaces proteína-proteína: con `from_binder` se especifican los residuos de la diana que forman la interfaz y el modelo genera binders compatibles, útil para explorar hipótesis de bloqueo o modulación de una interacción.
- Diseño de agentes de unión para diagnóstico: la generación condicionada por diana permite proponer binders contra epítopos concretos de proteínas marcadoras, con evaluación estructural previa a la validación experimental.
- Priorización de candidatos en pipelines de laboratorio: el flujo Extended añade evaluación con Protenix y cribado sobre 500 backbones, reduciendo el número de constructos que se llevan a expresión y ensayo.
- Generación de librerías de backbones para aprendizaje y benchmarking: `PxDesignBackbonePipeline` permite producir esqueletos sin evaluación, útiles para entrenar o comparar modelos de plegamiento y diseño.
- Reproducción de experimentos de PXDesignBench: el flujo Extended sigue la composición del benchmark oficial, lo que permite replicar evaluaciones y comparar variantes del modelo.
- Exploración de interfaces con evidencia MSA: el modo Extended acepta MSA de la diana en formato `.a3m`, lo que mejora la señal de plegamiento en dianas con homólogos conocidos.
- Integración en flujos de diseño computacional existentes: al distribuirse como paquete `ofoldx` instalable por pip, el modelo se puede orquestar desde scripts y notebooks junto con herramientas de análisis estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de PXDesign y a PXDesignBench para las evaluaciones, pero no incluye cifras concretas de métricas como éxito de diseño, ipTM, pLDDT o tasas de acierto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 2.9 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible. El modelo requiere ejecutar además ProteinMPNN, AlphaFold 2 y, en modo Extended, Protenix, por lo que el consumo agregado del pipeline es superior al del solo denoiser.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende de los requisitos de AlphaFold 2 y Protenix del pipeline.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`), con pipelines `design` y `PxDesignBackbonePipeline`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card describe el flujo como "fast" en el título del paper, pero no aporta cifras de tiempo por diseño.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PXDesign (este repo, OFoldX) | Difusión all-atom condicionada por diana | 139,024 M | Diseño de binders con evaluación AF2 y Protenix | AGPL-3.0 | Hugging Face (`oteam/pxdesign`) |
| PXDesign oficial (bytedance/PXDesign) | Difusión all-atom condicionada por diana | No disponible en la informacion | Flujo oficial con PXDesignBench | No disponible en la informacion | GitHub (`bytedance/PXDesign`) |
| ProteinMPNN | Red neuronal de asignación de secuencia | No disponible en la informacion | Asignación de secuencia sobre backbone fijo | No disponible en la informacion | Integrado como componente del pipeline |
| AlphaFold 2 | Predicción de estructura | No disponible en la informacion | Plegamiento y evaluación de complejos | No disponible en la informacion | Integrado como componente del pipeline |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo de PXDesign no escribió esta model card y que se trata de una implementación no oficial del equipo OFoldX; los resultados pueden diferir de los del repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, incluida la distribución del código fuente de obras derivadas que se ofrezcan en red; conviene revisar su compatibilidad antes de un uso comercial o en productos propietarios.
- Dependencia de componentes externos: el flujo completo requiere ProteinMPNN, AlphaFold 2 y, en modo Extended, Protenix; cada uno puede tener su propia licencia y requisitos de hardware.
- Riesgo de falsos positivos estructurales: la evaluación se basa en predictores (AF2, Protenix) y no en validación experimental; los candidatos rankeados requieren verificación en laboratorio.
- Sesgos de datos: el entrenamiento usa PDB hasta mayo de 2021, AlphaFold DB y MGnify, por lo que hereda los sesgos de cobertura estructural y de familias proteicas de esas bases de datos.
- Sin datos de benchmarks ni de latencia en la informacion disponible, lo que dificulta estimar el éxito esperado del diseño y el coste computacional real.
- Modelo especializado: no es un modelo de lenguaje ni un asistente general; no admite tool calling, agentes ni conversación.
- Idiomas: no aplica; la model card no declara idiomas soportados.
- Repositorio con muy poca tracción (14 descargas, 0 likes en el momento de la consulta): menor probabilidad de soporte comunitario y de corrección de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/pxdesign
- Paper: https://doi.org/10.1101/2025.08.15.670450
- Repositorio oficial de PXDesign: https://github.com/bytedance/PXDesign
- Benchmark oficial PXDesignBench: https://github.com/bytedance/PXDesignBench
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/pxdesign
- Guía de pipelines de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia AGPL-3.0 de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/license
- Sitio de la librería ofoldx: https://ofoldx.valtech.ai/
- PDB: https://www.rcsb.org/
- AlphaFold DB: https://alphafold.ebi.ac.uk/
- MGnify: https://www.ebi.ac.uk/metagenomics/
