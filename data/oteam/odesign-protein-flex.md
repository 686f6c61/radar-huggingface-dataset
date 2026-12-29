# oteam/odesign-protein-flex

## Resumen

ODesign es un modelo de difusión de coordenadas all-atom para el diseño de interacciones biomoleculares, desarrollado por Valhalla Technology y publicado como release oficial en el repositorio `oteam/odesign-protein-flex`. Resuelve el problema del diseño generativo de estructuras biomoleculares en contexto de receptor: genera esqueletos de proteína (backbones) condicionados a un complejo receptor, y posteriormente asigna secuencias o elementos mediante modelos de inverse folding (ProteinMPNN, LigandMPNN, OInvFold o gRNAde según la ruta).

La variante aquí documentada (`protein-flex`) genera backbones de proteína con contexto de receptor flexible, de modo que el receptor puede moverse durante la difusión, mientras que la variante `rigid` lo mantiene fijo. El modelo tiene 355,717 M de parámetros (355,7 millones) en el módulo de generación de coordenadas, con una arquitectura compuesta por bloques Pairformer (48), etapas MSA (4), bloques de token denoiser (24) y encoders/decoders de átomos (3 cada uno). Es relevante ahora porque acompaña al paper "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304) y proporciona un pipeline completo en la librería `ofoldx` que cubre proteínas, ADN, ARN y ligandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de coordenadas all-atom con asignacion de secuencia/elemento; bloques Pairformer (48), 4 etapas MSA, 24 bloques token denoiser, encoder/decoder de atomos (3+3) |
| Parametros totales | 355,717 M (355,7 millones) en el modelo de generacion de coordenadas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estructural, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

## Arquitectura y entrenamiento

ODesign emplea un modelo de difusión all-atom para el diseño generativo de interacciones biomoleculares. El componente de generacion de coordenadas combina bloques Pairformer con etapas de procesamiento de MSA y un denoiser de tokens con encoder y decoder de atomos, siguiendo el patron de arquitecturas tipo AlphaFold en un marco de difusión. El modelo genera coordenadas de la molecula diseñada condicionado a un contexto receptor que, en esta variante `flex`, puede moverse durante el proceso de difusión (a diferencia de la variante `rigid`, donde el receptor permanece fijo).

La asignación de secuencias o elementos se delega a modelos de inverse folding específicos según la ruta: ProteinMPNN cuando no hay atomos de ligando en el contexto, LigandMPNN en caso contrario, OInvFold para ADN y la ruta provisional de ligandos, y gRNAde para ARN. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Las estimaciones de cómputo publicadas son de 1,034 GFLOPs y 0,516 GMACs por forward single-pass sobre una entrada sintética pequeña.

## Capacidades

- Generacion de backbones de proteina condicionada a receptor con contexto flexible (el receptor puede moverse).
- Asignacion de secuencia de proteina mediante ProteinMPNN o LigandMPNN segun la presencia de atomos de ligando.
- Diseño de moleculas en contexto de complejo biomolecular (interacciones proteina-receptor).
- Generacion de novo: permite suministrar una `PolymerSequence` con residuos desconocidos para diseño desde cero.
- Soporte para seleccion de posiciones a diseñar mediante `PositionSelection`, con control de instancias (cadenas) concretas.
- Parametro `seed` para reproducibilidad en la generacion de candidatos.
- Generacion por lotes (`num_backbones`, `num_sequences`) en una sola llamada.
- Integracion en pipelines de diseño de ADN y ARN (variantes `dna-rigid` y `rna-rigid` con OInvFold y gRNAde).
- Ruta provisional de diseño de ligandos con coordenadas ordenadas, elementos predichos, probabilidades por atomo y logits de pares de enlace.

## Casos de uso

- Diseño de binders proteicos: el pipeline `ofoldx.pipeline("design", model="oteam/odesign-protein-flex")` permite generar backbones de proteina condicionados a un complejo receptor, util para diseñar ligandos proteicos de una diana farmaceutica.
- Diseño racional con receptor flexible: cuando el receptor adopta conformaciones distintas al unirse, la variante `flex` permite que el receptor se mueva durante la difusión, a diferencia de `rigid`, mejorando la modelizacion de interacciones inducidas.
- Diseño de sitios de union en cadena especifica: mediante `PositionSelection(instances=("B",))` se puede restringir el diseño a una cadena concreta del complejo, util para re-diseñar una interfaz protein-protein sin alterar el resto del sistema.
- Ingenieria de proteinas de novo: suministrando una `PolymerSequence` de residuos desconocidos se pueden generar backbones desde cero y asignarles secuencias con MPNN, para generar candidatos en pipelines de descubrimiento.
- Diseño de moleculas con ligando: si el contexto contiene atomos de ligando, la asignacion de sequence usa LigandMPNN automaticamente, permitiendo diseñar sitios de union a moleculas pequeñas.
- Generacion de bibliotecas combinatorias: los parametros `num_backbones` y `num_sequences` permiten generar multiples candidatos por llamada, adecuado para produccion de bibliotecas en cribado computacional.
- Investigacion en modelado de interacciones biomoleculares: el modelo sirve como base para estudiar la relación estructura-secuencia en complejos, y su codigo en `ofoldx.models.odesign` permite extender a nuevas variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de computo del modelo (355,717 M parametros, 1,034 GFLOPs, 0,516 GMACs por forward single-pass) pero no resultados de evaluacion de calidad estructural, acierto de diseño ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Condición orientativa: 355,7 M de parámetros en safetensors con pesos completos (repo de 1,4 GB) requieren del orden de 2-4 GB de VRAM para cargar el modelo en fp32/fp16, aunque la difusión con contexto receptor y generación de coordenadas all-atom incrementa el pico de memoria de forma no cuantificada.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo, cabría en GPUs consumer de gama media/alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100).
- Cab en consumer GPU: previsiblemente sí, aunque no hay cifras oficiales de VRAM máxima durante el pipeline completo.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`), con pipelines `ofoldx.pipeline("design", ...)`. No se indican soporte en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusión estructural).
- Latencia y throughput estimados: no disponibles. El único dato de cómputo es 1,034 GFLOPs y 0,516 GMACs por forward single-pass sobre una entrada sintética pequeña, que no equivale a una estimación de latencia real con receptores moleculares.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODesign protein-flex | Difusion all-atom para diseño biomolecular | 355,7 M (coordenadas) | No aplica | AGPL-3.0 | Hugging Face (`oteam/odesign-protein-flex`) |
| ODesign protein-rigid | Difusion all-atom, receptor rigido | 355,7 M (coordenadas) | No aplica | AGPL-3.0 | Hugging Face (`oteam/odesign-protein-rigid`) |
| ODesign dna-rigid | Difusion all-atom para ADN + OInvFold | No disponible | No aplica | AGPL-3.0 | Hugging Face (`oteam/odesign-dna-rigid`) |
| ODesign rna-rigid | Difusion all-atom para ARN + gRNAde | No disponible | No aplica | AGPL-3.0 | Hugging Face (`oteam/odesign-rna-rigid`) |
| ODesign ligand-rigid | Difusion all-atom provisional para ligandos | No disponible | No aplica | AGPL-3.0 | Hugging Face (`oteam/odesign-ligand-rigid`) |

No se dispone de datos de rendimiento comparativo con estos modelos ni con terceros (por ejemplo, modelos de difusion para diseño de proteinas como RFdiffusion); no disponibles.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y, en la practica, puede restringir su uso en productos propietarios; revisar implicaciones antes de uso comercial.
- Riesgo de alucinacion estructural: al ser un modelo generativo de coordenadas, puede producir geometrias no fisicamente plausibles o interfaces poco realistas; se requiere validacion posterior (plegado, energetica, etc.).
- Modelo especifico de biologia estructural: no es un modelo de lenguaje; no procesa texto ni tiene capacidades conversacionales.
- La variante `protein-flex` requiere contexto receptor y puede ser computacionalmente mas costosa que la rigida al mover el receptor.
- Dimensiones de la molecula: la arquitectura esta fijada (Single Size 384, Pair Size 128); el comportamiento en complejos de gran tamano no esta documentado.
- Formato especifico: depende de la libreria `ofoldx`, no de ecosistemas de inferencia estandar; no hay cuantizaciones disponibles.
- Idiomas: no disponible; no aplica.
- Dataset de entrenamiento no documentado en la model card: se desconoce la composición, los sesgos y la cobertura de tipos de complejos.
- Ruta de ligandos es provisional (bonds, formal charges y chemical component identities quedan sin determinar); no usar como diseño final sin validacion quimica.
- Número de descargas bajo (32) y 0 likes en el momento de la ficha: proyecto reciente, sin comunidad amplia que valide resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/odesign-protein-flex
- Paper: https://arxiv.org/abs/2510.22304
- Codigo de `ofoldx.models.odesign`: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Repositorio oficial ODesign: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Libreria `ofoldx`: https://ofoldx.valtech.ai/
- Guia de quimica para inputs: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
- Variantes relacionadas:
  - https://huggingface.co/oteam/odesign-protein-rigid
  - https://huggingface.co/oteam/odesign-dna-rigid
  - https://huggingface.co/oteam/odesign-rna-rigid
  - https://huggingface.co/oteam/odesign-ligand-rigid
