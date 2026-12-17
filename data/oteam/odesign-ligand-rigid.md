# oteam/odesign-ligand-rigid

## Resumen

ODesign es un modelo de difusión de coordenadas todo-atomo desarrollado por el Valhalla Team (Instituto de Diseño Molecular con IA) para el diseño de interacciones biomoleculares. La variante `oteam/odesign-ligand-rigid` está orientada a la generación provisional de coordenadas de ligandos manteniendo un contexto receptor rígido, asignando posteriormente los elementos químicos mediante un modelo de inverse folding de ligando.

El modelo combina una arquitectura de difusión con bloques Pairformer (48 bloques), un denoiser de tokens (24 bloques) y codificadores/decodificadores de átomos (3 bloques cada uno), con 355,717 millones de parámetros en el modelo de generación de coordenadas. Se entrenó sobre estructuras cristalográficas del PDB publicadas antes del 30 de septiembre de 2021, mediante denoising de coordenadas con objetivos auxiliares de reconstrucción de enlaces y distancias.

Es relevante porque aborda una tarea central en el diseño de fármacos: proponer geometrías de ligandos dentro de una cavidad proteica conocida. La variante es calificada explícitamente como "provisional" por sus autores, ya que no determina enlaces, cargas formales ni identidades de componentes químicos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de coordenadas todo-atomo con Pairformer y denoiser de tokens |
| Parametros totales | 355,717 M (modelo de generación de coordenadas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biomolecular, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ODesign emplea un modelo de difusión de coordenadas todo-atomo. La configuración publicada incluye un tamaño de single de 384, tamaño de pair de 128, 48 bloques Pairformer, 4 etapas de MSA, 24 bloques de denoiser de tokens y 3 bloques tanto en el codificador como en el decodificador de átomos. El recuento de parámetros indicado (355,717 M) corresponde únicamente al modelo de generación de coordenadas; la asignación de secuencias o elementos se realiza con modelos de inverse folding separados.

El entrenamiento se basó en denoising de coordenadas con objetivos auxiliares de reconstrucción de enlaces y distancias, usando estructuras cristalográficas del PDB liberadas antes del 30 de septiembre de 2021. En esta variante de ligando, la asignación de elementos se realiza con un modelo de inverse folding de ligando (ligand OInvFold). El contexto receptor permanece rígido durante la generación. No se especifican en la información disponible el número total de tokens de entrenamiento ni detalles sobre RLHF o DPO.

## Capacidades

- Generación de coordenadas de ligandos dentro de una cavidad proteica con contexto receptor rígido.
- Predicción de elementos químicos por átomo, con probabilidades por átomo.
- Predicción de logits de enlace por pares de átomos.
- Generación de candidatos ordenados de coordenadas (salida estructurada).
- Uso de contexto receptor fijo (variante rigid) frente a variantes flexibles de otras rutas.
- Integración con la librería `ofoldx` mediante pipeline de diseño (`ofoldx.pipeline("design", ...)`).
- Soporte de selección explícita de átomos a generar (`generated_atoms`) y semillas para reproducibilidad.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingües.

## Casos de uso

- Diseño provisional de ligandos en cavidades proteicas: dado un archivo `pocket.cif` con la estructura del receptor, el pipeline genera coordenadas de átomos del ligando dentro de la región seleccionada (`generated_atoms=range(8, 17)`), útil para explorar geometrías iniciales antes de un refinamiento químico posterior.
- Priorización de hipótesis de unión en descubrimiento temprano de fármacos: al producir candidatos ordenados con probabilidades por átomo, permite clasificar y filtrar geometrías plausibles antes de pasar a docking o dinámica molecular.
- Generación de puntos de partida para herramientas de química cuántica o docking: las coordenadas provisionales pueden servir como entrada inicial para pipelines que sí determinan enlaces, cargas y componentes químicos.
- Estudio de interacciones proteína-ligando con receptor congelado: la variante rigid es adecuada cuando se asume que la conformación del receptor no cambia, por ejemplo en cribados sobre estructuras cristalográficas de alta resolución.
- Integración en flujos de diseño computacional con `ofoldx`: el modelo se carga como pipeline de diseño y puede encadenarse con otros componentes de la librería para generación de coordenadas y evaluación posterior.
- Experimentación reproducible en investigación: el soporte de semilla (`seed=1016`) y de selección de átomos facilita la comparación controlada de configuraciones en estudios metodológicos.
- Benchmarking de modelos de difusión biomolecular: al ser una release oficial con paper asociado, sirve como referencia para comparar enfoques de generación de ligandos con contexto rígido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,4 GB, lo que da una cota inferior del espacio en disco de los pesos, pero no se especifica el consumo en memoria durante la difusión.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería oficial es `ofoldx` (`pip install ofoldx`), con pipeline `ofoldx.pipeline("design", model="oteam/odesign-ligand-rigid")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/odesign-ligand-rigid | Difusión de coordenadas, ligando, receptor rígido | 355,717 M (generación de coordenadas) | no disponible | AGPL-3.0 | Hugging Face, librería ofoldx |
| oteam/odesign-protein-rigid | Difusión de coordenadas, proteína, receptor rígido | no disponible en esta ficha | no disponible | AGPL-3.0 | Hugging Face |
| oteam/odesign-protein-flex | Difusión de coordenadas, proteína, receptor flexible | no disponible en esta ficha | no disponible | AGPL-3.0 | Hugging Face |
| oteam/odesign-dna-rigid / oteam/odesign-rna-rigid | Difusión de coordenadas, ácidos nucleicos, receptor rígido | no disponible en esta ficha | no disponible | AGPL-3.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos externos a la familia ODesign en la información proporcionada.

## Limitaciones y advertencias

- Los candidatos de ligando son provisionales: los enlaces, las cargas formales y las identidades de componentes químicos quedan sin determinar.
- El contexto receptor es rígido en esta variante; no modela cambios conformacionales del receptor.
- La asignación de elementos usa un modelo de inverse folding de ligando descrito como provisional por los autores.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; revisar compatibilidad antes de uso comercial o integración en productos propietarios.
- Riesgo de alucinación en sentido estricto no aplica (no es un modelo de lenguaje), pero sí existe riesgo de generar geometrías químicamente inviables que deben validarse con herramientas de química computacional.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento relativo frente a alternativas no está documentado en esta ficha.
- El modelo requiere la librería `ofoldx` y no es desplegable con los runners habituales de modelos de lenguaje.
- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento se limita a estructuras del PDB anteriores al 30 de septiembre de 2021, lo que puede sesgar la cobertura hacia familias proteicas y ligandos sobrerrepresentados en esa fecha.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/odesign-ligand-rigid
- Paper: https://arxiv.org/abs/2510.22304
- Repositorio oficial: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Librería ofoldx: https://ofoldx.valtech.ai/
- Guía de química: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
- Guía de pipelines: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- Variantes relacionadas:
  - https://huggingface.co/oteam/odesign-protein-flex
  - https://huggingface.co/oteam/odesign-protein-rigid
  - https://huggingface.co/oteam/odesign-dna-rigid
  - https://huggingface.co/oteam/odesign-rna-rigid
