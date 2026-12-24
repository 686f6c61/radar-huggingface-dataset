# Roncinante/openbind-challenge1-report

## Resumen

Roncinante/openbind-challenge1-report no es un modelo de lenguaje, sino un informe tecnico publicado como repositorio de Hugging Face. Documenta la participacion del equipo Cervantes en el OpenBind Blind Challenge 1, un reto ciego de prediccion de complejos proteina-ligando sobre la proteasa NS2B-NS3 del virus Zika (400 complejos ciegos).

El informe describe un pipeline determinista en cuatro etapas que combina una linea base de co-folding de codigo abierto (OpenBind-0) con un motor propietario de refinamiento estructural y seleccion de poses (Cervantes Engine v2.1). El resultado son 400 complejos PDB generados de forma 100 % automatizada a partir de SMILES ciegos y la secuencia de la diana, sin reentrenamiento ni datos posteriores al corte.

Su relevancia es metodologica: detalla controles de integridad ciega, puertas de validez fisica (PoseBusters, MDAnalysis, RDKit) y auditoria de estereoquimica 3D. El repositorio no contiene pesos, tokenizador ni pipeline de inferencia de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal desplegable: informe de un pipeline de co-folding (OpenBind-0 como linea base + post-procesado propietario Cervantes Engine v2.1) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No aplica / no disponible |
| Idiomas soportados | No disponible (contenido del informe en ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene un informe; se mencionan ficheros `.pdb` en formato `8.3f` sin registros `CONECT`) |

## Arquitectura y entrenamiento

El informe describe un flujo en cuatro etapas. La etapa A estandariza cada SMILES ciego con RDKit (topologia de atomos pesados, estados de ionizacion y tautomeros fisiologicos, enlaces rotables, sistemas de anillos y centros estereogenicos 3D R/S y E/Z) y estratifica los ligandos en series peptidomimeticas/non-peptidicas, fragmentos ortostericos de bajo peso molecular y quimiotipos atipicos. La etapa B genera candidatos de pose combinando la ensambladura de semillas de OpenBind-0 (15 muestras: 3 semillas deterministas x 5 muestras de difusion por ligando) con conformeros ETKDGv3 de RDKit y ajustes rotamericos discretos de cadenas laterales del bolsillo, sin alterar la geometria de la cadena principal.

La etapa C aplica el protocolo propietario de seleccion multi-criterio del Cervantes Engine v2.1, invariante a permutaciones de orden de atomos y a duplicacion de candidatos, que elige una unica pose ganadora (15 a 1) por compuesto. La etapa D valida cada `.pdb` releido de disco con cuatro puertas: ocupacion del bolsillo catalitico respecto a la serina catalitica `B:Ser126`, suite completa PoseBusters y MDAnalysis (longitudes y angulos de enlace, choques estericos internos, planaridad de anillos y dobles enlaces, energia interna, distancia minima proteina-ligando y solapamiento de volumen), reconstruccion de ordenes de enlace con `AssignBondOrdersFromTemplate` y auditoria dual de estereoquimica 3D (capas InChI `/t`, `/m`, `/s` y CIP 3D de RDKit con `useLegacyImplementation=False`).

No hubo reentrenamiento ni ajuste fino: las semillas iniciales usan pesos sin modificar de OpenBind-0 y la calibracion se hizo solo con estructuras cristalinas publicas de Zika NS2B-NS3 previas a la evaluacion ciega. En los 400 complejos exportados (214 residuos proteicos en cadenas A y B, 1.624 atomos pesados de proteina) la deriva de coordenadas Cα es de 0,000 Å respecto al marco receptor de OpenBind-0, sin hidrogenos explicitos. El calculo se ejecuto en instancias ARM64 Google Cloud `t2a-standard-32` (160 vCPU en total) con verificacion en Apple Silicon y sellado de manifiesto SHA-256.

## Capacidades

- Prediccion de poses de union en el bolsillo catalitico (S1, S1', S2) de la proteasa NS2B-NS3 del virus Zika para 400 ligandos ciegos.
- Estandarizacion quimica determinista de SMILES: estados de ionizacion, tautomeros, enlaces rotables, sistemas de anillos y estereoquimica R/S y E/Z.
- Estratificacion automatica por quimiotipo a partir de descriptores de grafo 2D.
- Generacion de conformeros 3D con RDKit ETKDGv3 y ajuste rotamerico discreto de cadenas laterales del bolsillo.
- Seleccion determinista de pose unica por consenso multi-criterio (15 a 1) invariante a permutaciones.
- Validacion fisica y estereoquimica automatizada con PoseBusters, MDAnalysis, RDKit e InChI 3D.
- Generacion de manifiestos SHA-256 para trazabilidad de los ficheros de salida.
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Evaluacion de metodologias de co-folding: el informe sirve como referencia para revisar como se combina una linea base de difusion (OpenBind-0) con post-procesado estructural y puertas de validez fisica antes de enviar poses a un reto ciego.
- Diseno de controles de integridad en retos ciegos: documenta comprobaciones de deriva de cadena principal (0,000 Å en Cα) y ausencia de hidrogenos explicitos y registros `CONECT` para demostrar que no hubo manipulacion manual de las poses.
- Validacion de poses en pipelines de drug discovery: las puertas de la etapa D (PoseBusters, MDAnalysis, RDKit) son reutilizables para filtrar poses generadas por cualquier modelo de co-folding antes de priorizar compuestos.
- Auditoria de estereoquimica 3D: el uso combinado de capas InChI (`/t`, `/m`, `/s`) y CIP 3D de RDKit sirve como plantilla para verificar que la pose final conserva la quimica del SMILES de entrada.
- Analisis de obstaculos de cadenas laterales en bolsillos flexibles: el informe describe el ajuste rotamerico discreto para corregir colapsos de cadenas laterales en los subbolsillos S1/S2, escenario comun en dianas con bolsillos flexibles.
- Reproducibilidad y trazabilidad computacional: la combinacion de instancias ARM64 `t2a-standard-32` con sellado SHA-256 es un modelo para documentar el coste y la trazabilidad de una campana de inferencia de 400 complejos.
- Referencia para el estudio de la proteasa NS2B-NS3 del Zika: los 400 complejos generados con restricciones de admisibilidad fisica, estereoquimica y de sitio activo pueden servir de punto de partida para priorizacion de compuestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El informe menciona comprobaciones de validez (deriva de Cα de 0,000 Å, suite PoseBusters completa, auditoria dual de estereoquimica 3D) pero no incluye metricas de acierto frente a estructuras experimentales ni comparaciones numericas con otros equipos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM para el informe en si: el repositorio contiene documentacion, no pesos de un modelo de lenguajes.
- Para replicar la generacion de semillas de la linea base se requiere inferencia de OpenBind-0: 15 muestras (3 semillas de los 5 muestras de difusion) por complejo y 400 complejos.
- El pipeline de refinamiento, seleccion por consenso y verificacion se ejecuto en CPU distribuida: instancias Google Cloud `t2a-standard-32` ARM64, 160 vCPU en total, mas verificacion local en Apple Silicon (serie M).
- No se informa de GPU concreta (A100, H100, RTX 4090) ni de VRAM estimada para OpenBind-0 en el informe.
- No se informa de latencia ni throughput medidos, ni de soporte de servidores de inferencia (vLLM, llama.cpp, Ollama, TGI), que no aplican a este artefacto.
- El almacenamiento debe soportar 400 ficheros `.pdb` con 214 residuos y 1.624 atomos pesados de proteina por complejo, mas el manifiesto SHA-256.

## Comparativa con modelos similares

| Aspecto | openbind-challenge1-report | Alternativa tipo (modelo de co-folding) | Alternativa tipo (informe de reto) |
|---|---|---|---|
| Naturaleza | Informe tecnico de una submission | Pesos y pipeline de inferencia | Documentacion metodologica |
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No aplica | No aplica | No aplica |
| Rendimiento en el reto | No se publican metricas | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad | Repositorio HF publico, 0 descargas, 0 likes | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada para establecer comparativas cuantitativas con otros modelos o informes de la misma categoria.

## Limitaciones y advertencias

- No es un modelo desplegable: no hay pesos, tokenizador, configuracion ni script de inferencia; quien busque un modelo de co-folding o un LLM no encontrara aqui ninguno.
- La licencia no esta indicada, por lo que no se puede asumir uso comercial permitido.
- El motor Cervantes Engine v2.1 es propietario y el informe solo lo describe a nivel funcional: los operadores matematicos y las ecuaciones de seleccion multi-criterio no son reproducibles a partir del texto.
- La seleccion de pose es determinista pero el ranking interno no es auditable externamente; el limite de unica pose por compuesto (15 a 1) descarta informacion de incertidumbre.
- El informe no publica metricas frente a las estructuras experimentales del reto, por lo que no hay evidencia numerica de precision en este documento.
- Los controles se limitan a la diana concreta Zika NS2B-NS3 y a 400 ligandos; la transferibilidad a otras dianas o quimiotipos no esta demostrada.
- El aviso de la model card sobre ausencia de datos posteriores al corte y de seleccion visual manual se basa en la declaracion del autor; no se acompanan ficheros de verificacion independiente en la informacion disponible.
- No hay datos sobre sesgos, riesgo de alucinacion en sentido de LLM (no aplica), limite de contexto ni comportamiento multilingue, porque el artefacto no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes y no se ha actualizado desde el 16 de diciembre de 2026: la validacion por la comunidad es nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Roncinante/openbind-challenge1-report
- No se han encontrado en la busqueda web otros enlaces (paper, blog, repositorio de codigo o demo) asociados a este informe.
