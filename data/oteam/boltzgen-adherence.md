# oteam/boltzgen-adherence

## Resumen

BoltzGen es un modelo de difusión atomística completa ("all-atom") disenado para el diseno de binders de proteinas y peptidos mediante la generacion conjunta de secuencia y estructura. La variante `oteam/boltzgen-adherence` es una implementacion no oficial publicada por el equipo OFoldX del modelo original desarrollado por Hannes Stark y colaboradores (MIT, entre otros), presentado en el preprint "BoltzGen: Toward Universal Binder Design". Resuelve el problema del diseno computacional de moleculas que se unan especificamente a una diana terapeutica, una tarea central en el descubrimiento de farmacos biologicos.

El modelo combina un trunk de tipo Pairformer reciclado (64 bloques Pairformer y 4 bloques MSA) con un denoiser EDM que genera simultaneamente secuencia y coordenadas atomicas. La variante "adherence" emplea una representacion de menor dimensionalidad (128 en lugar de 384) que favorece la adherencia a las restricciones de diseno, a diferencia de la variante "diverse" que prima la diversidad estructural. Cuenta con 482,2 millones de parametros y un modelo separado de inverse folding (BoltzIF, 3,07 millones de parametros) para redisenar la secuencia sobre el esqueleto generado.

Es relevante porque ofrece un pipeline completo de diseno de binders (generacion, rediseno y evaluacion por refolding) con multiples protocolos (proteinas, peptidos, nanobodies, anticuerpos, moleculas pequenas) bajo licencia AGPL-3.0, lo que facilita su integracion en flujos de trabajo academicos y de investigacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion atomistica completa con trunk Pairformer reciclado y denoiser EDM; inverse folding basado en grafos |
| Parametros totales | 482.212.802 (generador de estructura); 3.069.000 (inverse folding BoltzIF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estructural, no textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BoltzGen es un modelo de difusion para el diseno de biomoleculas. Un trunk Pairformer reciclado combina caracteristicas de atomos, tokens, MSA, plantillas, contactos, sitio de union y estructura secundaria; a continuacion, un denoiser EDM genera de forma conjunta la secuencia y las coordenadas atomicas. La variante `adherence` usa una representacion de 128 dimensiones (frente a 384 de la variante `diverse`), con 64 bloques Pairformer y 4 bloques MSA en el trunk, y 24 bloques de tokens en el denoiser. Un modelo independiente de inverse folding (BoltzIF, 6 bloques de encoder de grafo con 30 vecinos y 3 bloques de decoder de grafo) permite redisenar la secuencia sobre el esqueleto generado.

El entrenamiento utiliza estructuras experimentales del Protein Data Bank y estructuras predichas de AlphaFold DB y Boltz-1, incluyendo sistemas proteina-ligando, ARN y proteina-ADN. El generador de estructura aprende a eliminar ruido de estructuras recortadas con regiones de diseno muestreadas e informacion de condicionamiento, mientras que el modelo de inverse folding aprende a asignar secuencias condicionadas a estructuras moleculares. La generacion de coordenadas se entrena con denoising EDM y el inverse folding con un objetivo separado de secuencia condicionado por estructura.

## Capacidades

- Generacion conjunta de secuencia y estructura atomistica para diseno de binders de proteinas y peptidos.
- Protocolos multiples: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Rediseno de secuencia sobre esqueletos generados mediante inverse folding (SolubleMPNN por defecto o BoltzIF).
- Evaluacion por refolding y ranking de candidatos generados, con seleccion por diversidad.
- Uso de ADN y ARN como contexto fijo (no como segmentos generables).
- Generacion de candidatos con control de semilla y numero de candidatos.
- Flujos parciales: `design_backbones()` para generacion conjunta y `inverse_fold()` para rediseno sin evaluacion.
- No soporta tool calling, agentes ni capacidades linguisticas (no es un modelo de lenguaje).

## Casos de uso

- Descubrimiento de binders terapeuticos: el modelo genera candidatos de proteina que se unen a una diana concreta a partir de su estructura en formato CIF, usando el protocolo `protein-anything` con un numero configurable de candidatos y semilla reproducible.
- Diseno de peptidos bioactivos: con el protocolo `peptide-anything` se generan peptidos de longitud controlada (`total_len`) que pueden servir como punto de partida para moduladores de interacciones proteina-proteina.
- Ingenieria de nanobodies y anticuerpos: los protocolos `nanobody-anything` y `antibody-anything` permiten disenar dominios de union con especificidad hacia un epitopo definido en la estructura de la diana.
- Diseno de ligandos peptidicos para moleculas pequenas: el protocolo `protein-small_molecule` usa BoltzIF como inverse folder por defecto para generar binders frente a ligandos.
- Rediseno de secuencia de esqueletos existentes: `protein-redesign` permite optimizar la secuencia de una estructura dada sin alterar el esqueleto, util para mejorar solubilidad o estabilidad.
- Filtrado y priorizacion en pipelines de descubrimiento: la llamada completa `design()` devuelve candidatos evaluados, puntuaciones y vistas rankeadas y seleccionadas por diversidad, lo que permite priorizar experimentalmente un subconjunto reducido.
- Investigacion academica en diseno de proteinas: al ser codigo abierto (AGPL-3.0) y estar disponible via la libreria `ofoldx`, sirve como base reproducible para estudios comparativos de metodos de diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 482 millones de parametros, los pesos en precision FP32 ocupan aproximadamente 1,9 GB (tamano del repositorio), por lo que la inferencia en precision reducida requeriria del orden de 1-2 GB solo para pesos, mas memoria para el trunk Pairformer, MSA y el denoiser durante el muestreo.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPUs de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de pesos, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria `ofoldx` (instalable via `pip install ofoldx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoltzGen adherence (este) | 482,2 M | No aplica | No disponible | AGPL-3.0 | Hugging Face (oteam) |
| BoltzGen diverse | 482,2 M | No aplica | No disponible | AGPL-3.0 | Hugging Face (oteam) |
| BoltzGen structure-trained small | 136,9 M | No aplica | No disponible | No disponible | Hugging Face (oteam) |
| BoltzIF (inverse folding) | 3,07 M | No aplica | No disponible | No disponible | Hugging Face (oteam) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Implementacion no oficial: la model card ha sido redactada por el equipo OFoldX, no por los autores originales de BoltzGen; puede contener diferencias respecto al modelo oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su uso en servicios en red; debe evaluarse antes de un uso comercial.
- ADN y ARN solo pueden usarse como contexto fijo, no como segmentos generables.
- Cuando el inverse folding cambia la identidad de un residuo, las coordenadas de la nueva cadena lateral no estan disponibles hasta una prediccion estructural posterior.
- En el rediseno de cadena unica, las puntuaciones de interfaz no describen una interfaz real.
- El cribado utiliza unicamente los atomos presentes en cada estructura.
- Riesgo de alucinacion estructural: al ser un modelo generativo, los candidatos requieren validacion experimental; no se documentan tasas de exito.
- No se documentan sesgos ni limitaciones de idioma (no es un modelo linguistico).
- No se especifican requisitos de hardware ni latencias, lo que dificulta la planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/boltzgen-adherence
- Variante diverse: https://huggingface.co/oteam/boltzgen-diverse
- Modelo structure-trained small: https://huggingface.co/oteam/boltzgen-structure-small
- Modelo de inverse folding BoltzIF: https://huggingface.co/oteam/boltzgen-inversefolding
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Paper: https://doi.org/10.1101/2025.11.20.689494
- Repositorio oficial: https://github.com/HannesStark/boltzgen
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Protein Data Bank: https://www.rcsb.org/
- AlphaFold DB: https://alphafold.ebi.ac.uk/
