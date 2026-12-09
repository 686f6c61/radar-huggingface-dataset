# Roncinante/openbind-challenge1-report

## Resumen

`Roncinante/openbind-challenge1-report` no es un modelo de lenguaje ni un checkpoint de pesos: es un repositorio de Hugging Face que contiene el informe metodologico de la participacion de Marco Abujamra (investigador independiente) en el "OpenBind Blind Challenge 1", un concurso de prediccion a ciegas de estructuras 3D proteina-ligando para la proteasa NS2B-NS3 del virus Zika. El repositorio documenta como se generaron 400 complejos proteina-ligando predichos a partir de 400 moleculas ciegas (SMILES) y la secuencia cerrada de la proteasa.

El nucleo del trabajo se apoya en `OpenBind-0` (checkpoint `of3-ob-2025-06-30-174k.pt`, framework de inferencia `OpenFold3`), ejecutado con 3 semillas aleatorias y 5 muestras de difusion por semilla para producir 15 candidatos por compuesto (6.000 estructuras en total). Sobre esa base se aplico una pipeline propietaria de post-procesado estructural, seleccion de pose y validacion fisica, calibrada exclusivamente con 78 estructuras co-cristal de rayos X publicas de Zika NS2B-NS3 depositadas en el PDB.

La relevancia del repositorio es metodologica, no de modelo: demuestra que una pipeline de co-folding con seleccion de pose calibrada y validacion estereoquimica puede ejecutarse en hardware de consumo (un MacBook Pro M2 Max, aproximadamente 16,9 horas de computo en Apple Metal) para resolver un reto de docking ciego de 400 compuestos. No se publican pesos nuevos ni codigo de la pipeline de seleccion, que es cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de informe metodologico (no contiene pesos de modelo) |
| Parametros totales | No disponible (no es un modelo de parametros; el informe no describe el tamano de `OpenBind-0`) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el informe esta redactado en ingles) |
| Licencia | No disponible (la pipeline de post-procesado y seleccion de pose es propietaria y cerrada; `OpenFold3`, `OpenBind-0` y `RDKit` son open source segun el informe) |
| Formato de pesos | No aplica al repositorio; el checkpoint usado es `of3-ob-2025-06-30-174k.pt` (formato PyTorch `.pt`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo propio. La generacion de estructuras la realiza `OpenBind-0`, un modelo de co-folding (prediccion conjunta de estructura proteina-ligando) ejecutado mediante el framework `OpenFold3`, con muestreo por difusion. Para cada uno de los 400 compuestos se lanzaron 3 semillas independientes con 5 muestras de difusion por semilla, generando 15 complejos candidatos por compuesto y 6.000 estructuras en total.

Sobre ese pool se aplica una pipeline propietaria en tres etapas: (1) verificacion topologica y estereoquimica con `RDKit` (`AssignBondOrdersFromTemplate` y comprobacion de quiralidad tetraedrica 3D), corrigiendo centros estereogenicos invertidos o distorsiones de enlace covalente; (2) scoring de pose y refinamiento esterico local (rigido y torsional) mediante un algoritmo cerrado calibrado sobre 78 estructuras co-cristal de Zika NS2B-NS3 del PDB; y (3) certificacion final con comprobaciones de cotas intramoleculares por geometria de distancias, planaridad de anillos aromaticos, holgura de van der Waals intermolecular y reconstruccion de ordenes de enlace sin `CONECT`, validada con la herramienta oficial `validate_structure_submission`. El informe declara explicitamente cero transplante de coordenadas por MCS (subestructura maxima comun) y ausencia de datos experimentales privados.

## Capacidades

- Prediccion de estructura 3D de complejos proteina-ligando (co-folding) mediante `OpenBind-0` con muestreo de difusion multi-semilla.
- Generacion de pools de poses candidatas (15 por compuesto) para seleccion posterior.
- Correccion estereoquimica automatizada: reasignacion de ordenes de enlace desde plantilla SMILES y deteccion de centros quirales invertidos.
- Refinamiento esterico local para resolver colisiones en el sitio activo.
- Validacion fisica y geometrica de estructuras PDB: cotas de geometria de distancias, planaridad de anillos, clearance de van der Waals y reconstruccion de enlaces.
- Ejecucion en hardware de consumo con aceleracion Apple Metal (MPS), sin cloud ni cluster GPU.
- No incluye capacidades de lenguaje natural, vision, tool calling ni agentes: no es un modelo generativo de texto.

## Casos de uso

- Docking ciego a gran escala en descubrimiento de farmacos: replicar el flujo para cribar cientos de compuestos contra una diana terapeutica concreta, generando un pool de poses por compuesto y seleccionando la mejor con criterios fisicos calibrados sobre estructuras cristalograficas publicas.
- Validacion de pipelines de co-folding: usar el informe como referencia metodologica para disenar protocolos de control de calidad (estereoquimica, colisiones estericas, planaridad) antes de enviar predicciones a un reto o a un cliente.
- Reproduccion en hardware modesto: el caso demuestra que 6.000 complejos pueden generarse en unas 16,9 horas en un MacBook Pro M2 Max, lo que sirve para dimensionar experimentos sin acceso a GPU de datacenter.
- Cribado virtual en dianas de flavivirus: el protocolo (secuencia cerrada de NS2B-NS3, MSA publica, 78 co-cristales PDB) es directamente transferible a otros objetivos de la misma familia viral.
- Auditoria de resultados de retos de prediccion: la seccion de divulgacion de entradas y fuentes de datos (dataset ciego, FASTA, MSA, checkpoint publico) sirve como plantilla de trazabilidad para comites de evaluacion.
- Formacion y docencia en bioinformatica estructural: el desglose por etapas (generacion, seleccion, certificacion) es material didactico para explicar el ciclo completo de un pipeline de co-folding.
- Integracion en flujos de quimioinformatica: el uso de `RDKit` para corregir salidas crudas de difusion es un patron reutilizable en cualquier pipeline que consuma estructuras generadas por modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El informe no incluye metricas de acierto (RMSD, success rate, enrichment factor) ni comparacion con otros participantes del reto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el informe no detalla el consumo de memoria de `OpenBind-0`).
- Hardware empleado en el caso documentado: un unico Apple MacBook Pro M2 Max con memoria unificada, sin cloud ni cluster GPU.
- Tiempo de ejecucion medido: aproximadamente 16,9 horas de computo activo en Apple Metal (MPS) para generar los 6.000 complejos candidatos.
- Post-procesado: aproximadamente 21 minutos en 10 nucleos de CPU para la pipeline completa de seleccion y certificacion sobre los 400 compuestos.
- GPU recomendadas: no disponible. El informe no evalua A100, H100 ni RTX 4090; solo documenta la ejecucion en Apple Silicon.
- Opciones de despliegue: `OpenFold3` (framework de inferencia de `OpenBind-0`) y `RDKit` para quimioinformatica. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: derivables del caso, aproximadamente 2,8 segundos de media por estructura candidata (16,9 h / 6.000 estructuras) en M2 Max; no se reportan cifras para otras GPU.

## Comparativa con modelos similares

No disponible. El informe no compara `OpenBind-0` con alternativas de co-folding (AlphaFold3, Boltz-1, Chai-1 u otras) ni aporta metricas que permitan una comparacion cuantitativa. Tampoco se identifican en la informacion proporcionada otros repositorios de informe equivalentes.

## Limitaciones y advertencias

- El repositorio no contiene pesos, codigo de inferencia ni la pipeline de seleccion de pose: esta ultima es propietaria y cerrada, por lo que los resultados no son reproducibles de extremo a extremo.
- No se publican metricas de rendimiento del reto (RMSD, tasas de exito), de modo que no es posible evaluar la calidad real de las 400 predicciones.
- La calibracion del scoring se hizo exclusivamente sobre 78 estructuras co-cristal de Zika NS2B-NS3 del PDB; el sesgo hacia esa diana y esa conformacion cerrada limita la generalizacion a otras proteinas.
- El uso de 3 semillas y 5 muestras de difusion por compuesto es una eleccion de compromiso coste/cobertura; no se justifica empiricamente en el informe que sea suficiente.
- Riesgo de alucinacion estructural: los modelos de difusion pueden generar poses estereoquimicamente validas pero fisicamente invalidas; el informe mitiga parte del problema con validacion geometrica, pero no sustituye a la validacion experimental.
- Licencia no disponible en el repositorio: no puede asumirse permiso de uso comercial del contenido ni de la metodologia descrita.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-09) es posterior a la fecha actual, lo que sugiere un posible error de metadatos en la plataforma; conviene verificar la vigencia del contenido antes de citarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Roncinante/openbind-challenge1-report
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos del reto, de `OpenBind-0` ni de `OpenFold3`.
