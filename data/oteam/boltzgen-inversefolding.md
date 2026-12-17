# oteam/boltzgen-inversefolding

## Resumen

BoltzGen inversefolding (BoltzIF) es el modulo de inverso de plegamiento (*inverse folding*) del sistema BoltzGen para diseno de binders biomoleculares, publicado como implementacion no oficial por el equipo OFoldX bajo el identificador `oteam/boltzgen-inversefolding`. Su funcion es asignar una secuencia de aminoacidos sobre un esqueleto proteico ya generado, es decir, rediseñar la secuencia de una estructura tridimensional condicionada por la geometria molecular. Con 3.069 millones de parametros de representacion y un total de 3.074.900 pesos en el Hub, es un componente especializado y ligero dentro de la familia BoltzGen, cuyo generador de estructuras ronda los 136 y 482 millones de parametros.

El modelo resuelve un paso concreto del flujo de diseno de proteinas: tras generar un backbone con el denoiser de difusion, es necesario decidir que secuencia adopta esa geometria para que sea plegable y funcional. BoltzIF actua como decodificador grafico sobre la estructura, y en el pipeline completo se usa por defecto en el protocolo `protein-small_molecule` (mientras que el resto de protocolos emplean SolubleMPNN). Es relevante ahora porque forma parte del ecosistema BoltzGen, presentado en el preprint "BoltzGen: Toward Universal Binder Design" (bioRxiv, noviembre de 2025), una linea de trabajo que unifica diseno de binders de proteinas y peptidos mediante generacion conjunta de secuencia y estructura.

La arquitectura no es un transformer de lenguaje: es un modelo de grafos sobre atomos y residuos, con un codificador de 6 bloques y 30 vecinos por nodo y un decodificador de 3 bloques, con representacion de 128 dimensiones tanto en entrada como en salida. No dispone de ventana de contexto textual ni de soporte multilingue; su "entrada" es una estructura molecular en formato mmCIF/PDB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de grafos para inverse folding: 6 bloques de codificador grafico (30 vecinos) + 3 bloques de decodificador grafico |
| Parametros totales | 3.069 M (3.074.900 pesos completos en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada estructural, no textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano de representacion | 128 / 128 |
| Libreria | ofoldx |
| Pipeline | other (diseno de proteinas / inverse folding) |

## Arquitectura y entrenamiento

BoltzIF es un modelo de grafos condicionado por estructura. La model card especifica 6 bloques de codificador grafico con 30 vecinos por nodo y 3 bloques de decodificador grafico, con dimension de representacion de 128 en entrada y salida. Este modulo se integra en BoltzGen junto a un trunk Pairformer reciclado que combina caracteristicas de atomos, tokens, MSA, plantillas, contactos, sitio de union y estructura secundaria, y a un denoiser EDM que genera simultaneamente secuencia y coordenadas atomicas.

El entrenamiento del sistema completo combina dos objetivos: denoising EDM para la generacion de coordenadas y un objetivo separado de secuencia condicionada por estructura para el modulo de inverse folding. Los datos proceden de estructuras experimentales del Protein Data Bank y de estructuras predichas de AlphaFold DB y Boltz-1, incluyendo sistemas proteina-ligando, ARN y proteina-ADN. El disenador de estructuras aprende a eliminar ruido de recortes estructurales con regiones de diseno muestreadas e informacion de condicionamiento; el modelo de inverse folding aprende a asignar secuencias condicionadas por estructuras moleculares. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Rediseno de secuencia sobre un esqueleto proteico generado (inverse folding condicionado por estructura).
- Generacion conjunta de secuencia y coordenadas atomicas cuando se usa dentro del pipeline completo de BoltzGen (via `design_backbones()`).
- Evaluacion por refolding de los candidatos generados y ranking con seleccion por diversidad en la llamada completa `design()`.
- Protocolos de diseno: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Soporte de ARN y ADN como contexto fijo, aunque no como segmentos generables.
- Integracion con el inverse folder por defecto SolubleMPNN, con opcion de seleccionar BoltzIF (`inverse_fold_model="boltzif"`) o de desactivar el inverse folding (`inverse_fold_model=None`).
- Llamada independiente a `inverse_fold()` para rediseno de secuencia sin evaluacion.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni capacidades multilingues.

## Casos de uso

- Diseno de binders proteina-pequena molecula: el protocolo `protein-small_molecule` emplea BoltzIF como inverse folder por defecto, de modo que el modelo rediseña la secuencia del binder sobre el backbone generado para adaptarlo al bolsillo del ligando.
- Rediseno de secuencia de candidatos generados: tras ejecutar `design_backbones()`, se invoca `inverse_fold()` para obtener secuencias alternativas sobre el mismo esqueleto sin repetir la generacion estructural, lo que permite explorar el espacio de secuencias a bajo coste.
- Generacion de candidatos para cribado experimental: el pipeline devuelve candidatos ordenados con puntuaciones de evaluacion y vistas seleccionadas por diversidad, utilizables como lista priorizada para sintesis y ensayos de union.
- Diseno de peptidos y nanobodies: los protocolos `peptide-anything`, `nanobody-anything` y `antibody-anything` reutilizan el mismo modulo de inverse folding para asignar secuencias a esqueletos con topologias de peptido o de dominio de anticuerpo.
- Rediseno de interfaces de union: en `protein-redesign`, el modelo reasigna secuencias sobre una estructura existente para optimizar la interfaz, teniendo en cuenta que las puntuaciones de interfaz no describen una interfaz real en el caso de rediseno de cadena unica.
- Integracion en flujos de diseno computacional de proteinas: al ser invocable de forma independiente mediante la libreria `ofoldx`, puede insertarse como etapa de un pipeline propio que genere backbones con otro metodo y necesite asignar secuencias, siempre que las estructuras de entrada esten en mmCIF o PDB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 3.069 M de parametros, el modulo de inverse folding es ligero en terminos de pesos, pero el pipeline completo de BoltzGen incluye el trunk Pairformer y el denoiser, de modo que el consumo real depende del protocolo y del tamano de la estructura de entrada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`), con las funciones `design()`, `design_backbones()` e `inverse_fold()`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoltzGen inversefolding (BoltzIF) | 3.069 M | Inverse folding por grafos | no aplica | AGPL-3.0 | Hugging Face (`oteam/boltzgen-inversefolding`) |
| BoltzGen Diverse / Adherence | 482.213 M | Generador de estructuras (difusion EDM + Pairformer) | no aplica | AGPL-3.0 | Hugging Face (`oteam/boltzgen-diverse`, `oteam/boltzgen-adherence`) |
| BoltzGen structure-trained small | 136.886 M | Generador de estructuras (Miniformer) | no aplica | AGPL-3.0 | Hugging Face (`oteam/boltzgen-structure-small`) |
| SolubleMPNN | no disponible | Inverse folding (inverse folder por defecto del pipeline) | no aplica | no disponible | referenciado en la model card, sin enlace |

Los tres primeros son variantes de la misma familia BoltzGen y no alternativas externas; la model card no proporciona comparativas de rendimiento frente a otros metodos de inverse folding como ProteinMPNN o LigandMPNN, por lo que no es posible establecer una comparacion cuantitativa con ellos a partir de la informacion disponible.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de BoltzGen no escribio esta ficha y que se trata de una implementacion no oficial mantenida por OFoldX; el repositorio oficial es `HannesStark/boltzgen`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, incluida la distribucion del codigo fuente de obras derivadas y, en interpretaciones habituales, de servicios en red que la utilicen; conviene revisar el impacto antes de un uso comercial o en producto propietario.
- Coordenadas de cadena lateral incompletas: cuando el inverse folding cambia la identidad de un residuo, las nuevas coordenadas de cadena lateral no estan disponibles hasta una prediccion estructural posterior, lo que afecta a la evaluacion directa de los candidatos rediseñados.
- ARN y ADN solo como contexto fijo: no pueden generarse segmentos de acidos nucleicos.
- Puntuaciones de interfaz no validas en rediseno de cadena unica: en ese caso las puntuaciones de interfaz no describen una interfaz real.
- Sin datos publicados de benchmarks, sesgos, tasas de exito experimental ni evaluaciones de alucinacion estructural en la informacion disponible.
- Dependencia estricta de la libreria `ofoldx` y del formato de entrada estructural; no es un modelo de proposito general.
- El cribado utiliza los atomos presentes en cada estructura, por lo que la calidad del resultado depende de la integridad de la estructura de entrada.
- Riesgo de sobreajuste a las distribuciones del PDB y de AlphaFold DB/Boltz-1 no cuantificado en la documentacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/boltzgen-inversefolding
- Variante diverse: https://huggingface.co/oteam/boltzgen-diverse
- Variante adherence: https://huggingface.co/oteam/boltzgen-adherence
- Variante structure small: https://huggingface.co/oteam/boltzgen-structure-small
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Repositorio oficial de BoltzGen: https://github.com/HannesStark/boltzgen
- Paper (bioRxiv): https://doi.org/10.1101/2025.11.20.689494
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Protein Data Bank: https://www.rcsb.org/
- AlphaFold DB: https://alphafold.ebi.ac.uk/
