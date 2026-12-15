# oteam/alphafold2-ptm-model-4

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind (John Jumper et al.) y publicado en Nature en 2021. Esta ficha corresponde a la implementacion no oficial `oteam/alphafold2-ptm-model-4`, publicada por el equipo OFoldX en Hugging Face, que reproduce el checkpoint `model_1_ptm` de AlphaFold 2 con soporte para confianza pTM y PAE.

El modelo toma una secuencia de aminoacidos, un alineamiento multiple de secuencias (MSA) y plantillas estructurales opcionales, y predice coordenadas atomicas, marcos de backbone, angulos de cadena lateral y metricas de confianza. No es un modelo de lenguaje: es un predictor de estructura proteica con arquitectura Evoformer mas modulo estructural de atencion invariante a puntos.

Con 92.974.859 parametros (aproximadamente 93 millones) y un tamano de repositorio de 0,4 GB en formato safetensors, es relevante para investigadores que necesitan ejecutar inferencia de AlphaFold 2 en el ecosistema Python moderno mediante la libreria `ofoldx`, sin depender del repositorio original de DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques extra-MSA + modulo estructural de atencion invariante a puntos (8 bloques) |
| Parametros totales | 92.974.859 (segun metadatos del Hub; la model card indica 93.323 M para la variante Monomer pTM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en MSA y secuencia, no en ventana de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other |
| Tamano del repositorio | 0,4 GB |
| Dimensiones internas | MSA size 256, Pair size 128, Single size 384 |
| Trunk passes | 4 (incluye el pase inicial) |

## Arquitectura y entrenamiento

AlphaFold 2 actualiza conjuntamente representaciones de MSA y de pares de residuos mediante un tronco Evoformer de 48 bloques, seguido de 4 bloques extra-MSA y un modulo estructural de 8 bloques basado en atencion invariante a puntos. El modulo estructural predice marcos de backbone, angulos de cadena lateral, coordenadas atomicas y valores de confianza. La variante pTM anade prediccion de PAE (Predicted Aligned Error) y pTM (predicted TM-score) para estimar la calidad global del modelo predicho.

Segun la model card, el entrenamiento utiliza objetivos estructurales y de MSA enmascarado. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, que por otra parte no son habituales en este tipo de modelo. El checkpoint corresponde a `model_1_ptm` de la familia oficial de AlphaFold 2, con 4 trunk passes incluyendo el pase inicial.

## Capacidades

- Prediccion de estructura proteica de monomeros a partir de secuencia de aminoacidos y MSA.
- Prediccion de confianza por residuo (pLDDT) y confianza global (pTM) y de error alineado (PAE) en esta variante pTM.
- Uso opcional de plantillas estructurales como condicionamiento de entrada.
- Generacion de coordenadas atomicas, marcos de backbone y angulos de cadena lateral.
- Soporte de multiples muestras por ejecucion (parametro `num_samples`) y seleccion de la mejor prediccion.
- Integracion con relajacion de Amber via OpenMM y PDBFixer para refinamiento estructural (requiere monomeros lineales estandar).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Prediccion de estructura de proteinas monomericas en investigacion academica: el modelo acepta un fichero CIF con la secuencia y devuelve estructuras predichas con valores pLDDT y pTM, util para caracterizar proteinas sin estructura experimental conocida.
- Priorizacion de dianas en drug discovery: la confianza pTM y PAE permite descartar predicciones de baja calidad antes de costosos experimentos de cristalografia o cryo-EM.
- Analisis de variantes y mutaciones: ejecutando el pipeline con secuencias mutadas se pueden comparar cambios conformacionales y de confianza entre la proteina wild-type y variantes.
- Generacion de plantillas para metodos downstream: las coordenadas predichas pueden servir como punto de partida para docking molecular, simulacion de dinamica molecular o diseno de ligandos.
- Evaluacion de hipotesis estructurales en entornos docentes: la libreria `ofoldx` permite ejecutar el modelo desde Python con unas pocas lineas, lo que facilita su uso en cursos de bioinformatica estructural.
- Integracion en pipelines bioinformaticos automatizados: al estar empaquetado como safetensors y con API Python, se puede encadenar con herramientas de anotacion funcional o de analisis de interfaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,4 GB en safetensors, por lo que los pesos caben con holgura en cualquier GPU consumer moderna (por ejemplo, RTX 3060 de 12 GB o superior) y tambien en CPU, aunque la latencia en CPU sera alta.
- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos (aproximadamente 0,4 GB) mas activaciones del Evoformer, se espera que quepa en GPUs consumer de gama media-alta.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el perfil del modelo, GPUs con al menos 8-12 GB de VRAM son un punto de partida razonable.
- Opciones de despliegue: la libreria oficial de esta implementacion es `ofoldx` (`pip install ofoldx`), con pipeline `ofoldx.pipeline("fold", model=...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-ptm-model-4 (esta ficha) | ~93 M | MSA + secuencia + plantillas opcionales | pLDDT, pTM, PAE | AGPL-3.0 | Hugging Face, libreria ofoldx |
| oteam/alphafold2 | ~93,3 M | MSA + secuencia | pLDDT | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-multimer | ~93,3 M | MSA emparejado + caracteristicas por cadena | pLDDT, pTM, PAE | AGPL-3.0 | Hugging Face |
| google-deepmind/alphafold (oficial) | ~93 M por modelo | MSA + plantillas | pLDDT, pTM, PAE | Licencia propia de DeepMind | Repositorio GitHub oficial |

La diferencia principal frente a la variante `alphafold2` es la inclusion de pTM y PAE; frente a `alphafold2-multimer`, esta variante esta orientada a monomeros y no a complejos multi-cadena. Frente a la implementacion oficial de DeepMind, esta es una reimplementacion no oficial con API Python moderna via `ofoldx`.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de DeepMind no escribio esta model card y que se trata de una implementacion no oficial; para resultados de referencia conviene contrastar con el repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados requiere revision legal, ya que puede obligar a liberar el codigo fuente de la aplicacion que lo integre.
- Orientada a monomeros: para complejos proteicos hay que usar la variante `alphafold2-multimer`.
- Requiere MSA: el modelo depende de alineamientos multiples de secuencias; sin un MSA de calidad la prediccion puede degradarse notablemente.
- Riesgo de predicciones de baja confianza: conviene filtrar por pLDDT y pTM antes de usar las estructuras en decisiones experimentales.
- La relajacion de Amber solo funciona con monomeros lineales estandar y requiere OpenMM y PDBFixer.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento textual.
- No se dispone de informacion sobre sesgos, idiomas ni cuantizaciones para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-ptm-model-4
- Variante monomer: https://huggingface.co/oteam/alphafold2
- Variante pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess (binder design): https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial DeepMind: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
